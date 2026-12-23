# QinEmPeRoR93/nassila-sanad-9b

## Resumen

Nassila Sanad 9B es un ajuste fino (QLoRA) de Qwen/Qwen3.5-9B orientado a una tarea muy concreta: el *grounding* de afirmaciones sobre texto completo (*full-text claim grounding*). Dado un fragmento de manuscrito y unos extractos de fuentes, el modelo devuelve JSON estructurado con afirmaciones, veredictos y citas textuales literales. Forma parte de la aplicación Nassila, donde un verificador determinista externo —no el modelo— toma siempre la decisión final de aceptación.

El autor, QinEmPeRoR93, lo publica en formato GGUF para llama.cpp, con 8.953.803.264 parámetros de pesos completos y licencia Apache 2.0. El checkpoint corresponde a FT-6, entrenado sobre el conjunto `l3_grounding_train_v119.jsonl` con foco en la división de afirmaciones atómicas y multi-afirmación.

Es relevante ahora sobre todo como aviso: la model card lo marca explícitamente como **retirado y obsoleto** (RETIRED, legacy English-only). El autor recomienda migrar al sucesor bilingüe `QinEmPeRoR93/nassila-sanad-7b` (FT-7L / v131, inglés y árabe), que es más pequeño, más rápido y, según la model card, supera al 9B en todas las suites en inglés y pasa del 21,8 % al 90,7 % en grounding árabe a ciegas. Aun así, el repositorio acumula 5.288 descargas y sigue disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B); la model card no detalla la arquitectura interna más allá del modelo base |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificación del modelo; el ejemplo de despliegue usa `--ctx-size 8192` |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (familias Default y MTP) |
| Idiomas soportados | inglés (entrenamiento y evaluación solo en inglés; el árabe no está reclamado en L3); metadatos del Hub: en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp); familia Default sin MTP y familia MTP con cabeza *draft* de Qwen3.5 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA sobre Qwen/Qwen3.5-9B. La model card indica el checkpoint FT-6 y el conjunto de entrenamiento `l3_grounding_train_v119.jsonl`, con foco en dividir afirmaciones atómicas y multi-afirmación (el oro de FT-5 casi siempre tenía una sola afirmación por fila). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco se detalla la arquitectura interna del modelo base más allá de su origen Qwen3.5.

Hay dos innovaciones técnicas destacables en el empaquetado. Por un lado, se publican dos familias de GGUF con el mismo tronco FT-6: la familia Default, convertida con `--no-mtp` para evitar un bloque MTP fantasma, y la familia MTP, que conserva la cabeza *draft* real de Qwen3.5 para decodificación especulativa en `llama-server` con `--spec-type draft-mtp`. Por otro, la model card documenta que Qwen3.5 razona por defecto (etiquetas think), por lo que Nassila aplica una plantilla `qwen3.5-no-thinking.jinja`, `max_tokens: 2048` y un `stripQwenThinkingTraces` en la aplicación; sin esa plantilla, el modelo emite primero una traza de razonamiento y el JSON suele truncarse.

## Capacidades

- Generación de texto en inglés orientada a una tarea concreta: grounding de afirmaciones sobre texto completo con salida JSON estructurada (afirmaciones, veredictos, citas textuales).
- División de afirmaciones atómicas y multi-afirmación dentro de un pasaje de manuscrito.
- Extracción de citas textuales literales (*verbatim quotes*) de los extractos de fuente proporcionados.
- Modo conversacional y plantilla de chat compatible con `llama-server` (`--jinja`).
- Decodificación especulativa opcional mediante la familia de pesos MTP.
- No se documentan capacidades de visión, audio, tool calling, uso de agentes ni razonamiento matemático general; la model card se limita a la tarea de grounding.
- Multilingüe: no. El entrenamiento y la evaluación son solo en inglés y el árabe L3 no está reclamado.

## Casos de uso

- Verificación de citas en edición académica: dado un manuscrito y los extractos de las fuentes citadas, el modelo devuelve JSON con cada afirmación, su veredicto y la cita literal que la respalda; el verificador determinista de Nassila decide si se acepta, lo que reduce el riesgo de que un falso positivo del modelo llegue a producción.
- Control de calidad de manuscritos antes de revisión por pares: se ejecuta el modelo localmente con `llama-server` sobre pasajes completos y se revisan las afirmaciones marcadas como no respaldadas para pedir correcciones al autor.
- Auditoría de trabajos ya publicados: se procesan secciones de artículos junto con sus referencias para detectar afirmaciones sin respaldo textual en la fuente citada.
- Integración en pipelines editoriales: el formato GGUF y la API compatible con `llama-server` permiten desplegar el modelo en un servidor local y encadenarlo con el verificador determinista de Nassila en un flujo automatizado de revisión.
- Prototipado de asistentes de investigación: con 8.192 tokens de contexto en el ejemplo de despliegue, se pueden pasar pasajes y extractos de longitud moderada en una sola petición para obtener un borrador de veredictos que luego se revisa manualmente.
- Evaluación comparativa de modelos de grounding: al estar publicado con el mismo tronco en varias cuantizaciones (Q2_K a Q8_0) y en variante MTP, sirve para medir el efecto de la cuantización y de la decodificación especulativa en la calidad del JSON y en la latencia.
- Despliegue en equipos modestos: la cuantización Q4_K_M (5,2 GB) cabe en 8 GB de VRAM o 12 GB de RAM, lo que permite ejecutar la tarea de grounding en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta dos cifras comparativas con el sucesor `nassila-sanad-7b`: este 9B queda por detrás en todas las suites en inglés y obtiene un 21,8 % en grounding árabe a ciegas frente al 90,7 % del 7B. No se detallan las suites, el protocolo de evaluación ni los resultados numéricos del 9B en inglés.

