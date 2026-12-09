# Windmi1l/geoagenticrag-reranker-v6

## Resumen

geoagenticrag-reranker-v6 es un modelo de reranking (reordenación de candidatos) desarrollado por el usuario Windmi1l, afinado a partir de BAAI/bge-reranker-v2-m3. Su función no es generar respuestas, sino puntuar y ordenar documentos candidatos recuperados por un sistema de recuperación aumentada por generación (RAG) de carácter geoespacial, concretamente dentro del pipeline MapQA de QTroute. Se trata, por tanto, de un componente de infraestructura de recuperación, no de un modelo conversacional autónomo.

El modelo parte de la arquitectura XLM-RoBERTa, con 567.755.777 parámetros totales (aproximadamente 568 millones) y pesos en formato safetensors, lo que lo sitúa en la gama de modelos encoder de tamaño medio, aptos para inferencia en GPU de consumo. Su entrenamiento se realizó con etiquetas débiles generadas por reglas a partir de ramas de recuperación de MapQA ya guardadas, no con anotaciones humanas de referencia, un detalle relevante para interpretar su fiabilidad.

Es relevante ahora porque demuestra un patrón habitual en sistemas RAG de dominio específico: especializar un reranker multilingüe genérico para una tarea vertical (consulta geoespacial sobre mapas) mediante fine-tuning ligero. Su licencia Apache 2.0 y su reducido tamaño lo hacen fácilmente desplegable, aunque su utilidad está acoplada al ecosistema QTroute y su validación pública es todavía muy limitada (32 descargas, 0 likes en el momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base de BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base bge-reranker-v2-m3 es multilingüe, pero el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.2 GB |
| Tarea | Reranking de candidatos (cross-encoder) |
| Dominio | Geoespacial / MapQA (QTroute) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa, heredado directamente de BAAI/bge-reranker-v2-m3. En este tipo de arquitectura, la consulta y el documento candidato se procesan conjuntamente y el modelo produce una puntuación de relevancia, lo que permite un ranking más preciso que la similitud vectorial de un bi-encoder, a costa de mayor coste computacional por par consulta-documento.

El fine-tuning se realizó sobre el pipeline MapQA de QTroute, usando etiquetas débiles generadas por reglas a partir de ramas de recuperación ya guardadas. La model card indica explícitamente que estas etiquetas no son anotaciones de referencia de expertos. No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en un reranker) ni innovaciones técnicas adicionales. El repositorio contiene únicamente los pesos finales y los activos de inferencia; los checkpoints intermedios y los datos de entrenamiento no se incluyen.

## Capacidades

- Puntuación y reordenación de candidatos recuperados en un pipeline RAG geoespacial (MapQA).
- Cross-encoding consulta-documento para mejorar la precisión del ranking frente a la recuperación inicial.
- Integración como componente dentro del backend QTroute, invocado a través de su API de consulta.
- Especialización en consultas de tipo geoespacial ("Find facilities in the selected area") sobre datasets de mapas.
- No genera texto libre ni responde preguntas de forma autónoma: es un componente de ranking.
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica directamente; participa como paso de recuperación en un agente mayor (QTroute).
- Capacidades multilingües: no declaradas por el autor; el modelo base es multilingüe, pero no se confirma su comportamiento tras el fine-tuning.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Búsqueda geoespacial en aplicaciones de mapas: el reranker reordena los candidatos recuperados para una consulta como "Find facilities in the selected area", mejorando la relevancia de los resultados mostrados al usuario final dentro de QTroute.
- Asistentes de consulta sobre datos cartográficos: integrado en el pipeline MapQA, permite que un agente RAG devuelva informes ("mode": "report") con los documentos más relevantes en primer lugar.
- Sistemas de información territorial para administraciones: recuperación precisa de instalaciones, equipamientos o puntos de interés en un área seleccionada, apoyándose en el ranking especializado.
- Pipelines RAG verticales de dominio geoespacial: sirve como ejemplo y componente reutilizable para equipos que construyan recuperación especializada sobre un reranker multilingüe genérico.
- Evaluación y experimentación en recuperación: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado para probar estrategias de reranking en entornos de investigación con recursos limitados.
- Despliegue en infraestructura modesta: sus ~568 millones de parámetros permiten servirlo en una GPU de consumo como parte de un servicio QTroute autoalojado, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (~568 M de parámetros), en FP16 rondaría 1,1-1,2 GB de pesos, y en FP32 unos 2,3 GB, a lo que habría que sumar memoria para activaciones y lote.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo tipo RTX 3060/4060/4090 y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el autor documenta el uso mediante el backend QTroute y la descarga con Hugging Face CLI (`hf download`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoagenticrag-reranker-v6 | 567.755.777 | no disponible | Geoespacial (MapQA) | Apache 2.0 | Hugging Face (32 descargas) |
| BAAI/bge-reranker-v2-m3 (base) | no disponible en la información | no disponible | General multilingüe | no disponible en la información | Hugging Face (ampliamente usado) |
| Otros rerankers de la familia bge-reranker | no disponible | no disponible | General | no disponible | Hugging Face |

La comparación cuantitativa con alternativas no es posible con los datos proporcionados: no se dispone de benchmarks ni de especificaciones detalladas del modelo base en esta información. La diferencia principal frente al base es la especialización en el dominio geoespacial de QTroute mediante fine-tuning con etiquetas débiles.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son débiles (generadas por reglas), no anotaciones de expertos; esto puede limitar la fiabilidad del ranking en casos límite.
- No es un servicio de pregunta-respuesta autónomo: requiere el pipeline QTroute para funcionar de extremo a extremo.
- No se publican datos de benchmarks, por lo que su calidad real frente al modelo base no está cuantificada.
- Idiomas soportados no declarados; el comportamiento multilingüe tras el fine-tuning no está verificado.
- Longitud de contexto no documentada; consultas o documentos largos pueden truncarse según la configuración del tokenizador del modelo base.
- Riesgo de sesgo y alucinación: al ser un reranker no genera texto, pero puede priorizar documentos incorrectos si las etiquetas débiles introdujeron sesgos en el dominio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-reranker-v2-m3.
- Proyecto con muy poca tracción pública (32 descargas, 0 likes) y sin checkpoints ni datos de entrenamiento publicados; madurez y mantenimiento inciertos para producción.
- No se documentan cuantizaciones ni formatos alternativos, lo que puede complicar el despliegue fuera del stack QTroute.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Windmi1l/geoagenticrag-reranker-v6
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Documentación de descarga con Hugging Face CLI: incluida en la model card (`hf download Windmi1l/geoagenticrag-reranker-v6 --local-dir ./models/geoagenticrag-reranker-v6`)
- API de QTroute: endpoint documentado en la model card (`POST $QTROUTE_URL/api/v1/query`)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
