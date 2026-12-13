# WhiteUniversal/smart-request-router-setfit

## Resumen

Smart Request Router - SetFit System 1 (B1) es un sistema de clasificación de texto en dos cabezas desarrollado por WhiteUniversal para el enrutamiento de solicitudes de soporte bancario. No es un modelo generativo: combina una cabeza SetFit de intención (12 rutas de enrutamiento) con una cabeza de urgencia implementada como regresión logística sobre embeddings congelados de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. El sistema predice la intención Banking77 del mensaje y la mapea a una regla de urgencia en escala 0-3.

El modelo se posiciona como el "System 1" del proyecto smart-request-router: responde cuando tiene confianza suficiente y escala a un sistema superior cuando no la tiene, según una política de escalado definida en el repositorio. Está entrenado sobre `WhiteUniversal/smart-request-router-dataset` y soporta inglés y español.

Su relevancia práctica reside en la latencia: el p95 del System 1 es de unos 50 ms en CPU, lo que lo hace apto para preclasificación en línea antes de invocar modelos mayores. En el split de test sin escalado alcanza accuracy 0,767 y macro-F1 0,694; con la política de escalado sube a accuracy selectiva 0,874 con 66% de cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit (encoder de frases congelado + cabeza de clasificación) y regresión logística para urgencia |
| Parametros totales | no disponible (repo de 1,4 GB, incluye pesos y artefactos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (encoder MiniLM-L12 con límite típico de 128-512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (formato joblib y safetensors; sin variantes GGUF) |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y joblib (cabeza de urgencia con scikit-learn) |

## Arquitectura y entrenamiento

El sistema tiene dos cabezas independientes. La cabeza de intención es un clasificador SetFit sobre el encoder multilingüe congelado `paraphrase-multilingual-MiniLM-L12-v2`, con 12 clases de ruta. La cabeza de urgencia es una regresión logística entrenada sobre los mismos embeddings congelados que predice la intención Banking77 y la traduce a una regla de urgencia en escala 0-3; para mensajes de varias frases se puntúa frase por frase y prevalece la parte más urgente.

El entrenamiento se realizó sobre el dataset `WhiteUniversal/smart-request-router-dataset`. La model card advierte de que los datos de entrenamiento en español son traducciones automáticas y que las etiquetas de urgencia son basadas en reglas derivadas de la intención, no anotadas por humanos. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a un clasificador de este tipo).

## Capacidades

- Clasificación de intención en 12 rutas de soporte bancario.
- Predicción de urgencia en escala 0-3 con reglas derivadas de la intención.
- Procesamiento de mensajes multi-frase con puntuación por frase y selección de la parte más urgente.
- Soporte bilingüe inglés y español.
- Política de escalado: responde cuando la confianza supera el umbral y deriva al sistema superior en caso contrario.
- Inferencia en CPU con p95 de aproximadamente 50 ms.
- No soporta tool calling, function calling, agentes ni generación de texto: es un clasificador, no un LLM.

## Casos de uso

- Triaje de tickets de soporte bancario: el modelo asigna cada mensaje entrante a una de las 12 rutas antes de que un agente humano o un LLM lo procese, reduciendo el coste de enrutamiento manual.
- Detección de urgencia en colas de atención: la cabeza de urgencia prioriza los mensajes con escala 0-3, de modo que las solicitudes críticas se atienden antes; el recall de urgencia es 0,923 sin escalado y 1,0 con la política aplicada.
- Prefiltro en pipelines con LLM: al ejecutarse en CPU en unos 50 ms, actúa como primera etapa que descarta o deriva consultas antes de invocar un modelo generativo más caro.
- Enrutamiento en centros de contacto con volumen alto: la latencia en CPU permite desplegarlo en servidores sin GPU junto al sistema de ticketing.
- Clasificación de correos y formularios web bilingües: cubre clientes en inglés y español con un único modelo, útil en entidades con base de clientes mixta.
- Sistema de escalado selectivo: integrado con la política `policy.yaml`, permite fijar el umbral de cobertura (66% en test, 60% en el golden set) y derivar el resto a un modelo de mayor capacidad.
- Etiquetado asistido de nuevos tickets: las predicciones con alta confianza pueden usarse para preanotar datos de entrenamiento de iteraciones futuras.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Test (3.311 filas, sin escalado) | Accuracy | 0,767 |
| Test (3.311 filas, sin escalado) | Macro-F1 | 0,694 |
| Test (3.311 filas, sin escalado) | Recall de urgencia | 0,923 |
| Test con política (600 filas) | Accuracy selectiva | 0,874 |
| Test con política (600 filas) | Cobertura | 66% |
| Test con política (600 filas) | Recall de urgencia | 1,0 |
| Golden set (497 filas) | Accuracy selectiva | 0,883 |
| Golden set (497 filas) | Cobertura | 60% |
| Golden set (497 filas) | Recall de urgencia | 1,0 |
| Inferencia System 1 | Latencia p95 en CPU | ~50 ms |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el encoder MiniLM-L12 y las cabezas caben holgadamente en memoria de sistema (el repo ocupa 1,4 GB, principalmente artefactos y pesos).
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 3060 o superior) aceleraría la inferencia pero no es necesaria.
- Cabe en cualquier equipo consumer: sí, incluso en CPU sin GPU dedicada.
- Opciones de despliegue: carga mediante `snapshot_download` de `huggingface_hub` y `SetFitRouter.load(path)` del repositorio; la cabeza de urgencia requiere scikit-learn, joblib y sentence-transformers (grupo `ml`).
- Latencia y throughput: p95 de aproximadamente 50 ms por petición en CPU según la model card; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart Request Router SetFit (este) | Clasificador SetFit + regresión logística | no disponible | no disponible | Apache 2.0 | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Encoder de frases | ~118 M | no disponible | Apache 2.0 | Hugging Face |
| Clasificadores SetFit genéricos sobre MiniLM | Clasificador SetFit | ~118 M de encoder | no disponible | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría es limitada porque la información proporcionada no incluye otros modelos de enrutamiento bancario específicos. El modelo base MiniLM-L12 es el componente compartido con la mayoría de alternativas SetFit, por lo que las diferencias residen en las cabezas y en el dataset de entrenamiento, no en el encoder.

## Limitaciones y advertencias

- Solo soporta inglés y español; otros idiomas no están cubiertos.
- El dominio es exclusivamente soporte bancario con 12 rutas; fuera de ese ámbito las predicciones no son fiables.
- Los datos de entrenamiento en español son traducciones automáticas, lo que puede introducir sesgos y degradar el rendimiento en español real.
- Las etiquetas de urgencia son basadas en reglas derivadas de la intención, no anotadas por humanos; pueden no reflejar la urgencia percibida por el cliente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: accuracy sin escalado de 0,767 implica un 23,3% de errores en el test.
- La política de escalado es imprescindible para alcanzar accuracy selectiva de 0,874; sin ella el rendimiento cae.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repo ocupa 1,4 GB, lo que puede ser excesivo para despliegues con restricciones de almacenamiento.
- No hay métricas publicadas de calibración ni de rendimiento por clase, lo que dificulta evaluar el comportamiento en rutas minoritarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhiteUniversal/smart-request-router-setfit
- Dataset de entrenamiento: https://huggingface.co/datasets/WhiteUniversal/smart-request-router-dataset
- Repositorio del sistema: https://github.com/Leito2/smart-request-router
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
