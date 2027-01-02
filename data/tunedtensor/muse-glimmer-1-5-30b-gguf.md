# tunedtensor/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una cuantizacion en formato GGUF del modelo Muse Glimmer 1.5 30B de meta-models, publicada por tunedtensor el 26 de diciembre de 2026. Se distribuye como un unico fichero de 16,9 GB en cuantizacion Q4_K_M que incluye tokenizers y plantilla de chat, pensado para ejecutar chat de texto en local con llama.cpp sin necesidad de descargar los pesos BF16 originales de aproximadamente 55 GB de almacenamiento derivado de los cuantizados.

El modelo base es un transformer de 27.854.794.240 parametros (etiquetado comercialmente como 30B) con arquitectura de 53 capas segun los datos de offload reportados por el autor. La ficha se centra en el artefacto cuantizado: el autor documenta con detalle el uso de memoria de la cache KV, el rendimiento medido en un DGX Spark GB10 y el impacto de la cuantizacion sobre instrucciones estrictas, lo que resulta de interes para quien despliega modelos de este tamano en hardware limitado.

Su relevancia practica reside en que reduce los pesos aproximadamente un 70% respecto a BF16 y hace viable la inferencia con todos los pesos en GPU en equipos de 128 GB de memoria unificada, a unos 11,4-11,5 tokens/s de decodificacion, aunque con degradacion medible en tareas de seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 53 capas (segun offload documentado) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 4096 en los ejemplos por defecto; el autor documenta configuraciones probadas de 32.768, 131.072 y 262.144 tokens; maxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion Q4_K_M generada directamente desde el checkpoint BF16 fijado de meta-models/Muse-Glimmer-1.5-30B con la herramienta TT 0.38.0 y llama.cpp (commit 84e908c). El modelo base es un transformer denso de 27.854.794.240 parametros distribuido en 53 capas; el autor no documenta detalles de dataset de entrenamiento, tokens vistos ni tecnicas de alineamiento (RLHF/DPO) en la informacion disponible. El modelo base declara arquitectura de tipo conversacional y usa un esquema de chat con canales: plantilla embebida con mensajes de system, user y assistant, ajuste de razonamiento bajo de Meta y canal de respuesta directa; la plantilla omitida en esta copia no incluye herramientas (tools) ni fecha actual, y no hay entrada de vision.

El proceso de cuantizacion no es neutral: el autor evalua el efecto sobre IFEval con 128 prompts estrictos de seguimiento de instrucciones, donde BF16 pasa 98 y Q4_K_M pasa 97, pero con 15 cambios de veredicto (8 de pass a fail y 7 de fail a pass). Adicionalmente, el build de llama.cpp emite una advertencia al cargar sobre el token de fin de turno (end-of-turn), lo que exige verificar los limites de turno en conversaciones multi-turno.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat, con soporte de mensajes de system, user y assistant.
- Ajuste de razonamiento bajo y canal de respuesta directa (segun la plantilla embebida de Meta).
- Seguimiento de instrucciones: 97/128 aciertos en IFEval con Q4_K_M, frente a 98/128 en BF16.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible; la plantilla embebida omite herramientas.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Vision, audio u otras modalidades: no; el build no incluye entrada de vision.
- Generacion con longitud fija y control de contexto verificada mediante scripts de benchmark del autor.

## Casos de uso

- Chat local en estaciones de trabajo: despliegue con `llama-cli` o `llama-server` sobre un unico fichero GGUF de 16,9 GB, con contexto de 4.096 tokens por defecto; adecuado por simplicidad operativa y ausencia de dependencias de red.
- Asistente de documentacion interna con contextos largos: el autor mide configuraciones de 32.768 a 131.072 tokens con cache KV cuantizada (Q8_0/Q8_0 reduce la cache a 936 MiB en 131.072 frente a 1.762 MiB en F16); util para resumir y consultar repositorios extensos sin salir de un equipo con memoria unificada.
- Inferencia en DGX Spark o equipos de memoria unificada de 128 GB: con offload completo de las 53 capas el buffer CUDA consume 15.417 MiB, dejando margen para cache y buffers; el perfil encaja en prototipado con hardware de un solo nodo.
- Evaluacion comparativa de calidad post-cuantizacion: el repo incluye `benchmark.json` y scripts (`gguf_speed.py`) para medir el impacto de Q4_K_M frente a BF16 en formatos de salida criticos para la aplicacion.
- Servicio HTTP local con `llama-server`: comandos documentados con `-ngl 99`, flash attention (`-fa on`) y cuantizacion de cache KV, apto para integrar en herramientas internas mediante API compatible con endpoints.
- Procesos batch de generacion de texto con longitud de salida controlada: el autor mide con 523 tokens de entrada y 128 de salida por peticion, lo que permite estimar costes en pipelines offline.
- Validacion de turnos en chat multi-turno: dado el aviso sobre el token de fin de turno, se puede usar para pruebas de regresion en el mantenimiento de la plantilla y los limites de turno antes de llevar el modelo a produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| IFEval (128 prompts, BF16) | 98/128 |
| IFEval (128 prompts, Q4_K_M) | 97/128 |
| Cambios pass→fail / fail→pass | 8 / 7 |
| Decode tokens/s a 4.096 tokens (GB10, 1 slot) | 11,52 |
| Decode tokens/s a 32.768 tokens | 11,38 |
| Decode tokens/s a 131.072 tokens | 11,40 |
| Buffer CUDA subtotal a 4.096 tokens | 15.741,84 MiB |
| Buffer CUDA subtotal a 32.768 tokens | 16.133,84 MiB |
| Buffer CUDA subtotal a 131.072 tokens | 17.477,84 MiB |
| Cache KV F16/F16 a 4.096 / 32.768 / 131.072 / 262.144 | 150 / 514 / 1.762 / 3.426 MiB |
| Cache KV Q8_0/Q8_0 a 4.096 / 32.768 / 131.072 / 262.144 | 79 / 273 / 936 / 1.820 MiB |
| Cache KV Q4_0/Q4_0 a 4.096 / 32.768 / 131.072 / 262.144 | 42 / 144 / 495 / 963 MiB |

