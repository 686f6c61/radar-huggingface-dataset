# robrrrrt/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario robrrrrt. Se trata de un checkpoint en formato MLX (safetensors) generado con la herramienta oQ de oMLX v0.8.6rc1, que aplica cuantizacion afín (oQe) con un promedio efectivo de 6,779 bits por peso excluyendo la tabla de embeddings N-gram, o 6,859 bits por peso para el checkpoint completo. El objetivo es ofrecer una version comprimida del modelo base que pueda ejecutarse en hardware Apple Silicon con requisitos de memoria reducidos.

El modelo base es un transformer de tipo MoE con 56.823.261.843 parametros totales segun los safetensors reales, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token. Incluye torre de vision y una cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026, que segun el autor mejora la velocidad de generacion. La ventana de contexto nativa del modelo base es de 1024K tokens, aunque el limite practico en MLX depende de la memoria disponible.

La relevancia de esta ficha radica en que es un checkpoint beta, sin benchmarks de calidad publicados, probado unicamente en un Apple M5 Max de 48 GB con resultados de carga y generacion (160-180 tokens/s en decodificacion). No es una version oficial de oMLX ni de Qwen, y su uso en produccion requiere validacion propia. La licencia Apache 2.0 permite uso comercial, pero el caracter experimental del checkpoint aconseja precaucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 1024K tokens (limite del modelo base); limite practico en MLX segun memoria |
| Tipos de cuantizacion | oQe afín mixta, 6,779 bits/peso promedio (sin tabla N-gram) y 6,859 bits/peso (checkpoint completo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion estandar y una cabeza de prediccion multi-token (MTP) que Qwen actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion. Incluye una torre de vision, lo que lo habilita para tareas multimodales. Esta cuantizacion concreta no entrena el modelo: parte de los pesos en bfloat16 del repositorio Qwen/Qwen4-35B-A3B (revision c93e56b8) y aplica cuantizacion mixta con oQe, un esquema afín que asigna precision variable por capa o por grupo de pesos.

El proceso de cuantizacion se ejecuto en Linux con CUDA sobre una NVIDIA H200 de 140 GiB, usando MLX 0.32.5.dev y el conversor standalone de oMLX (rama feat/standalone-cuda-oqh, commit f7239fd0), que no es una release oficial. La calibracion uso 128 muestras de 512 tokens. Se activo MLX_ENABLE_TF32=0 para forzar precision float32 completa en las matmuls, lo que difiere de una conversion nativa en Mac (que usa TF32 en GPUs M5). Se preservaron tanto la cabeza MTP como la torre de vision. No se aplico RLHF ni DPO adicional en este paso; es una compresion del modelo ya entrenado.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo: el autor reporta que genero un parser de duraciones ISO-8601 que paso sus propios tests en 2 de 4 ejecuciones con muestreo recomendado (temperature 1.0).
- Capacidades multimodales: incluye torre de vision, por lo que puede procesar imagenes ademas de texto.
- Prediccion multi-token (MTP): la cabeza MTP incluida acelera la decodificacion; en la prueba del autor se acepto aproximadamente el 82% de los tokens propuestos.
- Contexto largo: soporta hasta 1024K tokens en el modelo base, con limite practico determinado por la memoria del equipo.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados en la model card).

## Casos de uso

- Generacion de codigo en local sobre Apple Silicon: el checkpoint cargado ocupa 29,03 GB en un M5 Max de 48 GB y decodifica a 160-180 tokens/s, lo que permite usarlo como asistente de programacion offline en un portatil de gama alta. Es adecuado por su tamano contenido tras cuantizacion y su velocidad de decodificacion.
- Procesamiento de documentos largos con contexto extendido: con 128K tokens de contexto en un Mac de 48 GB (tabla N-gram en SSD) o hasta 1024K en equipos de 96-128 GB, puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes en flujo local: al incluir torre de vision, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado de agentes con tool calling: si el modelo base confirma soporte de function calling, puede integrarse en bucles de agente para tareas de automatizacion; conviene validar esta capacidad antes de usarla en produccion.
- Experimentacion en investigacion de cuantizacion: el checkpoint documenta en detalle el proceso (oQe, calibracion, patches de CUDA) y sirve como referencia para estudiar el impacto de la cuantizacion mixta a 6 bits en modelos MoE.
- Evaluacion comparativa de MTP: la cabeza MTP incluida y la tasa de aceptacion del 82% permiten medir en primera persona el beneficio de la decodificacion especulativa en hardware Apple.
- Despliegue en estaciones de trabajo con 64-96 GB de RAM unificada: con la tabla N-gram en SSD, un Mac de 64 GB sostiene 693K tokens de contexto, adecuado para tareas de retrieval aumentado sobre corpus grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor indica explicitamente "No quality benchmarks yet". Los unicos datos de rendimiento son de la prueba de carga y generacion en un Apple M5 Max de 48 GB:

