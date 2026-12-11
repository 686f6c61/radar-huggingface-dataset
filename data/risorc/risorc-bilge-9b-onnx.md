# risorc/risorc-Bilge-9B-ONNX

## Resumen

risorc-Bilge-9B-ONNX es una conversión no oficial al formato ONNX del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). El modelo original es un transformer decoder-only de aproximadamente 9.000 millones de parámetros, entrenado principalmente en turco e inglés, y liberado como modelo base (no instruido, sin plantilla de chat). Esta versión concreta la publica el usuario independiente risorc y no está avalada ni soportada por TÜBİTAK.

La aportación de este repositorio es puramente de formato y cuantización: no se ha reentrenado ni ajustado nada, solo se han convertido los pesos a ONNX y se han cuantizado a INT4 para ejecución en CPU mediante ONNX Runtime GenAI. El resultado es un paquete de 7,67 GB que requiere entre 9 y 10 GB de RAM y que rinde a unas 25 tokens por segundo en un EPYC 9474F de 48 núcleos.

Es relevante para quienes necesiten desplegar un modelo turco-inglés de tamano medio en entornos sin GPU, con la advertencia de que se trata de un modelo base: no mantiene conversaciones, solo continúa texto, y requiere ejemplos few-shot para tareas de pregunta-respuesta. La licencia Bilge Community 1.0 (Apache-2.0 con términos adicionales) impone condiciones de uso aceptable que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, sin plantilla de chat) |
| Parametros totales | ~9.000 millones (derivado de Bilge-9B-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (variante cpu-int4, execution provider CPU) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con terminos adicionales de uso aceptable) |
| Formato de pesos | ONNX (onnxruntime-genai); repo de 7,7 GB, variante cpu-int4 de 7,67 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Bilge-9B-base de TÜBİTAK BİLGEM, un transformer decoder-only de unos 9.000 millones de parámetros orientado a turco e inglés. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo original, que no se ha incluido aquí.

Esta versión ONNX no introduce ninguna innovación de arquitectura ni de entrenamiento: es una conversión de formato más cuantización INT4 realizada con `onnxruntime_genai.models.builder` (parámetros `-p int4 -e cpu`). Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1). Al ser un modelo base, no incluye plantilla de chat ni etiquetas think.

## Capacidades

- Generación y continuación de texto en turco e inglés.
- Razonamiento aritmético básico (el autor reporta resultados en GSM8K-TR).
- Aprendizaje en contexto mediante ejemplos few-shot en el prompt (necesario para tareas de pregunta-respuesta).
- Ejecución en CPU sin GPU mediante ONNX Runtime GenAI.
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruido).
- No soporta agentes ni razonamiento multi-paso estructurado.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas a turco e inglés.

## Casos de uso

- Continuación de texto en turco: el modelo recibe un fragmento y lo continúa de forma coherente; adecuado para generación de borradores, resúmenes o paráfrasis con ejemplos few-shot en el prompt.
- Despliegue en servidores sin GPU: al ejecutarse con ONNX Runtime GenAI en CPU y requerir 9-10 GB de RAM, encaja en máquinas virtuales estándar o portátiles de gama alta sin acelerador.
- Procesamiento por lotes de documentos turcos: tareas de extracción, normalización o reescritura de texto que no requieren interactividad, aprovechando el throughput de ~25 tokens/s en CPU.
- Evaluación y benchmarking de cuantizaciones: útil como referencia para comparar la pérdida de calidad INT4 frente a BF16 (el autor reporta 57,54 en BF16 frente a 72,22 en el subconjunto de 100 problemas, con la advertencia de que no es una comparación precisa).
- Prototipado de aplicaciones de PLN en turco: permite validar pipelines con ONNX Runtime antes de invertir en infraestructura GPU.
- Educación e investigación: al ser un modelo base abierto con licencia permisiva con condiciones, sirve para estudiar el comportamiento de modelos turcos de tamano medio y para experimentos de prompting few-shot.

## Benchmarks y rendimiento

| Variante | Tamano (GB) | Tokens/s generación (EPYC 9474F, 48 núcleos) | GSM8K-TR (primeros 100 problemas) |
|---|---:|---:|---:|
| ONNX-int4-cpu | 7,67 | 25,18 | 72,22 (n=18) |

El modelo BF16 sobre el conjunto completo de 1.319 problemas obtiene 57,54. El autor advierte que el subconjunto de 100 problemas es una prueba de humo y no una comparación precisa. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM estimada: 9-10 GB para la variante cpu-int4.
- GPU: no requerida; la variante publicada usa el execution provider de CPU. No se proporcionan variantes GPU en este repositorio.
- Cabe en cualquier equipo con al menos 10 GB de RAM; no se especifican GPUs de consumo compatibles porque no hay build para ellas.
- Despliegue: ONNX Runtime GenAI (`onnxruntime_genai`), con descarga selectiva mediante `snapshot_download` y el patrón `cpu-int4/*`.
- Latencia y throughput: 25,18 tokens/s en un EPYC 9474F de 48 núcleos; el rendimiento en CPUs de menos núcleos será previsiblemente inferior, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| risorc-Bilge-9B-ONNX | ~9B | no disponible | tr, en | bilge-community-1.0 | ONNX INT4 |
| BILGEM-AI/Bilge-9B-base (original) | ~9B | no disponible | tr, en | bilge-community-1.0 | safetensors (BF16) |
| Otras cuantizaciones de risorc Bilge-9B | ~9B | no disponible | tr, en | bilge-community-1.0 | no disponible en esta ficha |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni responde a instrucciones sin ejemplos few-shot; no hay plantilla de chat.
- La cuantización es no oficial y no está probada, avalada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Con `repetition_penalty=1.1` el rendimiento en GSM8K-TR cae de 57,5 a menos de 1 según el autor; para números, código y formatos few-shot debe usarse sin penalización de repetición.
- Riesgo de alucinación inherente a un modelo base de 9B; no se han publicado evaluaciones de sesgo en la información disponible.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La licencia bilge-community-1.0 incluye términos de uso aceptable adicionales a Apache-2.0 que deben revisarse antes de uso comercial; "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-ONNX
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset de benchmarks y scripts: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
