# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_oe_o3-lr5e-6-letter-full_SFT

## Resumen

`Qwen2.5-VL-3B-Instruct-v7_tx_F1s_oe_o3-lr5e-6-letter-full_SFT` es un ajuste fino (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213 en Hugging Face. El modelo pertenece a la familia Qwen2.5-VL de Alibaba y esta orientado a tareas de razonamiento visual y espacial (image-text-to-text), segun se deduce del identificador del experimento ("spatial_reasoning") y del pipeline declarado.

El ajuste se ha realizado con TRL 1.3.0 sobre Transformers 4.57.6, con un nombre de experimento que indica una combinacion de configuraciones (`v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F1s_oe_o3_cfalse_g1_lr5e-6_letter@full_SFT`) y una tasa de aprendizaje de 5e-6. Se trata de un modelo de investigacion, sin descargas ni likes en el momento de la consulta, y con licencia no declarada en la ficha.

Su relevancia es limitada fuera del contexto del experimento del autor: no hay model card detallada, ni resultados de benchmarks, ni documentacion sobre el dataset de entrenamiento. Resulta util como referencia para reproducir o comparar tecnicas de SFT multimodal sobre Qwen2.5-VL-3B, pero no es un modelo listo para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen2.5-VL-3B-Instruct; transformer multimodal con vision encoder) |
| Parametros totales | no disponible (el modelo base declara 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica literalmente "license" sin especificar) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 30,0 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura en la ficha del modelo. Al ser un ajuste fino de `Qwen/Qwen2.5-VL-3B-Instruct`, hereda la arquitectura multimodal de ese modelo base (encoder de vision acoplado a un LLM de 3B parametros, con soporte de entrada image-text-to-text). El autor no documenta modificaciones estructurales.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL 1.3.0, usando Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2. El identificador del experimento sugiere una tasa de aprendizaje de 5e-6, el uso de un dataset de tipo "letter" y un run de Weights & Biases denominado `spatial_reasoning@SFT-full`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento espacial, presumiblemente el foco del ajuste segun el nombre del run de entrenamiento.
- Conversacion multi-turno en formato chat (etiqueta "conversational").
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.
- Soporte multilingue no confirmado en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de SFT multimodal: el modelo sirve como punto de comparacion frente a Qwen2.5-VL-3B-Instruct original para medir el efecto de un ajuste fino con lr=5e-6 sobre un dataset especifico.
- Investigacion en razonamiento espacial: el run asociado (`spatial_reasoning`) indica que puede emplearse para reproducir experimentos de interpretacion de relaciones espaciales en imagenes.
- Pruebas de pipelines de vision-lenguaje en entornos de investigacion: carga directa con `transformers.pipeline` y despliegue en TGI o endpoints de Hugging Face.
- Generacion de descripciones o respuestas sobre imagenes en prototipos internos, siempre con validacion manual dado que no hay benchmarks publicados.
- Fine-tuning adicional o destilacion: al estar en safetensors y con receta TRL, puede usarse como checkpoint intermedio en experimentos propios.
- Analisis comparativo de checkpoints: el repositorio de 30 GB sugiere que contiene multiples artefactos o checkpoints, util para estudiar la evolucion del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B en bfloat16 se situa aproximadamente en 6-8 GB de VRAM, aunque el repositorio ocupa 30 GB y podria contener checkpoints adicionales.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU consumer como RTX 4090, RTX 3090 o incluso RTX 4080 en cuantizacion o precision reducida.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en bfloat16/fp16.
- Opciones de despliegue: transformers (pipeline y `generate`), text-generation-inference (etiqueta declarada), endpoints de Hugging Face; no se ha verificado compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-...-SFT | no disponible (base 3B) | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | documentado en su model card original | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | documentado en su model card original | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa se limita al modelo base y su variante de mayor tamano, ya que no se dispone de datos de rendimiento de este ajuste.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base; podria degradarlo.
- Licencia no declarada de forma explicita en la ficha (aparece "license" sin identificador), lo que impide confirmar si se hereda Apache 2.0 del modelo base; verificar antes de cualquier uso comercial.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el idioma y posibles sesgos introducidos.
- Riesgo de alucinacion propio de los modelos de 3B en tareas visuales, agravado por la falta de evaluacion.
- Idiomas soportados no confirmados; el dataset "letter" podria indicar un foco en caracteres o texto especifico.
- Modelo de investigacion con 0 descargas y 0 likes: sin comunidad que lo haya validado.
- El repositorio ocupa 30 GB, muy por encima de lo esperado para un 3B en safetensors, lo que sugiere checkpoints intermedios o artefactos de entrenamiento; revisar el contenido antes de descargar.
- Compatibilidad con herramientas de inferencia distintas de transformers y TGI no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_oe_o3-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL: https://github.com/huggingface/trl
- Run de Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/thjdeh01
