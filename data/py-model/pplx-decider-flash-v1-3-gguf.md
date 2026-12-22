# py-model/pplx-decider-flash-v1.3-GGUF

## Resumen

Decider Flash v1.3 GGUF es la versión cuantizada para llama.cpp de Perplexity Decider Flash v1.3, un modelo de decisión de aproximadamente 5.000 millones de parámetros construido sobre el backbone Qwen3.5-4B y publicado por el autor py-model a partir de los pesos originales de Perplexity. A diferencia de un modelo generativo convencional, no produce texto libre: evalúa en una sola pasada hacia delante (forward pass) preguntas de tipo `noul` (sí/no), `choice` (elección entre criterios) y `score` (puntuación) sobre entradas de texto e imagen, devolviendo la respuesta sin generar ni un solo token de salida.

El modelo está empaquetado específicamente para el runtime Verdict sobre Apple silicon (macOS 14+), con pesos Q8_0 de 5,16 GB y un proyector de visión BF16 de 676 MB. La relevancia de esta ficha radica en que el formato GGUF estándar de llama.cpp no ejecuta correctamente estos ficheros: requieren un parche propio (`pplx-decider-v4-macaq`) o el servidor empaquetado en Verdict 0.17.0 o superior, algo crítico para cualquiera que intente desplegarlo en producción.

El modelo está orientado a tareas de clasificación y arbitraje estructurado —moderación, evaluación de reseñas, enrutamiento de consultas— donde la latencia importa más que la generación de explicaciones, y donde el coste por token de salida se elimina por completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B con proyector de visión (pipeline image-text-to-text) |
| Parametros totales | 4.841.450.496 (~4,84 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado con `--ctx-size 65536` en el ejemplo del autor) |
| Tipos de cuantizacion | Q8_0 para los pesos del modelo; BF16 para el proyector de visión |
| Idiomas soportados | No disponible (la model card no los enumera; hereda los del backbone Qwen3.5-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`pplx-decider-flash-v1.3-Q8_0.gguf`, 5,16 GB; `mmproj-pplx-decider-flash-v1.3-BF16.gguf`, 676 MB) |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone Qwen3.5-4B, un transformer denso de aproximadamente 4.840 millones de parámetros, al que se añade un proyector de visión en BF16 para aceptar entradas multimodales (texto e imagen). El pipeline declarado en el Hub es `image-text-to-text`. La innovación principal no está en la arquitectura sino en el paradigma de inferencia: el modelo está diseñado para responder preguntas estructuradas en un único forward pass, sin decodificación autoregresiva, lo que se traduce en `output_tokens: 0` y en una reducción drástica de la latencia frente a un modelo generativo que deba razonar y emitir texto.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. Tampoco se documenta explícitamente el mecanismo de atención ni si el proyector de visión emplea un adaptador tipo MLP o cross-attention. Sí se indica que el modelo base es `perplexity-ai/pplx-decider-flash-v1.3` y que esta versión es una cuantización del mismo, con relación `quantized`.

## Capacidades

- Evaluación de preguntas de tipo `noul` (sí/no) sobre texto e imágenes, devolviendo una respuesta booleana sin generar texto.
- Evaluación de preguntas de tipo `choice`, con criterios definidos por el usuario (por ejemplo `low`, `medium`, `high`) y selección de la opción más adecuada.
- Evaluación de preguntas de tipo `score`, devolviendo una puntuación numérica sobre la entrada.
- Procesamiento multimodal: acepta imágenes (por ejemplo, 512 px) junto con texto en la misma petición, con un proyector BF16 dedicado.
- Ejecución en un único forward pass sin tokens de salida (`output_tokens: 0`), lo que elimina el coste de decodificación.
- Soporte de contexto largo: hasta 65.536 tokens, con pruebas documentadas sobre estados de 20.000 tokens y documentos de ~6.100 tokens.
- Modos de decisión "separate" e "isolated" para procesar múltiples preguntas sobre un mismo estado, con ahorro de tokens de entrada en el modo aislado.
- Servidor HTTP compatible con el endpoint `/v1/decisions` en el puerto 8012, gestionado por Verdict.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido (thinking); al no generar tokens, estas capacidades no aplican en el sentido habitual.

