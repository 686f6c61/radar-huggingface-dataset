# zooai/zen7

## Resumen

Zen 7 es un modelo de lenguaje de tipo Mixture of Experts (MoE) disperso desarrollado por Hanzo AI y Zoo Labs Foundation (Zen LM), publicado bajo licencia Apache 2.0. Con 35.000 millones de parametros totales y unos 3.000 millones activos por token, esta disenado como modelo insignia de pesos abiertos orientado a razonamiento, generacion de codigo agentico y ejecucion de herramientas MCP (Model Context Protocol). Su arquitectura combina atencion lineal Gated DeltaNet con atencion dispersa QSA en 40 capas hibridas, e incorpora un mecanismo de recurrencia interna de tres pasadas sobre las capas 12 a 27.

El modelo destaca por integrar directamente en los pesos capacidades que habitualmente requieren adaptadores externos: identidad sin prompt de sistema, alineamiento calibrado de rechazos, soporte nativo de tool calling sobre 19 herramientas MCP canonicas y un modo de ejecucion minimalista denominado Freehand. Ademas, ofrece variantes cuantizadas en GGUF y MLX (de 2 a 8 bits) para despliegue local en Apple Silicon y GPU, y un motor propio (hanzo-engine) con decodificacion especulativa por difusion de bloques.

