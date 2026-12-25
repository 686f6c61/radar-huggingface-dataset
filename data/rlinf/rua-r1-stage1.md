# RLinf/RUA-R1-Stage1

## Resumen

RUA-R1-Stage1 es el checkpoint fundacional de la primera etapa (65 pasos de RL online) de RUA-R1, un modelo de visión-lenguaje-acción para robótica desarrollado por RLinf a partir de Qwen/Qwen3.8-27B. Se ha post-entrenado exclusivamente mediante refuerzo online asíncrono sin demostraciones ni SFT, sobre cinco simuladores heterogéneos (LIBERO, RoboLab-120, ManiSkill 3, Meta-World y RoboPaint). El modelo unifica percepción RGB-D calibrada, coordenadas de base de montaje y ejecución de acciones en chunks de hasta K_max = 4 mediante la interfaz agente-robot RUA-Harness.

Con 27.356 millones de parámetros y una ventana de contexto de despliegue de 128k tokens, el modelo actúa como agente robótico de múltiples pasos: captura observaciones, segmenta, proyecta al espacio 3D y ejecuta bloques de acciones hasta completar la tarea. Su relevancia radica en que alcanza un 70,8% de media en cuatro suites de manipulación tras solo 65 actualizaciones de RL, superando al estado del arte SFT Lento 1.0 (70,3%) sin usar ni una sola demostración, y mostrando transferencia zero-shot a entornos no vistos como RoboTwin 2.0 (54,2%) y RoboUniverse (23,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal visión-lenguaje-acción, base Qwen/Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k tokens (presupuesto de despliegue por defecto), hasta 100 turnos |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, bfloat16); tamaño del repo 54,7 GB |

## Arquitectura y entrenamiento

RUA-R1-Stage1 es un VLM multimodal de 27.356 millones de parámetros derivado del modelo base Qwen/Qwen3.8-27B, con la cabeza de inferencia adaptada para control robótico a través de RUA-Harness. La interfaz expone cinco primitivas: `capture`, `segment`, `back_project` y `execute_actions` (con K_max = 4 acciones por llamada) y `finish`. El modelo opera como agente multi-turno que percibe RGB-D calibrado, emite segmentaciones y proyecciones 3D y ejecuta chunks de acciones físicas.

El entrenamiento consiste íntegramente en RL online asíncrono (algoritmo DAGPO, guiado por currículum) sobre cinco simuladores: LIBERO, RoboLab-120, ManiSkill 3, Meta-World y RoboPaint. No hay SFT ni demostraciones de robot. La pila técnica incluye RUA-Infra, que coloca actor y motor de rollout en el mismo nodo y desagrega los pools de simuladores con batching balanceado entre simuladores. El objetivo conjunto del RL optimiza percepción 3D activa y control físico en chunks. La compresión de tokens episódicos baja de 40,8k en el Qwen3.8-27B base a 12,0k (360 tokens/turno, 3,47 acciones por llamada, 0,1% de reintentos de esquema).

## Capacidades

- Generación de texto y razonamiento multimodal sobre observaciones visuales y de profundidad.
- Percepción robótica activa: captura RGB-D calibrada, segmentación y retro-proyección 3D a coordenadas de base de montaje.
- Control físico por chunks: hasta K_max = 4 acciones por llamada dentro de un episodio de hasta 100 turnos.
- Agente multi-paso: planificación iterativa con bucle percibir-actuar-verificar hasta emitir `finish`.
- Ejecución con esquema estricto: llamadas a herramientas según la interfaz RUA-Harness con validación de esquema (0,1% de reintentos reportados).
- Transferencia cross-embodiment zero-shot a brazos bimanuales y simuladores no vistos en entrenamiento.
- Capacidad multilingüe: limitada a inglés según la model card.
- No se documentan tool calling genérico fuera de la interfaz robótica, ni visión generalista tipo VQA, ni capacidades de audio.

## Casos de uso

