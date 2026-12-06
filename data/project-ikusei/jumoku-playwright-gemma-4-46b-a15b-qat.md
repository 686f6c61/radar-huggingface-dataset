# Project-Ikusei/Jumoku-Playwright-Gemma-4-46B-A15B-QAT

## Resumen

Jumoku-Playwright-Gemma-4-46B-A15B-QAT es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Project Ikusei, un proyecto independiente que parte de Gemma 4 12B de Google. El modelo ha sido sometido a un proceso de "sparse upcycling": el backbone denso original de 12B se conserva como experto compartido de ancho completo y se le añaden 32 expertos enrutados de grano fino (1/8 del ancho de la FFN), alcanzando 45,93B parámetros totales con 15,14B activos por token. Incorpora además cabezas de Multi-Token Prediction (MTP) y un proceso de ablación ortogonalizada de la dirección de rechazo (denominado "Heretic") que elimina las respuestas de rechazo del modelo base.

El modelo está especializado en escritura creativa de formato largo, rol interpretativo (roleplay) con consistencia de personaje, construcción de mundos y narrativa interactiva sin filtros moralizantes. La variante QAT indica que los pesos han pasado por un entrenamiento consciente de cuantización de 4 bits, con el objetivo de que las versiones Q4_K_M, AWQ y EXL2 mantengan la calidad del modelo en precisión completa.

Es relevante porque combina varias técnicas poco habituales en un mismo artefacto open source: upcycling disperso desde un modelo denso, predicción multi-token y QAT, todo bajo licencia Apache 2.0. El modelo se distribuye únicamente en inglés y su pipeline es image-text-to-text, lo que sugiere capacidades multimodales heredadas de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con upcycling disperso desde Gemma 4 12B; 1 experto compartido de ancho completo + 32 expertos enrutados (1/8 del ancho de la FFN); cabezas de Multi-Token Prediction (MTP) |
| Parametros totales | 45,93B |
| Parametros activos | 15,14B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para 4 bits: Q4_K_M, AWQ, EXL2 (mencionados en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); no se confirma disponibilidad de GGUF en la informacion proporcionada |

## Arquitectura y entrenamiento

La arquitectura parte de google/gemma-4-12B-it, un transformer denso que se transforma en un MoE mediante upcycling disperso. El backbone denso original se mantiene intacto como un único experto compartido de ancho completo, y se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho de la FFN. El enrutador, los expertos y las cabezas MTP se entrenan sobre 60 millones de tokens de datos intercalados de múltiples fuentes procedentes del dataset Project-Ikusei-Playwright-Mix (v1.0). Antes del upcycling, el modelo base pasa por una ablación ortogonalizada de la dirección de rechazo ("Heretic"), que elimina las respuestas de rechazo sin degradar la inteligencia base, dando lugar al rootstock Jumoku-Heretic-Gemma-4-12B.

