# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_full_o2-lr5e-6-answer_full-full_SFT

## Resumen

Qwen2.5-VL-3B-Instruct-v7_tx_F1s_full_o2-lr5e-6-answer_full-full_SFT es un ajuste fino (SFT) del modelo multimodal Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213 en Hugging Face. El modelo base es un transformador multimodal de 3.000 millones de parámetros orientado a tareas de image-text-to-text, es decir, conversación con imágenes y texto de entrada. El ajuste se ha realizado con TRL 1.3.0 mediante supervisión directa (SFT) sobre el checkpoint base, y el nombre del repositorio y del run de Weights & Biases ("spatial_reasoning@SFT-full") sugiere que el entrenamiento se ha orientado a razonamiento espacial.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de investigación reproducible, no de un modelo de producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas soportados, y su tamaño (75,1 GB) es desproporcionado respecto a los 3B de parámetros del modelo base, lo que indica que el repositorio incluye artefactos de entrenamiento (checkpoints intermedios, estados del optimizador) además de los pesos finales. Para desarrolladores e investigadores es útil como referencia de un pipeline SFT multimodal con TRL sobre Qwen2.5-VL, pero no como modelo listo para desplegar.

La arquitectura subyacente, el contexto y las capacidades heredadas corresponden al modelo base Qwen2.5-VL-3B-Instruct; esta ficha distingue explícitamente entre lo declarado en la model card del ajuste y lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen2.5-VL), heredada del modelo base; el ajuste no introduce cambios arquitectonicos declarados |
| Parametros totales | 3B (heredado del modelo base Qwen2.5-VL-3B-Instruct; no verificado en este repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors; no se declaran versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors |
| Libreria | transformers 4.57.6, TRL 1.3.0, PyTorch 2.8.0+cu128 |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 75,1 GB |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen2.5-VL-3B-Instruct, un transformer multimodal de la familia Qwen2.5-VL que procesa entradas de imagen y texto y genera texto. No se han publicado en la informacion disponible detalles sobre la arquitectura interna del ajuste (configuracion de capas, cabezales de vision, resolucion de imagen soportada) ni sobre si se han modificado componentes del modelo base. El identificador del run de entrenamiento, `spatial_reasoning@SFT-full` en Weights & Biases, apunta a un entrenamiento orientado a razonamiento espacial, pero no se especifica la composicion del dataset, el numero de tokens ni el numero de pasos.

El procedimiento de entrenamiento declarado es SFT (supervised fine-tuning) con TRL 1.3.0, usando un nombre de experimento que sugiere una ablacion sistematica (`v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F1s_full_o2_cfalse_g1_lr5e-6_answer_full@full_SFT`), con tasa de aprendizaje 5e-6 y posibles variantes de configuracion (o2, cfalse, g1). No se declara el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La model card incluye una plantilla generica de TRL con un ejemplo de `pipeline("text-generation", model="None")`, sin ruta de modelo ni parametros de inferencia reales, lo que indica que la card no se ha completado mas alla del esqueleto autogenerado.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento espacial: el nombre del run de entrenamiento (`spatial_reasoning`) sugiere que el ajuste se ha orientado a tareas de comprension y razonamiento sobre relaciones espaciales en imagenes.
- Conversacion multi-turno en formato chat, segun el ejemplo de `pipeline` con lista de mensajes con roles.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (vision, comprension de documentos, grounding) no verificadas en este repositorio.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada para este ajuste.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Evaluacion de investigacion en razonamiento espacial: el modelo puede usarse como punto de partida para reproducir o comparar ablaciones de SFT sobre Qwen2.5-VL-3B-Instruct en tareas de relacion espacial entre objetos de una imagen.
- Experimentos de ajuste fino multimodal con TRL: el repositorio sirve como referencia de configuracion (TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128) para montar pipelines SFT propios sobre Qwen2.5-VL.
- Analisis de imagenes en prototipos de investigación: dado su caracter multimodal, puede emplearse en cuadernos de investigación para responder preguntas sobre una imagen en formato conversacional, siempre que se valide el comportamiento tras el ajuste.
- Generacion de descripciones de escenas con foco en disposicion espacial: util en tareas de anotacion asistida donde la posicion relativa de objetos sea relevante.
- Comparacion de checkpoints en estudios de ablacion: el nombre del modelo codifica hiperparametros (lr5e-6, o2, cfalse, g1), lo que facilita agrupar y comparar variantes en una misma bateria de pruebas.
- Docencia y demostracion de SFT multimodal: el ejemplo de `pipeline` de la model card permite ilustrar el flujo minimo de carga y generacion con mensajes con roles, aunque requiere corregir la ruta del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada para este repositorio. El modelo base Qwen2.5-VL-3B-Instruct tiene 3B de parametros; como referencia orientativa, en precision bf16 serian necesarios del orden de 6-7 GB de pesos mas memoria para activaciones y procesamiento de imagen, pero el dato no se ha verificado en este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. El entorno de entrenamiento declarado usa PyTorch 2.8.0+cu128, compatible con GPUs NVIDIA con soporte CUDA 12.8.
- Cabe en GPU de consumo: no disponible de forma verificada; por tamano del modelo base (3B) seria plausible en GPUs de consumo con VRAM suficiente, pero no se ha confirmado para este ajuste.
- Opciones de despliegue: la model card usa Transformers (`pipeline`); los tags incluyen `text-generation-inference` y `endpoints_compatible`. No se declaran pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct-v7_tx_F1s_full_o2-lr5e-6-answer_full-full_SFT (este) | 3B (heredado) | no disponible | no disponible | Hugging Face, 0 descargas, safetensors |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| Otras alternativas multimodales de ~3B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos comparables.

## Limitaciones y advertencias

- Licencia no declarada: la model card contiene un campo `licence: license` sin contenido, por lo que no se puede confirmar el uso comercial del ajuste. Las condiciones del modelo base Qwen2.5-VL-3B-Instruct deben consultarse por separado.
- Idiomas no declarados: no se especifica que idiomas soporta el ajuste tras el SFT.
- Riesgo de olvido catastrófico: al ser un SFT sobre un modelo base, las capacidades generales del Qwen2.5-VL-3B-Instruct pueden degradarse tras el ajuste; no se aportan evaluaciones que lo descarten.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este ajuste.
- Tamano del repositorio de 75,1 GB, muy superior a los pesos de un modelo de 3B: es probable que contenga checkpoints intermedios o estados de entrenamiento. Debe revisarse el listado de archivos antes de descargar.
- Repositorio sin traccion (0 descargas, 0 likes): no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Model card incompleta: el ejemplo de `pipeline` usa `model="None"`, sin ruta valida, y no incluye parametros de inferencia ni resultados de evaluacion.
- El identificador del modelo codifica hiperparametros de experimento, no una version estable; no se recomienda su uso en produccion sin validacion propia.
- Alcance del recuento de parametros sin verificar segun la informacion de Hugging Face: no debe inferirse tamano de pesos ni VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_full_o2-lr5e-6-answer_full-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/ldec6jei
