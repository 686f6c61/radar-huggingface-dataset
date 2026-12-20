# unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.03

## Resumen

`unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.03` es un ajuste fino (fine-tune) completo del modelo Qwen/Qwen3-1.7B, publicado por el usuario `unamed12` en Hugging Face. Se trata de un modelo de generacion de texto de 1.720.574.976 parametros, derivado de la familia Qwen3, orientado a tareas de razonamiento segun indica el propio nombre del repositorio: parece combinar un SFT sobre un conjunto de datos de aproximadamente 2.2k ejemplos con una fase de preferencia tipo P-DPO (DPO con beta 0.03 y learning rate 2e-7).

El modelo se ha entrenado con Llama-Factory en modo `full` (todos los pesos actualizados, no LoRA) y se distribuye en formato safetensors compatible con `transformers`. El repositorio ocupa 24.1 GB, lo que sugiere que puede contener varios checkpoints o artefactos intermedios ademas de los pesos finales. Su relevancia es limitada: es un experimento de investigacion personal con 0 descargas y 0 likes, acceso restringido (gated) y licencia "other", no un modelo listo para produccion.

Al estar basado en Qwen3-1.7B hereda la arquitectura, el contexto y las capacidades multilingues del modelo original, aunque no se han publicado detalles especificos sobre los datos de entrenamiento, el proceso de alineacion ni evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a posteriori posible via llama.cpp/GGUF, no publicada por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-1.7B |
| Metodo de ajuste | full fine-tune con Llama-Factory |
| Tamano del repositorio | 24.1 GB |
| Acceso | gated (restringido) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B, es decir, un transformer decoder-only con atencion por query/key/value estandar y las innovaciones propias de la familia Qwen3 (entre ellas, modo de razonamiento con etiquetas think en el modelo base). El ajuste se ha realizado con Llama-Factory en modo `full`, actualizando todos los parametros del modelo base, no mediante adaptadores LoRA.

Segun el nombre del repositorio, el entrenamiento combina un SFT sobre un conjunto de datos de aproximadamente 2.2k ejemplos (`sftcs2.2k`) con una fase de optimizacion de preferencias tipo P-DPO con hiperparametro beta 0.03 y learning rate 2e-7 (`pdpo`, `lr2e-7_beta0.03`). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, si hubo RLHF adicional ni sobre innovaciones tecnicas especificas introducidas por el autor. Tampoco se documenta el proceso de evaluacion ni la motivacion detras de los hiperparametros elegidos.

## Capacidades

- Generacion de texto conversacional en formato chat, segun los tags `conversational` y `text-generation`.
- Razonamiento: el nombre del modelo y su base Qwen3 sugieren soporte para cadenas de razonamiento con etiquetas think, aunque no se documenta explicitamente en la informacion disponible.
- Codigo, matematicas y capacidades multilingues: heredadas potencialmente de Qwen3-1.7B, pero no verificadas ni documentadas para este fine-tune.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion academica con tecnicas de alineacion: el modelo sirve como caso de estudio para comparar SFT + P-DPO frente al Qwen3-1.7B base en tareas de razonamiento, aunque requiere acceso gated y no ofrece garantias de calidad.
- Reproduccion de experimentos de Llama-Factory: los hiperparametros en el nombre del repositorio (lr 2e-7, beta 0.03, dataset de 2.2k ejemplos) permiten reproducir el pipeline de entrenamiento en entornos de investigacion.
- Evaluacion comparativa de fine-tunes pequenos: util como punto de referencia en estudios sobre el efecto del ajuste completo en modelos de 1.7B parametros.
- Prototipado de asistentes conversacionales de bajo coste: al tener 1.7B parametros, puede desplegarse en GPUs consumer para pruebas de concepto, siempre que se acepte la licencia "other" y el acceso restringido.
- Investigacion sobre sesgos y alucinacion en modelos ajustados con datos pequenos: el reducido tamano del dataset (2.2k ejemplos) lo hace interesante para estudiar sobreajuste y degradacion de capacidades.
- Uso interno como modelo de generacion de texto en pipelines de investigacion, con la advertencia de que no hay benchmarks publicados que respalden su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada con la lista `results` vacia, por lo que no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.4 GB solo para pesos (1.72B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits (GGUF Q4), alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, en GPUs con 6 GB o mas en fp16 y en GPUs con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (nativo, segun los tags), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM serian posibles tras convertir a GGUF o cargar los safetensors, pero no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.03 | 1.72B | no disponible | sin benchmarks publicados | other (gated) | acceso restringido |
| Qwen/Qwen3-1.7B | 1.72B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 (segun el modelo base, no verificado en esta ficha) | publico |
| Fine-tunes comunitarios de Qwen3-1.7B | ~1.72B | variable | variable, generalmente sin benchmarks | variable | publicos en su mayoria |

La comparativa se limita al modelo base y a fine-tunes genericos de la misma familia, ya que no se dispone de datos de rendimiento del modelo evaluado ni de alternativas concretas con caracteristicas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que complica su uso en pipelines automatizados.
- Licencia "other": no queda claro si se permite uso comercial; debe revisarse el texto completo de la licencia antes de cualquier despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el fine-tune mejore al Qwen3-1.7B base; el ajuste con solo 2.2k ejemplos puede degradar capacidades generales.
- Riesgo de sobreajuste: un dataset de entrenamiento de aproximadamente 2.2k ejemplos es muy pequeno para un ajuste completo de todos los parametros, lo que aumenta el riesgo de sobreajuste y de alucinacion.
- Idiomas no documentados: no se especifica que idiomas soporta el fine-tune, aunque el modelo base Qwen3 es multilingue.
- Contexto no documentado: no se indica la longitud de contexto efectiva tras el ajuste.
- Sin informacion sobre sesgos: no se han publicado analisis de sesgo ni de seguridad.
- Repositorio de 24.1 GB: el tamano sugiere checkpoints intermedios o artefactos adicionales; conviene revisar el contenido antes de descargarlo completo.
- Modelo de investigacion personal: 0 descargas y 0 likes, sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.03
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Llama-Factory (framework de entrenamiento mencionado en los tags): https://github.com/hiyouga/LLaMA-Factory