La fase final aplica Quantization-Aware Training (QAT) de 4 bits sobre 15 millones de tokens, seguida de una pasada de verificación de 10 millones de tokens, orientada a los formatos Q4_K_M, AWQ y EXL2. La integración de cabezas de Multi-Token Prediction permite predecir varios tokens por paso, lo que puede reducir la latencia de decodificación. No se especifican en la información disponible el número total de tokens de preentrenamiento del modelo base, la composición detallada del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto creativo de formato largo: ficción narrativa, diálogos, guiones y descripciones de escenarios detalladas.
- Roleplay con consistencia de personaje: mantiene voces distintas, lorebooks y estado de persona a lo largo de contextos extensos.
- Narrativa interactiva sin filtros: exploración narrativa sin rechazos moralizantes ni clichés repetitivos, gracias a la ablación de la dirección de rechazo.
- Capacidades multimodales: el pipeline image-text-to-text indica entrada de imagen y texto, heredada de Gemma 4.
- Predicción multi-token (MTP): decodificación de varios tokens por paso para reducir latencia.
- Cuantización lista para producción: pesos QAT para Q4_K_M, AWQ y EXL2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa asistida: el modelo está entrenado específicamente para borradores de ficción, diálogo y guiones; su ventana de contexto (no especificada) y su especialización en formato largo lo hacen adecuado para coautoría de novelas y relatos por capítulos.
- Roleplay de personajes en producción: mantiene voces de personaje y estado de persona a lo largo de conversaciones multi-turno, lo que encaja en aplicaciones de entretenimiento conversacional y simulación de personajes.
- Construcción de mundos y lorebooks: genera y mantiene coherencia en sistemas de magia, geografía, facciones e historia interna de un universo narrativo, aprovechando la consistencia de contexto largo.
- Narrativa interactiva tipo ficción interactiva: motor de historias ramificadas donde el usuario toma decisiones y el modelo continúa la trama sin rechazos ni moralizaciones, gracias a la ablación Heretic.
- Prototipado de videojuegos narrativos: generación de diálogos y descripciones de escenas para integrar en motores de juego, con cuantización Q4_K_M para despliegue en hardware modesto.
- Generación de contenido editorial sin filtros: redacción de ficción adulta o temáticas sensibles donde los modelos alineados rechazan la petición, con la advertencia de que la licencia Apache 2.0 permite uso comercial pero la responsabilidad legal recae en el desplegador.
- Investigación sobre MoE y QAT: el modelo sirve como artefacto de estudio para evaluar upcycling disperso, MTP y cuantización consciente en un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 45,93B parámetros totales y 15,14B activos, en cuantización de 4 bits los pesos ocupan aproximadamente 23-25 GB; en precisión completa (BF16) se requieren unos 92 GB solo para pesos.
- GPU recomendadas: para BF16, varias A100 80GB o H100 80GB en tensor parallel; para 4 bits, una A100 40GB o una RTX 4090 24GB puede ser insuficiente por el overhead de activaciones y cabezas MTP, por lo que se recomienda al menos 32-48 GB de VRAM.
- Cabe en GPU de consumo: con cuantización Q4_K_M o EXL2 de 4 bits, es probable que quepa en una RTX 4090 24GB o RTX 5090, aunque no se confirma en la información disponible; el tamaño total de 45,93B hace que sea ajustado.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para GGUF (no confirmado), vLLM y TGI para serving de alto rendimiento (no confirmado), y formatos AWQ/EXL2 para ExLlamaV2.
- Latencia y throughput estimados: no disponibles; las cabezas MTP deberían reducir la latencia de decodificación respecto a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumoku-Playwright-Gemma-4-46B-A15B-QAT | 45,93B / 15,14B | no disponible | Apache 2.0 | MoE upcycled desde Gemma 4 12B, QAT 4 bits, especializado en escritura creativa y roleplay |
| google/gemma-4-12B-it | 12B denso | no disponible | Gemma license | Modelo base original; sin upcycling, sin ablación de rechazo, alineado |
| Project-Ikusei/Jumoku-Heretic-Gemma-4-12B | 12B denso | no disponible | Apache 2.0 | Rootstock intermedio: Gemma 4 12B con ablación Heretic, sin MoE ni QAT |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La ablación de la dirección de rechazo elimina los mecanismos de seguridad del modelo base; puede generar contenido sensible, ofensivo o inapropiado sin filtro, lo que exige moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para este checkpoint.
- Solo soporta inglés según la model card; no se garantiza calidad en castellano u otros idiomas.
- La longitud de contexto no está especificada, lo que impide planificar despliegues que dependan de ventanas largas.
- El proceso de upcycling y QAT se entrenó sobre solo 60M + 15M + 10M tokens, un volumen reducido que puede limitar la generalización fuera del dominio de escritura creativa.
- La licencia Apache 2.0 permite uso comercial, pero el desplegador asume toda la responsabilidad legal sobre el contenido generado sin filtros.
- No se confirma la disponibilidad de pesos GGUF ni de integraciones en vLLM, TGI u Ollama; la única librería declarada es transformers.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Jumoku-Playwright-Gemma-4-46B-A15B-QAT
- Dataset de entrenamiento: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Playwright-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Jumoku-Heretic-Gemma-4-12B
- Modelo base upstream: https://huggingface.co/google/gemma-4-12B-it
- Hub del proyecto: https://huggingface.co/Project-Ikusei
