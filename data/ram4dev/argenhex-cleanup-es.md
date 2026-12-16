# ram4dev/argenhex-cleanup-es

## Resumen

ArgenHex Cleanup ES es un modelo de etiquetado de tokens (token classification) desarrollado por ram4dev para limpiar transcripciones de dictado en español rioplatense. Se trata de un fine-tuning de `jhu-clsp/mmBERT-small` (arquitectura ModernBERT, licencia MIT) con 140.643.076 parámetros, entrenado para clasificar cada token en cuatro categorías: `KEEP`, `FILLER`, `RESTART` y `CUE`. El postproceso en Rust del proyecto ArgenHex traduce esas etiquetas en texto limpio, eliminando muletillas, repeticiones y autocorrecciones.

El modelo resuelve un problema concreto de los pipelines de dictado por voz: el habla espontánea contiene disfluencias que degradan la calidad del texto transcrito. En lugar de aplicar reglas heurísticas frágiles, ArgenHex Cleanup ES aprende a distinguir qué tokens deben conservarse y cuáles eliminarse o marcarse como reinicio o señal. Su relevancia práctica radica en que se distribuye también como bundle Core ML para macOS, lo que permite ejecución local en Apple Silicon con una latencia mediana de unos 20 ms por caso.

Con un contexto máximo de 512 tokens, un tokenizer BPE de 256k tokens y un enfoque específico en habla técnica con spanglish, el modelo está orientado a aplicaciones de dictado en tiempo real más que a tareas generales de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (ModernBERT) |
| Parametros totales | 140.643.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana deslizante efectiva de 64 tokens en la exportación Core ML) |
| Tipos de cuantizacion | float32 (Core ML); float16 descartado por diferencias de etiquetas |
| Idiomas soportados | español (orientado a rioplatense y habla técnica con spanglish) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), bundle Core ML (.mlpackage en zip) |

## Arquitectura y entrenamiento

El modelo se basa en `jhu-clsp/mmBERT-small`, un transformer de la familia ModernBERT adaptado a clasificación de tokens con cuatro clases (`KEEP`, `FILLER`, `RESTART`, `CUE`). El tokenizer es un BPE de 256k tokens. La cabeza de clasificación produce una etiqueta por token y el texto final se obtiene aplicando `tokutil.py` o el port en Rust de ArgenHex, que además aplica reglas de seguridad para no eliminar contenido indebidamente.

El entrenamiento se realizó sobre el dataset `ram4dev/argenhex-cleanup-es-dataset`. La versión `model_tagger_v4` se entrenó 1 epoch desde `model_tagger_v3`, con batch 24, `max_len=160`, learning rate 1.2e-5 y pesos de clase 1, 4, 4, 4, en Apple MPS. La mezcla v4 contiene 49.740 filas de train y 6.250 de validación, con un F1 de validación para `DELETE_BINARY` de 0.9856. La exportación a Core ML se hizo en float32 con paridad numérica contra PyTorch; float16 se descartó porque producía diferencias de etiquetas y texto en los casos de control.

## Capacidades