Mediciones realizadas en una NVIDIA DGX Spark GB10 con llama.cpp commits 84e908c y 539e713, un slot, offload completo, flash attention y KV en F16 para el test de velocidad. No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible. El autor advierte que las pruebas de velocidad no evalúan calidad de respuesta, latencia de extremo a extremo ni rendimiento a contexto completo.

## Requisitos de hardware

- VRAM estimada: buffer CUDA de 15.417 MiB solo con pesos a completos offload en Q4_K_M; subtotal de 15.742 a 17.478 MiB segun contexto configurado, sin contar asignaciones de host, drivers y runtime.
- Con 12 GB de GPU es necesario offload parcial en esta configuracion, segun el autor.
- No verificado en GPU de escritorio de 16 GB.
- Recomendado para equipos de memoria unificada de 128 GB como DGX Spark GB10, unico entorno con datos medidos.
- Despliegue: llama.cpp con soporte de Muse Glimmer; el repo publica `gguf_speed.py` y comandos de `llama-cli` y `llama-server`. No se documentan configuraciones para vLLM, Ollama, TGI ni otros motores.
- Rendimiento medido: 11,52 tokens/s a 4.096 tokens, 11,38 a 32.768 y 11,40 a 131.072 con 523 tokens de entrada y 128 de salida.
- Para contextos largos conviene cuantizar KV: de F16 a Q8_0 en 131.072 tokens ahorra 826 MiB de cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tunedtensor/Muse-Glimmer-1.5-30B-GGUF | 27.854.794.240 | Hasta 262.144 probados con KV cuantizada | Apache 2.0 | GGUF Q4_K_M | Repo publico, 886 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 27.854.794.240 | no disponible | Apache 2.0 | BF16 | Checkpoint oficial fijado |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y su cuantizacion; no se dispone de datos sobre alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con cambios de comportamiento: 15 de 128 prompts de IFEval cambian de veredicto frente a BF16; hay que probar cualquier formato de salida critico antes de desplegar.
- El build de llama.cpp emite una advertencia sobre el token de fin de turno; revisar los limites de turno en conversaciones multi-turno.
- La plantilla embebida omite herramientas (tools) y la fecha actual; no hay soporte de function calling en este artefacto.
- Sin entrada de vision en este build.
- Contexto: las pruebas del autor usan 523 tokens de entrada; no se ha verificado calidad ni velocidad a contexto completo.
- No se ha verificado el uso en GPU discretas de 16 GB; una GPU de 12 GB requiere offload parcial.
- Las cifras de memoria son subtotales CUDA y no picos reales; hay que presupuestar aparte buffers de trabajo, drivers, asignaciones de host y otras aplicaciones. En DGX Spark la memoria es compartida.
- Riesgo de alucinacion, sesgos y cobertura idiomatica no documentados en la informacion disponible.
- Licencia Apache 2.0: uso comercial permitido por la licencia, pero el repositorio no documenta clausulas adicionales de Meta sobre el modelo base.
- No disponible informacion sobre el dataset de entrenamiento ni sobre el proceso de alineamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 fijado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b405
- Revision de pesos del GGUF: https://huggingface.co/tunedtensor/Muse-Glimmer-1.5-30B-GGUF/tree/d7ec6b8b397b9532e13d8afbafb83ca491f656f7
- Herramienta TT 0.38.0: https://github.com/tunedtensor/TT/releases/tag/v0.38.0
- llama.cpp (commit 84e908c): https://github.com/ggml-org/llama.cpp/commit/84e908c625fb60992b4cdef8180fb12fa9b4c4bf
- llama.cpp (commit 539e713): https://github.com/ggml-org/llama.cpp/tree/539e713d69f5551e4babf0959c5745b798f59366
- Resultados IFEval y ficheros auxiliares: `./benchmark.json`, `./cache.csv`, `./speed-gb10.csv` y `./gguf_speed.py` en el repositorio
