# tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-2

## Resumen
Qwen2.5-VL-7B-Inst-BR-SFT-2 es un ajuste fino completo (full fine-tuning) del modelo multimodal Qwen2.5-VL-7B-Instruct de Alibaba Qwen, publicado por el usuario tingcc01 en Hugging Face. El modelo parte de la arquitectura Qwen2.5-VL, un transformer multimodal de 8.292.166.656 parametros que acepta imagenes y texto como entrada y genera texto como salida (pipeline image-text-to-text). El ajuste se realizo con LLaMA-Factory sobre los conjuntos de datos denominados pos_rationale y neg_rationale, segun la model card.

La relevancia de esta publicacion es limitada: se trata de un experimento de ajuste supervisado (SFT) con semilla 123, sin documentacion tecnica sobre los datasets, sin resultados de evaluacion y con cero descargas y cero likes en el momento de la consulta. Resulta util unicamente como artefacto reproducible de un experimento concreto (probablemente generacion de racionales positivos y negativos en un dominio especifico), no como modelo listo para produccion.

Al no existir informacion detallada sobre el dataset de ajuste, composicion, capacidades añadidas o cambios respecto al modelo base, esta ficha se apoya en lo declarado en la model card y en las caracteristicas publicas conocidas del modelo base Qwen2.5-VL-7B-Instruct.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-lenguaje con ViT y LLM decoder) |
| Parametros totales | 8.292.166.656 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; el peso se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles declarados en la model card |
| Licencia | other (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16.6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Framework de entrenamiento | LLaMA-Factory (full fine-tuning) |

## Arquitectura y entrenamiento
El modelo es un ajuste completo del checkpoint Qwen2.5-VL-7B-Instruct, un modelo multimodal que combina un codificador visual tipo Vision Transformer con un decoder de lenguaje de 7B parametros. La arquitectura concreta del backbone corresponde a Qwen2.5-VL, disenada para procesar imagenes y texto y generar respuestas textuales; en esta ficha no se dispone de detalles adicionales sobre modificaciones arquitectonicas, ya que el autor no las documenta.

El entrenamiento fue un fine-tuning completo supervisado (full SFT) sobre los datasets pos_rationale y neg_rationale, segun la model card. Los hiperparametros declarados son: learning rate 1e-05, train_batch_size 4, eval_batch_size 8, gradient_accumulation_steps 16, tamano total de batch efectivo 64, optimizador ADAMW_TORCH_FUSED con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con warmup del 10%, 3 epocas, semilla 123 y entrenamiento multi-GPU. Entorno: Transformers 5.24.1, PyTorch 2.14.1+cu126, Datasets 4.0.0 y Tokenizers 0.23.3. No se documentan datos sobre RLHF, DPO, numero de tokens vistos ni composicion del dataset.

## Capacidades
- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text), heredada del modelo base Qwen2.5-VL-7B-Instruct.
- Capacidad esperada de razonamiento multimodal heredada del base, supeditada al alcance del ajuste sobre pos_rationale y neg_rationale.
- Generacion de racionales positivos y negativos en el dominio especifico de los datasets de ajuste (segun el nombre de los conjuntos referenciados en la model card: pos_rationale y neg_rationale).
- Posible soporte de tool calling / function calling heredado del base Qwen2.5-VL; no verificado tras el fine-tuning.
- Posible soporte multilingue heredado del base (Qwen2.5-VL cubre multiples idiomas); no declarado en la model card.
- Capacidades de agente y multi-step reasoning: herencia esperable del base, no verificada tras el ajuste.
- No se documentan modos especiales (thinking mode, audio, vision adicional) especificos de este checkpoint.

## Casos de uso
- Experimentos de investigacion sobre generacion de racionales positivos y negativos: el modelo se uso para ajustar respuestas en ese dominio concreto; puede emplearse para reproducir el experimento con semilla 123 o comparar variantes.
- Evaluacion comparativa frente a Qwen2.5-VL-7B-Instruct: util para medir el impacto del full SFT con los hiperparametros declarados sobre tareas multinivel.
- Generacion de justificaciones (rationales) en pipelines academicos de clasificacion o analisis: el modelo emite texto explicativo asociado a imagenes o texto de entrada.
- Prototipado interno de vision-lenguaje (VLM) en entornos controlados: dado el tamano de 8.3B parametros, sirve para validar tecnicas de fine-tuning multimodal antes de pasar a produccion.
- Base para iteracion de ajustes con LLaMA-Factory: el repositorio conserva exactamente los hiperparametros, lo que facilita repetir o modificar el entrenamiento.
- Evaluacion de tecnicas de cuantizacion sobre el checkpoint ajustado (no declaradas por el autor): puede convertirse a GGUF o AWQ para medir perdida de calidad respecto al safetensors original.
- Analisis de drift respecto al modelo base: util para cuantificar cuanto cambia el comportamiento multimodal tras 3 epocas de SFT.