## Casos de uso

- Moderación de contenido en plataformas: el modelo evalúa en una sola pasada si un texto o una imagen incumple una política (`noul`) y, si procede, clasifica la gravedad (`choice` con criterios `low`/`medium`/`high`). Su latencia de 0,16 s para tres preguntas cortas lo hace apto para filtrado en línea.
- Análisis de reseñas de producto: a partir de un texto de reseña, el modelo responde si reporta un defecto (`noul`) y su severidad (`choice`), como muestra el ejemplo `curl` de la model card. Al no generar texto, el coste por petición es mínimo.
- Enrutamiento de consultas en un asistente: dado un mensaje del usuario, el modelo decide entre varias categorías (`choice`) para dirigirlo al departamento o herramienta correspondiente, aprovechando el contexto de 65K tokens para incluir el historial completo.
- Evaluación de imágenes en control de calidad: con el proyector BF16, el modelo puede responder preguntas binarias o de elección sobre una imagen de 512 px en 0,46 s (cuatro preguntas), útil para inspección visual automatizada.
- Arbitraje de respuestas en pipelines RAG: el modelo puntúa (`score`) la relevancia o corrección de fragmentos recuperados frente a una consulta, actuando como re-ranker ligero sin generar explicaciones.
- Procesamiento de documentos largos: con estados de hasta 20.000 tokens resueltos en 6,44 s en un M5 Max, el modelo puede evaluar contratos, informes o expedientes completos con múltiples preguntas estructuradas en una sola llamada.
- Clasificación de tickets de soporte: combinar preguntas `noul` (¿es urgente?), `choice` (categoría) y `score` (prioridad) sobre el texto del ticket permite triaje automático con latencia subsegundo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento disponibles son mediciones de velocidad e infraestructura realizadas en un Apple M5 Max con 128 GB de memoria unificada y el `llama-server` empaquetado en Verdict:

| Carga de trabajo (M5 Max, 128 GB) | Tiempo | Aceleración vs motor anterior |
|---|---:|---:|
| Arranque en caliente | 1,6 s | — |
| 3 preguntas cortas (~300 tokens) | 0,16 s | — |
| Imagen de 512 px, 4 preguntas | 0,46 s | 1,23× |
| 2 preguntas de 5K tokens (~10K tokens) | 1,87 s | 1,58× |
| Estado de 20K tokens | 6,44 s | 1,70× |

