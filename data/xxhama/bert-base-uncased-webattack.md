# xxhama/bert-base-uncased-webattack

## Resumen
bert-base-uncased-webattack es un modelo de clasificación de texto desarrollado por el usuario xxhama a partir del checkpoint google-bert/bert-base-uncased. Su función es etiquetar un valor individual de una petición HTTP (un parámetro, una query string, una ruta o un cuerpo de formulario corto) en una de cinco categorías: benign, sqli, xss, cmdi o path_traversal. El modelo se posiciona explícitamente como una señal de triaje complementaria a un WAF o a un conjunto de reglas, no como sustituto de estos.

La arquitectura es la de BERT base estándar (encoder transformer), con 109.486.085 parámetros y una longitud máxima de entrenamiento de 256 tokens; la model card advierte que la inferencia corta la entrada a 512 tokens. El modelo se distribuye en formato safetensors bajo licencia Apache-2.0 y está pensado para integrarse en pipelines de seguridad mediante la librería transformers o mediante ingesta en Elasticsearch con eland.

La relevancia práctica del modelo reside en su enfoque: en lugar de detectar ataques por firma, clasifica valores individuales de peticiones con un encoder ligero, lo que permite desplegarlo en entornos con recursos limitados y combinarlo con reglas deterministas. Los resultados publicados por el autor, aunque limitados a conjuntos de prueba escritos por él mismo, muestran una tasa de detección alta en las familias de ataque cubiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 109.486.085 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en inferencia (entrenado con longitud máxima de 256) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión completa) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de google-bert/bert-base-uncased, un encoder transformer de 12 capas y 768 dimensiones de representación oculta, y se ajusta finamente como clasificador de secuencias con cinco etiquetas. El entrenamiento se realizó durante 2 épocas, con learning rate 2e-5, batch size 64 y longitud máxima de 256 tokens. El conjunto de datos consta de aproximadamente 735.000 filas, de las cuales 684.000 se destinaron a entrenamiento.

Los datos se generaron mediante scripts a partir de varias fuentes: URLs y texto de FineWeb (ODC-By), HTML de WebSight (CC-BY-4.0), comandos de tldr-pages (CC-BY-4.0), ejemplos de synthetic_text_to_sql (Apache-2.0) y sql-create-context (CC-BY-4.0). Los payloads de ataque provienen de PayloadsAllTheThings y SecLists (ambos MIT), expandidos con payloads generados y colocados en peticiones realistas. La model card no menciona uso de RLHF ni DPO; se trata de un ajuste supervisado convencional de clasificación.

## Capacidades
- Clasificación de valores de petición en cinco etiquetas: benign, sqli, xss, cmdi y path_traversal.
- Detección de inyección SQL en parámetros, query strings y cuerpos de formulario.
- Detección de XSS: etiquetas script, manejadores de eventos y enlaces javascript:.
- Detección de inyección de comandos cuando el comando se adjunta a la entrada mediante ;, |, &&, backticks o $(), así como llamadas de ejecución de código.
- Detección de path traversal: escapes con ../, ficheros sensibles o expuestos y wrappers de inclusión de ficheros.
- Acepta entrada codificada en URL o ya decodificada.
- Regla de desambiguación: cuando una entrada encaja en dos etiquetas, gana la que implica ejecución; un comando aislado como whoami se clasifica como benign.
- Integración con Elasticsearch mediante eland (task-type text_classification).
- No cubre tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador puro.

## Casos de uso
- Triaje previo a un WAF: clasificar cada valor de petición y usar la etiqueta como señal adicional antes de aplicar reglas de bloqueo, reduciendo falsos positivos cuando se combina con firmas deterministas.
- Monitorización de logs en Elasticsearch: ingestar el modelo con eland y enriquecer los documentos de log con la etiqueta predicha para construir paneles de detección y alertas sobre tráfico sospechoso.
- Análisis de tráfico histórico: ejecutar el clasificador sobre logs almacenados para identificar peticiones con payloads de ataque que pasaron desapercibidos y priorizar su revisión manual.
- Filtrado en pasarelas de API: aplicar el modelo a parámetros individuales de peticiones entrantes en un gateway para marcar o poner en cuarentena valores con etiquetas sqli, xss, cmdi o path_traversal.
- Enriquecimiento de alertas SOC: añadir la etiqueta del modelo a las alertas generadas por reglas para facilitar la priorización por parte de los analistas.
- Investigación y evaluación de detección: servir como línea base ligera para comparar con reglas, WAF comerciales o clasificadores más grandes en experimentos de seguridad.
- Formación y concienciación: usar las predicciones sobre payloads de ejemplo para ilustrar qué patrones de entrada se consideran peligrosos y por qué.

