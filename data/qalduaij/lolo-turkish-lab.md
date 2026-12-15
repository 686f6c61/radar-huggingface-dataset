# qalduaij/lolo-turkish-lab

## Resumen

LOLO TURKISH LAB es un repositorio de artefactos de inferencia local publicado por el usuario `qalduaij` en Hugging Face. No contiene pesos propios: distribuye conversiones cuantizadas en formato Apple MLX de 8 bits de la familia de modelos turcos BİLGE, creada por TÜBİTAK BİLGEM (centro de investigación de informática y seguridad de la información de Turquía). El paquete incluye dos checkpoints (`Bilge-9B-base-8bit` y `Bilge-gemma3-27b-translate-8bit`), un servidor FastAPI local en `127.0.0.1:8080` y un conjunto de utilidades de análisis (perplejidad, inspección de tokens, steering de activaciones).

El problema que aborda es la ejecución completamente offline, sin conectividad a la nube, de modelos soberanos turcos sobre Apple Silicon, con gestión adaptativa de memoria según el tamaño de RAM unificada (modo Hot-Swap en equipos de 64 GB y Co-Resident en equipos de 96 GB o más). Es relevante para investigadores que necesitan procesamiento lingüístico turco de calidad con garantías de confidencialidad y sin dependencia de proveedores externos.

