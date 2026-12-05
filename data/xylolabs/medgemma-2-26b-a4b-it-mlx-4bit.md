# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal (imagen-texto a texto) desarrollado por Google sobre la arquitectura Gemma 4, especializado en comprensión de texto e imagen de ambito medico. Esta ficha describe la cuantizacion MLX de 4 bits publicada por Xylolabs, que reduce el checkpoint original de BF16 a un payload de 15,346 GB manteniendo el codificador de vision SigLIP y el cabezal de lenguaje en BF16.

El modelo es un transformer decoder-only con mezcla de expertos (MoE): 26B parametros totales y aproximadamente 4B parametros activos por token, lo que lo situa en el rango de coste de inferencia de un modelo denso de 4B pero con la capacidad representacional de uno de 26B. Soporta una ventana de contexto de hasta 256K tokens, pensada para despliegues en servidores on-premise hospitalarios y nube privada.

La relevancia de esta publicacion concreta reside en la tecnica de cuantizacion: frente al metodo RTN (round-to-nearest) de la comunidad, Xylolabs aplica Optimal Brain Surgeon (OBS) con Hessianos completos y refit Gauss-Seidel de (scale, bias), lo que reduce la divergencia KL frente al BF16 exacto en mas de un 50% al mismo tamano de 15,346 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (Gemma 4), vision SigLIP + LM MoE de 30 capas |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B por token (128 expertos enrutados, top-8, mas MLP denso) |
| Longitud de contexto | 256K tokens (modelo base); 128K en la variante E4B |
| Tipos de cuantizacion | 4 bits afina (MLX affine), grupo con escala y bias; codificadores de vision/audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX, `format="mlx"`), 15.345.869.604 bytes |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 26B-A4B-it de Google, construido sobre Gemma 4 sin modificaciones a la arquitectura base. Se trata de un transformer decoder-only con capas de mezcla de expertos: 30 capas, 128 expertos enrutados con activacion top-8 y un MLP denso adicional. Incluye un codificador de vision SigLIP para entrada de imagen. El contexto maximo es de 256K tokens.

