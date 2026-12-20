# Serkan007/mBERT-onnx

## Resumen

mBERT-onnx es una conversión a formato ONNX de un modelo mBERT (Multilingual BERT), publicada por el usuario Serkan007 en Hugging Face. mBERT es el modelo BERT-base multilingüe original de Google, entrenado con textos de Wikipedia en más de 100 idiomas, y se utiliza habitualmente como encoder para tareas de comprensión del lenguaje natural (clasificación, NER, QA extractiva, similitud semántica) en entornos multilingües.

El repositorio no incluye model card descriptiva (solo la línea de licencia MIT), ni etiquetas de idioma, pipeline o métricas. La relevancia de esta publicación es operativa: ofrece los pesos en formato ONNX, lo que facilita la inferencia en producción con ONNX Runtime, incluido despliegue en CPU y en entornos con requisitos de latencia estrictos, sin depender de PyTorch.

Al tratarse de una conversión de un modelo conocido, las características técnicas de mBERT (arquitectura, tamaño y contexto) son las del modelo original; no obstante, los detalles específicos de esta conversión (versión exacta de mBERT, opset de ONNX, precisión de los pesos, existencia de cuantización) no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base multilingüe, según el modelo original mBERT) |
| Parametros totales | Aproximadamente 178 millones (modelo original mBERT-base; no confirmado en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de mBERT; no confirmado en el repositorio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en el repositorio (mBERT original: más de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento. Por el nombre del modelo, se trata de una exportación a ONNX de mBERT, un transformer encoder de tipo BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) preentrenado con objetivos de masked language modeling y next sentence prediction sobre Wikipedia multilingüe. No hay información sobre el dataset exacto, el número de tokens de entrenamiento, ni si se aplicó algún ajuste fino posterior a la conversión.

Tampoco se especifican detalles de la conversión a ONNX: versión de opset, si se exportó con optimizaciones (por ejemplo, fusión de operadores o dynamic axes), ni si los pesos están en FP32, FP16 o cuantizados. Esta ausencia de documentación impide verificar la fidelidad numérica de la conversión respecto al modelo original.

## Capacidades

- Codificación de texto multilingüe para tareas de comprensión: clasificación de secuencias, etiquetado de tokens (NER, POS), pregunta-respuesta extractiva y similitud semántica.
- Generación de representaciones (embeddings) de frases y documentos para búsqueda semántica y clustering.
- Inferencia acelerada mediante ONNX Runtime, con soporte potencial en CPU, GPU y otros proveedores de ejecución compatibles con ONNX.
- Capacidades multilingües heredadas de mBERT (más de 100 idiomas según el modelo original), aunque no confirmadas en este repositorio.
- No dispone de generación de texto autoregresiva, tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Clasificación de texto multilingüe en producción: el modelo puede ajustarse (fine-tuning) para moderación de contenido, detección de spam o categorización de tickets en varios idiomas, y exportarse de nuevo a ONNX para servir con ONNX Runtime en CPU.
- Extracción de entidades nombradas (NER): uso como encoder base para etiquetado de tokens en documentos multilingües, con despliegue ligero en servicios backend sin GPU.
- Búsqueda semántica y recuperación de información: generación de embeddings para indexar y recuperar documentos por similitud coseno en pipelines RAG o motores de búsqueda interna.
- Pregunta-respuesta extractiva sobre documentos: ajuste fino sobre datasets tipo SQuAD multilingüe para localizar respuestas en pasajes de hasta 512 tokens.
- Análisis de sentimiento y opiniones: clasificación de reseñas o comentarios en múltiples idiomas con un único modelo compartido, reduciendo el número de modelos a mantener.
- Despliegue en entornos con recursos limitados: al estar en formato ONNX, puede ejecutarse en dispositivos edge o servidores sin GPU, con latencias predecibles y sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP32 para los pesos del modelo original (178 millones de parámetros); en FP16, alrededor de 0,35 GB. No confirmado para esta conversión concreta.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3060, T4). En GPU de datacenter (A100, H100) el modelo queda sobredimensionado para su tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), con posibles integraciones en servidores de inferencia compatibles con ONNX; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mBERT-onnx (este) | ~178 M (original) | 512 (original) | ONNX | MIT | Conversión sin documentación técnica |
| bert-base-multilingual-cased | ~178 M | 512 | PyTorch/safetensors | Apache 2.0 | Modelo original de Google, ampliamente validado |
| XLM-RoBERTa base | ~278 M | 512 | PyTorch/safetensors | MIT | Mejor rendimiento multilingüe en muchos benchmarks, mayor tamaño |
| DistilmBERT | ~135 M | 512 | PyTorch/safetensors | Apache 2.0 | Versión destilada, más rápida y ligera |

## Limitaciones y advertencias

- El repositorio carece de model card técnica: no se documentan la versión exacta del modelo base, el opset de ONNX, la precisión de los pesos ni el proceso de conversión, lo que dificulta la reproducibilidad.
- No hay métricas ni benchmarks que permitan verificar la fidelidad de la conversión a ONNX respecto al modelo original.
- Riesgo de alucinación no aplica directamente (es un encoder, no un modelo generativo), pero sí existe riesgo de predicciones erróneas en tareas downstream sin ajuste fino adecuado.
- La longitud de contexto está limitada a 512 tokens en el modelo original, lo que restringe el procesamiento de documentos largos.
- Sesgos conocidos de mBERT: sesgos de género, culturales y lingüísticos derivados de los datos de Wikipedia, con rendimiento desigual entre idiomas de bajos recursos.
- La licencia MIT declarada en el repositorio debe contrastarse con la licencia del modelo original de Google (Apache 2.0) antes de su uso comercial en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/mBERT-onnx
- Modelo original mBERT (referencia): https://huggingface.co/bert-base-multilingual-cased
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
