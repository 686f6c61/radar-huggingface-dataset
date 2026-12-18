# WeReCooking/Duo-1.0-Distill-WebGPU-INT8

## Resumen

Duo-1.0-Distill-WebGPU-INT8 es una conversion experimental a WebGPU e INT8 del modelo Duo 1.0 Distill, desarrollada por el usuario WeReCooking a partir de los checkpoints oficiales de inclusionAI (Duo-1.0-distill-quant y Duo-1.0-causal-base) y del modelo de chat Qwen2.5-1.5B-Instruct. Se trata de un paquete orientado a ejecucion en navegador que combina un modelo de difusion (DiT) para generacion conjunta de video y audio, un codec causal con decodificador de video y audio, un extractor de caracteristicas de texto basado en Qwen3-VL con adaptador Duo y un modelo de dialogo separado en GGUF.

El paquete no es una release oficial de inclusionAI ni de MiniMax, sino una adaptacion de pesos modificados y assets de runtime para la demo Duo WebGPU alojada en Hugging Face Spaces. La inferencia es por turnos y, segun el propio autor, no alcanza tiempo real ni siquiera en una RTX 5090. El repositorio ocupa 35,90 GB en unidades decimales y los pesos suman aproximadamente 1.777 millones de parametros segun los metadatos del Hub.

Su relevancia radica en que demuestra una via practica para llevar un modelo generativo multimodal (avatar con voz y movimiento facial) a un entorno WebGPU con cuantizacion INT8 empaquetada, aunque con fuertes restricciones de licencia y de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: DiT (difusion) para video/audio, codec causal con decodificador de video y audio, extractor de texto Qwen3-VL con adaptador Duo, modelo de dialogo Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.777.088.000 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 empaquetado (proyecciones principales con productos punto INT8 con signo), FP8 requantizado por canal de salida, formatos mixtos en el resto, GGUF para los ficheros de texto |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (con restricciones territoriales); componentes Qwen bajo licencia Qwen |
| Formato de pesos | .duo (directorio JSON UTF-8 de 16 KiB seguido de arrays binarios tipados), ONNX, GGUF |

## Arquitectura y entrenamiento

El paquete integra varios componentes con funciones diferenciadas. Los ficheros `dit0.duo` a `dit49.duo` corresponden a un modelo de difusion (DiT) convertido desde Duo Distill Quant: las proyecciones originales en FP8 se requantizaron por canal de salida para productos punto INT8 empaquetados en WebGPU, y las tablas de modulacion se calcularon para el esquema de destilacion de cuatro pasos y la actualizacion final de cache limpia. Los ficheros `vae0.duo` a `vae35.duo`, `decoder.duo`, `sound.onnx` y `portrait.onnx` derivan del codec causal de Duo-1.0-causal-base: el decodificador de video usa matrices INT8 empaquetadas, mientras que el decodificador de audio y el codificador visual de un solo fotograma son exportaciones ONNX de geometria fija. La exportacion de retrato reduce la convolucion causal al segmento temporal activo para una sola imagen.

El resto del paquete incluye `context.duo`, `intent.duo`, `refine0.duo` y `refine1.duo` con datos precalculados de contexto, prompt y refinamiento; `conditioning.gguf`, un extractor de caracteristicas de texto cuantizado de 50 capas; y `chat.gguf`, el modelo de dialogo separado. Ninguno de los dos GGUF ejecuta el avatar por si solo. El modelo de video genera de forma conjunta habla y movimiento facial. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion conjunta de video y audio para avatar: el modelo de video produce habla y movimiento facial de forma simultanea.
- Generacion de voz a partir de texto mediante el decodificador de audio en ONNX.
- Codificacion y decodificacion visual con codec causal, incluyendo exportacion especifica para retrato de un solo fotograma.
- Extraccion de caracteristicas de texto con Qwen3-VL y adaptador Duo para condicionar la generacion.
- Dialogo conversacional mediante el modelo de chat Qwen2.5-1.5B-Instruct cuantizado en GGUF.
- Ejecucion en navegador mediante WebGPU con pesos INT8 empaquetados.
- Inferencia por turnos (no en tiempo real).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingueismo especifico del avatar.

## Casos de uso