Además, el autor indica que Flash v1.3 (Q8_0) coincidió en 10 de 10 respuestas principales con su baseline y que devuelve puntuaciones en un único forward pass con `output_tokens: 0`. La tabla de modos de decisión sobre un documento de ~6.100 tokens (mediana de 3 ejecuciones tras un calentamiento) aparece truncada en la información disponible, por lo que no se reproducen sus cifras completas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB recomendados en Apple silicon; 8 GB mínimos con caché KV en `q8_0`. Los pesos Q8_0 ocupan 5,16 GB y el proyector de visión 676 MB, con ~6 GB de espacio en disco necesarios.
- GPU recomendadas: el runtime documentado es Verdict 0.17.0 o superior sobre Apple silicon (macOS 14+), con mediciones en un Apple M5 Max de 128 GB. No se documentan pruebas en GPU NVIDIA (A100, H100, RTX 4090) ni en AMD.
- Cabe en GPU de consumo: sí, en equipos Apple silicon con al menos 8 GB de memoria unificada; no hay datos para GPU de consumo NVIDIA porque el parche de llama.cpp está orientado a `macaq` (Apple silicon).
- Opciones de despliegue: Verdict 0.17.0+ (app firmada para macOS que descarga y verifica los ficheros y sirve `/v1/decisions` en `127.0.0.1:8012`) o el `llama-server` parcheado de la rama `pplx-decider-v4-macaq` de llama.cpp. El llama.cpp estándar no ejecuta correctamente estos GGUF.
- Latencia y throughput: según la tabla anterior, 0,16 s para tres preguntas cortas, 0,46 s para una imagen de 512 px con cuatro preguntas y 6,44 s para un estado de 20K tokens en un M5 Max. No se publica throughput en tokens/s porque el modelo no genera tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona un modelo relacionado, Clef 2 GGUF for Verdict (`py-model/clef-2-GGUF`), pero no incluye parámetros, contexto ni rendimiento que permitan una comparación cuantitativa. Se indica como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Decider Flash v1.3 GGUF | ~4,84 B | 65.536 | Apache 2.0 | GGUF (Q8_0 + mmproj BF16) | Modelo de decisión sin generación de tokens |
| Clef 2 GGUF for Verdict | No disponible | No disponible | No disponible | GGUF | Modelo relacionado del mismo autor; sin datos comparables |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- El formato GGUF no es ejecutable con llama.cpp estándar: requiere Verdict 0.17.0+ o la rama parcheada `pplx-decider-v4-macaq`. Intentar usarlo con un llama.cpp sin parchear produce resultados incorrectos.
- El runtime documentado está restringido a Apple silicon con macOS 14+; no hay soporte documentado para Linux, Windows ni GPU NVIDIA.
- El modelo no genera texto explicativo: solo devuelve respuestas estructuradas (`noul`, `choice`, `score`). No es apto para tareas que requieran justificación en lenguaje natural.
- No se documentan los idiomas soportados; aunque hereda el multilingüismo de Qwen3.5-4B, no hay confirmación explícita en la model card.
- No se publican datos de sesgos, tasas de alucinación ni evaluación en dominios sensibles; al ser un clasificador, los errores se manifiestan como decisiones incorrectas silenciosas, sin texto que permita auditarlas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proyector de visión pueden estar sujetos a las condiciones de Perplexity; conviene verificar la licencia de `perplexity-ai/pplx-decider-flash-v1.3` antes de desplegar en producción.
- El repositorio tiene 829 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- Los benchmarks de velocidad se midieron únicamente en un Apple M5 Max; el rendimiento en equipos con menos memoria unificada (8 GB) no está cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/py-model/pplx-decider-flash-v1.3-GGUF
- Pesos originales: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- GGUF fuente (vblanco): https://huggingface.co/vblanco/pplx-decider-flash-v1.3-GGUF/tree/27e8d8ea49ae1fe8400b379ee3c5e6552a53e954
- Pesos Q8_0: https://huggingface.co/py-model/pplx-decider-flash-v1.3-GGUF/blob/main/pplx-decider-flash-v1.3-Q8_0.gguf
- Proyector de visión: https://huggingface.co/py-model/pplx-decider-flash-v1.3-GGUF/blob/main/mmproj-pplx-decider-flash-v1.3-BF16.gguf
- Parche de llama.cpp: https://huggingface.co/py-model/pplx-decider-flash-v1.3-GGUF/blob/main/llama.cpp-pplx-decider-v4-macaq.patch
- Modelo relacionado (Clef 2 GGUF): https://huggingface.co/py-model/clef-2-GGUF
- Runtime Verdict (GitHub): https://github.com/PyModel/verdict
- Releases de Verdict: https://github.com/PyModel/verdict/releases/latest
- Verdict 0.17.0: https://github.com/PyModel/verdict/releases/tag/v0.17.0
- Referencia de Verdict: https://github.com/PyModel/verdict/blob/main/REFERENCE.md
- Web de Verdict: https://verdict.pymodel.com
- Rama parcheada de llama.cpp: https://github.com/vblanco20-1/llama.cpp/tree/pplx-decider-v4-macaq
