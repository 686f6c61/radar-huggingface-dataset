# Vemployee/miiq-intent-e5-small-mh

## Resumen

MiiQ intent classifier es un modelo de clasificación de texto derivado de `intfloat/multilingual-e5-small`, desarrollado por Vemployee. Resuelve un problema concreto en asistentes conversacionales: dado un mensaje del usuario junto con el contexto de la conversación, produce cuatro salidas simultáneas en una sola pasada del encoder. Las salidas son la intención de recuperación (14 clases), la relación de la petición con el turno anterior (nueva, repetida, modificada o respuesta a una pregunta del asistente), la necesidad de invocar una herramienta y los dominios de negocio implicados (RRHH, finanzas, fintech, telecom, atención al cliente, otros).

El modelo se apoya en la arquitectura BERT de `multilingual-e5-small`, con 117.653.760 parámetros, y añade cabezas de clasificación lineales sobre el embedding medio del último estado oculto. La ventana de entrada está limitada a 256 tokens, lo que obliga a truncar el contexto por los turnos más antiguos. Está pensado para entornos de asistente laboral y se distribuye con licencia MIT.

Su relevancia actual radica en que empaqueta varias decisiones de enrutamiento que normalmente se resuelven con modelos separados o con un LLM generativo, en un clasificador pequeño (0,3 GB de repo) con latencias de decenas de milisegundos en CPU. Esto lo hace apto para preprocesamiento barato antes de llamar a un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: intfloat/multilingual-e5-small) con cabezas lineales de clasificación |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder BERT multilingüe. Sobre la representación pooled (media del último estado oculto aplicada sobre la máscara de atención, seguida de normalización L2) se aplican cuatro cabezas lineales: una para intención con softmax sobre 14 clases, otra para `request_relation` con softmax sobre 4 clases, otra para `tool_need` con softmax binario y otra para `domains` con sigmoid sobre 6 etiquetas independientes. El prefijo `"query: "` debe anteponerse a la entrada, siguiendo la convención de la familia E5.

El entrenamiento se realizó sobre 3.712 filas en inglés y árabe escritas específicamente para esta tarea a partir de una guía de etiquetado, con asistencia de IA; 1.713 de ellas incluyen conversación. No se usaron datos de usuarios reales. Las filas sin etiqueta de intención heredan la predicción del modelo de intención original (`Vemployee/miiq-intent-e5-small`). No se documenta uso de RLHF ni DPO; se trata de un ajuste supervisado con cabezas lineales. El modelo incluye además umbrales de confianza calibrados por idioma en `heads.json`, elegidos sobre una mitad de calibración reservada, de modo que al menos el 95 % de las respuestas aceptadas sean correctas (97 % para las dos decisiones de enrutamiento).

## Capacidades

- Clasificación de intención de recuperación entre 14 clases definidas por el modelo base.
- Clasificación de la relación de la petición con el turno anterior: `new`, `repeat`, `modify`, `answer`.
- Detección de necesidad de herramienta (`none` / `tool`).
- Etiquetado multietiqueta de dominio: `hr`, `finance`, `fintech`, `telecom`, `customer_support`, `other`.
- Procesamiento de contexto conversacional: incorpora los últimos 2 turnos de usuario y 2 de asistente (300 caracteres cada uno), la última llamada a herramienta y la anterior, y la pregunta abierta del asistente.
- Soporte bilingüe inglés y árabe.
- Umbrales de confianza calibrados por idioma para filtrar predicciones poco fiables.
- Inferencia en CPU con latencias bajas (23 ms sin contexto, 46 ms con contexto, en cuatro hilos).

## Casos de uso