- Avatares conversacionales en navegador: el paquete permite generar un avatar con voz y movimiento facial directamente en el cliente mediante WebGPU, sin servidor de inferencia, usando el loader del Space Duo WebGPU.
- Demostraciones interactivas de investigacion: util para prototipar interfaces de avatar por turnos en entornos web donde no se puede desplegar infraestructura GPU dedicada.
- Pruebas de cuantizacion INT8 en WebGPU: sirve como referencia tecnica para evaluar el rendimiento de productos punto INT8 empaquetados en proyecciones de un DiT y en decodificadores de video.
- Generacion de retratos animados: la exportacion `portrait.onnx` reduce la convolucion causal al segmento temporal activo, adecuada para animar una unica imagen fija con voz.
- Investigacion en codecs causales de video y audio: los ficheros `vae*.duo` y `decoder.duo` permiten estudiar la decodificacion de video con matrices INT8 y audio con ONNX de geometria fija.
- Evaluacion de pipelines multimodales condicionados por texto: el extractor `conditioning.gguf` (Qwen3-VL con adaptador Duo) y el modelo de chat `chat.gguf` permiten montar un flujo de dialogo que condicione la generacion del avatar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la implementacion en navegador es por turnos y no alcanza tiempo real en una RTX 5090 probada; no se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete completo ocupa 35,90 GB en disco, por lo que la carga completa en memoria requerira un orden de magnitud similar si no se carga por partes.
- GPU recomendadas: el autor menciona pruebas en RTX 5090; no se detallan otras GPU.
- Cabe en GPU de consumo: si, segun la prueba del autor en RTX 5090, aunque sin alcanzar tiempo real; no se confirma compatibilidad con GPU de gama inferior.
- Opciones de despliegue: el Space Duo WebGPU con su loader y manifiesto especificos; los ficheros `.duo` son propietarios de esta implementacion WebGPU y no son compatibles con vLLM, llama.cpp, Ollama ni TGI. Los GGUF (`conditioning.gguf`, `chat.gguf`) si podrian cargarse con runtimes GGUF, pero no ejecutan el avatar por si solos.
- Latencia y throughput: no disponibles; el autor solo indica que no es tiempo real en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo-1.0-Distill-WebGPU-INT8 | 1.777 M (metadatos) | no disponible | por turnos, no tiempo real en RTX 5090 | minimax-h3-community-license | Hugging Face (conversion no oficial) |
| Duo-1.0-distill (inclusionAI) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | no disponible en esta ficha | no disponible en esta ficha | Qwen license | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax H3 Community License excluye la concesion estandar para la UE, Reino Unido, Republica de Corea y Estados Unidos, e incluye limites territoriales, politica de uso aceptable y restricciones de uso y redistribucion.
- Requiere consentimiento u otros derechos validos para usar la imagen de una persona.
- Conversion no oficial: no es una release de inclusionAI ni de MiniMax; los pesos estan modificados y solo deben usarse con el codigo y manifiesto correspondientes.
- Los ficheros `.duo` son especificos de esta implementacion WebGPU y no son portables a otros runtimes.
- Inferencia por turnos: no alcanza tiempo real en RTX 5090, lo que limita su uso en produccion interactiva.
- Los GGUF incluidos (`conditioning.gguf`, `chat.gguf`) no ejecutan el avatar por si solos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- El tamano del repositorio (35,90 GB) puede ser prohibitivo para clientes web con ancho de banda limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WeReCooking/Duo-1.0-Distill-WebGPU-INT8
- Space Duo WebGPU: https://huggingface.co/spaces/WeReCooking/Duo-WebGPU
- Benchmark y limitaciones del Space: https://huggingface.co/spaces/WeReCooking/Duo-WebGPU/blob/main/README.md
- Modelo base Duo Distill: https://huggingface.co/inclusionAI/Duo-1.0-distill
- Checkpoint Duo Distill Quant: https://huggingface.co/inclusionAI/Duo-1.0-distill-quant
- Checkpoint Duo Causal Base: https://huggingface.co/inclusionAI/Duo-1.0-causal-base
- Modelo de chat Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Discusiones del repositorio: https://huggingface.co/WeReCooking/Duo-1.0-Distill-WebGPU-INT8/discussions
