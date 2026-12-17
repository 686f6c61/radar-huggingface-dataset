# qualcomm/NeuTTS-2E

## Resumen

NeuTTS-2E es un modelo compacto de texto a voz (TTS) con control emocional, desarrollado por Neuphonic y empaquetado por Qualcomm para su despliegue en dispositivos con chips Snapdragon. Combina un backbone de lenguaje causal Qwen3 de 236 millones de parámetros con el códec neural de audio NeuCodec a 50 Hz, y genera voz en inglés a 24 kHz con cuatro hablantes fijos y siete emociones. El checkpoint completo en precisión float ocupa 671 MB.

La característica diferencial es que no realiza clonación de voz: los cuatro hablantes se distribuyen como códigos de referencia pre-codificados, de modo que nunca se lee audio de referencia ni se invoca el encoder del códec. El backbone se exporta como dos grafos (prefill de 128 tokens y decode de un solo token) unidos en un único binario de contexto con pesos compartidos; el ensamblado del prompt, el condicionamiento emocional, el muestreo y la decodificación con NeuCodec se ejecutan en CPU dentro de la aplicación.

Este repositorio de Hugging Face contiene ficheros pre-exportados en formato QNN_CONTEXT_BINARY para una lista amplia de chipsets Qualcomm (Snapdragon 8 Elite Gen 5, Snapdragon X Elite, Dragonwing IQ-8275, SA8295P, entre otros) con QAIRT 2.51. Es relevante porque permite TTS neuronal de baja latencia completamente en dispositivo, sin depender de la nube, en móviles, PC y plataformas embebidas de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LM causal Qwen3 (236M) + codec neural NeuCodec a 50 Hz |
| Parametros totales | 236M (backbone LM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prefill de 128 tokens; contexto de decodificacion de 2048 tokens (variante prompt_ar128_cl2048) |
| Tipos de cuantizacion | Float (QNN_CONTEXT_BINARY); no se documentan otras precisiones en la informacion disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN_CONTEXT_BINARY (pre-exportado para Qualcomm AI Hub); checkpoint base en PyTorch |
| Tamano del checkpoint (float) | 671 MB |
| Frecuencia de muestreo de audio | 24 kHz |
| Pipeline | text-to-audio |
| Libreria | pytorch |

## Arquitectura y entrenamiento

El modelo acopla dos componentes: un backbone de lenguaje causal Qwen3 de 236M de parametros que modela la secuencia de tokens de audio condicionada por el texto y la emocion, y el codec neural NeuCodec que opera a 50 Hz y reconstruye la onda a 24 kHz. El backbone se exporta en dos grafos separados (prefill de 128 tokens y decode autoregresivo de un token) que comparten pesos dentro de un mismo binario de contexto. La logica auxiliar (ensamblado del prompt, condicionamiento emocional, muestreo y decodificacion con NeuCodec) permanece en CPU.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el diseno orientado a dispositivo: hablantes fijos pre-codificados que eliminan la necesidad de clonacion en tiempo de ejecucion, y una separacion prefill/decode optimizada para el runtime QNN de Qualcomm.

## Capacidades

- Generacion de voz en ingles a 24 kHz con calidad natural.
- Control emocional: siete emociones disponibles por hablante.
- Cuatro hablantes fijos incluidos como codigos de referencia pre-codificados.
- Sin clonacion de voz: no se procesa audio de referencia en inferencia.
- Ejecucion en dispositivo con baja latencia (tag real_time) en chipsets Qualcomm.
- Integracion con Android y plataformas embebidas Qualcomm via QNN.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Asistentes de voz en movil sin conexion: el modelo se ejecuta sobre el NPU/CPU del Snapdragon con QNN_CONTEXT_BINARY, ofreciendo TTS en ingles con emociones sin enviar texto a la nube y con latencia de tiempo real.
- Lectura de notificaciones y mensajes en Android: con 236M de parametros y 671 MB en float, cabe en el presupuesto de memoria de un telefono de gama alta y puede sintetizar avisos breves con entonacion emocional.
- Sistemas de infoentretenimiento en automocion: el soporte para SA8295P y otros chipsets de la familia Dragonwing permite integrar respuestas de voz en el coche con hablantes fijos y emociones controladas.
- Accesibilidad para personas con discapacidad visual: narracion de contenido en pantalla en dispositivos Snapdragon X Elite y moviles, con cuatro voces distintas para diferenciar roles o contextos.
- Kioscos y terminales interactivas: respuestas de voz locales en dispositivos embebidos (IQ-8275, QCS8550, IQ-9075) sin dependencia de conectividad ni coste por peticion.
- Prototipado de experiencias conversacionales con emociones: el condicionamiento emocional permite disenar dialogos donde el tono varia segun el estado de la conversacion, usando los siete estados disponibles.
- Evaluacion y benchmarking de TTS en dispositivo: Qualcomm AI Hub permite perfilar latencia y memoria en chips concretos para decidir despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, etc.) en la informacion disponible. La model card incluye una tabla de rendimiento de inferencia por chipset (tiempo de inferencia en ms y rango de memoria pico en MB) para la variante prompt_ar128_cl2048, pero los valores concretos aparecen truncados en la informacion proporcionada y no se pueden reproducir aqui. Se recomienda consultar la pagina de Qualcomm AI Hub del modelo para las metricas completas por dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada: 671 MB para el checkpoint en float; el binario QNN_CONTEXT_BINARY ocupa un espacio similar en almacenamiento y se carga en memoria del dispositivo.
- Chipsets soportados con assets pre-exportados: Snapdragon 8 Elite Gen 5 For Galaxy, Snapdragon 8 Elite For Galaxy, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Dragonwing IQ-8275, Dragonwing QCS8550 (proxy), Dragonwing IQ-9075, SA8295P, Snapdragon 8 Elite Extreme Gen 6 y Snapdragon 8 Elite Gen 6.
- GPU de escritorio: no se documenta soporte para A100, H100 ni RTX 4090; el despliegue esta orientado a QNN en hardware Qualcomm.
- Opciones de despliegue: runtime QNN con QAIRT 2.51 sobre los binarios pre-exportados, o exportacion personalizada con la libreria Qualcomm AI Hub Models (v0.69.0) para pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.
- Latencia y throughput: la model card etiqueta el modelo como real_time y proporciona tiempos de inferencia por chipset en Qualcomm AI Hub, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar NeuTTS-2E con alternativas concretas (parametros, contexto, rendimiento y licencia de otros modelos TTS). La comparativa queda como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- Solo cuatro hablantes fijos y siete emociones; no hay clonacion de voz ni voces personalizadas.
- La longitud de contexto del backbone es limitada (prefill de 128 tokens, contexto de decodificacion de 2048 tokens), lo que restringe la longitud de texto por sintesis.
- Los assets pre-exportados estan atados a chipsets y versiones de SDK concretas (QAIRT 2.51); cambios de runtime pueden requerir re-exportacion.
- No se documentan datos de entrenamiento ni evaluaciones de sesgo o robustez; el riesgo de alucinacion en TTS se traduce en posibles errores de pronunciacion o prosodia no medidos aqui.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del checkpoint base neuphonic/neutts-2e y del codec NeuCodec.
- Al ejecutarse en dispositivo, el rendimiento depende fuertemente del chipset; no hay datos publicados en esta ficha para GPUs de escritorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/NeuTTS-2E
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/neutts_2e
- Repositorio Qualcomm AI Hub Models (NeuTTS-2E): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/neutts_2e
- Implementacion de referencia de NeuTTS-2E (Neuphonic): https://github.com/neuphonic/neutts
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia: https://arxiv.org/abs/2509.09550
- Checkpoint base: neuphonic/neutts-2e (referenciado en la model card)
