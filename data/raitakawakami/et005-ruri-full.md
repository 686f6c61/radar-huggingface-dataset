# raitakawakami/et005-ruri-full

## Resumen

et005-ruri-full es un modelo de embeddings de texto en japones derivado de cl-nagoya/ruri-v3-310m, ajustado mediante LoRA y fusionado con los pesos originales. Lo desarrolla el usuario raitakawakami como trabajo final del curso "LLM講座2 2026" y su proposito es servir como codificador de recuperacion en sistemas RAG en japones, capaz de manejar consultas de un solo paso y de multiples pasos (multi-hop) para localizar los documentos relevantes.

Tecnicamente es un modelo ModernBERT de 314.611.968 parametros (unos 310M), especializado en feature-extraction y pensado para generar representaciones vectoriales de preguntas y documentos. Su innovacion practica no esta en la arquitectura, que hereda intacta del modelo base, sino en el ajuste supervisado sobre pares pregunta-documento en japones, incluyendo casos de razonamiento multi-hop en los que la respuesta requiere encadenar evidencias de varios pasajes.

Es relevante ahora porque los embeddings japoneses de calidad para RAG seguian concentrados en unos pocos modelos generalistas, y este ajuste anade entrenamiento especifico sobre conjuntos de QA japoneses (JaQuAD, TyDi QA, NIILC QA, JEMHopQA) con licencia Apache-2.0, lo que facilita su integracion en pipelines de recuperacion sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional) |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base ruri-v3-310m; la model card no la declara) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Modelo base | cl-nagoya/ruri-v3-310m (revision 18b60fb8c2b9df296fb4212bb7d23ef94e579cd3) |
| Tamano del repositorio | 1.3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT puro orientado a extraccion de caracteristicas: recibe texto y devuelve un embedding denso, sin cabeza generativa. Sobre el checkpoint ruri-v3-310m se aplico un ajuste supervisado con LoRA, y posteriormente el delta de los adaptadores se fusiono en los pesos base, de modo que el artefacto publicado es un unico modelo denso sin adaptadores separados. No se documenta el rango de LoRA, la tasa de aprendizaje ni el numero de pasos.

El entrenamiento usa pares pregunta-documento construidos a partir de cinco fuentes: JaQuAD (CC BY-SA 3.0), TyDi QA japones (Apache-2.0), NIILC QA (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0) y los chunks distribuidos en el curso, derivados de Wikipedia japonesa (CC BY-SA 4.0). Para los casos multi-hop se extraen evidencias por etapas, de modo que el encoder aprenda a recuperar pasajes intermedios. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de hard negative mining mas alla de la generacion de pares positivos y negativos mencionada.

## Capacidades

- Generacion de embeddings de texto en japones para recuperacion densa (dense retrieval).
- Codificacion conjunta de consultas y documentos con prefijos dedicados: `検索クエリ: ` para la pregunta y `検索文書: ` para el documento.
- Recuperacion para preguntas de un solo paso (single-hop).
- Recuperacion para preguntas de multiples pasos (multi-hop), entrenada sobre JEMHopQA.
- Indexacion de documentos compuestos por nombre de articulo y cuerpo concatenados por salto de linea.
- Uso simetrico: el mismo modelo se emplea tanto para indexar como para consultar.
- Compatible con Text Embeddings Inference (tag text-embeddings-inference) y con endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un encoder de representaciones.

## Casos de uso

- RAG sobre Wikipedia japonesa: indexar los chunks de articulos con el prefijo de documento y recuperar pasajes relevantes para preguntas de usuario, aprovechando el ajuste sobre los chunks del curso.
- Busqueda semantica en bases documentales internas en japones: sustituir la busqueda por palabras clave por recuperacion densa, con el prefijo de consulta aplicado a cada pregunta del empleado.
- Atencion al cliente automatizada en japones: recuperar los articulos de ayuda pertinentes antes de que un LLM generativo redacte la respuesta, reduciendo alucinaciones al anclar la generacion en pasajes reales.
- Preguntas multi-hop sobre corpus corporativos: cuando la respuesta exige combinar dos o mas documentos (por ejemplo, una politica y su procedimiento), el ajuste sobre JEMHopQA mejora la recuperacion de los pasajes intermedios.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: usar el modelo como primer eslabon de un pipeline retrieve-then-read con un LLM japones.
- Deduplicacion y clustering de documentos japoneses: calcular similitud coseno entre embeddings para agrupar articulos o detectar duplicados.
- Evaluacion de calidad de recuperacion: emplearlo como baseline en experimentos de RAG japones comparando con ruri-v3-310m sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,3 GB en fp32 para los 314M de parametros; aproximadamente 0,6-0,7 GB en fp16/bf16 y menos de 0,5 GB en cuantizacion de 8 bits, sin contar el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; para alto throughput, A100, H100 o L40S permiten procesar lotes grandes de documentos en paralelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (tag oficial en el repo), endpoints compatibles y servidores de embeddings propios; la model card no documenta exportaciones GGUF ni ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 310M, se espera un coste por documento bajo y apto para indexacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| et005-ruri-full | 314.611.968 | no disponible | ja | Apache-2.0 | Ajuste LoRA fusionado sobre ruri-v3-310m, orientado a RAG multi-hop |
| cl-nagoya/ruri-v3-310m | ~310M | no disponible | ja | Apache-2.0 | Modelo base sin ajuste; referencia directa para comparar la mejora |
| Otros embeddings japoneses de la familia ruri | no disponible | no disponible | ja | no disponible | La informacion proporcionada no incluye datos de otras variantes |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de recuperacion frente a alternativas.

## Limitaciones y advertencias

- Solo soporta japones; su uso con otros idiomas degradara la calidad de los embeddings.
- Es un encoder de recuperacion, no un modelo generativo: no responde preguntas por si mismo, solo devuelve vectores.
- El prefijo `検索クエリ: ` y `検索文書: ` es obligatorio; omitirlo o aplicarlo de forma inconsistente entre indexacion y consulta reduce la calidad de la recuperacion.
- El modelo se entreno sobre datasets con licencias CC BY-SA (JaQuAD, NIILC QA, JEMHopQA y los chunks del curso); aunque los pesos se publican como Apache-2.0, conviene revisar las obligaciones de atribucion y share-alike de esas fuentes si se redistribuye el modelo o sus derivados.
- Riesgo de sesgo heredado del corpus de entrenamiento (Wikipedia japonesa y datasets de QA academicos), con posible infrarrepresentacion de dominios especializados.
- No se documentan evaluaciones de robustez, ni resultados de recuperacion, por lo que no hay evidencia cuantitativa de la mejora frente al modelo base.
- El modelo tiene 8 descargas y 0 likes en el momento de la consulta: es un artefacto de curso con validacion externa limitada, no un modelo de produccion contrastado.
- No se especifica la longitud maxima de contexto, lo que impide planificar el troceado de documentos con precision; se recomienda consultar la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/raitakawakami/et005-ruri-full
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Revision del modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m/tree/18b60fb8c2b9df296fb4212bb7d23ef94e579cd3
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- NIILC QA: https://github.com/mynlp/niilc-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
