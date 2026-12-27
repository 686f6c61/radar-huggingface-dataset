# Xylolabs/Ling-3.0-flash-Sante-MLX-3bit

## Resumen
Ling-3.0-flash-Sante-MLX-3bit es una cuantizacion en 3 bits (con `group_size=64`) del modelo inclusionAI/Ling-3.0-flash-Sante, un modelo especializado en el ambito sanitario construido sobre Ling-3.0-flash y publicado por inclusionAI (Alibaba/Ant Group). La version aqui descrita ha sido generada por Xylolabs en formato MLX para ejecucion en Apple Silicon. El modelo original cuenta con 124 000 millones de parametros totales y 5 100 millones activos por token gracias a una arquitectura Mixture-of-Experts (MoE) hibrida con atencion lineal, pensada para razonamiento medico, investigacion sanitaria y flujos de trabajo asistidos por herramientas.

Esta cuantizacion concreta reduce el peso del repositorio a 56,74 GB (52,85 GiB), lo que permite ejecutarlo en Macs con 96 GB de memoria unificada o, con contexto corto, en equipos de 64 GB. Es relevante porque acerca un modelo MoE de 124B parametros a hardware consumer de Apple sin salir del ecosistema MLX, manteniendo una fidelidad de distribucion medida frente al checkpoint BF16 original (KL medio de 0,0505 y Top-1 medio alrededor del 93 %).

