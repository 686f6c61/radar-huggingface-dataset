# Xylolabs/Ling-3.0-flash-Sante-MLX-6bit

## Resumen

Ling-3.0-flash-Sante-MLX-6bit es una cuantizacion en formato MLX de 6 bits (con `group_size=64`) del modelo inclusionAI/Ling-3.0-flash-Sante, un modelo de lenguaje especializado en el ambito sanitario y publicado bajo licencia MIT. El original, denominado Sante a partir de la palabra francesa *santé*, esta desarrollado por inclusionAI y esta disenado para razonamiento clinico, investigacion medica, investigacion profunda y flujos de trabajo asistidos por herramientas, conservando las capacidades generales de Ling-3.0-flash. La version cuantizada corre a cargo de Xylolabs y esta pensada para su ejecucion en Apple Silicon mediante la libreria mlx-lm.

El modelo base combina una arquitectura hibrila lineal-MoE con Kimi Delta Attention (KDA), MLA con puerta (*gated MLA*) y capas MoE dispersas, con 124.000 millones de parametros totales y 5.100 millones activos por token, y una ventana de contexto entrenada de hasta 256.000 tokens. El build MLX-6bit ocupa 102,04 GB (95,03 GiB), de modo que encaja en Mac de 128 a 192 GB de memoria unificada; los expertos enrutados (capas 2 a 41) se almacenan en 6 bits, el tronco usa Q8 con MLA absorbida (`embed_q`/`unembed_out`) y las normalizaciones y routers permanecen en BF16/F32.

Su relevancia actual radica en dos factores: por un lado, es una de las pocas cuantizaciones disponibles del modelo sanitario que permiten ejecutar un MoE de 124B en hardware Apple con perdida medible y baja frente al checkpoint BF16 original (KL medio de 0,0168 y acuerdo top-1 del 97,3 % en datos retenidos, segun cifras del propio autor); por otro lado, el modelo soporta de forma nativa el modo de razonamiento (etiquetas think activadas por defecto) y el uso de herramientas a traves de frameworks de servido compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrila lineal: Kimi Delta Attention (KDA), MLA con puerta y capas MoE dispersas (familia `bailing_hybrid` / `bailing`) |
| Parametros totales | 124.000 millones (modelo base Ling-3.0-flash-Sante) |
| Parametros activos | 5.100 millones por token |
| Longitud de contexto | Hasta 256.000 tokens (entrenamiento extendido del modelo base) |
| Tipos de cuantizacion | 6 bits MLX con `group_size=64`; expertos enrutados en 6 bits, tronco Q8, normalizaciones y routers en BF16/F32. Variantes disponibles: MLX-3bit, MLX-4bit, MLX-8bit, NVFP4 y GGUF |
| Idiomas soportados | No disponible (la ficha del repositorio no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors en cuantizacion MLX (libreria `mlx`), tamano de repo 102,1 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atencion hibrila: capas de Kimi Delta Attention (KDA) junto con MLA con puerta (*gated MLA*) y capas de mezcla de expertos dispersas. Solo se activan 5.100 millones de parametros de un total de 124.000 millones por token, lo que reduce sustancialmente el coste computacional en inferencia frente a un modelo denso de tamano equivalente. El entrenamiento se extiende hasta 256.000 tokens de contexto, orientado a analisis de documentos extensos, sintesis de evidencia y busqueda en varios pasos. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantizacion de Xylolabs mantiene los expertos enrutados en 6 bits y el tronco en Q8, con MLA absorbida mediante `embed_q`/`unembed_out`; las normalizaciones y routers no se cuantizan. No se incluye el *drafter* MTP del modelo base, ya que mlx-lm no lo carga, por lo que no hay decodificacion especulativa integrada en este build. La precision se evaluo en NVIDIA H200 frente al checkpoint BF16 original sobre WikiText-2, chat y texto retenido, con KL medio de 0,0168 y acuerdo top-1 del 97,32 % en texto retenido.

## Capacidades

- Generacion de texto y conversacion multiturno con ventana de hasta 256.000 tokens.
- Razonamiento clinico y medico, conocimiento sanitario y tareas de seguridad en salud.
- Modo de razonamiento activado por defecto (etiquetas think).
- Uso de herramientas (*tool calling* / *function calling*) mediante frameworks de servido compatibles.
- Investigacion profunda: sintesis de evidencia, analisis de documentos largos y flujos de varios pasos.
- Colaboracion multiagente y flujos asistidos por herramientas.
- Capacidades generales heredadas de Ling-3.0-flash ademas de las especializadas en salud.
- Capacidades multilongue no detalladas en la informacion disponible.

## Casos de uso

- Asistencia a la investigacion medica: el modelo puede resumir y sintetizar articulos y abstracciones clinicas extensas aprovechando la ventana de 256.000 tokens, manteniendo las citas y el contexto dentro de una sola pasada.
- Revision de historiales clinicos extensos: analisis de documentos de paciente largos para extraer hallazgos relevantes antes de una revision humana, con la ventaja de que el MoE activa solo 5.100 millones de parametros por token.
- Flujos de investigacion profunda con herramientas: combinacion de busqueda documental y llamadas a herramientas mediante *tool calling* para construir informes de evidencia en varios pasos.
- Asistente de documentacion regulatoria y farmaceutica: generacion y contraste de borradores tecnicos que requieren trazabilidad y verificacion humana posterior.
- Sistemas de soporte a decisiones en entornos sanitarios de baja criticidad: respuestas preliminares sobre terminologia, dosis estandar o guias clinicas siempre con revision de profesionales cualificados.
- Prototipado de agentes sanitarios en Apple Silicon: ejecucion local en Mac de 128 a 192 GB con mlx-lm para desarrollo y evaluacion sin depender de GPUs de centro de datos.
- Analisis de literatura cientifica para equipos academicos: resumen comparativo de varios articulos con el modelo en local y datos sensibles que no abandonan el equipo.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden a la fidelidad de la cuantizacion frente al checkpoint BF16 original, medidos en NVIDIA H200 por el autor de la cuantizacion. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada.

| Conjunto | KL | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,0044 | 98,24 % |
| Chat | 0,0412 | 96,68 % |
| Texto retenido | 0,0048 | 97,32 % |
| Media | 0,0168 | No disponible |

## Requisitos de hardware

- Memoria: los pesos ocupan 102,04 GB (95,03 GiB); para ejecutarlo con comodidad se recomienda un Mac con memoria unificada de 128 a 192 GB.
- Variantes de la familia: MLX-3bit cabe en 96 GB, MLX-4bit en 96 a 128 GB y MLX-8bit en 192 GB.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB), ni en Mac de 64 GB.
- Despliegue: mlx-lm con el comando `mlx_lm.generate`; la generacion y el formateo de prompt se realizan mediante esa libreria. Para variantes no MLX hay builds GGUF y NVFP4 que pueden servirse con otras herramientas, aunque los requisitos no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles. La cuantizacion reduce el coste frente al BF16 pero los valores concretos dependen del hardware y no se publican.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-flash-Sante-MLX-6bit | 124B totales / 5,1B activos | 256.000 | MIT | MLX safetensors, 102 GB | Cuantizacion 6 bits para Apple Silicon |
| inclusionAI/Ling-3.0-flash-Sante (BF16) | 124B totales / 5,1B activos | 256.000 | MIT | Safetensors BF16 | Modelo base sanitario; requiere mucha mas memoria |
| Xylolabs/Ling-3.0-flash-Sante-MLX-4bit | 124B totales / 5,1B activos | 256.000 | MIT | MLX safetensors | Ajusta en 96-128 GB con mas perdida que 6 bits |
| Xylolabs/Ling-3.0-flash-Sante-MLX-8bit | 124B totales / 5,1B activos | 256.000 | MIT | MLX safetensors | Mayor fidelidad; requiere 192 GB de memoria |