Sobre el entrenamiento del modelo base, la informacion disponible indica que es un checkpoint instruction-tuned orientado a razonamiento clinico y flujos de trabajo medicos reales, pero no se detalla en la documentacion proporcionada el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica documentada en esta publicacion es la cuantizacion: OBS con Hessianos de activacion por prefijo cuantizado (128 x 2048 tokens de un corpus multilingue/codigo/tecnico disjunto de evaluacion), ordenacion de saliencia por grupo e intra-grupo, y refit Gauss-Seidel de 4 barridos sobre (scale, bias) con guarda monotonica por fila frente a RTN. El resultado se evalua en PyTorch FP32 log-softmax contra el checkpoint BF16 sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes medicas (radiologia, patologia, etc.) junto con texto y genera respuestas en lenguaje natural.
- Razonamiento clinico multi-paso: el modelo base esta disenado para flujos de trabajo medicos que requieren inferencia encadenada, no solo QA pasivo.
- Comprension de imagen-texto: pipeline `image-text-to-text` con codificador SigLIP preservado en BF16.
- Ventana de contexto larga: hasta 256K tokens, adecuada para historiales clinicos extensos o series de imagenes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografia o imagen diagnostica y generar un resumen estructurado de hallazgos (por ejemplo, "Summarize key imaging findings for pneumonia", segun el ejemplo de uso de la model card). Es adecuado por su codificador SigLIP y su entrenamiento medico.
- Asistencia a la documentacion clinica: dado un historial de texto largo mas imagenes asociadas, el modelo puede generar borradores de informes. La ventana de 256K permite incluir multiples estudios en un solo contexto.
- Triaje y priorizacion en servidor on-premise: con ~4B parametros activos, el coste de inferencia por token es contenido, lo que permite desplegarlo en servidores hospitalarios privados sin exponer datos a la nube.
- Segunda lectura de estudios de imagen: el modelo puede actuar como revisor automatizado que señala hallazgos potencialmente omitidos, integrado en un pipeline de MLX sobre hardware Apple Silicon.
- Investigacion clinica y anotacion: extraccion de entidades y relaciones a partir de texto medico e imagenes en lotes, aprovechando el formato MLX para ejecucion local en estaciones de trabajo Mac.
- Prototipado rapido en entornos con recursos limitados: la cuantizacion de 4 bits (15,3 GB) permite ejecutar un modelo medico de 26B en hardware de consumo de gama alta con memoria unificada, agilizando la validacion de ideas antes de pasar a despliegues mayores.
- Educacion medica: generacion de explicaciones sobre imagenes clinicas con contexto de caso, en un entorno local y privado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de fidelidad de cuantizacion (divergencia KL y top-1 frente al BF16 exacto en PyTorch FP32), no benchmarks de tareas clinicas.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS 3bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| nativ-community RTN 4bit | 15,346 GB | 0,547502 (71,24%) | 0,539548 (76,59%) | 0,430959 (76,02%) |
| Xylolabs OBS 4bit (este repo) | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| nativ-community RTN 6bit | 21,651 GB | 0,167966 (84,27%) | 0,125190 (89,33%) | 0,134481 (86,76%) |
| Xylolabs OBS 6bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| nativ-community RTN 8bit | 27,957 GB | 0,109541 (87,47%) | 0,086207 (91,67%) | 0,103028 (88,95%) |
| Xylolabs OBS 8bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 15,346 GB solo para los pesos en 4 bits; anade margen para el codificador de vision en BF16, KV cache y overhead de runtime (orientativamente 18-20 GB en total para contextos moderados).
- Hardware Apple Silicon: el formato MLX requiere Apple Silicon con memoria unificada; un Mac con 32 GB o mas es el minimo practico, y 64 GB da holgura para contextos largos.
- GPU dedicadas: el formato MLX no esta pensado para CUDA; para A100, H100 o RTX 4090 habria que usar el checkpoint original en BF16 o una cuantizacion GGUF/AWQ equivalente.
- Cabe en GPU de consumo: no en el formato MLX; el checkpoint BF16 original (~52 GB) no cabe en una RTX 4090 de 24 GB, pero una cuantizacion de 4 bits equivalente si cabria.
- Despliegue: `mlx-vlm` / `mlx-lm` (comando `python -m mlx_vlm.generate`). Para otros entornos, vLLM o llama.cpp requeririan convertir el checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it-MLX-4bit (este) | 25,8B totales / ~4B activos | 256K | 4 bits MLX (OBS) | HAI-DEF | Hugging Face |
| nativ-community medgemma-2-26B-A4B-it-4bit | 25,8B totales / ~4B activos | 256K | 4 bits RTN | HAI-DEF | Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 25,8B totales / ~4B activos | 256K | BF16 | HAI-DEF | Hugging Face |
| google/medgemma-2-4B-E4B-it | ~4B efectivos | 128K | BF16 | HAI-DEF | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento en tareas que permitan contrastar con otros modelos medicos de la competencia.

## Limitaciones y advertencias

- Uso clinico: es un modelo de asistencia para desarrolladores; no sustituye el juicio clinico ni esta validado como dispositivo medico. Requiere supervision humana.
- Licencia HAI-DEF: el uso comercial esta sujeto a los terminos de Google Health AI Developer Foundations, que imponen restricciones especificas (por ejemplo, prohibicion de uso en diagnosticos autonimos sin validacion). Revisar los terminos antes de produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir hallazgos o referencias inexistentes, especialmente en imagenes atipicas.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base puede heredar sesgos de los datos de entrenamiento medico, que suelen estar sesgados hacia determinadas poblaciones y equipos.
- Cobertura idiomatica: no disponible; no se confirma el soporte de castellano ni de otros idiomas distintos del ingles.
- Restriccion de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin conversion.
- Perdida por cuantizacion: aunque reducida (KL ~0,21-0,29 frente a BF16), existe degradacion respecto al checkpoint original; para tareas de alta precision conviene validar contra el BF16.
- Sin datos de benchmarks de tareas clinicas: no hay evidencia publicada en esta ficha sobre su rendimiento en conjuntos medicos estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Contacto y soporte: https://developers.google.com/health-ai-developer-foundations/medgemma/get-started#contact