- Manipulación robótica en simulación con LIBERO: el modelo resuelve tareas de un brazo con 82,5% de éxito usando su bucle agente-robot de hasta 100 turnos y ejecución en chunks de 4 acciones.
- Investigación en RL sin demostraciones: sirve como referencia para reproducir el pipeline DAGPO sobre entornos personalizados, tomando el checkpoint Stage 1 como inicialización.
- Transferencia a brazos bimanuales: con 54,2% zero-shot en RoboTwin 2.0 (+28,1 pp sobre base), se usa para prototipar políticas bimanuales sin reentrenamiento.
- Etiquetado y exploración autónoma en simuladores nuevos: con 23,0% en RoboUniverse completamente no visto, permite obtener señal inicial para currículos RL posteriores.
- Investigación sobre interfaz agente-robot: RUA-Harness con `capture`/`segment`/`back_project`/`execute_actions` permite comparar codificaciones de acción y tamaños de chunk sin reentrenar desde cero.
- Benchmarking reproducible de políticas robóticas: los números sobre nueve benchmarks (LIBERO, LIBERO-PRO, RoboLab-120, RoboTwin 2.0, RoboDojo, Meta-World, ManiSkill 3, RoboPaint, RoboUniverse) permiten comparar políticas abiertas frente a SFT y RL previas.
- Base para el RUA-R1 completo (200 pasos, 70,8%→80,0% de media): útil como punto de partida cuando no se puede afrontar el entrenamiento completo de 7 simuladores.
- Control de tareas de pintura visual en simulación (RoboPaint): el modelo produce acciones para aproximaciones visuales, evaluadas con similitud visual.

## Benchmarks y rendimiento

Tasa de éxito (%) en ocho benchmarks de manipulación y similitud visual media (0-100) en RoboPaint. **Avg.** promedia LIBERO, LIBERO-PRO, RoboLab-120 y RoboTwin 2.0.

| Método | Post-entrenamiento | Avg. | LIBERO | LIB-PRO | RoboLab | RoboTwin | RoboDojo | MetaW. | ManiSk. | R-Paint | RoboUniv. |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| GPT-6 Astra† | — | 85,7 | 94,0 | 93,0 | 77,9 | 78,0 | 39,5 | 92,0 | 80,5 | 54,3 | 63,0 |
| Lento 1.0 (27B) | SFT (6,6k) | 70,3 | 84,9 | 76,7 | 55,5 | 64,0 | — | — | — | — | — |
| PyRUA-Coder 1.0 (27B)† | SFT (2,0k) + RL (195) | 71,9 | 88,5 | 80,6 | 61,2 | 57,1 | 34,1 | — | — | — | — |
| PEAR-27B | RL (340) | 48,1 | 74,4 | 67,6* | 37,3 | 12,9* | 5,5 | 17,6* | 11,8* | 5,1* | 8,0* |
| **RUA-R1-Stage1** | **RL (65, sin SFT)** | **70,8** | **82,5** | **78,5** | **67,9** | **54,2** | no disponible | **73,0** | **65,0** | no disponible | **23,0** |
| RUA-R1 (Stage 2) | RL (200) | 80,0 | no disponible | 88,3 | no disponible | 75,9 | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas de la model card: el Qwen3.8-27B base con RUA-Harness obtiene 19,9% de media en cuatro suites; con PEAR Bare-EEF cae a 4,1% de media. La transferencia zero-shot de Stage 1 a RoboTwin 2.0 pasa de 26,1% (base) a 54,2% (+28,1 pp) y en RoboUniverse de 10,5% a 23,0% (+12,5 pp). La compresión de tokens en LIBERO-PRO baja de 40,8k a 12,0k (3,4×) con 360 tokens/turno.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: no disponible en la información proporcionada; por el tamaño del checkpoint (27,4B parámetros, 18 shards en bf16, repo de 54,7 GB) se requiere un nodo con memoria de pesos distribuida para cargar el modelo en precisión publicada.
- GPU recomendadas: no disponibles datos de despliegue específicos; el tamaño de pesos bf16 (≈54,7 GB) exige GPUs con >54 GB de VRAM o sharding entre varias GPUs.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB) en bf16; requeriría cuantización (no publicada) para caber en memoria.
- Opciones de despliegue: la model card cita transformers y RUA-Harness con 128k de contexto, hasta 100 turnos, K_max = 4 y temperatura 0,6. No se enumeran vLLM, llama.cpp, Ollama ni TGI para este checkpoint; no disponible.
- Latencia y throughput: no disponibles. Solo se reporta compresión de tokens del episodio (360 tokens/turno, 3,47 acciones/call, 0,1% reintentos de esquema).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg. cuatro suites | LIBERO | LIBERO-PRO | RoboTwin 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Lento 1.0 | 27B | no disponible | 70,3 | 84,9 | 76,7 | 64,0 | no disponible | no disponible |
| PyRUA-Coder 1.0 | 27B | no disponible | 71,9 | 88,5 | 80,6 | 57,1 | no disponible | no disponible |
| PEAR-27B (PEAR Bare-EEF) | 27B | no disponible | 48,1 | 74,4 | 67,6 | 12,9 | no disponible | no disponible |
| RUA-R1-Stage1 | 27,356B | 128k | 70,8 | 82,5 | 78,5 | 54,2 | Apache-2.0 | Hugging Face (RLinf/RUA-R1-Stage1) |
| RUA-R1 (Stage 2) | 27,356B | 128k | 80,0 | no disponible | 88,3 | 75,9 | Apache-2.0 | Hugging Face (RLinf/RUA-R1) |

