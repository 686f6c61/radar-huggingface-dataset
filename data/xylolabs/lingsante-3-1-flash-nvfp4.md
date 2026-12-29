# Xylolabs/LingSante-3.1-flash-NVFP4

## Resumen

LingSante-3.1-flash-NVFP4 es una cuantizacion a NVFP4 (FP4 E2M1 con grupos de 16, formato `nvfp4-pack-quantized` de `compressed-tensors`) del modelo inclusionAI/LingSante-3.1-flash, publicada por Xylolabs. El modelo original es un transformer hibrido con arquitectura denominada "bailing", de tipo MoE (mixture of experts), segun las etiquetas del repositorio. La cuantizacion se ha realizado con OBS/GPTQ sobre las proyecciones enrutadas de los expertos (capas 4 a 71 y capa MTP 72), manteniendo en BF16 las capas densas 0 a 3, la atencion, los expertos compartidos, los routers, las normalizaciones, los embeddings y `lm_head`.

La relevancia de esta ficha es practica: el checkpoint pesa 345,5 GB y esta pensado para servirse en vLLM 0.35.0 sobre GPU NVIDIA Hopper (H100/H200) con el backend `--moe-backend marlin`. Incluye mediciones de fidelidad (KL y top-1) frente al checkpoint FP8 original deincrementado a BF16, comparando W4A16 y W4A4 frente a builds RTN del mismo tamano.

El repositorio tiene licencia MIT y esta etiquetado como `text-generation`, `conversational` y `custom_code`. No se publican datos de parametros totales, contexto nativo ni idiomas en la informacion disponible; el unico dato de contexto citado es la cache de 0,4 GB para una ventana de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido tipo "bailing" con MoE (etiquetas `bailing`, `bailing_hybrid`, `moe`); requiere `custom_code` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cifra en 0,4 GB la cache para una ventana de 32K) |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, FP4 E2M1 con grupos de 16); modos W4A16 y W4A4 en proyecciones enrutadas de expertos; BF16 en capas densas 0-3, atencion, expertos compartidos, routers, normas, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 345,6 GB); existe variante GGUF en Xylolabs/LingSante-3.1-flash-GGUF |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/LingSante-3.1-flash, en la revision `7a6274439e29a425e62f0189dee2b4068ced0301`. Las etiquetas indican una arquitectura MoE hibrida denominada "bailing" (`bailing_hybrid`), con una capa MTP (multi-token prediction) identificada como capa 72. La capa de cuantizacion de Xylolabs actua sobre las proyecciones enrutadas de los expertos de las capas 4 a 71 mas la capa 72; el resto de modulos, incluidos routers y expertos compartidos, permanecen en BF16, lo que preserva la precision de enrutamiento y de la normalizacion.

