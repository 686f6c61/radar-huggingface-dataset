# Sai923/Chirayan-Omni-2.4B

## Resumen

Chirayan-Omni-2.4B es un modelo multimodal publicado por el usuario Sai923 en Hugging Face, con acceso restringido (gated). Se presenta como un modelo de 2.400 millones de parametros (segun el nombre) orientado a comprension de vision, audio, video y documentos, construido mediante ajuste fino con QLoRA y destilacion de conocimiento sobre el modelo base XHToken/Spark-X2.6-1.7B. El repositorio ocupa 5,0 GB y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo resulta relevante porque propone una arquitectura omni-modal compacta (vision, audio, video y documentos en un unico checkpoint de ~2,4B), un rango de tamano que permite despliegue en GPU de consumo. No obstante, la informacion publica disponible es muy limitada: no hay model card detallada, pipeline declarado, idiomas especificados ni resultados de benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

Advertencia importante: la fecha de creacion del repositorio (19 de diciembre de 2026) es posterior a la fecha actual, lo que sugiere un artefacto con metadatos anomalos o un modelo experimental sin validacion publica. Cualquier evaluacion en produccion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (multimodal; probablemente transformer con encoders de vision y audio, no confirmado) |
| Parametros totales | 2,4B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,0 GB |
| Modelo base | XHToken/Spark-X2.6-1.7B (fine-tune); tambien referencia a XHToken/Spark-X2.6-4B y google/embeddinggemma-2 |
| Metodo de ajuste | QLoRA + destilacion de conocimiento |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. Los tags indican que es un modelo multimodal con soporte de vision, audio, video y comprension de documentos, y que se ha obtenido mediante QLoRA (ajuste fino con cuantizacion de bajo rango) y destilacion de conocimiento. El modelo base declarado es XHToken/Spark-X2.6-1.7B, aunque tambien aparece referenciado XHToken/Spark-X2.6-4B y google/embeddinggemma-2, lo que sugiere que el autor pudo combinar componentes o encoders de distintos modelos.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La denominacion "Omni" y el tamano de 2,4B apuntan a un modelo unificado que integra modalidades en un unico checkpoint, pero se trata de una inferencia a partir de los tags, no de informacion confirmada.

## Capacidades

- Comprension de imagenes (vision) segun los tags del repositorio.
- Comprension de audio segun los tags del repositorio.
- Comprension de video segun los tags del repositorio.
- Comprension de documentos (document-understanding).
- Generacion de texto: no confirmado explicitamente, pero esperable en un modelo de este tipo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Analisis de documentos escaneados: el modelo podria extraer informacion estructurada de facturas, contratos o formularios en imagen, aprovechando su tag de document-understanding, aunque no hay datos de precision publicados.
- Transcripcion y analisis de audio: con soporte de audio, podria emplearse para resumir reuniones o clasificar llamadas, siempre que se valide su calidad en castellano, idioma no confirmado.
- Comprension de video para indexacion: permitiria generar descripciones o etiquetas de clips de video para sistemas de busqueda interna, sujeto a validacion de contexto y latencia.
- Asistente multimodal en aplicaciones de escritorio: su tamano de ~2,4B facilitaria despliegue local en GPU de consumo para consultas sobre imagenes y documentos.
- Prototipado de pipelines RAG multimodales: combinado con google/embeddinggemma-2 (referenciado como base), podria usarse para recuperacion sobre documentos e imagenes en un pipeline experimental.
- Investigacion academica en destilacion multimodal: el modelo sirve como caso de estudio de QLoRA y destilacion sobre modelos Spark, aunque su falta de benchmarks limita la comparacion rigurosa.
- Clasificacion de contenido multimedia en moderacion: potencial uso para etiquetar imagenes o audio, pero requiere evaluacion previa de sesgos y alucinaciones, no documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~2,4B en FP16 requiere aproximadamente 5-6 GB de VRAM solo para pesos, mas el overhead de los encoders multimodales (vision/audio), que no se detalla.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo con 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090) si se confirma la cifra de parametros y se usa cuantizacion, pero no hay datos oficiales.
- Cabe en consumer GPU: probablemente si, segun el tamano del nombre, pero sin confirmacion.
- Opciones de despliegue: no se listan; el repo solo contiene safetensors. No hay GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chirayan-Omni-2.4B | ~2,4B (no confirmado) | no disponible | vision, audio, video, documentos (segun tags) | Apache 2.0 | Gated en Hugging Face |
| XHToken/Spark-X2.6-1.7B | ~1,7B | no disponible | no disponible | no disponible | Modelo base referenciado |
| XHToken/Spark-X2.6-4B | ~4B | no disponible | no disponible | no disponible | Modelo base referenciado |
| google/embeddinggemma-2 | no disponible | no disponible | no disponible (modelo de embeddings) | no disponible | Referenciado como base |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber model card detallada, no se puede evaluar sesgo de genero, etnia, idioma o dominio.
- Riesgo de alucinacion: no evaluado; modelos multimodales de este tamano suelen alucinar en tareas de OCR y descripcion de video, pero no hay evidencia publicada para este checkpoint.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede anadir requisitos adicionales.
- Metadatos anomalos: la fecha de creacion (diciembre de 2026) es posterior a la actual, lo que sugiere un artefacto experimental o con metadatos incorrectos.
- Sin validacion publica: 0 descargas y 0 likes; no hay evidencia de que el modelo haya sido probado por terceros.
- Dependencia de modelos base: el rendimiento depende de XHToken/Spark-X2.6-1.7B y de los componentes referenciados, cuya documentacion no se ha verificado.
- Uso en produccion: no recomendado sin una evaluacion propia de calidad, latencia y seguridad, dada la ausencia de benchmarks y de model card.

## Enlaces

- Hugging Face: https://huggingface.co/Sai923/Chirayan-Omni-2.4B
- Modelo base referenciado: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Modelo base referenciado: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base referenciado: https://huggingface.co/google/embeddinggemma-2