Comparativa cualitativa: frente a Lento 1.0 (SFT con 6,6k demostraciones), RUA-R1-Stage1 llega a una media muy similar (70,8 vs 70,3) sin SFT ni demostraciones. Frente a PyRUA-Coder 1.0 (SFT 2,0k + RL 195), Stage 1 supera en MediaW./ManiSkill y queda por debajo en LIBERO/LIBERO-PRO. RUA-R1 (Stage 2, 200 pasos y 7 simuladores) supera a Stage 1 en Avg. (80,0 vs 70,8), LIBERO-PRO (88,3 vs 78,5) y RoboTwin 2.0 (75,9 vs 54,2).

## Limitaciones y advertencias

- Solo inglés como idioma declarado; no se garantiza comportamiento multilingüe.
- El modelo está entrenado exclusivamente en RL sobre simuladores; el rendimiento en hardware real no está documentado.
- Transferencia limitada en entornos completamente no vistos: 23,0% en RoboUniverse, frente a 80,0% del Stage 2 en Avg.
- Las métricas reportadas pertenecen al propio autor del modelo (RLinf); no hay verificación independiente.
- Riesgo de alucinación de acciones o de proyecciones 3D: al emitir llamadas a RUA-Harness, errores de esquema o de coordenadas requieren validación externa.
- Licencia Apache-2.0: permite uso comercial sin condiciones adicionales según la licencia publicada; no se indican restricciones particulares en la model card.
- Checkpoint es un estado intermedio (Stage 1, 65 pasos); los autores recomiendan RUA-R1 (Stage 2) para máximo rendimiento.
- No se publica paper definitivo (marcado "Coming Soon") ni configuración de despliegue para motores como vLLM, llama.cpp o Ollama.
- Sin datos de cuantización publicados, el despliegue en GPU de consumo no está soportado oficialmente.
- Robustez ante variaciones de cámara, iluminación o morfología de brazo distinta a las cinco suites de entrenamiento no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/RLinf/RUA-R1-Stage1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint final RUA-R1 (Stage 2): https://huggingface.co/RLinf/RUA-R1
- Colección RUA-R1: https://huggingface.co/collections/RLinf/rua-r1-6b2cfa2f56c128bcc099da37
- Página del proyecto: https://rua-r1.github.io
- Código (RLinf, rama reproduce/rua-r1): https://github.com/RLinf/RLinf/tree/reproduce/rua-r1
- Paper: anunciado como "Coming Soon" en la model card (enlace placeholder https://arxiv.org/abs/xxxx.xxxxx)