## Benchmarks y rendimiento
Los resultados publicados por el autor en la model card son los siguientes:

| Prueba | Filas | Resultado |
|---|---|---|
| Conjunto de prueba escrito a mano, nunca usado en entrenamiento | 400 | 199 de 200 ataques detectados; 5 falsos positivos en 200 filas benignas |
| Conjuntos anteriores de inyección SQL escritos a mano | 186 | 99 de 99 ataques detectados; 2 falsos positivos en 87 filas benignas |
| Familias de ataque excluidas del entrenamiento | 738 | al menos 97,8 % detectado por clase |
| Valores cotidianos generados de tipos presentes en entrenamiento (IPs, versiones, tokens, fechas) | 6.400 | 2 marcados |
| Valores cotidianos generados de 30 tipos, la mayoría ausentes en entrenamiento | 6.000 | 31 marcados (0,5 %) |
| URLs y texto web de FineWeb, no usados en entrenamiento | 40.000 | 9 marcados (0,02 %) |

El propio autor advierte que los conjuntos escritos a mano fueron redactados por la misma persona que diseñó los generadores de datos, por lo que el rendimiento sobre tráfico real será inferior y debe validarse sobre logs propios antes de activar alertas o bloqueos.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 109 millones de parámetros, más el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 es más que suficiente. Para lotes grandes, A100 o H100 permiten mayor throughput.
- Cabe en GPU consumer y también en CPU para volúmenes moderados, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles, y Elasticsearch mediante eland_import_hub_model con task-type text_classification.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo se espera una latencia de milisegundos por petición en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xxhama/bert-base-uncased-webattack | 109,5 M | 512 tokens | Clasificación de ataques web (5 etiquetas) | Apache-2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base de propósito general | Apache-2.0 | Hugging Face |
| Clasificadores WAF basados en reglas (ModSecurity CRS) | no aplica | no aplica | Detección por firmas | Apache-2.0 | Repositorios públicos |

No se dispone de datos de benchmarks comparativos con otros clasificadores de ataques web en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias
- Los ataques codificados en Base64 se detectan en su mayoría como benignos; es necesario decodificarlos antes de la inferencia.
- Las peticiones de ficheros de backup o temporales como index.php.bac se marcan como path_traversal, lo que puede generar falsos positivos.
- Texto con aspecto de código, como selectores CSS, puede marcarse como xss.
- Una comilla o un punto y coma aislados en una ruta URL pueden marcarse como ataque.
- Quedan fuera del alcance la inyección NoSQL, la inyección de plantillas, XXE y SSRF.
- El texto que supera el límite de longitud no se procesa: un ataque situado después del token 512 se pierde salvo que se dividan los campos largos (la model card sugiere usar la opción span del procesador de inferencia).
- El modelo solo soporta inglés, lo que limita su uso sobre tráfico con contenido en otros idiomas.
- Los conjuntos de evaluación fueron escritos por el mismo autor que los generadores de datos; el rendimiento sobre tráfico real será inferior y requiere validación con logs propios.
- Es una señal de triaje, no un sustituto de un WAF ni de reglas deterministas; no debe usarse como único mecanismo de bloqueo.
- No se han publicado datos sobre sesgos del modelo.
- Riesgo de alucinación no aplica en sentido estricto por ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en entradas ambiguas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xxhama/bert-base-uncased-webattack
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- SecLists: https://github.com/danielmiessler/SecLists
- tldr-pages: https://github.com/tldr-pages/tldr
