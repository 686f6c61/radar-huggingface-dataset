# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google, parte de la coleccion MedGemma 2, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales del modelo base. Se trata de un checkpoint instruction-tuned de aproximadamente 4B parametros efectivos, disenado para despliegues en edge, moviles y entornos locales, con una ventana de contexto de hasta 128K tokens. El modelo procesa texto e imagenes medicas (radiologia 2D y 3D, histopatologia, oftalmologia, dermatologia) y, en esta variante, tambien audio medico.

Este repositorio concreto, publicado por Xylolabs, no es el modelo original de Google, sino una cuantizacion a 8 bits en formato MLX pensada para ejecutarse en hardware Apple Silicon mediante las librerias `mlx-lm` y `mlx-vlm`. La cuantizacion se ha realizado con el metodo OBS en dos pasadas con reajuste de escalas y sesgos, manteniendo los encoders de vision y audio en BF16 sin cuantizar. El resultado es un paquete de 8,887 GB que, segun el autor, conserva un Top-1 del 95,88% en WikiText-2 y del 98,12% en chat respecto al modelo BF16 de referencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo medico multimodal de Google en un portatil con chip Apple, algo impensable con los pesos originales en BF16. No obstante, conviene subrayar que se trata de una cuantizacion de terceros, no oficial, y que la licencia HAI-DEF impone restricciones de uso que deben revisarse antes de cualquier despliegue clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B dense), con encoders de vision y audio nativos de Gemma 4 |
| Parametros totales | no disponible (el autor indica "effective 4B parameters" para la variante E4B; el recuento no esta verificado) |
| Parametros activos | no aplica (variante dense; la variante A4B es la MoE de 26B) |
| Longitud de contexto | 128K tokens (segun model card upstream) |
| Tipos de cuantizacion | 8-bit MLX (OBS, dos pasadas con reajuste de escala y sesgo); encoders de vision y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), repo de 8,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 E4B dense, un transformer decoder-only sin modificaciones respecto al base. La parte multimodal incorpora los encoders de vision nativos de Gemma 4, a diferencia de MedGemma 1 y 1.5, que usaban un encoder derivado de MedSigLIP. El post-entrenamiento del componente LLM parte de Gemma 4 y utiliza datos medicos desidentificados y con licencia: texto medico, pares pregunta-respuesta, datos EHR en formato FHIR, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia, dermatologia, documentos medicos y, en la variante de 4B, audio medico.

La cuantizacion de este repositorio aplica OBS (Optimal Brain Surgeon) en dos pasadas con reajuste posterior de escalas y sesgos, preservando los encoders de vision y audio en BF16 para no degradar la representacion multimodal. El autor reporta la fidelidad de la cuantizacion medida en NVIDIA H200 con PyTorch frente a BF16: KL de 0,015266 en WikiText-2 (Top-1 95,88%), 0,005897 en chat (Top-1 98,12%) y 0,012237 en texto held-out (Top-1 96,51%). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, con modo de razonamiento segun la model card upstream ("reasoning-capable models").
- Comprension de imagenes medicas: radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia.
- Procesamiento de audio medico en la variante de 4B (E4B).
- Respuesta a preguntas visuales (image-text-to-text) y conversacion multi-turno.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clinicos extensos y series de imagenes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona capacidades de razonamiento, pero no se detalla el soporte de agentes.
- Capacidades multilingues: no disponible; los idiomas no estan listados.

## Casos de uso

- Resumen de hallazgos radiologicos: el modelo recibe una radiografia o un estudio 2D/3D y genera un resumen estructurado de hallazgos, aprovechando el encoder de vision nativo de Gemma 4 y el contexto de 128K para incorporar informacion clinica previa del paciente.
- Triaje dermatologico asistido: clasificacion y descripcion de lesiones cutaneas en imagenes, con generacion de texto explicativo para el profesional, ejecutable localmente en un Mac con Apple Silicon gracias a la cuantizacion MLX de 8 bits.
- Analisis de histopatologia en laboratorio: procesamiento de imagenes de tejidos para generar descripciones morfologicas y sugerir diagnosticos diferenciales, con despliegue en estaciones de trabajo locales sin enviar datos a la nube.
- Procesamiento de notas clinicas y documentos medicos: extraccion y resumen de informacion de informes en texto, con contexto largo para manejar historiales completos o multiples documentos en una sola pasada.
- Asistente de formacion medica: generacion de explicaciones y casos de estudio a partir de imagenes y texto, en entornos educativos donde la inferencia local evita costes de API y problemas de privacidad.
- Transcripcion y analisis de audio clinico: en la variante E4B, procesamiento de grabaciones de consulta para extraer sintomas y generar notas estructuradas, manteniendo el audio en el dispositivo.
- Prototipado rapido en investigacion: validacion de pipelines multimodales medicos en portatiles Apple antes de escalar a infraestructura con GPU, gracias al formato MLX y a la fidelidad de cuantizacion reportada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas clinicas. Se reproducen a continuacion:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8-bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,887 GB en 8-bit; en Apple Silicon la memoria unificada debe cubrir el modelo mas el overhead de MLX y el contexto. Con 16 GB de memoria unificada es ajustado; 24 GB o mas es recomendable para contextos largos.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No es compatible de forma nativa con GPU NVIDIA, aunque el autor midio la fidelidad en H200 con PyTorch.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente. En GPU NVIDIA consumer no aplica este formato.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). Para el modelo original en BF16 se podria usar vLLM o TGI, pero no para estos pesos MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-8bit | ~4B efectivos (no verificado) | 128K | MLX safetensors 8-bit | HAI-DEF | Hugging Face (412 descargas) |
| google/medgemma-2-E4B-it | ~4B efectivos | 128K | safetensors BF16 | HAI-DEF | Hugging Face (oficial) |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | safetensors | HAI-DEF | Hugging Face (oficial) |
| MedGemma 1.5 | no disponible | no disponible | safetensors | HAI-DEF | Hugging Face (oficial) |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de tareas que permitan contrastar con modelos medicos de otros autores.

## Limitaciones y advertencias

- Cuantizacion de terceros: este repositorio no es oficial de Google; la fidelidad reportada es del autor y no ha sido validada de forma independiente.
- Licencia HAI-DEF: el uso comercial y clinico esta sujeto a los terminos de Health AI Developer Foundations, que imponen obligaciones adicionales; revisar antes de desplegar.
- Riesgo de alucinacion: como todo modelo generativo, puede producir hallazgos o diagnosticos inexistentes; no debe usarse como dispositivo medico sin validacion clinica.
- Sesgos: no se documentan en la informacion disponible; los datos de entrenamiento medicos pueden no representar todas las poblaciones.
- Idiomas: no se especifican los idiomas soportados; el rendimiento en castellano no esta garantizado.
- Contexto: aunque la model card indica 128K, el rendimiento real en contextos muy largos no esta verificado para esta cuantizacion.
- Formato propietario de facto: MLX limita el despliegue a hardware Apple; no sirve para servidores NVIDIA sin conversion.
- Sin datos de tool calling ni agentes: no se confirma soporte, por lo que no debe asumirse en pipelines automatizados.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
