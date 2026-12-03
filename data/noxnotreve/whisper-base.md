# NoxNotreve/whisper-base

## Resumen

Whisper Base LiteRT es una exportacion al formato LiteRT (`.tflite`) del modelo de reconocimiento automatico del habla `openai/whisper-base`, publicada por el usuario NoxNotreve en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de OpenAI a un formato optimizado para inferencia en dispositivos, lo que permite ejecutar la transcripcion de audio en entornos con recursos limitados como moviles, navegadores o sistemas embebidos.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper en su variante base, con aproximadamente 74 millones de parametros, y procesa ventanas de audio de 30 segundos representadas como espectrogramas mel de 80 canales. La exportacion expone dos firmas claras, `encode` y `decode`, que facilitan la integracion en pipelines de inferencia personalizados sin depender del framework original de PyTorch.

Su relevancia actual radica en la creciente demanda de transcripcion local y privada: al distribuirse como un unico fichero `.tflite` de unos 0,4 GB en FP32, permite desplegar ASR en el dispositivo sin envio de audio a servidores externos. La licencia Apache 2.0 del modelo base se mantiene, lo que habilita uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | ~74 millones (heredados de openai/whisper-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos; 128 tokens de decodificacion por paso |
| Tipos de cuantizacion | FP32 (unico fichero publicado: `whisper_base_30s_f32.tflite`) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base de OpenAI: un encoder transformer que transforma el espectrograma mel de entrada (`float32[1,80,3000]`, es decir, 80 canales mel por 3000 frames correspondientes a 30 segundos) en una secuencia de representaciones ocultas de dimension 512 y longitud 1500 (`float32[1,1500,512]`). El decoder es autorregresivo y recibe las representaciones del encoder, los tokens previos (`int32[1,128]`) y una mascara de atencion causal (`float32[1,1,128,128]`), produciendo logits sobre un vocabulario de 51865 tokens (`float32[1,128,51865]`).

No se aporta informacion sobre el proceso de entrenamiento en esta publicacion: es una conversion de pesos, no un fine-tuning. El modelo base original de OpenAI fue entrenado con 680 000 horas de audio supervisado (segun la documentacion publica de Whisper), pero ese dato corresponde al modelo de origen y no se detalla en la model card de esta exportacion. La innovacion tecnica de esta version es exclusivamente el empaquetado en LiteRT con firmas separadas para encoder y decoder, lo que permite orquestar la decodificacion autorregresiva desde runtimes ligeros como TensorFlow Lite, LiteRT o MediaPipe.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante la firma `encode`/`decode`.
- Procesamiento de audio en ventanas de 30 segundos con espectrograma mel de 80 canales.
- Decodificacion autorregresiva con vocabulario de 51865 tokens.
- Ejecucion en dispositivo (on-device) gracias al formato LiteRT, sin dependencia de PyTorch en inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Whisper soporta multiples idiomas, pero esta exportacion no lo declara).
- Tool calling / function calling: no soportado (modelo de ASR).
- Modo thinking, vision o audio generativo: no disponible.
- Soporte de agentes: no aplica.

## Casos de uso

- Transcripcion local en aplicaciones moviles: el fichero `.tflite` puede embeberse en apps Android o iOS mediante LiteRT, transcribiendo notas de voz sin enviar audio a la nube y preservando la privacidad del usuario.
- Subtitulado en tiempo casi real en el navegador: con TensorFlow.js o runtimes WASM compatibles con TFLite, se puede procesar audio capturado por el microfono en ventanas de 30 segundos para generar subtitulos en aplicaciones web.
- Procesamiento por lotes en dispositivos de borde: en Raspberry Pi o dispositivos IoT con aceleradores, la firma `encode`/`decode` permite transcribir grabaciones almacenadas localmente en entornos sin conectividad.
- Prototipado rapido de pipelines ASR: las firmas explicitas facilitan integrar el modelo en frameworks propios de inferencia (C++, Python con intérprete TFLite) sin cargar la libreria completa de Transformers.
- Investigacion en eficiencia de ASR: util como referencia para comparar latencia y consumo entre la version PyTorch y la version LiteRT en el mismo hardware.
- Preprocesado de voz para asistentes domoticos: transcripcion de comandos de voz en altavoces inteligentes con recursos de memoria limitados, dado el tamano contenido del modelo base.
- Generacion de transcripciones para analitica de reuniones en entornos con requisitos de residencia de datos, al no requerir servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero FP32 ocupa aproximadamente 0,4 GB; en inferencia se recomienda al menos 1 GB de memoria libre para acomodar tensores intermedios (entrada mel de 80x3000 y salida de logits 128x51865).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En caso de aceleracion, GPUs integradas o moviles con delegados LiteRT (GPU delegate) son suficientes.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con mas de 1 GB de memoria; tambien en CPU moderna.
- Opciones de despliegue: interprete LiteRT / TensorFlow Lite, MediaPipe, TensorFlow.js (WASM/WebGL), y wrappers personalizados en C++ o Python. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.tflite`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoxNotreve/whisper-base (esta ficha) | ~74 M | 30 s | TFLite FP32 | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 M | 30 s | PyTorch safetensors | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~244 M | 30 s | PyTorch safetensors | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | ~39 M | 30 s | PyTorch safetensors | Apache 2.0 | Hugging Face |

La diferencia principal frente a `openai/whisper-base` es el formato de distribucion: esta version esta pensada para runtimes ligeros, mientras que la original requiere PyTorch o Transformers. Frente a `whisper-small` y `whisper-tiny`, el tamano intermedio de base ofrece un equilibrio entre precision y consumo, aunque no se dispone de datos de benchmarks especificos de esta exportacion para cuantificar la diferencia.

## Limitaciones y advertencias

- Modelo de conversion, no de entrenamiento: cualquier sesgo o limitacion del Whisper base original se hereda sin cambios.
- Riesgo de alucinacion: Whisper puede generar texto plausible en segmentos de silencio o ruido, un comportamiento documentado en el modelo original y no corregido en esta exportacion.
- Idiomas soportados no declarados: la model card no especifica que idiomas cubre esta version, por lo que no se puede garantizar el rendimiento multilingue sin pruebas propias.
- Ventana fija de 30 segundos: audios mas largos requieren segmentacion manual y concatenacion de resultados, con posible perdida de contexto entre ventanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda mantener la atribucion a OpenAI y revisar los terminos del modelo base.
- Formato limitado: al ser `.tflite`, no se integra con ecosistemas como Hugging Face Transformers, vLLM o llama.cpp, lo que reduce las opciones de despliegue estandar.
- Sin cuantizacion disponible: solo se publica FP32, por lo que no se aprovechan las ventajas de tamano y velocidad de INT8 en dispositivos de bajos recursos.
- Repositorio con pocas descargas (40) y sin likes: no hay evidencia de validacion comunitaria ni de pruebas de calidad reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoxNotreve/whisper-base
- Modelo base original: https://huggingface.co/openai/whisper-base
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Documentacion de LiteRT: https://ai.google.dev/edge/litert
- Documentacion de TensorFlow Lite: https://www.tensorflow.org/lite
