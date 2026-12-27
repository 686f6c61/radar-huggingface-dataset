# Val198765/qwen4-35b-a3b-inf2-mtp

## Resumen

`Val198765/qwen4-35b-a3b-inf2-mtp` es un artefacto companion publicado por el usuario Val198765: la cabeza de borrador MTP (Multi-Token Prediction) del modelo Qwen4-35B-A3B, empaquetada en un formato propietario de cuantizacion W4 con kernel y loader propios del proyecto `qwen4-inf2-bench`. El repositorio ocupa 0,51 GB e incluye unicamente la capa `mtp.layers.0` (atencion completa QSA + MoE) junto con las proyecciones `fc_embedding`/`fc_hidden`, las normalizaciones RMSNorm previas y los pesos del mezclador de hiperconexiones.

No es un modelo autonomo: requiere obligatoriamente el modelo empaquetado principal `Val198765/qwen4-35b-a3b-inf2-w4` y el loader personalizado del repositorio GitHub del proyecto. No debe cargarse con `AutoModelForCausalLM` ni con checkpoints estandar de Transformers o vLLM. Su relevancia actual es experimental y de investigacion: sirve para evaluar decodificacion especulativa con MTP sobre Qwen4 en un pipeline de cuantizacion propio.

El estado declarado por el autor es intermedio: los pesos se empaquetaron y verificaron el 2026-12-26, pero la verificacion/rollback/aceptacion end-to-end del MTP y el serving completo siguen en curso en el repositorio del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa MTP de Qwen4 (atencion completa QSA + MoE) con mezclador de hiperconexiones (HC) y proyecciones de embedding/hidden |
| Parametros totales | No disponible (artefacto de 0,51 GB en disco; corresponde solo a la cabeza MTP, no al modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4_G64_SYM_BF16 (expertos enrutados, chunk-major, simetrica con grupo 64), W4_G64_FP8E4M3_SYM_BF16 (q_proj/o_proj), BF16 (capas sensibles: norms, router, shared experts, indexer, fusion, fc_embedding, fc_hidden) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato empaquetado propio `qwen4-inf2-custom` con `manifest.json` como fuente autoritativa del layout por tensor |

## Arquitectura y entrenamiento

El artefacto contiene una unica capa MTP de Qwen4 (`mtp.layers.0`) compuesta por atencion completa tipo QSA y bloque MoE (sin PLE), mas un mezclador de hiperconexiones final que colapsa los streams a dimension `[T, 2048]` para conectar con el `lm_head` compartido del modelo principal. El flujo pre-FC aplica Gemma RMSNorm al embedding del token (ancho 2048) y al estado oculto multi-stream (ancho 8192 = `hc_count*H`); `fc_embedding` y `fc_hidden` proyectan a `[T, 2048]`, y la proyeccion del embedding se suma como residual a la salida del bloque HC de la capa de borrador. No se incluyen `lm_head` ni `embed_tokens` propios: ambos se comparten con el modelo principal.

La cuantizacion se aplica de forma selectiva: los expertos enrutados usan W4 simetrico con grupo 64 y acumulacion BF16 en layout chunk-major, las proyecciones de atencion `q_proj`/`o_proj` usan W4 con escalas FP8 E4M3 y acumulacion BF16, y se preservan en BF16 las capas consideradas sensibles (normalizaciones, router, shared experts, indexer, fusion, `fc_embedding`, `fc_hidden` y `hyper_connection_mixer`). No hay informacion sobre datos de entrenamiento, regimen de RLHF/DPO ni proceso de ajuste: los pesos derivan del checkpoint publico Qwen4-35B-A3B y fueron repackeados el 2026-12-26 con el packer del proyecto.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa MTP sobre el modelo principal Qwen4-35B-A3B.
- Consumo del estado oculto multi-stream pre-mezclador (`[hc_count*H=8192]`) emitido por el modelo principal.
- Proyeccion de embedding y hidden a 2048 dimensiones mediante `fc_embedding` y `fc_hidden`.
- Reutilizacion del `lm_head` y de los embeddings del modelo principal (no incluidos en este repo).
- Verificacion/aceptacion de tokens propuestos mediante el bucle MTP del loader del proyecto (en desarrollo segun el autor).
- No soporta de forma autonoma generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: depende integramente del modelo principal.

## Casos de uso

- Investigacion en decodificacion especulativa: la cabeza MTP se usa para proponer varios tokens por paso y verificar su aceptacion contra el modelo principal, midiendo el factor de aceleracion en el pipeline del proyecto.
- Evaluacion comparativa de cuantizacion W4 en cabezas MTP: permite medir el impacto de comprimir expertos enrutados a W4_G64_SYM_BF16 frente a mantener BF16 en las capas sensibles.
- Pruebas de integracion del loader `qwen4-inf2-custom`: el artefacto incluye `manifest.json` con el layout por tensor, util para validar parsers y kernels propios antes de escalar al modelo completo.
- Ajuste de kernels de atencion y MoE: al aislar una sola capa MTP con atencion full QSA + MoE, sirve como banco de pruebas de bajo coste en GPU consumer.
- Benchmarking de memoria y latencia de la ruta de borrador: el repositorio de 0,51 GB permite estimar el coste marginal anadido al serving del modelo principal.
- Reproducibilidad de pipelines de empaquetado: documenta el layout exacto (dtypes, grupos, chunk-major, escalas FP8) para replicar el proceso de repack sobre otros checkpoints derivados de Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para este artefacto: en torno a 0,5 GB en disco; la carga en memoria en BF16/W4 mixto sera del orden de 0,5-1 GB, pero el uso real depende del modelo principal Qwen4-35B-A3B, cuyos requisitos no estan detallados en la informacion disponible.
- GPU recomendadas: no disponibles especificamente; el proyecto apunta a kernels personalizados (`qwen4-inf2-custom`) compatibles con atencion y MoE cuantizados, sin lista oficial de GPUs soportadas.
- Consumer GPU: el artefacto companion cabe sobradamente en cualquier GPU consumer por tamano, pero la inferencia completa depende del modelo principal, no evaluable con los datos disponibles.
- Opciones de despliegue: exclusivamente el loader y los kernels del repositorio `https://github.com/Val198765/qwen4-inf2-bench`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles; el autor indica que el serving full-model y la verificacion end-to-end del MTP siguen en curso.

## Comparativa con modelos similares

| Modelo | Rol | Tamano en disco | Licencia | Formato / compatibilidad |
|---|---|---|---|---|
| `Val198765/qwen4-35b-a3b-inf2-mtp` (este) | Cabeza MTP companion | 0,51 GB | Apache-2.0 | `qwen4-inf2-custom`, loader propio |
| `Val198765/qwen4-35b-a3b-inf2-w4` | Modelo principal empaquetado W4 | No disponible | Apache-2.0 | `qwen4-inf2-custom`, loader propio |
| `Qwen/Qwen4-35B-A3B` | Modelo base oficial | No disponible | Apache-2.0 | Checkpoint estandar Qwen4 |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo principal `Val198765/qwen4-35b-a3b-inf2-w4` y el loader del proyecto no puede ejecutarse.
- Formato propietario `qwen4-inf2-custom`: incompatible con el ecosistema estandar (Transformers, vLLM, llama.cpp, TGI, Ollama); no usar `AutoModelForCausalLM`.
- Estado experimental: verificacion/rollback/aceptacion MTP end-to-end y serving completo en curso; no apto para produccion.
- Repositorio sin descargas ni likes (0/0) y de creacion muy reciente (2026-12-27): sin validacion comunitaria independiente.
- No incluye `lm_head` ni `embed_tokens`; depende de compartirlos del modelo principal, lo que introduce acoplamiento de version entre artefactos.
- Sin informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cabeza; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de incompatibilidad de layout si `manifest.json` no se respeta en el loader (el autor lo declara fuente autoritativa).
- Licencia Apache-2.0: redistribuir manteniendo `LICENSE` y `NOTICE` por la atribucion a Qwen team / Alibaba Cloud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-mtp
- Modelo principal empaquetado: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-w4
- Repositorio de codigo y loader: https://github.com/Val198765/qwen4-inf2-bench
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