- Enrutamiento de peticiones en asistentes de RRHH: el modelo clasifica si la consulta va sobre vacaciones, nóminas o políticas internas (dominio `hr`) y decide si requiere herramienta, antes de invocar el backend correspondiente.
- Detección de repeticiones y modificaciones en conversaciones multi-turno: permite reutilizar la llamada anterior a herramienta cuando `request_relation` es `repeat` o `modify`, evitando coste de un LLM generativo en cada turno.
- Resolución de respuestas a preguntas abiertas del asistente: cuando el asistente ha preguntado por un parámetro (por ejemplo, la ciudad), el modelo etiqueta el mensaje como `answer` y extrae la intención subyacente para continuar el flujo.
- Clasificación de dominio en atención al cliente: separar consultas de `telecom`, `finance` o `customer_support` para dirigirlas a colas o agentes especializados.
- Prefiltro de invocación de herramientas en pipelines de agentes: usar `tool_need` como gate barato antes de decidir si se lanza una llamada a función, reduciendo llamadas innecesarias a modelos mayores.
- Análisis de conversaciones en árabe e inglés en entornos corporativos multilingües: el modelo cubre ambos idiomas con umbrales calibrados por separado, útil en centros de soporte con clientes en Oriente Medio.
- Etiquetado y enriquecimiento de logs de chat para analítica: clasificar históricos de conversaciones por intención y dominio sin depender de APIs externas.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card, sobre filas reservadas escritas aparte del conjunto de entrenamiento (1.653 filas, 875 con conversación):

| Medida | Inglés | Árabe |
|---|---|---|
| Request relation, accuracy | 95,3 % | 91,1 % |
| Request relation, filas con conversación | 90,4 % | 86,0 % |
| Tool need, accuracy | 93,2 % | 91,3 % |
| Turnos enrutados a la llamada previa o a la pregunta abierta con gates al 97 %, proporción correcta | 96,6 % (203 turnos) | 96,1 % (203 turnos) |

Intención, sobre los conjuntos del modelo de intención (sin conversación): 93,8 % en held-out, 87,5 % en preguntas sobre archivos propios del usuario y 81,7 % sobre 82 consultas reales tecleadas durante pruebas internas.

Latencia mediana en cuatro hilos de CPU: 23 ms para un mensaje solo y 46 ms con conversación (medida en una máquina con carga).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (117,6 M de parámetros); en fp16 aproximadamente 0,24 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) acelera la inferencia de forma marginal dado el tamaño.
- Cabe en GPU consumer: sí, en todas las actuales, e incluso en CPU.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, Text Embeddings Inference (TEI), o exportación a GGUF para llama.cpp si se convierte manualmente. No se publican artefactos preconvertidos.
- Latencia y throughput: 23 ms mediana por mensaje sin contexto y 46 ms con contexto en cuatro hilos de CPU; el throughput en GPU no se documenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vemployee/miiq-intent-e5-small-mh | 117,6 M | 256 tokens | Clasificación multi-salida (intención, relación, herramienta, dominio) | MIT | Hugging Face |
| intfloat/multilingual-e5-small (base) | 117,6 M | 512 tokens | Embeddings de texto | MIT | Hugging Face |
| Vemployee/miiq-intent-e5-small | no disponible | no disponible | Clasificación de intención (14 clases) | no disponible | Hugging Face |
| Modelos de clasificación BERT-base genéricos | ~110 M | 512 tokens | Clasificación de texto de una sola tarea | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en árabe para `request_relation` con contexto es inferior al de inglés (86,0 % frente a 90,4 %).
- Las etiquetas siguen una única guía de etiquetado y las conversaciones son escritas, no grabadas, lo que puede introducir sesgo de distribución respecto a conversaciones reales.
- El modelo está ajustado para asistentes laborales y no se ha evaluado en otros dominios.
- La entrada se trunca a 256 tokens, descartando primero los turnos más antiguos; conversaciones largas pierden contexto.
- Solo cubre inglés y árabe; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero pueden producirse predicciones erróneas en intenciones poco representadas o fuera de la guía de etiquetado.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento deben revisarse por separado si se redistribuye.
- Los umbrales de confianza están calibrados para los idiomas y distribución declarados; recalibrar si se aplica a otro dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vemployee/miiq-intent-e5-small-mh
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo de intención original: https://huggingface.co/Vemployee/miiq-intent-e5-small
