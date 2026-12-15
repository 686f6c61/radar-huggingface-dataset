# vwdubb/sabi-noema-basalt

## Resumen

Sabi-Noema Basalt es un paquete de inferencia en formato `.basalt` (version 2) que empaqueta el modelo Sabi-Noema, un fine-tune de Qwen3.8-27B orientado a agentes mediante RL, en un unico archivo autocontenido de 21,7 GiB con cuantizacion mixta NVFP4/FP8. Lo publica el usuario vwdubb y esta pensado exclusivamente para el motor de inferencia local Basalt (>= 0.2.0), construido con la herramienta Basalt v0.7.3. El archivo incluye pesos, tokenizador, plantilla de chat, un drafter de bloques DFlash 2 y la torre de vision en BF16.

La arquitectura subyacente es `qwen35`, un transformer hibrido con atencion lineal GDN y atencion completa (48 capas lineales y 16 completas), con 1.337 tensores en el pack. La cuantizacion procede del checkpoint PTQ `vwdubb/sabi-noema-NVFP4` (NVIDIA Model Optimizer, `MIXED_PRECISION`): FFN densa y cabeza de salida en NVFP4, proyecciones GDN y de atencion en FP8 E4M3, embeddings en BF16 y parametros de decaimiento GDN en FP32.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de 27B con contexto de hasta 262.144 tokens en hardware NVIDIA Blackwell (sm_120/121) con memoria unificada, como una DGX Spark (GB10, 128 GB), usando KV en int8 y decodificacion especulativa con el drafter incluido. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen35` (atencion lineal GDN + atencion completa; 48 capas lineales / 16 completas) |
| Parametros totales | 27B (segun denominacion Qwen3.8-27B del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configurado con KV int8) |
| Tipos de cuantizacion | Mixta: NVFP4 (E2M1, escala UE4M3 por 16 valores, escala de matriz FP32) en FFN densa y cabeza; FP8 E4M3 en proyecciones GDN y atencion; BF16 en embeddings y torre de vision; FP32 en normas y parametros de decaimiento GDN; Q8_0 en el drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (archivo unico autocontenido de 21,7 GiB; 1.337 tensores) |

## Arquitectura y entrenamiento

El modelo base Sabi-Noema es un fine-tune con RL orientado a agentes de Qwen3.8-27B, segun indica la model card. La arquitectura `qwen35` combina capas de atencion lineal GDN (Gated DeltaNet) con capas de atencion completa en un esquema hibrido de 48 capas lineales y 16 completas, lo que reduce el coste de atencion en contextos largos. El pack conserva los parametros de decaimiento GDN (`A_log`, `dt_bias`) en FP32 para no perder precision, y mantiene la torre de vision en BF16 desde el checkpoint original (`model.visual.*`).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con NVIDIA Model Optimizer en modo PTQ `MIXED_PRECISION` y se traslado al formato `.basalt` con las reglas de almacenamiento documentadas en `docs/model-file/qwen38-27b.md` del repositorio del motor. El pack incorpora un drafter de bloques DFlash 2 (`z-lab/Qwen3.8-27B-DFlash2`, cuantizado en Q8_0) para decodificacion especulativa, y no incluye cabeza MTP: la model card advierte explicitamente de no usar `--drafter mtp` con este pack.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento completo (`reasoning_effort="xhigh"`), segun los parametros de generacion de Qwen3.8-27B.
- Capacidades agenticas: el modelo base fue ajustado con RL para tareas de agente (Terminal-Bench, DeepSWE, tau3-bench, segun la model card).
- Soporte de vision mediante la torre visual en BF16 incluida en el pack, con modo `vision: "dynamic"` en la configuracion de ejemplo.
- Contexto largo de hasta 262.144 tokens con KV en int8, adecuado para tareas multi-paso y documentos extensos.
- Decodificacion especulativa automatica mediante el drafter DFlash 2 integrado.
- Exposicion mediante APIs compatibles con OpenAI y Anthropic a traves del servidor `basalt serve`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de 27B en una DGX Spark (GB10, 128 GB de memoria unificada): el pack de 21,7 GiB con KV int8 deja margen para contexto de 262K, lo que permite desplegar el modelo en un equipo de escritorio con memoria unificada sin GPU de centro de datos.
- Tareas agenticas de terminal y desarrollo: el modelo base esta ajustado con RL para benchmarks como Terminal-Bench y DeepSWE, por lo que encaja en flujos donde el modelo ejecuta comandos, edita archivos y razona en multiples pasos.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar repositorios completos, contratos extensos o registros de conversacion sin trocear, manteniendo coherencia entre secciones.
- Asistentes con vision: la torre visual en BF16 permite tareas de comprension de imagenes combinadas con razonamiento textual y contexto largo, por ejemplo revision de capturas de pantalla o diagramas tecnicos.
- Integracion en pipelines existentes mediante API: el servidor Basalt habla las APIs de OpenAI y Anthropic con la plantilla de chat de Sabi, lo que facilita sustituir un endpoint remoto por uno local sin reescribir el cliente.
- Evaluacion de cuantizacion en produccion: al ser una cuantizacion NVFP4/FP8 no benchmarkeada, el pack sirve para medir la degradacion real frente al checkpoint BF16 `sabicap/sabi-noema` en una carga de trabajo concreta antes de adoptarlo.
- Inferencia con latencia reducida en Blackwell: la decodificacion especulativa con el drafter DFlash 2 incluido acelera la generacion en GPUs sm_120/121, util en aplicaciones interactivas donde la latencia por token es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de esta cuantizacion NVFP4/FP8 en la informacion disponible. La model card indica que los benchmarks del modelo base `sabicap/sabi-noema` (agenticos: Terminal-Bench, DeepSWE, tau3-bench; y capacidad general retenida) aplican "en espiritu", pero que esta cuantizacion concreta no ha sido evaluada y debe verificarse en la carga de trabajo del usuario antes de confiar en ella.

| Benchmark | Resultado de este pack | Referencia BF16 (`sabicap/sabi-noema`) |
|---|---|---|
| Terminal-Bench | No disponible | No disponible en la informacion proporcionada |
| DeepSWE | No disponible | No disponible en la informacion proporcionada |
| tau3-bench | No disponible | No disponible en la informacion proporcionada |
| Capacidad general | No disponible | No disponible en la informacion proporcionada |

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Blackwell (sm_120/121). El pack no funciona en arquitecturas anteriores.
- Memoria: archivo de 21,7 GiB; empaquetado y probado en una DGX Spark (GB10, 128 GB de memoria unificada) con margen holgado para contexto de 262K con KV en int8.
- VRAM estimada para inferencia: no disponible de forma independiente; el consumo depende del contexto configurado y del KV en int8.
- Cabe en GPU de consumo: no disponible; la restriccion de arquitectura Blackwell limita los modelos compatibles (por ejemplo, RTX 50xx con sm_120), pero no se proporcionan datos de prueba en esas GPUs.
- Despliegue: motor Basalt (>= 0.2.0), con `basalt serve --config basalt_config.json`; expone APIs compatibles con OpenAI y Anthropic. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; de hecho, la model card senala que la variante FP8 completa (`vwdubb/sabi-noema-FP8`) es la usable con vLLM, mientras que los packs Basalt de 27B requieren la FFN y la cabeza en NVFP4.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter DFlash 2 se aplica automaticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwdubb/sabi-noema-basalt (este pack) | 27B | 262.144 tokens | NVFP4/FP8 mixta, `.basalt` v2, 21,7 GiB | Apache 2.0 | Hugging Face; solo motor Basalt en Blackwell |
| sabicap/sabi-noema | 27B | No disponible | BF16 (checkpoint de referencia) | Apache 2.0 | Hugging Face |
| vwdubb/sabi-noema-NVFP4 | 27B | No disponible | NVFP4 (PTQ NVIDIA Model Optimizer) | Apache 2.0 | Hugging Face; fuente de la cuantizacion |
| vwdubb/sabi-noema-FP8 | 27B | No disponible | FP8 de pesos completos | Apache 2.0 | Hugging Face; usable con vLLM |

Los cuatro son variantes del mismo modelo base, por lo que la comparativa relevante es de formato y motor de ejecucion mas que de capacidad. El pack Basalt es el unico autocontenido con drafter y torre de vision integrados, pero tambien el mas restrictivo en hardware y software.

## Limitaciones y advertencias

- La cuantizacion NVFP4/FP8 concreta de este pack no ha sido benchmarkeada; la model card recomienda verificar la calidad en la carga de trabajo propia antes de confiar en ella.
- Requiere hardware NVIDIA Blackwell (sm_120/121) y el motor Basalt >= 0.2.0; no es portable a vLLM, llama.cpp ni otras pilas de inferencia.
- No incluye cabeza MTP; usar `--drafter mtp` con este pack es incorrecto segun la model card.
- Los checkpoints fine-tune sin MTP y con parametros GDN en FP32 son rechazados por el convertidor estandar de Basalt v0.7.3/main; el repositorio incluye un parche (`convert/finetune-checkpoint_qwen35.patch`) con dos correcciones de una linea necesarias para reproducir la conversion.
- Riesgo de alucinacion y sesgos: no se proporciona informacion especifica; son los heredados del modelo base Qwen3.8-27B y del fine-tune con RL, no documentados en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar las condiciones del checkpoint `sabicap/sabi-noema` y del drafter `z-lab/Qwen3.8-27B-DFlash2`, cuyas licencias no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/vwdubb/sabi-noema-basalt
- Modelo base: https://huggingface.co/sabicap/sabi-noema
- Fuente cuantizada NVFP4: https://huggingface.co/vwdubb/sabi-noema-NVFP4
- Variante FP8 completa: https://huggingface.co/vwdubb/sabi-noema-FP8
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion del formato para Qwen3.8-27B: `docs/model-file/qwen38-27b.md` en el repositorio de Basalt
