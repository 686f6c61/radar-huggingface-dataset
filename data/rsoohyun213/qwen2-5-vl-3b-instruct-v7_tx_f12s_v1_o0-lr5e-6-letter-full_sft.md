# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v1_o0-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo multimodal Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213. Se trata de un experimento de entrenamiento supervisado realizado con la librería TRL (versión 1.3.0) sobre el checkpoint base de 3.000 millones de parámetros de Qwen, orientado a tareas de razonamiento espacial segun se deduce del nombre del proyecto en Weights & Biases ("spatial_reasoning@SFT-full").

El modelo mantiene la arquitectura Qwen2.5-VL (transformer multimodal con torre de visión y componente de lenguaje) y la interfaz de pipeline image-text-to-text de Transformers. El nombre del checkpoint codifica hiperparámetros del experimento (learning rate 5e-6, configuración "letter-full", bloques seleccionados "only_blocks_ver7", etc.), lo que indica que se trata de una variante experimental de investigación más que de un modelo listo para producción.

Su relevancia es limitada fuera del contexto del experimento: no tiene descargas ni likes, la licencia no está declarada de forma explícita en los metadatos y el tamaño del repositorio (75,1 GB) sugiere que contiene múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal: torre de visión + modelo de lenguaje) |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-3B-Instruct soporta hasta 32K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye el campo "licence: license" sin especificar) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un modelo multimodal de la familia Qwen2.5-VL que combina un codificador visual con un modelo de lenguaje basado en transformer. El ajuste se ha realizado mediante Supervised Fine-Tuning (SFT) con TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2.

El nombre del checkpoint ("v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F12s_v1_o0_cfalse_g1_lr5e-6_letter@full_SFT") y la referencia al proyecto de Weights & Biases "spatial_reasoning@SFT-full" indican que el entrenamiento se centró en razonamiento espacial, probablemente con un dataset propio y una configuración experimental que selecciona bloques concretos del modelo ("only_blocks_ver7") y aplica un learning rate de 5e-6. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text), heredadas del modelo base Qwen2.5-VL-3B-Instruct.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Razonamiento multimodal, presumiblemente reforzado en tareas espaciales por el ajuste SFT.
- Conversación multi-turno en formato chat (etiquetas de rol user/assistant).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen2.5-VL lo soporta, pero no se confirma para este ajuste).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el modelo base Qwen2.5 soporta múltiples idiomas, pero no se declara en esta ficha).
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación de investigación en razonamiento espacial: el modelo sirve como checkpoint experimental para medir el efecto del SFT sobre tareas de localización, relaciones espaciales y descripción de escenas, comparándolo con el Qwen2.5-VL-3B-Instruct original.
- Reproducción de experimentos de ajuste fino: al estar entrenado con TRL y documentar versiones exactas de framework, permite reproducir la receta de SFT en entornos de investigación.
- Prototipado de asistentes visuales de bajo coste: con 3B parámetros, puede desplegarse en una GPU consumer para pruebas de concepto de pregunta-respuesta sobre imágenes.
- Análisis de documentos con componente visual: el pipeline image-text-to-text permite extraer información de capturas, diagramas o figuras en entornos controlados.
- Generación de descripciones de imágenes en pipelines internos: útil para etiquetado automático o accesibilidad en flujos de trabajo experimentales.
- Base para ajustes posteriores: al ser un checkpoint SFT intermedio, puede servir de punto de partida para nuevos fine-tunes en dominios específicos con TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un modelo de 3B parámetros en fp16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, más overhead de activaciones y del codificador visual; en cuantización de 4 bits podría situarse en torno a 2-3 GB, aunque estas cifras no están confirmadas para este checkpoint.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en fp16, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente sí, en GPUs con 8 GB o más de VRAM en fp16, aunque no se confirma en la documentación.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y presumiblemente vLLM y llama.cpp por compatibilidad con Qwen2.5-VL, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v1_o0-lr5e-6-letter-full_SFT | 3B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B | 32K (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | 7B | 32K (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Hugging Face |

La comparativa se limita al modelo base y a la variante de 7B de la misma familia, ya que no se dispone de datos de rendimiento de este checkpoint para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Licencia no declarada de forma explícita: la model card incluye "licence: license" sin especificar términos, lo que impide confirmar si se permite uso comercial. Conviene consultar con el autor antes de cualquier uso en producción.
- Modelo experimental sin validación pública: 0 descargas y 0 likes, sin benchmarks publicados; no hay evidencia de su rendimiento real frente al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje multimodal de 3B, puede generar contenido incorrecto sobre imágenes, especialmente en escenas complejas o con texto pequeño.
- Idiomas no declarados: no se confirma el soporte multilingüe de este ajuste concreto, aunque el modelo base Qwen2.5-VL sí es multilingüe.
- Tamaño del repositorio de 75,1 GB: sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento; conviene revisar los archivos antes de descargar todo el repositorio.
- Contexto no confirmado: no se documenta la longitud de contexto efectiva tras el ajuste; podría diferir del modelo base.
- Sin garantías de soporte de tool calling o modo agente en este ajuste concreto.
- El nombre del checkpoint indica una configuración muy específica de entrenamiento ("only_blocks_ver7", "letter-full"), lo que sugiere que el ajuste puede estar sesgado hacia el dataset de razonamiento espacial utilizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v1_o0-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Run de Weights & Biases del entrenamiento: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/95yqrrwx