- Clasificación de tokens en cuatro etiquetas: `KEEP`, `FILLER`, `RESTART` y `CUE`.
- Limpieza de dictado: eliminación de muletillas, repeticiones y autocorrecciones mediante postproceso.
- Detección de reinicios de frase (`RESTART`) y señales (`CUE`) para segmentar el habla.
- Soporte de español rioplatense y habla técnica con spanglish.
- Ejecución local en macOS vía Core ML (bundle schema 4, `CleanupTaggerES.mlpackage`).
- Inferencia en PyTorch mediante `AutoModelForTokenClassification`.
- No es un modelo generativo: no produce texto libre, solo etiquetas por token.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Dictado por voz en macOS: ArgenHex descarga e instala el bundle Core ML automáticamente en `~/Library/Application Support/hex/models/cleanup-es/` y lo usa para limpiar la transcripción en tiempo real con ~20 ms de mediana por caso en Apple Silicon.
- Limpieza de transcripciones de reuniones técnicas: el modelo etiqueta muletillas y repeticiones en habla con spanglish, y el postproceso en Rust genera actas más legibles sin perder contenido técnico.
- Preprocesado de corpus de habla espontánea: para proyectos de investigación que necesitan normalizar transcripciones antes de análisis lingüístico o entrenamiento de otros modelos.
- Integración en pipelines de subtitulado: las etiquetas `RESTART` y `CUE` permiten segmentar y depurar subtítulos generados automáticamente a partir de audio.
- Evaluación y benchmarking de pipelines de limpieza: el repositorio incluye `hex dev cleanup-eval` para medir el pipeline nativo contra casos de referencia en NDJSON.
- Desarrollo de asistentes de voz locales: al ejecutarse en Core ML sin depender de la nube, encaja en aplicaciones de privacidad estricta donde el audio y el texto no deben salir del dispositivo.
- Investigación sobre disfluencias en español: el dataset y el modelo sirven como base para estudiar patrones de muletillas y autocorrecciones en rioplatense.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 `DELETE_BINARY` (validación, mezcla v4) | 0.9856 |
| Test fresco de 90 casos: texto exacto | 65/90 |
| Test fresco de 90 casos: palabras exactas | 87/90 |
| Test fresco de 90 casos: F1 de borrado (modelo + reglas finales) | 0.9924 |
| Paridad en ArgenHex (90 casos) | 90/90 salidas exactas contra referencia Python |
| Latencia mediana en Mac Apple Silicon | ~20 ms por caso |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: el modelo tiene 140,6 M de parámetros; en float32 ocupa aproximadamente 560 MB de pesos, más overhead de activaciones para secuencias de hasta 512 tokens.
- Bundle Core ML: zip de ~502 MB y paquete descomprimido de ~537 MB en float32.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se hizo en Apple MPS. Para inferencia en PyTorch es viable en CPU o en cualquier GPU consumer con suficiente memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1-2 GB de VRAM libre en float32.
- Opciones de despliegue: Core ML en macOS (bundle oficial), PyTorch vía `transformers` en cualquier plataforma. No hay bundle ONNX para Windows/Linux en esta versión.
- Latencia y throughput: ~20 ms de mediana por caso en Mac Apple Silicon con el bundle Core ML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArgenHex Cleanup ES | 140,6 M | 512 | Token classification (limpieza de dictado) | MIT | Hugging Face + Core ML |
| jhu-clsp/mmBERT-small (base) | ~140 M | 8192 (ModernBERT) | Modelo base de lenguaje | MIT | Hugging Face |
| Modelos NER en español (p. ej. fine-tunes de BERT-base) | ~110 M | 512 | Token classification genérica | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas específicas de limpieza de dictado en español rioplatense en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para español rioplatense y habla técnica; puede fallar con otros dialectos o dominios alejados del dataset.
- Solo se publica el bundle Core ML para macOS; no hay ONNX para Windows/Linux en esta versión, y ArgenHex deja el dictado sin limpiar en esas plataformas.
- El modelo solo produce etiquetas por token; requiere el postproceso de `tokutil.py` o el port Rust para obtener texto limpio.
- El zip Core ML pesa ~502 MB y el paquete descomprimido ~537 MB, lo que puede ser pesado para distribución.
- float16 se descartó en la exportación Core ML por diferencias de etiquetas y texto en casos de control; solo se ofrece float32.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de borrado incorrecto de contenido si el modelo etiqueta como `FILLER` un token relevante; las reglas de seguridad del postproceso mitigan este riesgo.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- No incluye datos personales de dictado según la model card; consultar el dataset card para más detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ram4dev/argenhex-cleanup-es
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset: https://huggingface.co/datasets/ram4dev/argenhex-cleanup-es-dataset
- Repositorio ArgenHex: https://github.com/ram4-dev/ArgenHex
