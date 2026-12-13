# subthx/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2.0 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs. Esta versión la publica el usuario subthx para su integración en SubThx, una herramienta de subtitulado. El repositorio incluye dos variantes exportadas en FP16: la versión Nano de 455 millones de parámetros y la versión completa de 2000 millones de parámetros, ambas con soporte de caché KV y atención multi-cabeza fusionada mediante el operador `com.microsoft::MultiHeadAttention`.

El modelo resuelve el problema de la transcripción de audio a texto multilingüe, cubriendo catorce idiomas entre los que se incluyen inglés, japonés, chino, coreano, alemán, español, francés, italiano, portugués, neerlandés, polaco, griego, árabe y vietnamita. Su relevancia radica en que ofrece una alternativa ejecutable mediante ONNX Runtime en CUDA, DirectML y CPU, lo que facilita el despliegue en entornos Windows y en hardware sin aceleradores dedicados, algo poco habitual en modelos ASR de esta cobertura lingüística.

La exportación mantiene la licencia Apache 2.0 del modelo base, lo que permite uso comercial sin restricciones adicionales. El tamaño del repositorio es de 5,2 GB, coherente con las dos variantes en FP16. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; exportación ONNX con atencion multi-cabeza fusionada y cache KV) |
| Parametros totales | 455 M (Nano) y 2 B (version completa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (unico formato exportado en este repositorio) |
| Idiomas soportados | ja, en, zh, ko, de, es, fr, it, pt, nl, pl, el, ar, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0. Lo que sí se documenta es el proceso de exportación: ambos modelos se han convertido a ONNX en precisión FP16 con el operador `com.microsoft::MultiHeadAttention` fusionado y soporte de caché KV, generados mediante el script `tools/export_cohere.py`. Esta configuración está pensada para inferencia eficiente en ONNX Runtime sobre CUDA, DirectML y CPU.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación más allá del soporte de caché KV inherente a la exportación.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en catorce idiomas.
- Soporte multilingüe: japonés, inglés, chino, coreano, alemán, español, francés, italiano, portugués, neerlandés, polaco, griego, árabe y vietnamita.
- Ejecución en ONNX Runtime con aceleración por CUDA, DirectML y CPU.
- Dos tamaños disponibles (455 M y 2 B parámetros) para equilibrar latencia y precisión.
- Integración orientada a la generación de subtítulos mediante la herramienta SubThx.
- Soporte de caché KV para decodificación incremental.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Generación automática de subtítulos para vídeo: el modelo se integra en SubThx para producir archivos de subtítulos a partir de pistas de audio, con la variante Nano para procesamiento rápido en tiempo casi real y la variante de 2 B para máxima precisión.
- Transcripción de reuniones multilingües: al cubrir catorce idiomas, permite transcribir conversaciones con participantes que hablan español, inglés, alemán o japonés sin cambiar de modelo.
- Despliegue en Windows sin GPU dedicada: la exportación a DirectML y CPU permite ejecutar la transcripción en equipos de sobremesa convencionales mediante ONNX Runtime.
- Servicios de subtitulado en lote: la variante de 2 B en FP16 sobre CUDA puede procesar grandes volúmenes de audio en servidores con GPU para plataformas de contenido.
- Accesibilidad en tiempo real: la variante Nano, con 455 M de parámetros, es adecuada para subtitulado en directo con requisitos de latencia ajustados.
- Archivado y búsqueda de contenido audiovisual: la transcripción permite indexar y buscar por texto dentro de bibliotecas de audio y vídeo en varios idiomas.
- Integración en pipelines de edición de vídeo: al ser ONNX, puede incorporarse en herramientas de postproducción que ya utilizan ONNX Runtime para otras tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante Nano (455 M) en FP16 requiere aproximadamente 1 GB de VRAM; la variante de 2 B en FP16, en torno a 4-5 GB, sin contar el consumo del runtime y del procesamiento de audio.
- GPU recomendadas: cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 en adelante) o con DirectML en Windows; para la variante de 2 B se recomienda al menos 6 GB de VRAM.
- Cabe en GPU de consumo: sí, ambas variantes caben en tarjetas de gama media como la RTX 3060 o la RTX 4060; la variante Nano puede ejecutarse incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CUDA, DirectML y CPU), integración en SubThx; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que se trata de un modelo ASR y no de un LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ONNX (este) | 455 M / 2 B | no disponible | 14 | Apache 2.0 | ONNX FP16 |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |
| Whisper small (OpenAI) | 244 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |

La comparación con Whisper se ofrece como referencia de categoría (ASR multilingüe de pesos abiertos); no se dispone de datos de rendimiento que permitan una comparación cuantitativa con Cohere Transcribe 2.0.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación inherente a los modelos ASR: pueden generar texto plausible en segmentos con ruido o silencio.
- La cobertura lingüística se limita a los catorce idiomas listados; otros idiomas no están soportados.
- Solo se ofrece cuantización FP16 en este repositorio; no hay versiones INT8 ni GGUF.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validación comunitaria.
- La exportación la realiza un tercero (subthx) y no Cohere Labs; posibles diferencias de comportamiento respecto al modelo original no están documentadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No se especifican requisitos de longitud de audio ni de segmentación para la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subthx/cohere-transcribe-2.0-onnx
- Modelo base completo: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta SubThx: https://github.com/Kellenok/SubThx
