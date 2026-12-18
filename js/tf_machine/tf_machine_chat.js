import {TwitchChat} from 'twitchChat';
import {config as TFMachineConfig} from tfMachineConfig;

export class TFMachineChat extends TwitchChat {
  constructor (tfMachineQueue) {
    super();
    this.tfMachineQueue = tfMachineQueue;
  }

  async handleChatMessage(event) {
    let me = this;
    let commandArr = event.message.text.split(/\s+/);
    let isMod = me.twitchUtils.isUserMod(event.chatter_user_login, event.broadcaster_user_id);

    let command = commandArr[0].trim();


    if (command === "!tfmachine" && isMod) {
      // console.log(`DEBUG: commandArr: ${JSON.stringify(commandArr)}`);
      me.tfMachineQueue.enqueue(commandArr[1].trim());
    }
    
    if (event.cheer) {
      let bits = event.cheer.bits;
      console.log(`bits in message: ${bits}`);

      let thresholdType = TFMachineConfig.bitsToDropLogic;
      let threshold = TFMachineConfig.bitsToDropThreshold;

      function checkThreshold(bitAmount) {
        if (threshold === 'equal') {
          return bitAmount === threshold;
        } else if (threshold === 'surpass') {
          return bitAmount >= threshold;
        }

        return false;
      }
      // ...

      if (checkThreshold(bits)) {
        me.tfMachineQueue.enqueue(event.chatter_user_login);
      }
    } else {
      // ...
    }
  }

  async handleChatNotification(event) {
  }


}