La información disponible sobre el modelo en sí (arquitectura detallada, contexto, licencia, benchmarks) es muy limitada: la model card se centra en el runtime y las herramientas del laboratorio, no en las especificaciones técnicas de los pesos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (desde cero) para Bilge-9B-base; Gemma 3 para Bilge-gemma3-27b-translate |
| Parametros totales | ~9B (Bilge-9B-base); ~27B (Bilge-gemma3-27b-translate) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (conversión local del autor) |
| Idiomas soportados | Turco, inglés y árabe (según la descripción del pipeline de antropología del laboratorio); no se detalla el conjunto completo |
| Licencia | no disponible en la información proporcionada (la sección de licencia de la model card aparece truncada) |
| Formato de pesos | MLX (safetensors para el checkpoint OCR auxiliar `Unlimited-OCR-2-8bit`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte y cuantiza a 8 bits en Apple MLX checkpoints de terceros. El checkpoint principal, `Bilge-9B-base`, deriva de `BILGEM-AI/Bilge-9B-base`, una arquitectura Qwen3 entrenada desde cero por TÜBİTAK BİLGEM con foco en turco. El segundo checkpoint, `Bilge-gemma3-27b-translate-8bit`, deriva de `BILGEM-AI/Bilge-gemma3-27b-translate`, basado en Gemma 3 y orientado a traducción bilingüe turco-inglés.

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Como innovación técnica destacable, la model card menciona que el tokenizador de `Bilge-9B-base` alcanza una fertilidad media de aproximadamente 1,4 subpalabras por palabra turca, frente a unas 3 subpalabras en modelos multilingües generales, lo que reduce el número de tokens generados y mejora velocidad y consumo de memoria. El runtime añade procesadores de logits en GPU Metal para enmascarar fugas de cabeceras de rol y forzar extracción de entidades en JSON antes del muestreo, así como steering de activaciones (CAA) en la capa 18 con cuatro ejes configurables.

## Capacidades

- Generación de texto en turco con completado de texto y respuesta a preguntas con formato de plantilla (`### Bağlam`, `### Soru`, `### Cevap`).
- Traducción bilingüe turco-inglés de alta precisión mediante el checkpoint Gemma 3 de 27B.
- Análisis de perplejidad por token y fertilidad de tokenizador mediante el endpoint `POST /v1/analyze/perplexity`.
- Inspección morfológica de subpalabras (Token X-Ray) y ramificación de continuaciones paralelas (Loom-Lite).
- Steering de activaciones en tiempo real con cuatro controles cognitivos: `diplomatic_vs_casual`, `journalistic_vs_literary`, `sovereign_pride_vs_neutral` y `ahbvu_anthropology_phd_vs_translationese`.
- Transcripción de audio en turco offline con `mlx-whisper` (`whisper-large-v3-turbo`).
- OCR de PDF escaneados mediante el checkpoint auxiliar `Unlimited-OCR-2-8bit` (aproximadamente 3,9 GB).
- Auditoría de cumplimiento académico turco (YÖK, TDK, APA 7) sobre documentos `.docx`.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Investigación académica en turco con requisitos de confidencialidad: el servidor FastAPI en `127.0.0.1:8080` permite procesar textos sin salida a la nube, adecuado para tesis y materiales sujetos a restricciones institucionales.
- Traducción turco-inglés de documentos académicos: el checkpoint Gemma 3 de 27B está orientado a traducción bilingüe y edición académica comparativa, con ~30 GB de huella de memoria.
- Análisis de calidad de traducción automática: el endpoint de perplejidad y las alternativas nativas top-5 permiten detectar traducción literal o "çeviri kokusu" en textos generados o traducidos.
- Auditoría de trabajos de posgrado: el workbench incluye un auditor de cumplimiento para normas YÖK, TDK y APA 7, con lista de comprobación de 20 puntos y glosario bilingüe de 55 términos.
- Procesamiento de audio en turco offline: transcripción con `mlx-whisper` sincronizada bajo bloqueo Metal de un solo vuelo, útil para entrevistas etnográficas o material de campo.
- Digitalización de PDF escaneados: el checkpoint OCR auxiliar permite extraer texto de documentos sin capa de texto, con lectura local y verificación mediante pruebas sin red.
- Experimentación con control de estilo de generación: el steering CAA en la capa 18 permite ajustar el registro (diplomático frente a casual, periodístico frente a literario) sin modificar los pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Huella de memoria aproximada: ~10 GB para `Bilge-9B-base-8bit` y ~30 GB para `Bilge-gemma3-27b-translate-8bit`, ambos en MLX 8-bit.
- Equipos validados: Apple M2 Max con 64 GB (modo Hot-Swap, manteniendo el uso en torno a 30-32 GB) y Apple M5 Max con 128 GB (modo Co-Resident, cargando ambos modelos y `mlx-whisper` simultáneamente).
- No es compatible con GPU NVIDIA ni con CUDA: el runtime está construido sobre MLX y Metal, exclusivo de Apple Silicon.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por la dependencia de MLX; en Mac, el requisito práctico mínimo es un equipo con al menos 32 GB de memoria unificada para el modelo de 9B y 64 GB para el de 27B.
- Opciones de despliegue: `mlx-lm` para inferencia directa en Python, servidor FastAPI propio lanzado con `./start_bilge.sh` en `127.0.0.1:8080`, y `mlx-whisper` para audio.
- Latencia y throughput: no disponibles; la model card solo afirma "alto rendimiento" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LOLO TURKISH LAB (`Bilge-9B-base-8bit`) | ~9B | no disponible | no disponible | MLX 8-bit en Hugging Face |
| `BILGEM-AI/Bilge-9B-base` (upstream) | ~9B | no disponible | no disponible | Pesos originales en Hugging Face |
| `BILGEM-AI/Bilge-gemma3-27b-translate` (upstream) | ~27B | no disponible | no disponible | Pesos originales en Hugging Face |
| Gemma 3 (upstream de Google) | 27B en la variante citada | no disponible en esta ficha | no disponible en esta ficha | Disponible en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada (la sección de licencia de la model card aparece truncada), por lo que no puede confirmarse el uso comercial; debe consultarse el repositorio upstream de TÜBİTAK BİLGEM antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado con un minuto de diferencia; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos no están incluidos y deben descargarse por separado; el script de arranque puede requerir conexión inicial para cachear artefactos.
- Dependencia exclusiva de Apple Silicon y Metal: no hay soporte para CUDA, ROCm ni CPU convencional.
- El modelo de 27B requiere al menos 64 GB de memoria unificada para operar con holgura; en equipos de 64 GB el modo Hot-Swap descarga y recarga checkpoints, lo que introduce latencia entre peticiones.
- La model card no documenta sesgos, tasas de alucinación, límites de contexto ni comportamiento fuera del turco, el inglés y el árabe.
- El steering de activaciones y los procesadores de logits son mecanismos heurísticos del runtime; su efecto sobre la fidelidad factual no está cuantificado.
- El pipeline de OCR depende de un checkpoint externo (`mlx-community/Unlimited-OCR-2-8bit`) cuya licencia y precisión no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qalduaij/lolo-turkish-lab
- Perfil del autor: https://huggingface.co/qalduaij
- Organización upstream TÜBİTAK BİLGEM: https://huggingface.co/BILGEM-AI
- Modelo upstream `Bilge-9B-base`: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo upstream `Bilge-gemma3-27b-translate`: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Checkpoint OCR auxiliar: https://huggingface.co/mlx-community/Unlimited-OCR-2-8bit
