# OhRats/NemoChonk-Nano-95B-Water

## Resumen

OhRats/NemoChonk-Nano-95B-Water es una coleccion de cuantizaciones Trellis2D publicadas por OhRats sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mistral de 95B parametros totales con 7B activos (arquitectura MoE, segun la nomenclatura A7B). El repositorio no contiene pesos originales, sino versiones cuantizadas en cuatro niveles de calidad (`m1.5d4.0`, `m2.0d4.0`, `m3.0d4.0` y `m4.0d4.0`) generadas con la libreria Water.

El interes practico reside en que la variante `m1.5d4.0` ocupa 25,4 GiB en disco con 19,2 GiB de pesos en GPU y permite ejecutar el modelo 100% residente en una unica RTX 3090 (24 GB VRAM) a 104 tok/s de decodificacion y 3.467 tok/s de prefill, usando embeddings fijados en CPU. Esto abre la puerta a servir un modelo de 95B en hardware consumer, a costa de una perdida de calidad medible frente a la referencia nativa MXFP4+BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Mistral, nomenclatura A7B); detalles internos no disponibles |
| Parametros totales | 95B (segun nombre del modelo base) |
| Parametros activos | 7B (segun nomenclatura A7B) |
| Longitud de contexto | no disponible (la tabla de VRAM incluye una columna "@ 1M (K4V2)", que sugiere contexto de hasta 1M tokens con cache KV K4V2) |
| Tipos de cuantizacion | Trellis2D con cuatro perfiles: `m1.5d4.0`, `m2.0d4.0`, `m3.0d4.0`, `m4.0d4.0` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Water (libreria propia `water`), derivado de MXFP4+BF16 nativo |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un transformer de tipo mixture-of-experts de Mistral con 95B parametros totales y 7B activos por token. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO; la model card no los detalla.

La innovacion principal de este repositorio es el esquema de cuantizacion Trellis2D implementado en la libreria Water. Parte de pesos nativos MXFP4+BF16 de 58,9 GiB y los comprime a tamanos entre 25,4 GiB y 51,6 GiB segun el perfil. La calidad se mide frente a la referencia nativa sobre 2.046 tokens retenidos de WikiText-2, reportando Top-1 y divergencia KL. El perfil `m1.5d4.0` es el unico validado para ejecucion completa en una RTX 3090 con embeddings en CPU.

## Capacidades

- Generacion de texto autoregresiva (capacidades concretas no documentadas en la model card).
- Razonamiento y codigo: no disponible (no se detalla en la informacion proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Lo unico verificable es el rendimiento de inferencia: 104 tok/s de decode y 3.467 tok/s de prefill en RTX 3090 con el perfil `m1.5d4.0`.

## Casos de uso

- Inferencia local de un modelo de 95B en una RTX 3090: el perfil `m1.5d4.0` deja el modelo 100% residente en 24 GB VRAM con embeddings en CPU, lo que permite experimentar con un MoE de gran tamano en una workstation consumer sin GPU de datacenter.
- Servicio HTTP propio: la libreria Water expone `python -m water.serving.http_api --model-dir ...`, de modo que se puede levantar un endpoint compatible con clientes HTTP para prototipos internos.
- Evaluacion de trade-offs de cuantizacion: los cuatro perfiles permiten medir en produccion la relacion entre tamano en disco, VRAM y calidad (Top-1 y KL) para elegir el punto de la frontera de Pareto adecuado.
- Despliegue en equipos con VRAM limitada: `m2.0d4.0` (24,4 GiB de pesos en GPU) y `m3.0d4.0` (34,9 GiB) cubren escenarios con una o dos GPU consumer o una GPU profesional de gama media.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia reproducible para comparar Trellis2D frente a otros esquemas sobre el mismo modelo base.
- Entornos con contexto largo: la columna VRAM "@ 1M (K4V2)" indica que el diseno contempla ventanas de hasta 1M tokens con cache KV cuantizada K4V2, util para tareas de documento largo si el modelo base lo soporta.

## Benchmarks y rendimiento

Datos de calidad de cuantizacion frente a la referencia nativa MXFP4+BF16, medidos sobre 2.046 tokens retenidos de WikiText-2:

| Perfil | Tamano en disco | Pesos en GPU | VRAM @ 1M (K4V2) | Top-1 | KL | RTX 3090 |
|---|---:|---:|---:|---:|---:|---:|
| `m1.5d4.0` | 25,4 GiB | 19,2 GiB | 22,0 GiB | 59,0% | 1,146 | 104 tok/s |
| `m2.0d4.0` | 30,6 GiB | 24,4 GiB | 27,3 GiB | 75,1% | 0,372 | - |
| `m3.0d4.0` | 41,1 GiB | 34,9 GiB | 37,8 GiB | 86,8% | 0,100 | - |
| `m4.0d4.0` | 51,6 GiB | 45,4 GiB | 48,3 GiB | 89,8% | 0,059 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 22,0 GiB (`m1.5d4.0`) y 48,3 GiB (`m4.0d4.0`) con contexto de 1M y cache KV K4V2.
- GPU recomendadas: RTX 3090 (24 GB) para `m1.5d4.0`; para `m2.0d4.0` (27,3 GiB) se requiere al menos una GPU de 32 GB o reparto entre dos GPU; `m3.0d4.0` y `m4.0d4.0` encajan en A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: si, `m1.5d4.0` en RTX 3090 (24 GB) con embeddings fijados en CPU.
- Opciones de despliegue: libreria Water (`python -m water.serving.http_api --model-dir ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 104 tok/s de decode y 3.467 tok/s de prefill en RTX 3090 con `m1.5d4.0`. No hay datos para el resto de perfiles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparativas con otros modelos de la misma categoria. Como referencia interna, los cuatro perfiles del propio repositorio constituyen la unica comparativa disponible (ver tabla de benchmarks).

## Limitaciones y advertencias

- El perfil `m1.5d4.0` pierde calidad de forma notable: Top-1 del 59,0% y KL de 1,146 frente a la referencia nativa, lo que puede degradar tareas sensibles a la precision.
- La licencia no esta declarada en el repositorio; antes de uso comercial hay que verificar la licencia del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- El modelo base es una version "Preview", por lo que su comportamiento y disponibilidad pueden cambiar.
- La evaluacion de calidad se limita a 2.046 tokens de WikiText-2; no hay evidencia publicada sobre rendimiento en codigo, matematicas, razonamiento o multilingue.
- El repositorio depende de la libreria Water, con un flujo de despliegue propio; no hay soporte documentado para ecosistemas estandar como vLLM o llama.cpp.
- El repositorio completo ocupa 136,3 GB, aunque solo se descarga el perfil elegido con `--include`.
- Riesgo de alucinacion y sesgos: no disponible (no documentados).
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/NemoChonk-Nano-95B-Water
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Libreria Water: https://github.com/OhRats-Technologies/water