La cuantizacion emplea OBS/GPTQ (no RTN), con soporte para dos modos: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4; en la medicion de precision se emula por software en SM90). No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion especulativa mas alla de la capa MTP.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`), con pipeline `text-generation`.
- Razonamiento y codigo: no hay evaluaciones especificas publicadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la model card menciona un flujo de "quickstart with agents" para agentes de codigo, pero no describe capacidades de agente del modelo).
- Multilingue: no disponible.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explicito.
- Vision y audio: no disponibles.

## Casos de uso

- Servicio de inferencia en produccion sobre GPU Hopper: desplegar el modelo con vLLM 0.35.0 y `--moe-backend marlin` en cuatro H200 de 141 GB para tareas de generacion y chat. La cuantizacion W4A16 permite reducir el ancho de banda de memoria de los expertos enrutados, que son la mayor parte del peso.
- Evaluacion comparativa de esquemas de cuantizacion FP4: usar las metricas KL/top-1 publicadas (WikiText-2, chat, held-out) como referencia para medir el impacto de W4A16 frente a W4A4 en el propio pipeline antes de pasar a produccion.
- Investigacion sobre modelos MoE hibridos: el checkpoint sirve para reproducir el comportamiento de la arquitectura bailing con pesos de baja precision y estudiar la sensibilidad de routers y expertos compartidos (que se mantienen en BF16).
- Prototipado de asistentes conversacionales de contexto largo: la cache de 0,4 GB para 32K permite ventanas amplias sin un coste de memoria dominante frente a los 345,5 GB de pesos.
- Integracion en entornos con requisitos de licencia permisiva: al heredar MIT del modelo base, el checkpoint puede incorporarse a productos comerciales sujeto a las condiciones de MIT y a las dependencias de codigo personalizado (`custom_code`).
- Benchmarking de fidelidad de cuantizacion: los datos de KL y top-1 permiten construir suites internas de regresion de precision para validar conversiones FP8/BF16 a FP4 en modelos MoE de gran tamano.
- Uso con otras herramientas de despliegue: existe un checkpoint GGUF publicado por el mismo autor para entornos fuera de vLLM, aunque no se detallan los niveles de cuantizacion disponibles.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad frente al checkpoint FP8 original deincrementado a BF16, en NVIDIA H200 (PyTorch/transformers, streaming de shards de expertos desde RAM del host; W4A4 emulado por software en SM90).

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 345,53 GB | 0,039235 | 95,02% | 0,017114 | 95,78% | 0,024458 | 94,26% | 0,026936 |
| Xylolabs NVFP4 (W4A4) | 345,53 GB | 0,075445 | 92,91% | 0,028101 | 94,25% | 0,045484 | 91,88% | 0,049677 |
| RTN NVFP4 mismo tamano (W4A16) | 345,53 GB | 0,042818 | 94,69% | 0,021231 | 95,15% | 0,029897 | 93,49% | 0,031315 |
| RTN NVFP4 mismo tamano (W4A4) | 345,53 GB | 0,078658 | 92,51% | 0,032126 | 94,05% | 0,051130 | 91,66% | 0,053971 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM: los pesos ocupan 345,5 GB; la cache para una ventana de 32K ocupa 0,4 GB. Hay que anadir los buffers de vLLM, por lo que la recomendacion del autor es planificar cuatro NVIDIA H200 de 141 GB.
- GPU recomendadas: NVIDIA H200 (141 GB) como configuracion de referencia del autor; NVIDIA H100 como alternativa, dado que la model card indica usar `--moe-backend marlin` en H100 y H200. No hay informacion sobre otras GPU.
- GPU de consumo: no cabe en GPU consumer; no hay datos publicados para RTX 4090 u otras.
- Software de despliegue: vLLM 0.35.0 con el loader de `compressed-tensors` y `--moe-backend marlin`; existe checkpoint GGUF del mismo autor, pero no se detallan opciones de llama.cpp, Ollama o TGI.
- Precision en el ultimo tramo del modelo: vLLM, con el kernel por defecto, recorta las activaciones de los expertos a 7 en las ultimas capas, mientras que el limite propio del modelo es 10; esto es relevante para la fidelidad en produccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LingSante-3.1-flash-NVFP4 | no disponible | no disponible (cache 0,4 GB a 32K) | NVFP4 W4A16/W4A4, BF16 en modulos sensibles | MIT | Hugging Face (345,6 GB) |
| inclusionAI/LingSante-3.1-flash | no disponible | no disponible | FP8/BF16 (checkpoint upstream) | no disponible en esta ficha | Hugging Face |
| Xylolabs/LingSante-3.1-flash-GGUF | no disponible | no disponible | GGUF | MIT (segun la ficha actual) | Hugging Face |

No hay modelos comparables de otros autores con datos verificables en la informacion disponible. La comparativa mas directa que si se puede hacer es la de esquemas de cuantizacion publicada por el autor (W4A16 vs. W4A4, OBS/GPTQ vs. RTN) incluida en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; al ser una cuantizacion FP4, la degradacion en tareas generativas puede aparecer aunque las metricas KL sean bajas.
- Contexto e idiomas: no se especifica la longitud de contexto nativa ni la cobertura de idiomas; no se recomienda asumir un rendimiento multilingue sin evaluacion previa.
- Licencia: MIT, permisiva para uso comercial, pero el modelo hereda dependencias del upstream y requiere `custom_code`, por lo que hay que revisar el codigo remoto y el NOTICE/LICENCE del repositorio antes de integrarlo.
- Precision: el modo W4A4 reduce significativamente la fidelidad (Mean KL 0,049677 frente a 0,026936 en W4A16), por lo que para tareas sensibles conviene el modo W4A16.
- Compatibilidad de kernel: el backend marlin y el clamp de activaciones a 7 frente al limite 10 del modelo pueden alterar la salida en las ultimas capas; verificar con pruebas propias.
- Requisitos de hardware: 345,5 GB de pesos implican, como minimo, un nodo multi-GPU; inviable en GPU de consumo o en un unico H200.
- Recuento de parametros no verificado: el tag de tamano del repositorio y los parametros no se han confirmado en la informacion disponible; cualquier calculo de VRAM debe basarse en los 345,5 GB declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Revision upstream: https://huggingface.co/inclusionAI/LingSante-3.1-flash/tree/7a6274439e29a425e62f0189dee2b4068ced0301
- Variante GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
