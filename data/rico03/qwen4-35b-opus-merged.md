# rico03/qwen4-35b-opus-merged

## Resumen

rico03/qwen4-35b-opus-merged es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) publicado por el usuario rico03. El modelo base pertenece a la familia Qwen4 y emplea una arquitectura MoE con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token (de ahi el sufijo A3B). El ajuste se ha realizado con la libreria Unsloth y TRL de Hugging Face, segun indica la propia model card, y se distribuye bajo licencia Apache 2.0.

El modelo esta orientado a generacion de texto y a tareas image-text-to-text (segun el pipeline declarado en Hugging Face), lo que sugiere capacidades multimodales heredadas del modelo base. El repositorio ocupa 91,0 GB y los pesos se distribuyen en formato safetensors, compatible con transformers y text-generation-inference.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con una model card minima que no detalla el dataset de ajuste, el numero de tokens de entrenamiento ni las capacidades reales del modelo resultante. Cualquier evaluacion en produccion deberia partir de una validacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun tag qwen4_moe |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline declarado | image-text-to-text |
| Tamano del repositorio | 91,0 GB |
| Libreria | transformers |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) en el que solo se activan 3B de los 35B parametros totales por token procesado. Esta configuracion busca reducir el coste computacional de inferencia manteniendo una capacidad de representacion cercana a la de un modelo denso de mayor tamano. No se dispone de informacion detallada sobre el numero de capas, dimension del hidden state, numero de expertos ni estrategia de enrutamiento, ya que la model card no los especifica.

El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun la model card, lo que sugiere un entrenamiento supervisado (SFT) o posiblemente DPO, aunque el autor no especifica la tecnica exacta, el dataset utilizado, el numero de tokens de entrenamiento ni si hubo etapas de RLHF. Tampoco se documenta si el ajuste preserva las capacidades multimodales del modelo base o si se ha especializado en texto. La ausencia de estos datos impide evaluar la calidad y el alcance real del ajuste.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational del repositorio.
- Procesamiento image-text-to-text, segun el pipeline declarado (capacidad presumiblemente heredada del modelo base, no confirmada por el autor).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, vision o audio: no disponible (no documentado).
- Compatibilidad con text-generation-inference y endpoints_compatible para despliegue.

## Casos de uso

- Generacion de texto en ingles para asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en ingles, aunque se desconoce la ventana de contexto exacta y conviene validarla empiricamente antes de desplegarlo.
- Experimentacion e investigacion con arquitecturas MoE: su configuracion de 35B totales y 3B activos lo hace util para estudiar el equilibrio entre coste de inferencia y calidad en entornos de investigacion.
- Prototipado de pipelines image-text-to-text: si el ajuste preserva la multimodalidad del modelo base, podria emplearse para tareas de descripcion de imagenes o respuesta a preguntas visuales, previa validacion.
- Fine-tuning posterior como base: al estar bajo Apache 2.0 y en formato safetensors, puede servir como punto de partida para ajustes especificos con Unsloth o TRL.
- Despliegue en entornos con GPUs de gama alta: su naturaleza MoE permite inferencia con menor coste por token que un modelo denso de 35B, adecuado para servicios de generacion de texto con requisitos moderados de latencia.
- Evaluacion comparativa de tecnicas de ajuste: util como caso de estudio de finetunes rapidos con Unsloth frente al modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un entorno con 80 GB o mas.
- Cuantizacion a 8 bits: alrededor de 35-40 GB de VRAM, viable en una A100 40GB o H100.
- Cuantizacion a 4 bits: alrededor de 18-22 GB, potencialmente viable en una RTX 4090 (24 GB) o RTX 3090, aunque con margen ajustado.
- GPU recomendadas: A100 80GB, H100 80GB para precision completa; A100 40GB o L40S para 8 bits; RTX 4090 para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion a 4 bits, con limitaciones de contexto.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), vLLM (compatible con arquitecturas MoE), llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rico03/qwen4-35b-opus-merged | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Modelos MoE de 30-40B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no esta disponible en la informacion proporcionada. La unica referencia directa es el modelo base Qwen4-35B-A3B, del que este finetune hereda arquitectura y licencia.

## Limitaciones y advertencias

- Modelo sin validacion publica: cero descargas y cero likes en el momento de la consulta; no hay evidencia de calidad ni de reproducibilidad.
- Model card minima: no se documentan dataset, hiperparametros, tokens de entrenamiento ni tecnica de ajuste, lo que impide auditar el proceso.
- Sesgos conocidos: no documentados; al derivar de un modelo entrenado principalmente en ingles, es probable que presente sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni pruebas publicadas no puede descartarse.
- Limitacion idiomatica: el campo language declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita su uso en tareas de contexto largo sin validacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de los datos de ajuste.
- Multimodalidad incierta: el pipeline image-text-to-text sugiere vision, pero el ajuste podria haber degradado esa capacidad; requiere prueba empirica.
- Repositorio de 91 GB: el despliegue exige infraestructura de almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rico03/qwen4-35b-opus-merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
