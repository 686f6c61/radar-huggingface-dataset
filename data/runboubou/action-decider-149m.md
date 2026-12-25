# runboubou/action-decider-149m

## Resumen

BouBou Action Decider 149M es un modelo encoder de clasificación de texto desarrollado por runboubou, publicado en Hugging Face el 16 de diciembre de 2026. Se trata de un fine-tune de tasksource-decider-nano (a su vez derivado de Ettin reranker 150M v1) que estima si el último turno del usuario solicita una acción entre las funciones que ofrece una aplicación. El modelo actúa como componente opcional de enrutamiento en sistemas de tool calling, no como un ejecutor ni como un generador de respuestas.

Con 149.015.041 parámetros en FP32 y una arquitectura basada en ModernBERT, el modelo procesa los últimos tokens del usuario, turnos recientes, el estado compacto de la aplicación y los nombres y descripciones de las funciones disponibles. Devuelve una puntuación de acción (uno menos la probabilidad de la opción "responde hablando") que la aplicación puede usar como señal previa a la planificación.

Su relevancia actual radica en que ofrece un componente pequeño, local y con licencia Apache 2.0 para filtrar cuándo un turno de usuario merece iniciar un flujo de acción, reduciendo llamadas innecesarias a modelos generativos mayores en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, basado en Ettin reranker 150M v1 via tasksource-decider-nano) |
| Parametros totales | 149.015.041 (FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de contexto y 64 tokens por opción antes del separador en el script de referencia |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 149 millones de parámetros afinado sobre tasksource-decider-nano, que a su vez parte de Ettin reranker 150M v1. El tokenizador y los ficheros de configuración upstream se mantienen sin cambios; el autor indica que la configuración del padre (`decider_config.json`) no aplica a este checkpoint y que debe usarse `boubou.json`. La entrada combina los últimos tokens del usuario, turnos recientes, el estado compacto de la aplicación y los nombres y descripciones de las funciones ofrecidas. El pooling de opciones y la softmax se especifican en el encoder de referencia del repositorio de GitHub; el índice cero corresponde a una respuesta hablada y la puntuación de acción es uno menos la probabilidad de esa opción.

El entrenamiento se realizó con 6.950 ejemplos sintéticos en inglés distribuidos en 24 aplicaciones ficticias, de los cuales 794 son nuevos en esta versión (situaciones en las que el asistente acaba de informar, ofrecer o preguntar algo). Se descartaron 16 ofertas vacías, quedando 5.804 turnos de entrenamiento y 1.130 turnos de validación procedentes de cuatro aplicaciones distintas. Se seleccionó la época 2 por pérdida, con semilla 3 elegida entre tres semillas según el coste en 420 casos de desarrollo, batch size 8, AdamW y autocast BF16. El digest del checkpoint archivado es `86c141694f902d927814f99f10480cb5ef509126ae59d11db040e43013af75df`. La versión anterior R2-S1 sigue disponible en la revisión `f50347678cee47873fd48798b8ccfbcca63b3414`.

## Capacidades

- Clasificación de texto orientada a decisión de acción: estima si el último turno del usuario pide ejecutar alguna de las funciones ofrecidas.
- Enrutamiento hacia función concreta: entre las rutas positivas, el modelo puede señalar qué función de las ofrecidas es la más probable.
- Soporte de tool calling como componente de decisión previa, no como generador de argumentos.
- Procesamiento de contexto conversacional corto: últimos tokens del usuario, turnos recientes y estado compacto de la aplicación.
- Funcionamiento local y offline: el repositorio contiene solo ficheros de datos, sin código personalizado en el Hub.
- Uso con umbral calibrado (0,16 en los casos de desarrollo reportados por el autor).
- Idioma: inglés exclusivamente.

## Casos de uso

- Enrutamiento previo en asistentes con herramientas: el modelo puntúa cada turno del usuario antes de invocar un planificador generativo, evitando llamadas a modelos mayores cuando la puntuación indica que el usuario solo conversa.
- Filtrado de peticiones no servibles: en aplicaciones con catálogo cerrado de funciones, el modelo ayuda a detectar solicitudes que la aplicación no puede atender, siempre que se combine con una ruta de no acción.
- Reducción de coste en pipelines de agentes: al ser un encoder de 149M en FP32, puede ejecutarse en local y descartar turnos sin acción antes de activar un LLM de mayor tamaño.
- Detección de trampas y comentarios casuales: el autor reporta mediciones específicas sobre negativas (comentarios casuales, trampas y peticiones no servibles), lo que permite usar el score como señal de segunda opinión en sistemas con confirmación explícita.
- Pre-clasificación en entornos con privacidad estricta: al ser un modelo pequeño y ejecutable offline, encaja en despliegues donde el texto del usuario no debe salir del entorno local antes de decidir si se inicia una acción.
- Evaluación de flujos conversacionales sintéticos: el repositorio de GitHub incluye datos sintéticos y scripts de evaluación que permiten reproducir las métricas del autor y calibrar umbrales en nuevos dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta mediciones de enrutamiento sobre conjuntos sintéticos:

| Conjunto | Métrica | Resultado |
|---|---|---|
| 500 casos sintéticos (segundo conjunto) | Peticiones claras no detectadas | 13/220 |
| 500 casos sintéticos | Función incorrecta entre rutas positivas | 8/207 |
| 500 casos sintéticos | Negativas enrutadas hacia acción | 27/247 (4/120 casuales, 9/85 trampas, 14/42 no servibles) |
| 319 casos retenidos con asistente recién hablado | Peticiones no detectadas | 5/157 |
| 319 casos retenidos | Función incorrecta | 2/152 |
| 319 casos retenidos | Negativas enrutadas hacia acción | 20/162 |

El autor advierte que estas cifras son mediciones de enrutamiento anteriores a la generación de argumentos o ejecución y que no demuestran mejora neta en ninguna aplicación desplegada.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP32 ocupa aproximadamente 1,2 GB en disco (tamaño del repo), por lo que la inferencia en FP32 requiere del orden de 1,2 a 1,5 GB de VRAM según overhead.
- GPU recomendadas: el script de referencia exige CUDA, pero por tamaño cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100).
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: el autor proporciona scripts propios (`encoder.py`, `score.py`) en el repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un encoder de clasificación, las vías habituales serían transformers o los scripts de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| runboubou/action-decider-149m | 149.015.041 | 256 tokens de contexto y 64 por opción (script de referencia) | Enrutamiento de acciones en tool calling | Apache 2.0 | Hugging Face |
| tasksource/tasksource-decider-nano (modelo base) | no disponible | no disponible | Decisión de acción | no disponible | Hugging Face |
| cross-encoder/ettin-reranker-150m-v1 (ancestro) | ~150M | no disponible | Reranking | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El score depende de las ofertas de funciones: retractaciones, citas, errores de reconocimiento, detalles ausentes, herramientas no disponibles y objetivos cambiados pueden leerse mal.
- Las etiquetas de entrenamiento tratan las acciones no disponibles o ya en ejecución como habla, lo que limita la capacidad de distinguir esos casos.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento es exclusivamente sintético en inglés y sobre 24 aplicaciones ficticias.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y falsos negativos) con las tasas reportadas por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor recalca que el modelo no debe usarse como única señal en decisiones críticas de seguridad.
- Caveats para producción: recalibrar el umbral en cada nuevo checkpoint (el retraining cambia los pesos), mantener una ruta de no acción y validar contra el comportamiento nativo en cada entorno. Los resultados no establecen fiabilidad en otros idiomas o dominios.
- Una puntuación positiva no es permiso para ejecutar una operación: la aplicación debe verificar el objetivo exacto, los argumentos, los permisos, el estado actual y cualquier confirmación requerida.

## Enlaces

- Hugging Face: https://huggingface.co/runboubou/action-decider-149m
- Modelo base: https://huggingface.co/tasksource/tasksource-decider-nano/tree/2c7c01ffe5aba74dd15968cf38b0fdc83d1f3810
- Ancestro Ettin reranker: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Código y datos sintéticos de referencia: https://github.com/runboubou/boubou/tree/main/eval/actions
- Encoder de referencia: https://github.com/runboubou/boubou/blob/c946c50a7bbf7f6cb7f34d258e1945907432aa3c/eval/actions/encoder.py
- Criterios de evaluación: https://github.com/runboubou/boubou/issues/305
- Licencia: https://huggingface.co/runboubou/action-decider-149m/blob/main/LICENSE
- Revisión anterior R2-S1: https://huggingface.co/runboubou/action-decider-149m/tree/f50347678cee47873fd48798b8ccfbcca63b3414
