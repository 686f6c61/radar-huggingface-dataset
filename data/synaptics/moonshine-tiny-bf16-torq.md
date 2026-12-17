# Synaptics/moonshine-tiny-bf16-torq

## Resumen

`Synaptics/moonshine-tiny-bf16-torq` es una versión compilada y cuantizada en bf16 del modelo de reconocimiento automático del habla (ASR) Moonshine Tiny, originalmente desarrollado por Useful Sensors y redistribuido por Synaptics para su despliegue en los aceleradores de borde de la familia Astra SL2600 y SL1600 mediante el compilador Torq. El modelo resuelve la transcripción de voz en tiempo real en dispositivos con recursos muy limitados: a diferencia de Whisper, que procesa la entrada en ventanas fijas de 30 segundos, Moonshine emplea una arquitectura de longitud variable que solo computa la duración real del audio recibido, lo que reduce de forma notable el coste de inferencia en fragmentos cortos.

La variante Tiny cuenta con aproximadamente 27 millones de parámetros y acepta como entrada una forma de onda mono de 16 kHz de hasta 30 segundos, devolviendo una secuencia de identificadores de token. El repositorio, de 0,7 GB, contiene los artefactos ya compilados para Torq (encoder y decoder) junto con los modelos fuente en `Synaptics/Moonshine`, y se distribuye bajo licencia MIT, lo que facilita su integración tanto en prototipos como en productos comerciales.

Su relevancia actual radica en que permite ejecutar ASR de calidad razonable completamente en el dispositivo (MPU y NPU de Synaptics) sin depender de la nube, con latencias de decenas de milisegundos por token en el decoder, algo crítico para interfaces de voz, wearables y electrónica de consumo con presupuesto energético restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer con procesamiento de audio de longitud variable (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | ~27 M (variante Tiny) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio de hasta 30 s a 16 kHz) |
| Tipos de cuantizacion | bf16 (modelo compilado para Torq); la model card indica "Quantization: None" para el modelo fuente |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card menciona la version en ingles como open source) |
| Licencia | MIT |
| Formato de pesos | Artefactos compilados de Torq (repo de 0,7 GB); modelos fuente en `Synaptics/Moonshine` |

## Arquitectura y entrenamiento

Moonshine sigue un esquema encoder-decoder orientado a ASR. El encoder consume la forma de onda cruda (array 1D de floats, audio mono a 16 kHz) y el decoder genera la secuencia de tokens de texto. La innovacion principal frente a Whisper es la arquitectura de longitud variable: en lugar de rellenar siempre hasta 30 segundos, el modelo calcula solo la porcion correspondiente al audio real, lo que se traduce en un coste computacional proporcional a la duracion de la locucion. En esta ficha concreta, los pesos se han convertido a bf16 y compilado con Torq v2.0.0 para ejecutarse en los MPU/NPU de Synaptics.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales como decodificacion especulativa o atencion lineal; unicamente se documenta el diseno de longitud variable y las metricas de inferencia en hardware SL2610 (decoder: 15,6 ms por inferencia, 64,1 inferencias/s; encoder con 5 s de audio: 156,1 ms, 6,4 inferencias/s).

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio mono de 16 kHz en formato de forma de onda cruda.
- Procesamiento de audio de hasta 30 segundos por peticion, con coste proporcional a la duracion real.
- Salida como secuencia de identificadores de token (integers), pensada para ser decodificada a texto por el pipeline de la aplicacion.
- Ejecucion en tiempo real en hardware de borde (Synaptics Astra SL2600 con Torq y SL1600 con Synap).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo; es exclusivamente un modelo ASR.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card menciona la publicacion de la version en ingles).

## Casos de uso

- Interfaces de voz en wearables y auriculares: el modelo transcribe fragmentos cortos de audio en el propio dispositivo con latencias de decenas de milisegundos en el decoder (64,1 inferencias/s en SL2610), lo que permite activacion por voz y comandos locales sin enviar audio a la nube.
- Domotica y electrodomesticos conectados: integrado en un MPU Astra SL2600, el modelo puede reconocer ordenes habladas ("enciende la luz", "pon el temporizador") con una huella de ~27 M de parametros, compatible con presupuestos de memoria de unos pocos cientos de MB.
- Subtitulado y notas de voz offline: al procesar audio de hasta 30 segundos por ventana y solo computar la duracion real, es adecuado para transcribir mensajes de voz en aplicaciones moviles o grabadoras digitales sin conexion.
- Kioscos y terminales de atencion: combinado con un decodificador de texto y una logica de dialogo, sirve para capturar la consulta del usuario en entornos ruidosos controlados y con baja latencia percibida.
- Automocion y manos libres: transcripcion de comandos cortos en cabina sobre hardware embebido, donde el coste energetico y la ausencia de dependencia de red son requisitos criticos.
- Accesibilidad: transcripcion en tiempo real de conversaciones presenciales en dispositivos de bajo coste para personas con discapacidad auditiva, aprovechando la licencia MIT para su redistribucion en productos.
- Pipelines de voz a texto en IoT industrial: registro de incidencias por voz por parte de operarios en planta, con procesamiento local que evita enviar datos sensibles fuera del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia en hardware SL2610 con Torq v2.0.0:

| Plataforma | Etapa del modelo | Entorno | Tiempo de inferencia (ms) | Inferencias/s |
|---|---|---|---|---|
| SL2610 | Moonshine Tiny Decoder | Torq v2.0.0 | 15,6 | 64,1 |
| SL2610 | Moonshine Tiny Encoder (audio de 5 s) | Torq v2.0.0 | 156,1 | 6,4 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al tratarse de un modelo de ~27 M de parametros en bf16, los pesos ocupan del orden de decenas de MB (el repositorio completo, con artefactos compilados, pesa 0,7 GB); no se proporciona una cifra oficial de memoria en ejecucion.
- GPU recomendadas: no aplica en el caso de uso previsto; el modelo esta compilado para MPU/NPU de Synaptics Astra SL2600 (Torq) y SL1600 (Synap), no para GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible; la informacion proporcionada no documenta ejecucion en CUDA ni en GPUs como RTX 4090.
- Opciones de despliegue: compilador y runtime Torq v2.0.0 (documentacion en synaptics-torq.github.io), con ejemplos en los repositorios `synaptics-torq/torq-examples` y `synaptics-astra-demos/sl2610-examples`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en SL2610, 15,6 ms por paso de decoder (64,1 pasos/s) y 156,1 ms para codificar 5 segundos de audio (6,4 codificaciones/s). No se dispone de cifras de latencia extremo a extremo ni de WER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Synaptics/moonshine-tiny-bf16-torq | ~27 M | Audio mono 16 kHz hasta 30 s, longitud variable | MIT | Hugging Face (artefactos Torq) |
| Moonshine Tiny (fuente, Useful Sensors) | ~27 M | Audio mono 16 kHz hasta 30 s, longitud variable | MIT | Hugging Face (`Synaptics/Moonshine`) |
| Whisper Tiny (OpenAI) | ~39 M | Ventanas fijas de 30 s | MIT | Hugging Face / openai/whisper |

La comparativa se limita a estos modelos porque la informacion disponible no incluye datos de rendimiento (WER) que permitan contrastar calidad frente a alternativas como Whisper Base o modelos ASR de borde de otros fabricantes. La ventaja estructural de Moonshine frente a Whisper es el procesamiento de longitud variable, que evita computar silencio de relleno en audios cortos.

## Limitaciones y advertencias

- No se han publicado datos de sesgo, dominios de entrenamiento ni evaluacion de robustez frente a ruido, acentos o audio de baja calidad.
- Riesgo de alucinacion en transcripciones de audio ambiguo o con ruido de fondo: no hay informacion sobre mecanismos de mitigacion.
- Idioma: la model card solo menciona explicitamente la version en ingles; el soporte de otros idiomas no esta confirmado en la informacion disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial tanto del modelo fuente como del compilado, segun la model card.
- El modelo esta empaquetado para el runtime Torq y el hardware Astra SL2600/SL1600; no es directamente ejecutable en stacks convencionales de GPU sin recompilar o reconvertir los pesos fuente.
- La entrada esta limitada a audio mono de 16 kHz y 30 segundos por peticion; audios mas largos requieren segmentacion y ensamblado externo de transcripciones.
- No incluye funcionalidades de puntuacion, diarizacion de hablantes ni marcas de tiempo; la salida es unicamente una secuencia de token IDs.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica del artefacto compilado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptics/moonshine-tiny-bf16-torq
- Modelo fuente: https://huggingface.co/Synaptics/Moonshine
- Documentacion del compilador Torq: https://synaptics-torq.github.io/torq-compiler/v/latest/
- Tutorial Speech-To-Text SL2600: https://developer.synaptics.com/docs/sl/sl2600/introduction
- Tutorial Speech-To-Text SL1600: https://developer.synaptics.com/docs/sl/sl1600/getting-started/speech-to-text#useful-sensorss-moonshine
- Ejemplos Torq: https://github.com/synaptics-torq/torq-examples
- Ejemplos SL2610: https://github.com/synaptics-astra-demos/sl2610-examples
- Synaptics AI Developer Zone: https://developer.synaptics.com
- Portal de soporte Astra: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
