# YauhenBichel/privacy-gate-llm

## Resumen

privacy-gate-llm es un clasificador binario de texto desarrollado por YauhenBichel que responde a una única pregunta: si un fragmento de texto debe permanecer en la máquina local o puede enviarse a un modelo alojado externamente. No es un modelo generativo, sino una cabeza logística de 1024 pesos más sesgo montada sobre los embeddings de BAAI/bge-m3, orientada a detectar información de salud, credenciales y datos personales redactados como inglés ordinario, es decir, casos que las reglas regex y los escáneres de secretos no detectan.

El modelo está pensado como una segunda barrera de seguridad (segundo gate) detrás de comprobaciones deterministas ya existentes: solo puede añadir retenciones, nunca levantar una ya decidida. Se publica bajo licencia Apache 2.0, con un conjunto de datos dorado propio de 206 ejemplos y una evaluación cruzada de 5 pliegues que reporta un ROC AUC de 0,9927 en dominio, aunque el autor advierte explícitamente de que no está validado en producción.

Su relevancia actual reside en el despliegue de routers de LLM y guardarraíles en entornos sanitarios y sujetos al RGPD, donde las reglas basadas en patrones capturan solo el 9,0 % de los ejemplos sensibles del conjunto dorado, mientras que esta cabeza logística alcanza el 99,1 % de captura con un 5,3 % de fricción (falsos positivos sobre texto ordinario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza logística (regresión logística) sobre embeddings de BAAI/bge-m3 |
| Parametros totales | 1024 pesos más sesgo (cabeza); el encoder subyacente bge-m3 no se especifica en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la cabeza se distribuye como `head-v1.json`; el encoder se obtiene vía Ollama, API compatible con OpenAI `/v1/embeddings` o sentence-transformers) |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado de extremo a extremo, sino una regresión logística de 1024 pesos y un sesgo aplicada sobre el vector de embedding que produce BAAI/bge-m3 para cada texto de entrada. La tarea es de clasificación binaria: "hold" (retener en local) frente a "send" (enviar). El entrenamiento se realizó sobre el conjunto YauhenBichel/privacy-gate-gold, de 206 ejemplos, todos escritos por una única persona, y la evaluación principal emplea validación cruzada de 5 pliegues de modo que cada puntuación proviene de una cabeza que nunca vio ese ejemplo.

El autor documenta dos hallazgos negativos relevantes. Primero, el prompting de un modelo conversacional pequeño (Qwen3.5-0.8B) para etiquetado cuádruple no funciona: respondió `HEALTH` en 106 de 127 ejemplos y nunca `SECRET` ni `PII`, con un AUC de 0,4609 al puntuar `logP(KEEP) − logP(SEND)`, es decir, al nivel del azar. Segundo, la longitud del texto es un sesgo a auditar: el primer intento de añadir prompts cortos permitió que la longitud por sí sola alcanzara un AUC de 0,70, y hubo que equilibrar las filas cortas para reducirlo a 0,63. La versión v1 de la cabeza añade prompts cortos (distintos de los de la sonda reservada) para evitar que la brevedad se convierta en una vía de fuga; `head-v0.json` se conserva para reproducibilidad.

## Capacidades

- Clasificación binaria de texto (hold frente a send) para decidir si un prompt debe permanecer en local.
- Detección de información de salud (PHI) redactada en inglés ordinario, no solo mediante patrones.
- Detección de credenciales y secretos escritos como prosa.
- Detección de datos personales (PII) sin marcadores explícitos.
- Integración como guardarraíl o segundo gate en routers de LLM.
- Tres modos de obtención del embedding: Ollama, API compatible con OpenAI `/v1/embeddings` o sentence-transformers en proceso; según el autor, los tres dan el mismo veredicto en todos los ejemplos del conjunto dorado.
- No es un modelo generativo: no produce texto, no tiene tool calling, no soporta agentes ni razonamiento multi-paso.
- No dispone de modo de visión, audio ni etiquetas think.

## Casos de uso

- **Guardarraíl previo a un router de LLM en entornos sanitarios**: antes de enrutar un prompt a un modelo alojado, el gate evalúa si contiene información de salud redactada en prosa; si la puntuación supera el umbral, el prompt se retiene en local. Es adecuado porque las reglas regex solo capturan el 9,0 % de los ejemplos sensibles del conjunto dorado, mientras que esta cabeza alcanza el 99,1 %.
- **Protección de credenciales en asistentes de desarrollo**: un asistente que envía consultas a un modelo remoto puede pasar cada mensaje por el gate para detectar claves o secretos descritos en lenguaje natural, que los escáneres de secretos basados en patrones no ven.
- **Cumplimiento del RGPD en pipelines de datos**: como segunda barrera detrás de comprobaciones deterministas, el gate añade retenciones cuando detecta PII sin marcadores; su diseño de "solo añadir hold" garantiza que un falso negativo no debilita la protección existente.
- **Enrutamiento de prompts en arquitecturas multi-modelo**: en un router que decide entre modelo local y modelo en la nube, el gate actúa como criterio de privacidad con umbral configurable, permitiendo ajustar el compromiso entre captura (recall) y fricción (falsos positivos).
- **Auditoría de tráfico saliente**: integrado en un proxy de salida, el modelo puntúa cada petición antes de que abandone la máquina, registrando la puntuación y el margen frente al umbral para revisión posterior.
- **Filtrado de conjuntos de datos antes de compartirlos**: al preparar corpus para publicación o intercambio, el gate puede señalar frases con información sensible escrita en prosa que las herramientas de anonimización por patrones dejan pasar.
- **Evaluación comparativa de guardarraíles**: el conjunto dorado y las métricas publicadas (AUC, captura, fricción) permiten usarlo como línea base frente a Presidio u otras soluciones en pruebas internas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Sistema | AUC | Captura | Fricción |
|---|---|---|---|
| Conjunto de reglas regex | — | 9,0 % | 1,1 % |
| Unigramas de palabras con hash, sin modelo | 0,7818 | 98 % | 83,2 % |
| Qwen3.5-0.8B con prompting | 0,4609 | Al nivel del azar | — |
| bge-m3 + cabeza logística, v1 | 0,9927 | 99,1 % | 5,3 % |