## Limitaciones y advertencias

- Es un modelo de investigacion, no un dispositivo medico: las salidas pueden ser incompletas o incorrectas y no deben sustituir el consejo, diagnostico o tratamiento profesional.
- Los usos de alto riesgo exigen revision humana cualificada, verificacion independiente y cumplimiento de las normas aplicables de privacidad, seguridad y regulacion sanitaria.
- La ficha del autor no publica sesgos conocidos ni datos detallados de composicion del dataset, por lo que no se pueden evaluar sesgos de entrenamiento.
- El modelo carece del *drafter* MTP en este build, por lo que no hay decodificacion especulativa integrada y la latencia puede ser mayor que en despliegues con ese componente.
- La lista de idiomas soportados no esta disponible; no hay garantia documentada de cobertura multilongue.
- El modo de razonamiento esta activado por defecto y puede aumentar el numero de tokens generados y el coste de inferencia.
- El acuerdo top-1 de la cuantizacion en datos de chat es del 96,68 %, con KL de 0,0412, superior al de WikiText-2, lo que indica mayor deriva en conversacion que en texto plano.
- El formato MLX restringe la ejecucion a hardware Apple; para otras plataformas hay que recurrir a las variantes GGUF o NVFP4.
- La licencia MIT permite uso comercial, pero se aplican las advertencias de uso sanitario del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Revision concreta del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Modelo Ling-3.0-flash: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Variantes de la cuantizacion:
  - NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
  - GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
  - MLX-3bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
  - MLX-4bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit
  - MLX-8bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ling-3.0-flash-sante-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks y artefactos del repositorio: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST (en la raiz del repositorio Hugging Face)
- Página de inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