## Benchmarks y rendimiento
La model card declara un bloque model-index con nombre "Qwen2.5-VL-7B-Inst-BR-SFT-seed123" y la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El checkpoint se distribuye en safetensors con 8.29B parametros y un tamano de repositorio de 16.6 GB (coherente con pesos en FP16/BF16).
- Inferencia en BF16/FP16: aproximadamente 16-17 GB de VRAM para los pesos, mas overhead de activaciones; requiere al menos una GPU con 24 GB.
- GPU consumer compatibles en BF16: RTX 3090/4090 (24 GB) con margen ajustado; A10G (24 GB), L4 (24 GB) para despliegue en nube.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB, L40S 48 GB; para multiples usuarios simultaneos conviene A100/H100.
- Cuantizacion a 8 bits: ~8-9 GB de VRAM, viable en RTX 3080 Ti/4070 Ti /4080; cuantizacion a 4 bits: ~4-6 GB, viable en GPUs de 8-12 GB como RTX 3060 12 GB o 4070.
- Opciones de despliegue: transformers (libreria declarada), TGI (tag text-generation-inference y endpoints_compatible presentes), vLLM como opcion habitual para Qwen2.5-VL; llama.cpp/Ollama no declarados por el autor y requeririan conversion previa a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-2 (este modelo) | 8.29B | No disponible | other | Hugging Face, 0 descargas | Full SFT con LLaMA-Factory sobre pos_rationale y neg_rationale, semilla 123 |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~8.3B | No disponible en esta ficha | Qwen (modelo base) | Hugging Face, ampliamente usado | Modelo multimodal instruction-tuned de Alibaba; base de este checkpoint |
| tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT (variantes) | 8.29B | No disponible | other | Hugging Face | El nombre de este repo (sufijo -2, seed123) sugiere variantes adicionales del mismo experimento; no verificadas |
| Alternativas multimodales de tamano similar (p. ej. Llama-3.2-11B-Vision, InternVL2.5-8B) | Variable | No disponible en esta ficha | Licencias propias | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- No se documenta el dataset de ajuste (pos_rationale y neg_rationale): se desconoce su tamano, origen, idioma y posibles sesgos.
- Ausencia total de evaluacion: el model-index esta vacio y no hay benchmarks, lo que impide validar calidad o regresiones respecto al modelo base.
- Repositorio sin traccion (0 descargas, 0 likes en la consulta) y model card autocontenida: no existe soporte de la comunidad ni documentacion adicional.
- Licencia "other" heredada incompletamente: conviene revisar los terminos exactos que se apliquen desde Qwen/Qwen2.5-VL-7B-Instruct antes de uso comercial.
- Riesgo de alucinacion propio de los VLM ajustados con SFT: sin evaluacion adicional, el ajuste puede degradar el comportamiento general del modelo base.
- Alcance reducido a los datos de entrenamiento: al haber sido ajustado sobre dos conjuntos especificos, puede sobreespecializarse y perder capacidades generales del base.
- Idiomas no declarados: no se garantiza comportamiento multilingue tras el fine-tuning.
- Formato unico safetensors: no se publican versiones GGUF, AWQ ni GPTQ, por lo que el despliegue en entornos ligeros exige conversiones no verificadas por el autor.
- Longitud de contexto no especificada en la model card: no se garantiza el mantenimiento del contexto nativo del modelo base tras el ajuste.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-2
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- LLaMA-Factory (framework de entrenamiento referenciado en tags): https://github.com/hiyouga/LLaMA-Factory
- Repositorio Qwen2.5-VL (codigo y documentacion): https://github.com/QwenLM/Qwen2.5-VL
- Repositorio Qwen2.5-VL en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- No se han encontrado papers, blogs, demos ni repositorios adicionales del autor tingcc01 en la informacion disponible.