| Metrica | Valor |
|---|---|
| Tamano cargado | 29,03 GB |
| Velocidad de decodificacion | 160-180 tokens/s (batch 1) |
| Aceptacion de tokens MTP | aproximadamente 82% |
| Exito en tarea de codigo (parser ISO-8601) | 2 de 4 ejecuciones con temperature 1.0 |
| KV cache | aproximadamente 2,5 GiB por 128K tokens (fp16) |

## Requisitos de hardware

- VRAM/RAM unificada: el checkpoint pesa 48,7 GB en disco, de los cuales 17,9 GB corresponden a la tabla de lookup N-gram. Cargado ocupa 29,03 GB en el ejemplo del autor.
- GPU recomendadas: Apple Silicon M5 Max de 48 GB o superior; el autor lo probo en M5 Max (48 GB, macOS 27.2.1). En NVIDIA se uso una H200 solo para la conversion, no para inferencia.
- Compatibilidad con consumer GPU: en Mac de 24 GB y 36 GB no cabe (ni con tabla N-gram en SSD). En 48 GB cabe con la tabla en SSD y contexto de 128K. En 64 GB, contexto de 693K con tabla en SSD. En 96 GB, 926K con tabla en RAM o 1024K con tabla en SSD. En 128 GB, contexto completo.
- Opciones de despliegue: oMLX (runtime MLX), con Trust remote code activado y el paquete xgrammar. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: 160-180 tokens/s en decodificacion con batch 1 en M5 Max de 48 GB. No hay datos de prefill ni de throughput con lotes mayores.
- Nota de memoria: en un Mac de 48 GB con otras aplicaciones abiertas, el guard de memoria equilibrado rechazo la carga por unos 0,1 GB; fue necesario el guard agresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (este) | 56,8B totales, ~3B activos | 1024K (limite practico segun RAM) | MLX safetensors, 6,8 bits/peso | Apache 2.0 | Beta, sin benchmarks de calidad |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | 1024K | bfloat16 safetensors | Apache 2.0 | Pesos completos, requiere mas memoria |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre alternativas comparables de otros autores o familias en la documentacion facilitada; los datos de rendimiento del modelo base tampoco estan publicados en esta ficha.

## Limitaciones y advertencias

- Estado beta: el autor lo marca explicitamente como beta y sin benchmarks de calidad; no debe asumirse paridad con el modelo base.
- No es una release oficial: el conversor oMLX usado (rama feat/standalone-cuda-oqh) no forma parte de una version publicada de oMLX.
- Diferencias de conversion: la cuantizacion se hizo en CUDA con TF32 desactivado, por lo que no es byte-identica a una conversion nativa en Mac (que usa TF32 en GPUs M5); el comportamiento numerico puede diferir.
- Fiabilidad en codigo: en la prueba del autor, solo 2 de 4 ejecuciones produjeron codigo correcto; con decodificacion greedy (temperature 0) se obtuvo un parser con errores. Requiere muestreo recomendado y validacion.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks, se desconoce la tasa de alucinacion respecto al modelo base.
- Idiomas: no se especifican los idiomas soportados en la model card.
- Requisitos de runtime: necesita Trust remote code activado y el paquete xgrammar; sin ellos no carga en oMLX.
- Memoria: en Mac de 48 GB con carga de trabajo concurrente puede requerir el guard de memoria agresivo; con la tabla N-gram en SSD el contexto maximo baja a 128K.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint no oficial conviene verificar la procedencia y los terminos del modelo base antes de desplegarlo en produccion.
- Soporte comunitario limitado: 0 descargas y 0 likes en el momento de la ficha; los problemas deben reportarse en la pestana Community del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit del conversor usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Rama del conversor standalone CUDA: https://github.com/robrrrrt/omlx/tree/feat/standalone-cuda-oqh
- Contenedor de conversion: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