Al tratarse de una especializacion medica, conviene recordar que el propio autor upstream lo declara modelo de investigacion y no dispositivo medico: cualquier uso en produccion sanitaria requiere revision humana cualificada y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal: Kimi Delta Attention (KDA), gated MLA (Multi-head Latent Attention) y capas MoE dispersas; tag `bailing_hybrid` |
| Parametros totales | 124B (segun model card del modelo base) |
| Parametros activos | 5,1B por token |
| Longitud de contexto | Hasta 256K tokens en entrenamiento |
| Tipos de cuantizacion | 3 bits en formato MLX, `group_size=64`; expertos enrutados (capas 2 a 41) a 3 bits, tronco en Q8 con MLA absorbida (`embed_q`/`unembed_out`), normas y routers en BF16/F32; capa MTP 42 omitida (`num_nextn_predict_layers=0`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX (`safetensors`), libreria `mlx`; tamano del repo 56,8 GB (56,74 GB / 52,85 GiB segun el autor) |

## Arquitectura y entrenamiento
El modelo base Ling-3.0-flash-Sante emplea una arquitectura Mixture-of-Experts hibrida que combina Kimi Delta Attention (KDA), gated MLA y capas MoE dispersas. Con 124B parametros totales y 5,1B activos por token, el coste computacional por token es reducido frente a un modelo denso equivalente. La ventana de entrenamiento se extiende hasta 256K tokens, lo que habilita analisis de documentos largos, sintesis de evidencia y razonamiento de multiples pasos. Segun la model card, el modo de razonamiento (etiquetas think) esta activado por defecto y el tool calling se soporta mediante frameworks de serving compatibles.

En esta build cuantizada, Xylolabs aplica cuantizacion de 3 bits (`group_size=64`) especificamente sobre los expertos enrutados de las capas 2 a 41, mientras que el tronco se mantiene en Q8 con MLA absorbida y las normas y routers permanecen en BF16/F32. La capa MTP (Multi-Token Prediction) numero 42 queda omitida (`num_nextn_predict_layers=0`), lo que reduce el tamano del checkpoint. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo upstream ni sobre el uso concreto de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades
- Generacion de texto y conversacion multi-turno orientada a dominios sanitarios y de investigacion.
- Razonamiento profundo con modo de thinking activado por defecto (etiquetas think).
- Razonamiento medico y conocimiento clinico especializado.
- Investigacion y sintesis de evidencia sobre documentos largos (hasta 256K tokens).
- Soporte de tool calling y function calling via frameworks de serving compatibles.
- Flujos de trabajo asistidos por herramientas y colaboracion multi-agente.
- Capacidades generales heredadas de Ling-3.0-flash.
- Capacidades multilingues: no detalladas en la informacion disponible (nombre del modelo proviene del frances _sante_, pero no se especifica la lista de idiomas).

## Casos de uso
- Asistencia en investigacion clinica: analisis y sintesis de articulos cientificos o expedientes extensos aprovechando los 256K tokens de contexto para comparar multiples documentos en una sola sesion.
- Soporte a profesionales sanitarios como herramienta de consulta: el modelo puede generar resumenes estructurados de evidencia clinica, siempre con revision humana obligatoria y bajo los avisos del autor.
- Sistemas de preguntas y respuestas sobre literatura biomedica: el modelo destaca en tareas de conocimiento medico y puede integrarse en buscadores internos con re-ranking o generacion aumentada por recuperacion.
- Investigacion profunda (deep research) automatizada: integrado en pipelines con tool calling para consultar bases de datos, APIs externas o calculadoras medicas y consolidar resultados.
- Flujos multi-agente de revision documental: un orquestador puede delegar al modelo la extraccion de secciones de ensayos clinicos o historiales anonimizados, aprovechando la baja activacion por token (5,1B) para reducir latencia.
- Ejecucion local en portatiles Mac para trabajo confidencial de datos: al correr en MLX sobre Apple Silicon con 64-96 GB, permite procesar informacion sensible sin salir del equipo, en escenarios donde el cumplimiento de privacidad impide enviar datos a la nube.
- Prototipado rapido de asistentes especializados por desarrolladores: la disponibilidad de cuantizaciones hermanas en 4, 6 y 8 bits, GGUF y NVFP4 permite iterar entre calidad y coste segun el hardware disponible.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a fidelidad frente al checkpoint BF16 upstream, medida en NVIDIA H200 sobre WikiText-2, chat y texto reservado (held-out):

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-3bit | 56,74 GB | 0,0273 | 93,30 % | 0,1001 | 92,02 % | 0,0240 | 92,77 % | 0,0505 |

Nota del autor: por debajo de 4,5 bpw, pensado para configuraciones con memoria limitada. No se han publicado resultados estandar (MMLU, HumanEval, GSM8K u otros) del modelo base ni de esta cuantizacion en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: 56,74 GB (52,85 GiB) de pesos en formato MLX 3-bit.
- Macs: cabe en equipos de 96 GB de memoria unificada; en equipos de 64 GB solo con contexto corto y aplicando `sudo sysctl iogpu.wired_limit_mb=59392`.
- Versiones hermanas: MLX 4-bit en 96-128 GB, MLX 6-bit en 128 GB (con `wired_limit_mb=106496`) y MLX 8-bit en 192 GB.
- GPU dedicadas: no es un formato para GPU NVIDIA/H100; la verificacion de fidelidad se realizo en H200, pero la inferencia de esta build es exclusiva de Apple Silicon via MLX.
- Opciones de despliegue: `mlx-lm` (instalacion via `pip install -U mlx-lm`); el modelo no incluímos variantes GGUF ni NVFP4 en este repositorio, pero el autor publica builds separadas para esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante (BF16) | 124B totales / 5,1B activos | 256K | safetensors | MIT | Hugging Face, ModelScope |
| Ling-3.0-flash-Sante-MLX-3bit (este) | 124B totales / 5,1B activos | 256K (entrenamiento) | MLX safetensors | MIT | Hugging Face |
| Ling-3.0-flash-Sante-MLX-4bit | 124B totales / 5,1B activos | 256K (entrenamiento) | MLX safetensors | MIT | Hugging Face |
| Ling-3.0-flash-Sante-MLX-6bit | 124B totales / 5,1B activos | 256K (entrenamiento) | MLX safetensors | MIT | Hugging Face |
| Ling-3.0-flash-Sante-MLX-8bit | 124B totales / 5,1B activos | 256K (entrenamiento) | MLX safetensors | MIT | Hugging Face |

Los datos de rendimiento comparado frente a modelos de otras familias (tamano o dominio equivalente) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion, no dispositivo medico: el autor advierte que las salidas pueden ser incompletas o incorrectas y no deben sustituir consejo, diagnostico o tratamiento profesional.
- Uso en entornos de alto riesgo: requiere revision humana cualificada, verificacion independiente y cumplimiento de normativas de privacidad, seguridad y salud.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion clinica o cientifica incorrecta con apariencia de rigor.
- Cuantizacion agresiva: 3 bits por debajo de 4,5 bpw implica perdida de fidelidad frente al BF16 original (KL medio de 0,0505), con Top-1 en chat inferior al 93 % en la medicion publicada.
- Capa MTP omitida: la prediccion multi-token (capa 42) no esta disponible en esta build, lo que puede afectar a tecnicas de decodificacion especulativa.
- Contexto efectivo reducido en Macs de 64 GB: el propio autor indica que solo se usa con contexto corto en esas configuraciones.
- Idiomas: no se detallan los idiomas soportados; el uso en castellano u otros idiomas no esta verificado.
- Licencia MIT: permite uso comercial, pero la advertencia upstream sobre caracter sanitario sigue siendo aplicable.
- Repositorio sin descargas ni likes registrados: es un artefacto muy reciente (creado el 27 de diciembre de 2026), sin validacion externa conocida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
- Modelo base upstream: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Revision upstream fijada: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- ModelScope upstream: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Hugging Face de inclusionAI: https://huggingface.co/inclusionAI
- Ling-3.0-flash (base general): https://huggingface.co/inclusionAI/Ling-3.0-flash
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Builds hermanas: [NVFP4](https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4), [GGUF](https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF), [MLX-4bit](https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit), [MLX-6bit](https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit), [MLX-8bit](https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit)
- Detalles de benchmark: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit/MANIFEST
