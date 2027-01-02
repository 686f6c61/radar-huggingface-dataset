# zerotrustdata/qwen3-0.6b-zero-trust-arbiter-v1

## Resumen

`qwen3-0.6b-zero-trust-arbiter-v1` es un ajuste fino (LoRA fusionado) del modelo `Qwen/Qwen3-0.6B` de Alibaba, publicado por zerotrustdata dentro de su suite Zero Trust Data (ZTD). El modelo actúa como "System One" en una arquitectura de plano de control en tres niveles: un router de decisión y especialista de "Tribunal" pensado para enrutar, clasificar (triage) y decidir escalados en milisegundos.

Su relevancia radica en la relación tamaño/latencia: con solo 462 MiB en cuantización `Q4_K_M`, el autor reporta un 97,8 % de acierto en validación de 3 tareas (n=540) y un 95,6 % en enrutamiento de escalado (n=90), con una latencia p50 de 95,6 ms en una RTX 4070 Ti SUPER y 367 ms en una GTX 1070. Es, por tanto, un candidato para routers de decisión en dispositivos periféricos (edge) con recursos muy limitados.

El principio de diseño de la suite ZTD es que "un modelo puede preguntar, pero no puede actuar directamente": este modelo emite decisiones de enrutamiento que otro componente ejecuta y valida, no acciones de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modo `pplx-decider`), ajuste fino LoRA fusionado sobre Qwen3-0.6B |
| Parametros totales | 0,6B (el autor indica 440M no-embedding en el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en los ejemplos de despliegue con `--ctx-size 8192`) |
| Tipos de cuantizacion | `Q4_K_M` (462 MiB) y `Q8_0` (767 MiB); solo GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el autor indica fusion en BF16 antes de exportar |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B` (licencia Apache 2.0), un transformer denso de 0,6B parametros (440M sin embeddings). Sobre esa base se aplico un LoRA de tres tareas etiquetado como `pplx-decider` (routing, triage y tribunal), entrenado durante 1 epoca con el dataset `badoot/ztd-datasets`. Tras el ajuste, los pesos se fusionaron en BF16 y se exportaron en dos cuantizaciones GGUF: `Q4_K_M` (462 MiB) y `Q8_0` (767 MiB).

El modelo se etiqueta con `general.decision_type = "pplx-decider"`, es decir, esta especializado en producir decisiones estructuradas (enrutar, clasificar, escalar) en lugar de generacion de texto libre. No se documentan detalles sobre composicion del dataset, numero de tokens de entrenamiento, ni uso de RLHF o DPO. La carta del modelo destaca la integridad criptografica de los artefactos (hashes SHA-256 de cada GGUF) y una integracion con el motor `ztd` y con llama.cpp.

## Capacidades

- Generacion de texto limitada a tareas de decision del plano de control (routing, triage, tribunal).
- Clasificacion y enrutamiento de peticiones en 3 tareas, con validacion reportada del 97,8 %.
- Enrutamiento de escalado (escalation routing) con validacion reportada del 95,6 %.
- Deteccion de casos fuera de distribucion (OOD Trib84 @0.70: 85,7 %, AUROC 0,9337).
- Soporte de inferencia via llama.cpp (GGUF) y via `ztd engine serve`.
- Solo ingles.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Router de decision en edge: desplegar el modelo con llama.cpp en un dispositivo con menos de 1 GiB de VRAM o en CPU para decidir, en menos de 400 ms, a que especialista o modelo mayor derivar cada consulta.
- Triage de peticiones en atencion al cliente: clasificar consultas entrantes (validacion reportada de 98,7 % en la tarea de triage, n=78) para dirigirlas al agente o flujo adecuado antes de invocar un modelo mayor.
- Enrutamiento de escalado en pipelines de agentes: usar el modelo como primer eslabon que decide si una peticion se resuelve localmente o se escala a un modelo de mayor tamano (ztd-arbiter-e2b-v4), aprovechando su ratio de 21x mas rapido que modelos de 8B-9B.
- Guardia de bajo coste en CPU: con 462 MiB en `Q4_K_M` y 367 ms p50 en una GTX 1070, puede actuar como compuerta barata que filtra y clasifica trafico antes de modelos caros.
- Evaluacion y witness en sistemas zero-trust: el modelo emite decisiones verificables que otro componente ejecuta, encajando en el principio ZTD de "pedir pero no actuar".
- Prototipado de control planes locales: sustituir heuristicas o reglas por un clasificador ligero entrenado sobre el dataset ZTD de tres tareas.
- Deteccion de OOD como primera linea: su AUROC de 0,9337 en Trib84 permite marcar consultas anomales para revision humana o para el modelo de 2B.

## Benchmarks y rendimiento

Datos publicados por el autor en su comparativa de 18 modelos de decision:

| Modelo | Tamano | Val 3-Task (n=540) | Val Escalation (n=90) | Val Triage (n=78) | OOD Trib84 @0.70 | 5-Seat p50 (GTX 1070 / 4070 TiS) |
|---|---|---|---|---|---|---|
| `qwen3-0.6b-zero-trust-arbiter-v1` | 462 MiB (Q4_K_M) | 97,8 % (#1) | 95,6 % (#1) | 98,7 % | 85,7 % (BAR 90,5 %, AUROC 0,9337) | 367 ms / 95,6 ms |
| `ztd-arbiter-e2b-v4` (2B) | 3,19 GiB | 97,7 % | 93,3 % | 98,7 % | 100,0 % (AUROC 1,0000) | 1.058 ms / 105 ms |
| `nvidia-nemotron-3.5-decision-8b` (8,5B) | 5,37 GiB | 93,1 % | 82,2 % | no disponible | 100,0 % | 7.758 ms / no disponible |
| `laya-0.4b` (0,4B) | 0,42 GiB | 51,8 % | 48,9 % | no disponible | 51,2 % | 608 ms / no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son validaciones internas del autor sobre sus propias tareas.

## Requisitos de hardware

- VRAM estimada: ~768 MiB con `Q4_K_M` y ~1024 MiB con `Q8_0`, segun el autor.
- GPU recomendadas: cualquiera con al menos 1-2 GiB de VRAM; el autor cita GTX 1070 (367 ms p50) y RTX 4070 Ti SUPER (95,6 ms p50).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien en CPU (el autor menciona routers de edge con CPU).
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 8192 -ngl 99`) y `ztd engine serve`; el repositorio incluye etiquetas `llama-cpp` y `gguf`.
- Latencia y throughput estimados: latencia p50 de 95,6 ms en 5-seat en RTX 4070 Ti SUPER y 367 ms en GTX 1070; el autor reporta ser 21x mas rapido que modelos de 8B-9B en su shootout. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (val 3-task) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3-0.6b-zero-trust-arbiter-v1` | 0,6B / 462 MiB | 8192 | 97,8 % (3-task), 85,7 % OOD | Apache 2.0 | GGUF en HF |
| `ztd-arbiter-e2b-v4` | 2B / 3,19 GiB | no disponible | 97,7 % (3-task), 100 % OOD | no disponible en la info | GGUF/GGUF-like en HF (misma suite) |
| `nvidia-nemotron-3.5-decision-8b` | 8,5B / 5,37 GiB | no disponible | 93,1 % (3-task), 100 % OOD | no disponible en la info | no disponible en la info |
| `laya-0.4b` | 0,4B / 0,42 GiB | no disponible | 51,8 % (3-task), 51,2 % OOD | no disponible en la info | no disponible en la info |

La guia del propio autor es usar este modelo para enrutamiento y triage de latencia ultra baja, y `ztd-arbiter-e2b-v4` cuando se requiere bloqueo zero-shot OOD al 100 % o juicio de evaluacion.

## Limitaciones y advertencias

- Solo soporta ingles; no apto para produccion en castellano u otros idiomas.
- Especializado en tareas de decision (routing/triage/tribunal): no es un modelo de proposito general para chat, codigo o matematicas.
- Rendimiento OOD notablemente inferior al modelo de 2B (85,7 % frente a 100 %): en casos fuera de distribucion puede requerir escalado.
- Las cifras de benchmarks son validaciones internas del autor (n=540, 90 y 78) sobre tareas propias, no benchmarks estandar; tratar con cautela.
- No se documenta composicion del dataset de entrenamiento ni datos sobre sesgos o alucinaciones.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener el aviso de licencia y atribucion correspondiente al modelo base Qwen3-0.6B.
- Proyecto muy reciente (creado el 2027-01-02) con 0 descargas y 0 likes: sin validacion independiente de la comunidad.
- Requiere usar el motor `ztd` o llama.cpp para reproducir los modos documentados; otras herramientas que no interpreten el modo `pplx-decider` pueden no comportarse igual.

## Enlaces

- Hugging Face: https://huggingface.co/zerotrustdata/qwen3-0.6b-zero-trust-arbiter-v1
- Repositorio de codigo: https://github.com/zerotrustdata/ztd
- Leaderboard: https://opendevops.ai/
- Web del autor: https://zerotrustdata.io/
- Archivo de investigacion (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Modelo comparable en la suite: https://huggingface.co/zerotrustdata/ztd-arbiter-e2b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset citado: https://huggingface.co/datasets/badoot/ztd-datasets
