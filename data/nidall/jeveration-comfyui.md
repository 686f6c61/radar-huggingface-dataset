# NidAll/Jeveration-ComfyUI

## Resumen

Jeveration-ComfyUI es un paquete de checkpoints de un solo archivo del modelo Jeveration, empaquetados por el usuario NidAll para su uso con el node pack ComfyUI-Jeveration. Jeveration es un modelo multimodal desarrollado por Yuhe Liu, Qi Li, Shihua Zhang y Xinchao Wang (paper arXiv:2611.24738, repositorio Carol-lyh/Jeveration) que unifica generacion de imagen y prediccion densa en un unico paso de inferencia sobre un backbone de lenguaje congelado Qwen3.5-4B, al que se le fusiona una LoRA de rango 256.

El modelo resuelve dos familias de tareas con la misma arquitectura: por un lado, text-to-image e image-to-image con multiples estilos (bordes suaves, profundidad, colorize, anime, Ghibli, acuarela); por otro, prediccion densa con segmentacion de 13 clases, mapas de profundidad y normales de superficie. Todo ello en una sola pasada del modelo de lenguaje congelado, lo que lo convierte en una propuesta poco convencional frente a los pipelines de difusion habituales.

La relevancia de este repositorio concreto es practica: ofrece los pesos en bf16 y en int8 con cuantizacion ConvRot, junto con informes de validacion medidos en una Tesla T4, de modo que un usuario de ComfyUI puede cargar un unico archivo y ejecutar el modelo sin montar el pipeline original de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje Qwen3.5-4B congelado con LoRA de rango 256 fusionada; atencion completa y DeltaNet; torre de vision ViT-L/14-336; cabezas de logits y cabezas densas; decodificador de imagen con codebook VQ |
| Parametros totales | no disponible (repo de 17,4 GB; backbone base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (LoRA fusionada en fp32 antes del redondeo; cabezas de logits en fp32, codebook en fp16) e int8 ConvRot (per-channel, ConvRot 256; weight-only en LM y cabezas, con matmul en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (single-file checkpoints para ComfyUI) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B como backbone de lenguaje congelado, al que se le fusiona una LoRA de rango 256. La arquitectura combina capas de atencion completa con capas DeltaNet, e incorpora una torre de vision ViT-L/14-336 (procedente de CLIP de OpenAI) para las tareas condicionadas por imagen. La generacion de imagen no usa un UNet de difusion: el modelo emite codigos sobre un codebook VQ (tokenizer TA-TiTok, turkeyju/tokenizer_tatitok_bl128_vq) que un decodificador transforma en pixeles, y las tareas densas se resuelven con cabezas especificas de segmentacion, profundidad y normales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la unificacion de generacion y prediccion densa en una sola pasada del LM congelado, junto con un esquema de cuantizacion cuidadosamente disenado: la LoRA se fusiona en fp32 antes de cualquier redondeo, la cuantizacion lee el peso fusionado en fp32, y la torre de vision se mantiene en bf16 porque la cuantizacion int8 degradaba las tareas condicionadas por imagen.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en una sola pasada.
- Image-to-image con multiples estilos: bordes suaves, profundidad, colorize, anime, Ghibli y acuarela.
- Prediccion densa: segmentacion de 13 clases, estimacion de profundidad y estimacion de normales de superficie.
- Procesamiento condicionado por imagen mediante torre de vision ViT-L/14-336.
- Ejecucion nativa en ComfyUI mediante el nodo Load Jeveration.
- Soporte de cuantizacion int8 con kernel de activaciones int8 en GPUs desde sm80.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Generacion de ilustraciones para prototipado: cargar el checkpoint bf16 en ComfyUI y generar imagenes a partir de prompts de texto para maquetas y pruebas de concepto, aprovechando la integracion nativa con el nodo Load Jeveration.
- Estilizado por lotes de imagenes existentes: usar image-to-image con los estilos predefinidos (anime, Ghibli, acuarela) para transformar un catalogo de imagenes de forma consistente.
- Segmentacion semantica en pipelines de vision: emplear la salida de 13 clases para preetiquetar imagenes en tareas de anotacion o segmentacion previa a otros modelos.
- Estimacion de profundidad para reconstruccion o efectos: obtener mapas de profundidad y normales en una sola pasada para composicion, realidad aumentada o generacion de mallas aproximadas.
- Colorizacion de material en blanco y negro: aplicar la tarea de colorize sobre fotografias o ilustraciones antiguas.
- Despliegue en hardware modesto: usar el checkpoint int8_convrot, validado en una Tesla T4, para servir el modelo en GPUs de gama media o en entornos con VRAM limitada.
- Investigacion sobre modelos de lenguaje aplicados a vision: servir como base reproducible para experimentar con generacion y prediccion densa unificadas sobre un LM congelado.

## Benchmarks y rendimiento

Validacion medida en Kaggle sobre Tesla T4 con compute bfloat16, comparando el runtime de ComfyUI de cada archivo con la referencia fp32 y los mismos estados aleatorios (32 prompts de text-to-image, 12 casos de image-to-image, 4 escenas densas).

| Archivo | T2I code KL | T2I top-1 | I2I code KL | PSNR decodificador (dB) | Gap mIoU segmentacion (pts) | MAE profundidad (m) | Normales (grados) | Gates |
|---|---|---|---|---|---|---|---|---|
| `int8_convrot` | 0,0056 | 0,935 | 0,0340 | 45,6 | 5,79 | 0,0047 | 0,66 | pass |

Los umbrales de aceptacion son code KL ≤ 0,02 / 0,04 / 0,10 (bf16 / int8 / W4A8) y PSNR del decodificador ≥ 40 dB. En T4 (sm75) el modo W4A8 se ejecuta con pesos desquantizados, por lo que su fila no incluye activaciones int8; las GPUs desde sm80 usan el kernel de activaciones int8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 17,4 GB, y el checkpoint int8 reduce el peso respecto al bf16.
- GPU validadas: Tesla T4 (sm75) para el checkpoint int8; GPUs desde sm80 aprovechan el kernel de activaciones int8.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del checkpoint bf16 sugiere que requiere GPUs con VRAM amplia.
- Opciones de despliegue: ComfyUI con el node pack ComfyUI-Jeveration y el nodo Load Jeveration; los archivos deben colocarse en `ComfyUI/models/jeveration/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration-ComfyUI | backbone 4B + LoRA r256 | no disponible | LM congelado + codebook VQ; generacion y prediccion densa | Apache-2.0 | Hugging Face (NidAll) |
| Modelos de difusion text-to-image (p. ej. SDXL, FLUX) | no disponible en esta ficha | no disponible | difusion latente | varía | amplia |
| Modelos de segmentacion/profundidad dedicados (p. ej. SAM, Depth Anything) | no disponible en esta ficha | no disponible | tarea unica | varía | amplia |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de equidad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion y de artefactos en la generacion de imagen no cuantificado mas alla de las metricas de validacion del autor del empaquetado.
- La validacion se realizo en una unica GPU (Tesla T4) y con un conjunto limitado de casos (32 T2I, 12 I2I, 4 escenas densas); la generalizacion a otros dominios no esta verificada.
- El gap de mIoU de segmentacion de 5,79 puntos respecto a la referencia fp32 indica una degradacion medible en prediccion densa con int8.
- En GPUs sm75 (como la T4) el modo W4A8 no usa activaciones int8, por lo que el rendimiento puede diferir del esperado en hardware moderno.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia Apache-2.0 para los pesos de Jeveration, Qwen3.5-4B y TA-TiTok; la torre de texto CLIP es de OpenAI (CLIP ViT-L/14-336), conviene revisar sus terminos para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un empaquetado de terceros, no del repositorio oficial del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/NidAll/Jeveration-ComfyUI
- Modelo base: https://huggingface.co/linlinlinlinsdada/Jeveration
- Paper: https://arxiv.org/abs/2611.24738
- Codigo: https://github.com/Carol-lyh/Jeveration
- Backbone: https://huggingface.co/Qwen/Qwen3.5-4B
- Tokenizer VQ: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- Torre de vision: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
