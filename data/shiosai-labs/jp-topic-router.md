# shiosai-labs/jp-topic-router

## Resumen

jp-topic-router es un clasificador de texto muy ligero desarrollado por shiosai-labs para enrutar textos cortos en japones por tematica. No es un modelo neuronal ni un transformer: se trata de un clasificador Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4 gramos) entrenado con scikit-learn, cuyos parametros se serializan como JSON portable en lugar de un checkpoint de pesos. La inferencia solo requiere Python 3, sin dependencias de terceros ni acceso a red.

El modelo resuelve el problema de la clasificacion rapida de fragmentos breves de japones (por ejemplo, decidir si un texto pertenece a la categoria "work" u otras) en entornos donde no se puede desplegar infraestructura de GPU ni cargar un transformer. Su relevancia es la de un prototipo minimo: el autor lo describe explicitamente como tal y advierte que sus metricas no constituyen evidencia de generalizacion en el mundo real.

La informacion disponible es muy limitada. No se documentan el numero de clases, el tamano del vocabulario, la longitud de contexto ni el volumen del dataset de entrenamiento mas alla de la existencia del repositorio `shiosai-labs/jp-topic-router-data`. La evaluacion publicada es de 8 ejemplos de test con una accuracy de 0,25, lo que refleja un rendimiento muy bajo y un conjunto de evaluacion insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4 gramos), entrenado con scikit-learn (alpha=0.5) |
| Parametros totales | no disponible (parametros serializados como JSON, no como checkpoint neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo orientado a textos cortos; no se especifica limite) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors ni GGUF; incompatible con pipelines automaticos de Transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial que opera sobre n-gramas de caracteres de longitud 2 a 4, con suavizado de Laplace fijado en alpha=0.5. El entrenamiento se realizo con scikit-learn y los parametros ajustados se exportan a JSON, de modo que la inferencia puede ejecutarse con Python 3 puro, sin bibliotecas de terceros ni conexion de red. No hay red neuronal, atencion, capas transformer ni mecanismo de decodificacion.

No se especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El dataset de entrenamiento se publica en el repositorio `shiosai-labs/jp-topic-router-data` y, segun la model card, los ejemplos de texto son de autoria independiente e ilustrativos, con dos ejemplos por clase reservados para test. No se documentan innovaciones tecnicas destacables.

## Capacidades

- Clasificacion de texto corto en japones por tematica (enrutamiento por materia).
- Inferencia en Python 3 puro, sin dependencias de terceros ni acceso a red.
- Salida de una etiqueta de clase por entrada (por ejemplo, "work" en el ejemplo de la model card).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo japones.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- No es compatible con pipelines automaticos de Transformers.

## Casos de uso

- Enrutamiento de tickets o mensajes cortos en japones: el modelo puede asignar una etiqueta tematica a fragmentos breves antes de derivarlos a un flujo o equipo concreto, aprovechando su inferencia sin dependencias en entornos restringidos.
- Prefiltrado en pipelines de datos: clasificar grandes volumenes de textos cortos en japones en un paso barato y sin GPU antes de aplicar modelos mas costosos.
- Prototipado rapido de clasificadores: servir como linea base reproducible para comparar con clasificadores neuronales en tareas de tematica en japones.
- Despliegue en entornos embebidos o sin red: al requerir solo Python 3 y un JSON de parametros, puede ejecutarse en sistemas aislados o con recursos minimos.
- Etiquetado asistido de datos sinteticos: apoyar la organizacion tematica de conjuntos de texto corto generados de forma sintetica.
- Experimentacion educativa: ilustrar el funcionamiento de Naive Bayes con n-gramas de caracteres sobre japones en entornos docentes o de investigacion inicial.
- Advertencia: dado su rendimiento documentado (accuracy 0,25 sobre 8 ejemplos), no es adecuado para decisiones con consecuencias sin validacion independiente.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,25 | 8 ejemplos de test retenidos del mismo dominio ilustrativo |
| Ejemplos de test | 8 | Dos ejemplos por clase retenidos |
| Prediccion de ejemplo | work | Ejemplo de la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que estas metricas no son evidencia de generalizacion en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (no requiere GPU).
- GPU recomendadas: ninguna; la inferencia es en CPU con Python 3.
- Cabe en cualquier equipo consumer: si, incluidos sistemas de muy bajos recursos.
- Opciones de despliegue: ejecucion directa del modulo `inference.Model` en Python 3; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un Naive Bayes sobre n-gramas de caracteres, la latencia por muestra es muy baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiosai-labs/jp-topic-router | Naive Bayes multinomial (n-gramas de caracteres) | no disponible (JSON) | no disponible | Apache-2.0 | Hugging Face |
| Clasificadores transformer para japones (p. ej. BERT japones afinado) | Transformer encoder | cientos de millones | 512 tokens tipico | variable | Hugging Face |
| fastText supervisado | Bolsa de n-gramas + regresion lineal | millones | no aplica | MIT | GitHub |

No se dispone de datos de rendimiento comparables publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Rendimiento documentado muy bajo: accuracy de 0,25 sobre solo 8 ejemplos de test, insuficiente para inferir capacidad real.
- El autor califica el modelo como prototipo pequeno y advierte que las metricas no son evidencia de generalizacion.
- Entradas fuera de los rangos o tematicas documentadas pueden producir predicciones poco fiables.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si de clasificaciones erroneas por sobreajuste a ejemplos ilustrativos.
- Limitacion de idioma: solo japones; no soporta otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja su uso para decisiones con consecuencias sin validacion independiente.
- No compatible con pipelines automaticos de Transformers, lo que limita su integracion en ecosistemas estandar.
- No se documentan el numero de clases, el vocabulario ni el tamano del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiosai-labs/jp-topic-router
- Dataset de entrenamiento: https://huggingface.co/datasets/shiosai-labs/jp-topic-router-data