Por su relacion entre parametros totales y activos, Zen 7 se posiciona en la categoria de modelos MoE eficientes tipo 30B-A3B, donde compite con propuestas como Qwen3-30B-A3B o Mixtral 8x7B, ofreciendo un coste de inferencia bajo a cambio de una ventana de contexto que, segun la informacion disponible, no se especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 40 capas hibridas (3:1 Gated DeltaNet linear attention + QSA sparse full attention) sobre highway Hyper-Connection de 4 flujos, con recurrencia interna de 3 pasadas en capas L12..L27 |
| Parametros totales | 35B |
| Parametros activos | ~3B (256 expertos enrutados, top-8 routing + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (Q2_K a Q8_0), MLX 2/3/4/6/8 bits |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8 mas un experto compartido denso, lo que resulta en aproximadamente 3.000 millones de parametros activos por token sobre un total de 35.000 millones. El cuerpo del modelo consta de 40 capas hibridas que alternan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en una proporcion 3:1, montadas sobre una estructura de tipo highway con cuatro flujos de Hyper-Connection. Adicionalmente incorpora un mecanismo de recurrencia interna de tres pasadas aplicado sobre las capas 12 a 27, con pesos dedicados en `zen7_loop_weights.safetensors` y configuracion en `config.json["zen7_loop"]`.

El autor indica que las capacidades de identidad, alineamiento calibrado de rechazos y conocimiento del ecosistema Hanzo/Lux/Zoo estan integradas directamente en los pesos, sin necesidad de adaptadores externos. El modelo incluye soporte nativo de etiquetas de tool call para 19 herramientas MCP canonicas y un modo Freehand con prompt de ejecucion de aproximadamente 165 palabras. Para inferencia, el autor proporciona hanzo-engine con kernels Metal generados por DSL, prefill MoE con binning en GPU, decodificacion especulativa por difusion de bloques (DFlash 2) y Latent Sparse Attention (LSA). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de ejecucion agentica con contexto autogestionado.
- Generacion de codigo y tareas de coding agentico con soporte nativo de tool calling.
- Tool calling / function calling nativo sobre 19 herramientas MCP canonicas: fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo.
- Ejecucion en modo Freehand: harness minimo con prompt de ejecucion de ~165 palabras, timeouts fijados por el modelo y medidor por turno.
- Identidad nativa sin prompt de sistema y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento calibrado de rechazos que reduce falsos rechazos en tareas tecnicas y de seguridad benignas, manteniendo la seguridad ante peticiones daninas.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Despliegue nativo en Metal, CUDA y ROCm mediante hanzo-engine.

## Casos de uso

- Asistente de coding agentico en IDE o CLI: el modelo puede planificar, editar ficheros, ejecutar comandos y consultar repositorios mediante las herramientas MCP nativas (fs, code, exec, git), integrandose en flujos de trabajo de desarrollo sin adaptadores adicionales.
- Automatizacion de pipelines CI/CD: con soporte de tool calling y ejecucion de comandos, puede diagnosticar fallos de build, proponer parches y validarlos ejecutando tests dentro del pipeline.
- Agente de investigacion y navegacion web: las herramientas fetch, browser y research permiten construir agentes que consultan documentacion, extraen informacion y sintetizan resultados en tareas multi-paso.
- Despliegue local en Apple Silicon: las variantes MLX de 2 a 4 bits permiten ejecutar el modelo en Macs con memoria unificada limitada, habilitando asistentes privados sin conexion.
- Gestion de tareas y memoria persistente: las herramientas memory, tasks y tracker permiten construir asistentes que mantienen estado entre sesiones y gestionan listas de tareas.
- Atencion tecnica especializada en seguridad: el alineamiento calibrado de rechazos reduce las negativas erroneas en consultas tecnicas legitimas, lo que resulta util en entornos de analisis de seguridad y administracion de sistemas.
- Servicio de inferencia cloud de bajo coste: al activar solo ~3B parametros por token, el coste por peticion es sustancialmente menor que el de un modelo denso de 35B, lo que lo hace adecuado para cargas de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 70 GB solo para pesos; en GGUF Q4, en torno a 20-22 GB; en Q2_K, aproximadamente 13-14 GB; en MLX 2 bits, alrededor de 9-10 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o multiples GPU; para cuantizaciones de 4 bits, RTX 4090 (24 GB), A6000 (48 GB) o L40S.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion de 4 bits o inferior; en GPUs de 16 GB probablemente solo con Q2_K o MLX 2 bits.
- Apple Silicon: las variantes MLX de 2 a 4 bits estan pensadas para Macs con memoria unificada de 16 GB en adelante.
- Opciones de despliegue: hanzo-engine (motor oficial con soporte Metal/CUDA/ROCm), llama.cpp y derivados para GGUF, MLX para Apple Silicon, y transformers para los pesos BF16. No se menciona soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor menciona decodificacion especulativa DFlash 2 y LSA como optimizaciones, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 | 35B / ~3B | no disponible | Apache 2.0 | safetensors, GGUF, MLX |
| Qwen3-30B-A3B | 30B / ~3B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B / ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |

La comparacion de rendimiento con estas alternativas no esta disponible, ya que no se han publicado benchmarks de Zen 7 en la informacion proporcionada. Frente a Mixtral 8x7B, Zen 7 activa aproximadamente una cuarta parte de parametros por token, lo que reduce el coste de inferencia; frente a Qwen3-30B-A3B, el perfil de parametros es similar, pero Zen 7 anade soporte MCP nativo y variantes MLX oficiales.

## Limitaciones y advertencias

- No se han publicado benchmarks oficiales, por lo que el rendimiento real frente a modelos comparables no esta verificado de forma independiente.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con documentos largos.
- El modelo se publica con 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026, por lo que su ecosistema y validacion comunitaria son practicamente inexistentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el alineamiento calibrado de rechazos podria, en teoria, aumentar la permisividad ante peticiones ambiguas si no se revisa en produccion.
- El soporte de herramientas esta disenado en torno a las 19 herramientas MCP canonicas del ecosistema Hanzo; su integracion con otros frameworks de agentes no esta documentada.
- La identidad nativa sin prompt de sistema puede ser dificil de sobrescribir mediante prompting convencional.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones de los pesos de recurrencia (`zen7_loop_weights.safetensors`) y de las variantes cuantizadas publicadas en repositorios separados.
- El rendimiento optimo depende de hanzo-engine; el comportamiento en otros runners (llama.cpp, MLX, transformers) puede diferir y no esta cuantificado.

## Enlaces

- Hugging Face (hub de descubrimiento): https://huggingface.co/zooai/zen7
- Pesos BF16 safetensors: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF (Q2_K a Q8_0): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- MLX 2 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- MLX 3 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- MLX 4 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- MLX 6 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- MLX 8 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Motor de inferencia hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7-coder: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Documentacion HIP: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Propuestas ZIPS: https://zips.zoo.ngo
