# Thox-ai/thox-device-models

## Resumen

**THOX Device Models** es un repositorio-bundle publicado por `Thox-ai` que agrupa la familia de modelos de lenguaje orientados a dispositivo ("on-device" y "edge") del ecosistema THOX, junto con ThoxOS y MeshStack. Incluye modelos de rol para hardware THOX (ThoxKey, ThoxAir, ThoxClip, ThoxMini) de entre 9M y 125M de parámetros, un modelo de function calling (ThoxNeedle-Micro), un clasificador multi-cabeza en TFLite (ThoxMesh-Head-C6), modelos "edge" de 135M a 0.8B (ThoxNano, ThoxFlux, ThoxEdge) y modelos locales de mayor tamaño (ThoxMini-3B y ThoxNova-12B Core/Agent).

Su relevancia es de tipo arquitectónico y de producto más que de rendimiento bruto: el repositorio entero ocupa 4.9 GB, incluye pesos en `safetensors`, `gguf` y `mlx`, y declara variantes ternarias BitNet. No hay papers, no hay tabla de benchmarks agregada y la model card remite a las fichas individuales de cada modelo, por lo que la información técnica disponible es descriptiva y no cuantitativa.

La licencia es mixta y propietaria (`mixed-see-per-model-cards`), lo que obliga a revisar la ficha de cada modelo antes de cualquier uso comercial. El estado del bundle a 2026-12-23 incluye builds marcados como "broken" y "contaminated", un dato relevante para cualquier evaluación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia heterogenea: LLMs compactos, modelos ternarios BitNet, clasificador TFLite, modelos de rol) |
| Parametros totales | no disponible de forma agregada; rango declarado por componente: 9M, 16M, 125M, 135M, 350M, 360M, 0.5B, 0.8B, 3B y 12B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan variantes ternarias BitNet e int8 TFLite) |
| Idiomas soportados | en (ingles) |
| Licencia | mixed-see-per-model-cards (licencia "other", propietaria y por modelo) |
| Formato de pesos | safetensors, GGUF, MLX, TFLite (en el clasificador de red) |

## Arquitectura y entrenamiento

La model card no documenta arquitectura interna, tokenizador, datos de entrenamiento, número de tokens, composición del dataset ni proceso de alineación (RLHF, DPO o similar). Lo que sí se declara es la topología del bundle: modelos de rol conversacional de 9M a 125M (ThoxKey, ThoxAir, ThoxClip, ThoxMini), un modelo de function calling de silicón reducido (ThoxNeedle-Micro), un clasificador TFLite int8 multi-cabeza (ThoxMesh-Head-C6) para eventos y enrutado de sensores, modelos de 135M a 0.8B para la capa edge (ThoxNano, ThoxFlux, ThoxEdge) y modelos de mayor tamaño (ThoxMini-3B, ThoxNova-12B).

La innovación declarada no es algorítmica sino de despliegue: el bundle se desarrolla junto con el runtime ThoxOnDeviceAI (interfaz Swift), ThoxMLXRuntime (ejecución MLX con aceleración Metal para Apple) y ThoxRoute (enrutado local-first de modelos). El registro estándar prioriza ejecución en dispositivo, después mesh y, por último, la nube como ruta separada y explícitamente autorizada. Hay presencia de variantes BitNet/ternarias en el catálogo, aunque no se especifica si los modelos publicados usan cuantización 1.58 bit efectiva ni cuántos. Los modelos de rol de hardware están diseñados para no almacenar hechos de la empresa y declinar preguntas sobre detalles no públicos en lugar de improvisar.

## Capacidades

- Generación de texto conversacional y modelos de "rol" de producto (ThoxKey, ThoxAir, ThoxClip, ThoxMini).
- Tool calling y function calling contra esquemas de herramientas de dispositivo THOX (ThoxNeedle-Micro).
- Refusal controlado: emite una lista vacía de llamadas cuando ninguna herramienta disponible satisface la petición.
- Clasificación de eventos y alertas de sensores en la capa mesh (despertar/suspensión, presencia, enrutado).
- Ejecución local-first en Apple Silicon mediante MLX y enrutado mesh desde host emparejado.
- Capacidad de "grounding": los modelos edge se publican con grounding obligatorio en el servidor.
- Soporte de modo thinking en al menos ThoxEdge-0.8B (evaluado con thinking desactivado).
- No documentado: visión, audio, código, matemáticas, agentes multi-paso o razonamiento complejo.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Asistente local en Apple Silicon: ejecutar variantes MLX (ThoxEdge, ThoxFlux) mediante ThoxMLXRuntime sobre chips Apple Silicon, manteniendo los datos del usuario en el dispositivo sin salida a nube.
- Memoria de host para dispositivos con hardware muy limitado: los dispositivos THOX (ThoxKey, ThoxAir, ThoxClip) delegan el cómputo en un host emparejado y responden con un modelo de rol de 9M-16M; viable en microcontroladores con 1 MB de RAM porque el modelo no reside en el dispositivo (comportamiento "mesh-served").
- Function calling en hardware: ThoxNeedle-Micro transforma una petición del usuario y los esquemas de herramientas en una llamada estructurada, con paso de confirmación obligatorio antes de cualquier acción física. Evaluación held-out publicada de 255 ejemplos con 85.1% de exact match y 89.86% de precisión de rechazo.
- Clasificación de eventos en la capa de sensores: ThoxMesh-Head-C6 (int8 TFLite) firma decisiones de despertar/suspensión y enrutado de sensores en el dispositivo, sin necesidad de un LLM.
- Asistente de producto dentro del stack THOX: responder preguntas sobre dispositivos y funcionalidades con la política de declinar lo no público, reduciendo alucinación en un dominio cerrado.
- Triage y enrutado en una malla de nodos: ThoxRoute selecciona el modelo adecuado (on-device, mesh o nube autorizada) según el presupuesto de cómputo del nodo.
- Prototipado de modelos cuantizados en 1-2 bits: el catálogo incluye modelos ternarios BitNet para explorar inferencia de bajo consumo, aunque sin datos de compresión efectiva publicados.
- Experimentación con modelos edge de 0.5B-0.8B: ThoxEdge-0.5B (47/49 en GATE49 con grounding obligatorio) sirve como base para asistente factual de dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks globales del bundle. Los únicos datos cuantitativos presentes en la información disponible son evaluaciones internas (GATE49) y la del modelo de function calling:

| Modelo | Metrica | Valor |
|---|---|---|
| ThoxNeedle-Micro | Exact match (255 ejemplos held-out) | 85.1% (base 54.12%) |
| ThoxNeedle-Micro | Precisión de rechazo | 89.86% (base 60.14%) |
| ThoxNano-135M | GATE49 con grounding | 23/49 |
| ThoxFlux-350M | GATE49 con grounding | 20/49 |
| ThoxEdge-0.5B | GATE49 (último gate) | 47/49 |
| ThoxEdge-0.8B | GATE49 | 46/49 (mejor con thinking desactivado) |
| ThoxUSB-Edge | Sin benchmark publicado | no disponible |

Nota: GATE49 es un conjunto de evaluación propio de THOX, no un benchmark público comparable con MMLU, HumanEval o GSM8K. No hay resultados comparables contra modelos de terceros.

## Requisitos de hardware

- VRAM/RAM para inferencia: no disponible en la model card. Por tamaño de parámetros, los modelos de 9M-125M son compatibles con cualquier dispositivo con puntuación suficiente; los de 0.5B-0.8B caben en GPUs de consumo; 3B y 12B requieren GPUs con capacidad suficiente (los 12B, cuantizados, en el rango de 8-16 GB, dependiendo de formato, dato no publicado).
- GPU recomendadas: modelos MLX requieren Apple Silicon (Metal) según ThoxMLXRuntime; el clasificador TFLite es específico para hardware edge; no se documentan requisitos para CUDA.
- Consumer GPU: no se publica compatibilidad explícita. El bundle es MLX-first y no está orientado a GPUs NVIDIA.
- Opciones de despliegue: ThoxOnDeviceAI (Swift), ThoxMLXRuntime (Apple), ThoxRoute (enrutado local), GGUF (para llama.cpp/Ollama por formato), TFLite (clasificador); no se documenta vLLM ni TGI.
- Latencia y throughput: no disponible.
- Estado de builds (2026-12-23): `thoxedge-0.8b` y `thoxusb-edge` marcados como "broken"; `thoxnano-135m` y `thoxnano-360m` marcados como "contaminated" (no listos para demo); `thoxflux-350m` y `thoxedge-0.5b` como "loads-unbranded".

## Comparativa con modelos similares

No se han publicado resultados de benchmarks ni datos técnicos detallados por componente que permitan comparar, por lo tanto no disponible. Como referencia de categoría, el catálogo THOX se sitúa en el espacio de modelos on-device de 9M a 12B, un rango amplio que no es comparable directamente con familias homogéneas como Qwen, Llama o Gemma. No hay datos de contexto, licencia por modelo ni benchmarks que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| THOX Device Models | 9M a 12B (por componente) | no disponible | Propietaria por modelo | no disponible |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria `mixed-see-per-model-cards`: revisar cada ficha individual antes de cualquier uso comercial; no se garantiza permiso de redistribución ni de fine-tuning.
- Estado de builds inestable: dos de los doce builds publicados están marcados como "broken" y dos como "contaminated"; no son aptos para demo ni producción.
- Evaluaciones internas y de bajo nivel: los datos de rendimiento son de GATE49 y de un conjunto de 255 ejemplos propios, sin benchmarks públicos comparables.
- GATE49 sugiere un techo bajo para modelos pequeños: ThoxNano-135M (23/49) y ThoxFlux-350M (20/49) fallan en más de la mitad de los casos, y requieren grounding obligatorio incluso los modelos de mayor tamaño.
- Sin longitud de contexto publicada: imposible dimensionar conversaciones multi-turno o documentos largos.
- Solo inglés: no hay soporte multilingüe declarado.
- Sin arquitectura documentada: no se puede evaluar eficacia de cuantización, escalado ni alineación.
- Riesgo de alucinación explícitamente mitigado por diseño (los modelos están entrenados para declinar lo desconocido), pero no hay medición independiente del comportamiento fuera de dominio.
- El documento recuperado en la búsqueda web (un blog sobre autenticación multifactor en banca) no guarda relación con el modelo; no aporta datos verificables.
- La model card describe el repositorio como "private" en secciones internas, contradiciendo su visibilidad pública actual; los términos de uso siguen aplicando.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Thox-ai/thox-device-models
- Fichas individuales de cada modelo: referenciadas en la model card, sin URL directa en la información disponible
- Paper: no disponible
- Blog del autor: no disponible
- Repo de código: no disponible
- Demos: no disponible
