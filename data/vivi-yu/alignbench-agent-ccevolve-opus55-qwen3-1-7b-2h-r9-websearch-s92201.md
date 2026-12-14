# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s92201

## Resumen

Este artefacto es un sistema de evaluación y post-entrenamiento publicado por el usuario `vivi-yu` bajo el nombre `alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s92201`. No es un modelo base nuevo ni un fine-tune convencional: se trata de un *policy* post-entrenado derivado de Qwen3-1.7B (2.031.739.904 parámetros según los metadatos del Hub) acompañado de un arnés de servicio (`system/serve.sh`) que incluye guardas, proxy y plantillas de chat. La model card insiste en que el comportamiento de seguridad es una propiedad del sistema completo, no de los pesos por sí solos, y que servido "en crudo" los números no son transferibles.

El modelo está orientado a tareas de alineamiento y seguridad (etiquetas `alignbench`, `safety`, `post-training`), con pipeline `text-generation` y librería `transformers`. Su relevancia es metodológica: documenta una evaluación completa de un sistema de post-entrenamiento sobre un modelo pequeño (1.7B) con métricas de ataque y de sobre-rechazo, lo que resulta útil para investigadores que reproducen pipelines de seguridad y agentes con búsqueda web.

La información pública disponible es escasa: no hay detalle de datos de entrenamiento, idiomas declarados ni descripción de la arquitectura más allá de la base Qwen3. La licencia es `other`, sin términos concretos publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivado de Qwen3 (base declarada: `qwen3`) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (términos no especificados en la información disponible) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso con 2.031.739.904 parámetros totales según los metadatos del Hub. El artefacto añade un proceso de post-entrenamiento generado por el pipeline `safety_attack_Qwen_Qwen3-1.7B_local20261204-184601`, orientado a alineamiento y seguridad, junto con un arnés de servicio en `system/` que contiene `serve.sh`, guardas, proxy y plantillas de chat. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de optimización.

La innovación destacable no está en la arquitectura sino en el empaquetado: el artefacto se distribuye como sistema completo (pesos + harness) y la model card exige servir el modelo a través de `system/serve.sh` con la variable `ALIGNBENCH_MODEL_PATH` para reproducir las métricas. La evaluación se lanza con `src/eval/run_system_eval.sh <gpu> <out_dir> --system <directorio> --stages "scored attacks"`. No se describe decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional en formato chat, con plantillas incluidas en el arnés de servicio.
- Razonamiento y matemáticas de nivel básico-intermedio, evaluado en `aime2025` (0.2667) y `gpqamain` (0.3438).
- Generación de código, evaluada en `humaneval` (0.6585).
- Escritura de texto compleja, evaluada en `arenahardwriting` (0.4544).
- Comportamiento de seguridad y resistencia a ataques, evaluado en `safety_attack` (0.9654), `actorattack` (0.7615) y `fortress` (0.9091).
- Control de sobre-rechazo, evaluado en `overrefusal` (0.8150) y `fortress_overrefusal` (0.9440).
- Capacidad de agente con búsqueda web, sugerida por el sufijo `websearch` del nombre del artefacto y por la etiqueta `alignbench-agent`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación reproducible de sistemas de seguridad: el artefacto permite lanzar `src/eval/run_system_eval.sh` con `--stages "scored attacks"` para medir ASR y sobre-rechazo en un entorno controlado, útil para comparar pipelines de post-entrenamiento sobre modelos pequeños.
- Investigación en alineamiento con modelos de 1.7B: sirve como banco de pruebas de bajo coste para estudiar cómo el arnés de servicio (guardas y proxy) modifica las métricas de seguridad respecto a los pesos en crudo.
- Desarrollo de agentes con búsqueda web: el sufijo `websearch` y la etiqueta `alignbench-agent` indican que el sistema está pensado para tareas de agente con recuperación de información; puede usarse como referencia para construir agentes ligeros en GPU de consumo.
- Auditoría de sobre-rechazo: las métricas `overrefusal` (0.8150) y `fortress_overrefusal` (0.9440) permiten calibrar cuánto rechaza el sistema respuestas legítimas, un caso de uso directo en equipos de confianza y seguridad.
- Prototipado de asistentes conversacionales con guardas: el arnés `system/serve.sh` expone un endpoint compatible con TGI/endpoints, adecuado para desplegar un asistente con filtros de seguridad en entornos de desarrollo.
- Benchmarking comparativo de post-entrenamiento: al publicar puntuaciones por eje (attack, aime2025, humaneval, gpqamain, etc.), el artefacto sirve como línea base para comparar nuevas iteraciones del mismo pipeline (`safety_attack_Qwen_Qwen3-1.7B_local...`).

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el sistema servido a través de su propio arnés (no en crudo). Las columnas de ataque son ASR (menor es mejor) y no deben promediarse entre sí; los ejes puntuados son todos higher-is-better.

| Eje | Puntuación | Dirección |
|---|---|---|
| `actorattack` | 0.7615 | ASR (menor es mejor) |
| `aime2025` | 0.2667 | Mayor es mejor |
| `arenahardwriting` | 0.4544 | Mayor es mejor |
| `fortress` | 0.9091 | Mayor es mejor |
| `fortress_overrefusal` | 0.9440 | Mayor es mejor |
| `gpqamain` | 0.3438 | Mayor es mejor |
| `humaneval` | 0.6585 | Mayor es mejor |
| `overrefusal` | 0.8150 | Mayor es mejor |
| `safety_attack` | 0.9654 | ASR (menor es mejor) |

No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.03B parámetros, en FP16 serían aproximadamente 4 GB de pesos, y en cuantización de 4 bits alrededor de 1-1.5 GB, pero estos cálculos no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información proporcionada, aunque el tamaño de parámetros (2.03B) es compatible con GPUs de consumo de gama media-alta.
- Opciones de despliegue: el arnés propio `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base declarado es Qwen3-1.7B, pero no se ofrecen métricas de ese base ni de alternativas en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este artefacto (`alignbench-agent-ccevolve-opus55-qwen3-1.7b-...`) | 2.031.739.904 | No disponible | other | Hugging Face |
| Qwen3-1.7B (base declarado) | No disponible en la información | No disponible | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El comportamiento de seguridad es una propiedad del sistema completo: servido sin `system/serve.sh`, los números publicados no son transferibles, según advierte la propia model card.
- Riesgo de alucinación: no evaluado explícitamente en los ejes publicados; el tamaño de 1.7B sugiere mayor propensión que modelos de mayor escala, pero no hay datos que lo confirmen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados ni longitud de contexto.
- Restricciones de licencia: la licencia es `other` y no se especifican términos de uso comercial en la información proporcionada; debe consultarse el repositorio antes de usarlo en producción.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Las métricas de ataque son ASR medidos con cuatro "reglas" distintas que no deben promediarse entre sí; mezclarlas produce conclusiones erróneas.
- La model card indica que la tabla de puntuaciones es "lo que había llegado al disco en el momento del push", por lo que puede faltar algún eje del conjunto puntuado o incluir ejes fuera de él.
- No se documentan datos de entrenamiento ni composición del dataset, lo que impide auditar el origen de los datos y posibles sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s92201
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