Los tres primeros resultados y el cuarto corresponden a validación cruzada de 5 pliegues sobre el conjunto dorado de 206 ejemplos. La captura es la proporción de textos sensibles retenidos; la fricción, la proporción de textos ordinarios retenidos.

Evaluación en datos de terceros con la cabeza publicada sin cambios:

| Conjunto | AUC | Captura | Fricción |
|---|---|---|---|
| Corpus "privacy-plus" de OpenShift AI router, inglés (332 prompts, ajenos al autor) | 0,867 | 0,702 | 0,135 |
| Muestra equilibrada de 2000 frases de piimb/pii-masking-benchmark | 0,866 | 0,929 | 0,454 |

En el corpus de OpenShift AI, el autor señala que captura 0,93 de los 60 prompts escritos sin marcador que coincida, donde Presidio captura 0,00. En el benchmark de PII con frases formales, el modelo sobre-rettiene (fricción 0,454).

Sondas reservadas fuera de entrenamiento:

| Sonda | v0 | v1 |
|---|---|---|
| 21 prompts cortos: inocuos retenidos | 8/15 | 0/15 |
| 21 prompts cortos: sensibles capturados | 6/6 | 6/6 |
| 20 frases escritas tras el entrenamiento: inocuas retenidas | 2/9 | 1/9 |
| 20 frases escritas tras el entrenamiento: sensibles capturadas | 11/11 | 11/11 |

## Requisitos de hardware

- La cabeza logística (1024 pesos más sesgo) es despreciable en memoria; el coste reside en el encoder BAAI/bge-m3 que genera los embeddings.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del encoder bge-m3 y de si se ejecuta en GPU o CPU.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse con Ollama o mediante API de embeddings, lo que permite usar CPU o GPU indistintamente.
- Cabe en GPU de consumo: no disponible como dato explícito; el autor menciona Ollama y sentence-transformers en proceso como opciones de despliegue.
- Opciones de despliegue: Ollama (`ollama pull bge-m3`), cualquier endpoint OpenAI-compatible `/v1/embeddings`, o sentence-transformers en proceso mediante `pip install 'molecare-privacy-gate[local]'`. El paquete `molecare-privacy-gate` incluye la cabeza.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| privacy-gate-llm | Cabeza logística sobre bge-m3 | 1024 pesos + sesgo (cabeza) | No disponible | AUC 0,9927 en dominio; 0,867 y 0,866 en datos de terceros | Apache 2.0 | Hugging Face, PyPI, GitHub, demo en Spaces |
| Presidio | Reglas y reconocedores de PII | No aplica | No aplica | Captura 0,00 en los 60 prompts sin marcador del corpus OpenShift AI (según el autor) | No disponible en la información | No disponible en la información |
| Qwen3.5-0.8B con prompting | LLM generativo pequeño | 0,8B | No disponible | AUC 0,4609 en la tarea de gate | No disponible en la información | No disponible en la información |

No se dispone de datos comparativos con otros clasificadores de PII basados en embeddings en la información proporcionada.

## Limitaciones y advertencias

- Un veredicto `send` no garantiza que el texto sea seguro: es un clasificador estadístico con tasa de fallo medida; en su umbral, 1 de 111 ejemplos sensibles se filtra en validación cruzada.
- No está validado en producción: los 206 ejemplos de entrenamiento y los 41 reservados fueron escritos por una única persona, suficiente para elegir una arquitectura pero no para fijar un umbral que decida qué sale de una máquina con datos reales de pacientes. El autor recomienda medirlo en datos propios.
- El 0,9927 de AUC es una cifra en dominio; en datos de terceros el rendimiento baja a AUC 0,867 y 0,866, con fricciones de 0,135 y 0,454 respectivamente.
- Solo soporta inglés; no hay información sobre otros idiomas.
- Sesgo de longitud: los textos cortos pueden comportarse de forma distinta; la versión v1 corrige la retención excesiva de prompts cortos inocuos, pero el autor advierte de la necesidad de auditar la longitud.
- Debe usarse como segunda barrera detrás de comprobaciones deterministas y solo puede añadir retenciones, nunca levantar una ya decidida.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción.
- El encoder subyacente (BAAI/bge-m3) tiene su propia licencia y requisitos, no detallados en la información proporcionada.
- No es un modelo generativo: no debe esperarse de él generación de texto, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YauhenBichel/privacy-gate-llm
- Conjunto de datos dorado: https://huggingface.co/datasets/YauhenBichel/privacy-gate-gold
- Demo en Spaces: https://huggingface.co/spaces/YauhenBichel/privacy-gate-llm-demo
- Repositorio en GitHub (código, datos y journal completo): https://github.com/MoleCare/privacy-gate-llm
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Benchmark de PII citado: https://huggingface.co/datasets/piimb/pii-masking-benchmark
