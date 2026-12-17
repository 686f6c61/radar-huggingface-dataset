# searchivarius-tech/kazqad-only-xlmr-reranker

## Resumen

KazQAD-only XLM-R reranker es un modelo cross-encoder basado en XLM-R-base (278 millones de parametros) desarrollado por searchivarius-tech para la reordenacion de pasajes en kazajo. Recibe pares consulta-pasaje y devuelve una puntuacion escalar por par, de modo que puntuaciones mas altas indican mayor relevancia. Se entrenó exclusivamente con datos del corpus KazQAD (preguntas y respuestas de dominio abierto en kazajo), a diferencia del reranker descrito en el articulo original de KazQAD, que incluia una etapa intermedia de entrenamiento con MS MARCO en ingles.

El modelo se exporto con FlexNeuCORE y se entrenó con FlexNeuART, e incluye codigo personalizado (`trust_remote_code=True`). Su relevancia practica radica en que cubre una tarea de recuperacion de informacion en un idioma de bajos recursos como el kazajo, donde existen muy pocos rerankers especificos. El contexto de uso tipico es una segunda fase de ranking sobre candidatos recuperados con BM25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder cross-encoder (XLM-RoBERTa-base) |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (XLM-R-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Funcion | text-classification / reranker (cross-encoder) |
| Modelo base | FacebookAI/xlm-roberta-base |
| Libreria | transformers (con codigo personalizado de FlexNeuCORE) |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre el backbone XLM-RoBERTa-base. La consulta y el pasaje se codifican conjuntamente como una unica secuencia, y la cabeza de clasificacion produce una puntuacion de relevancia. El export incluye un wrapper de FlexNeuCORE, por lo que la carga requiere `trust_remote_code=True`. Cada par consulta-pasaje recibe una puntuacion bruta y las puntuaciones mas altas se ordenan primero.

El entrenamiento se realizo integramente con datos de KazQAD, partiendo del backbone preentrenado XLM-R-base. El conjunto de entrenamiento combina dos exportaciones generadas a partir de la misma ejecucion de candidatos BM25-mix + Model 1: por un lado, los juicios de relevancia originales (QRELs) a nivel de pasaje distribuidos con KazQAD; por otro, QRELs basados en respuestas, donde FlexNeuART marca un pasaje como relevante si contiene alguna de las respuestas cortas anotadas para la pregunta, mediante busqueda de subcadena insensible a mayusculas. Estos ultimos proporcionan etiquetas positivas debiles. La exportacion mixta emplea la ejecucion de candidatos de desarrollo de la exportacion original. No se indica en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Reordenacion de pasajes (reranking) para pares consulta-pasaje en kazajo.
- Puntuacion de relevancia escalar por par, apta para ordenar listas de candidatos.
- Integracion en pipelines de recuperacion de informacion en dos fases (recuperacion con BM25 o similar y reranking posterior).
- Manejo de texto en kazajo (idioma principal y unico declarado).
- Soporte de inferencia por lotes mediante tokenizacion con padding y truncation.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda documental en kazajo: reordenar los N mejores pasajes recuperados por un motor BM25 para mejorar la precision en la parte superior de la lista, aprovechando que el modelo fue entrenado sobre candidatos de ese mismo tipo.
- Sistemas de preguntas y respuestas abiertas: seleccionar el pasaje que contiene la respuesta corta anotada, gracias al entrenamiento con QRELs basados en respuestas.
- Recuperacion aumentada por generacion (RAG) en kazajo: filtrar y ordenar fragmentos antes de pasarlos a un modelo generador, reduciendo el ruido en el contexto.
- Evaluacion de baselines de IR: servir como referencia reproducible en experimentos sobre KazQAD, ya que el dataset de entrenamiento esta publicado.
- Clasificacion de relevancia en corpus kazajos: asignar una puntuacion de relevancia a pares consulta-documento en tareas de anotacion asistida.
- Investigacion en idiomas de bajos recursos: estudiar el efecto de entrenar solo con datos del idioma objetivo frente a incluir etapas intermedias en ingles como MS MARCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,1 GB solo de pesos, mas activaciones; en la practica se recomienda al menos 4-6 GB para lotes pequenos.
- En fp16/bf16: alrededor de 0,6 GB de pesos, con margen para activaciones; cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100, H100 o RTX 4090 para mayor throughput en lotes grandes.
- Cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y tambien en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el paquete `flexneucore==0.1.0`; no se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KazQAD-only XLM-R reranker | 278 M | no disponible (XLM-R-base hasta 512) | kazajo | no disponible | Hugging Face |
| Reranker de KazQAD con etapa MS MARCO | no disponible | no disponible | kazajo | no disponible | descrito en el articulo de KazQAD |
| XLM-RoBERTa-base (backbone) | 278 M | 512 tokens | multilingue | MIT (segun el modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de KazQAD; su generalizacion a otros dominios o corpus en kazajo no esta documentada.
- Uso de etiquetas positivas debiles (coincidencia de subcadena de respuestas cortas), lo que puede introducir ruido en el entrenamiento.
- Requiere `trust_remote_code=True` y la instalacion de `flexneucore==0.1.0`, lo que implica ejecutar codigo personalizado del autor.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador de relevancia), pero si puede producir puntuaciones erroneas en pares fuera de distribucion.
- Idioma limitado al kazajo declarado; el comportamiento en otros idiomas no esta documentado.
- Longitud de contexto no declarada explicitamente en la model card; se asume la del backbone XLM-R-base (512 tokens).
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/searchivarius-tech/kazqad-only-xlmr-reranker
- Dataset de entrenamiento: https://huggingface.co/datasets/searchivarius-tech/kazqad-ir-baselines-data
- Repositorio FlexNeuART: https://github.com/searchivarius-tech/FlexNeuART
- Articulo KazQAD (LREC-COLING 2024): https://aclanthology.org/2024.lrec-main.843/
- Articulo FlexNeuART (NLPOSS 2020): https://aclanthology.org/2020.nlposs-1.6/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