## Requisitos de hardware

- VRAM/RAM estimada según la model card (familia Default): Q2_K 3,6 GB (4 GB VRAM / 8 GB RAM); Q3_K_M 4,3 GB (6 GB VRAM / 8 GB RAM); Q4_K_M 5,2 GB (8 GB VRAM / 12 GB RAM); Q5_K_M 6,0 GB (8 GB VRAM / 16 GB RAM); Q6_K 6,9 GB (10 GB+ VRAM); Q8_0 8,9 GB (12 GB+ VRAM).
- Familia MTP (algo más grande): Q2_K 3,9 GB; Q3_K_M 4,7 GB; Q4_K_M 5,8 GB; Q5_K_M 6,6 GB; Q6_K 7,6 GB; Q8_0 9,8 GB.
- Cabe en GPU de consumo: sí, desde 4 GB de VRAM con Q2_K y de forma cómoda con Q4_K_M en 8 GB (por ejemplo, tarjetas de la gama RTX 3060 Ti/4060 en adelante). No se especifican GPU de datacenter recomendadas (A100, H100) porque el modelo está pensado para llama.cpp local.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja` y la plantilla `qwen3.5-no-thinking.jinja`), integración directa en la aplicación Nassila 2.0.x–2.1.x (en 2.2.0+ el valor por defecto pasa a `nassila-sanad-7b`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card solo indica que la variante MTP sirve para decodificación especulativa con `--spec-type draft-mtp` en un `llama.cpp` reciente, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Nassila Sanad 9B (este) | 8.953.803.264 | no disponible (ejemplo con 8192) | Inferior al 7B en todas las suites en inglés; 21,8 % en grounding árabe a ciegas | Apache 2.0 | Retirado, solo inglés |
| Nassila Sanad 7B (FT-7L / v131) | no disponible | no disponible | Supera al 9B en todas las suites en inglés; 90,7 % en grounding árabe a ciegas | Apache 2.0 | Activo, inglés y árabe |
| Nassila Sanad 4B | no disponible | no disponible | no disponible | Apache 2.0 | Retirado (era abstracta) |
| Nassila Sanad 12B | no disponible | no disponible | no disponible | Apache 2.0 | Retirado (era abstracta) |
| Nassila Sanad E4B | no disponible | no disponible | no disponible | Apache 2.0 | Retirado (era abstracta) |

No se dispone de datos de modelos comparables de otros autores para la tarea de grounding de texto completo.

## Limitaciones y advertencias

- Modelo retirado y sin mantenimiento: la propia model card lo marca como RETIRED y recomienda usar `nassila-sanad-7b` para trabajo nuevo.
- Solo inglés: el entrenamiento y la evaluación son únicamente en inglés; el árabe L3 no está reclamado, pese a que los metadatos del Hub listan `ar`.
- Riesgo de alucinación en las citas: aunque el modelo devuelve citas textuales, la decisión final de aceptación corresponde al verificador determinista de Nassila, no al modelo; no debe usarse su veredicto como autoridad.
- El modelo razona por defecto (etiquetas think): sin la plantilla `qwen3.5-no-thinking.jinja` o sin gestionar la traza, el JSON puede truncarse.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) pueden degradar la calidad del JSON estructurado; la model card no publica evaluaciones por cuantización.
- La variante MTP requiere un `llama.cpp` reciente y la familia Default se convirtió con `--no-mtp` para evitar un bloque MTP fantasma; mezclar ambas familias sin revisar la versión puede dar problemas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen/Qwen3.5-9B conviene revisar también las condiciones del modelo base.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto más allá de las indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QinEmPeRoR93/nassila-sanad-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sucesor recomendado (bilingüe): https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Hermanos retirados: https://huggingface.co/QinEmPeRoR93/nassila-sanad-4b · https://huggingface.co/QinEmPeRoR93/nassila-sanad-12b · https://huggingface.co/QinEmPeRoR93/nassila-sanad-e4b
- Aplicación Nassila (repositorio): https://github.com/gsakkaf93/Nassila
- Guía de configuración de Nassila Sanad: https://nassila-web.vercel.app/
