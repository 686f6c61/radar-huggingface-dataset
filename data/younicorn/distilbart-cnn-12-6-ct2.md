# Younicorn/distilbart-cnn-12-6-CT2

## Resumen

DistilBART CNN 12-6 CT2 es una conversión a CTranslate2 del modelo de resumen `sshleifer/distilbart-cnn-12-6`, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el mismo modelo destilado de BART, empaquetado en el formato binario de CTranslate2 para reducir el coste de inferencia en CPU y GPU. El repositorio incluye dos variantes almacenadas (float16 e int8_float16) que permiten elegir el tipo de cómputo en tiempo de carga.

El modelo base es un transformer encoder-decoder de tipo BART destilado (12 capas en encoder y 6 en decoder, de ahí el sufijo 12-6), afinado para resumen abstractivo de documentos en inglés, principalmente artículos de noticias del corpus CNN/DailyMail. Su relevancia práctica está en que ofrece resumen de calidad razonable con un coste computacional muy bajo, adecuado para despliegues en producción con recursos limitados.

La conversión a CTranslate2 es el valor diferencial de esta ficha: el repositorio ocupa 0,9 GB en total y permite ejecutar el modelo con CTranslate2 en CPU o CUDA sin necesidad de PyTorch en el servidor de inferencia. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART destilado, 12 capas encoder / 6 capas decoder) |
| Parametros totales | no disponible (modelo base destilado de BART-large; el repo pesa 0,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BART soporta tipicamente 1024 tokens) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 solo en CPUs Intel) |
| Idiomas soportados | no disponible (el modelo base esta entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` de 613 MB e `int8_float16/` de 311 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es `sshleifer/distilbart-cnn-12-6`, una destilación de BART-large afinada para resumen. BART es un transformer encoder-decoder con atención completa bidireccional en el encoder y causal en el decoder; la variante 12-6 reduce el número de capas del encoder a 12 y del decoder a 6 respecto al BART-large original. El afinamiento para resumen se realizó sobre el corpus CNN/DailyMail, que contiene pares de noticias y resúmenes de referencia en inglés.

Esta publicación concreta no aporta entrenamiento nuevo: es una conversión de pesos a CTranslate2. La model card indica que se almacenan dos modelos (float16 e int8_float16) y que el tipo de cómputo se elige al cargar. La carpeta `float16/` puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último en CPUs Intel); la carpeta `int8_float16/` ocupa la mitad y carga únicamente los tipos int8. No se detallan en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni técnicas de RLHF o DPO.

## Capacidades

- Generación de resumen abstractivo de textos, especialmente documentos tipo noticia en inglés.
- Generación de texto condicionada (seq2seq), con control de longitud de salida mediante parámetros de decodificación.
- Inferencia optimizada en CPU y GPU mediante CTranslate2, con soporte de cuantización int8 y float16.
- Selección del tipo de cómputo en tiempo de carga (hasta ocho variantes desde la carpeta float16).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No dispone de visión ni audio.
- Capacidades multilingües: no disponibles; el modelo base está orientado al inglés.

## Casos de uso

- Resumen automático de noticias en un CMS: el modelo recibe el cuerpo de un artículo y devuelve un resumen de una o dos frases; su bajo coste permite procesar lotes grandes en CPU sin GPU dedicada.
- Generación de sumarios en boletines internos: a partir de correos o informes en inglés, producir un extracto breve para la cabecera del boletín, usando la variante int8_float16 para reducir el consumo de memoria.
- Preprocesado en pipelines de búsqueda y RAG: condensar documentos largos antes de indexarlos, de modo que los embeddings posteriores se calculen sobre texto reducido y se ahorre almacenamiento.
- Moderación y triaje de contenido: resumir hilos o tickets largos para que un revisor humano decida rápidamente, desplegando el modelo con CTranslate2 en el mismo servidor que el resto del servicio.
- Servicio de resumen en una API interna: cargar la carpeta float16 como int8_float16 en CPU para servir peticiones concurrentes con baja latencia sin depender de PyTorch.
- Etiquetado y curación de datasets: generar resúmenes de referencia para corpus en inglés antes de una revisión manual, aprovechando el throughput de la variante cuantizada.
- Evaluación comparativa de pipelines de inferencia: usar este artefacto como referencia para medir latencia y calidad entre CTranslate2 y otras runtimes (ONNX Runtime, PyTorch) con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tamaños de las carpetas (613 MB para float16, 311 MB para int8_float16) y los tipos de cómputo admitidos; no incluye métricas ROUGE ni comparativas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la carpeta int8_float16 ocupa 311 MB en disco y la float16 613 MB, por lo que la memoria necesaria en GPU es del orden de esos tamaños más el espacio de activaciones.
- GPU recomendadas: cualquier GPU CUDA con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Una GTX 1650, RTX 3050 o superior es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con soporte CUDA, y en CPU sin GPU.
- Opciones de despliegue: CTranslate2 (runtime nativo, objeto `ctranslate2.Translator`), con posibles integraciones a través de servidores compatibles con CTranslate2. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, del tipo de cómputo elegido y de la longitud de entrada. La variante int8_float16 reduce a la mitad el peso en disco respecto a float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/distilbart-cnn-12-6-CT2 | no disponible (destilado de BART-large) | no disponible | Resumen abstractivo | Apache 2.0 | CTranslate2 |
| sshleifer/distilbart-cnn-12-6 (modelo base) | no disponible (destilado de BART-large) | no disponible | Resumen abstractivo | Apache 2.0 | PyTorch safetensors |
| facebook/bart-large-cnn | ~400 M | 1024 tokens | Resumen abstractivo | Apache 2.0 (con restricciones de uso del modelo base) | PyTorch safetensors |
| google/pegasus-cnn_dailymail | ~568 M | 1024 tokens | Resumen abstractivo | Apache 2.0 | PyTorch safetensors |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todas las limitaciones del modelo base `sshleifer/distilbart-cnn-12-6`.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre noticias en inglés, puede reproducir sesgos de ese corpus.
- Riesgo de alucinación: presente en la generación abstractiva; los resúmenes pueden introducir información no contenida en el texto original.
- Limitaciones de idioma: el modelo base está orientado al inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original y del corpus de entrenamiento.
- El repositorio no documenta métricas de calidad ni instrucciones de uso más allá de la carga con CTranslate2; no hay garantía de mantenimiento.
- El campo `pipeline` no está definido y el número de descargas es cero, lo que indica un artefacto de baja difusión; validar su comportamiento antes de usarlo en producción.
- La fecha de creación indicada (2026-12-12) es futura respecto a la fecha habitual de consulta; verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/distilbart-cnn-12-6-CT2
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- Repositorio de CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentación de CTranslate2: https://opennmt.net/CTranslate2/
- Paper de BART: https://arxiv.org/abs/1910.13461
- Paper de DistilBART (Shleifer et al.): https://arxiv.org/abs/2005.11401
