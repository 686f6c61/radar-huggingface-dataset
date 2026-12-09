# pinatcha/travel-agent-scope-gate

## Resumen

travel-agent-scope-gate es un clasificador de alcance (scope gate) disenado para un asistente de agencia de viajes multilingue en frances, ingles y arabe. No es un modelo generativo, sino un filtro binario que decide si una consulta entrante esta dentro del dominio de viajes antes de pasarla al modelo principal del asistente. Lo desarrolla el usuario pinatcha y se publica bajo licencia Apache 2.0.

Tecnicamente se trata de un One-Class SVM de scikit-learn entrenado sobre embeddings L2-normalizados producidos por `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (commit fijado `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`). El modelo se ajusta unicamente con consultas dentro de alcance (in-scope), de modo que aprende la frontera de la distribucion de peticiones legitimas y rechaza lo que cae fuera. Los hiperparametros declarados son nu 0.01, gamma 8.0 y un umbral de decision de -0.014743.

Su relevancia practica es la de un componente de seguridad y enrutamiento: evita que un asistente especializado responda a preguntas fuera de dominio, reduzca alucinaciones y derive correctamente las consultas no relacionadas con viajes. El repositorio ocupa 0.0 GB (un unico artefacto joblib de tamano reducido) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | One-Class SVM (scikit-learn) sobre embeddings de sentence-transformers |
| Parametros totales | no disponible (el SVM no expone un recuento de parametros tipo red neuronal; depende del numero de vectores de soporte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder subyacente MiniLM-L12-v2 trunca a 128 tokens por defecto; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | frances, ingles y arabe (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib pickle (serializado con scikit-learn 1.9.1) |
| Modelo de embeddings base | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 @ e8f8c211226b894fcb81acc59f3b34ba3efd5f42 |
| Hiperparametros | nu 0.01, gamma 8.0, threshold -0.014743 |
| Version de scikit-learn requerida | 1.9.1 |
| SHA256 del artefacto | 0bfe2c37f195bb758263a9617009a35c874c52f3b1662fc54ed84575f4755327 |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El componente combina dos piezas. La primera es un encoder denso multilingue (`paraphrase-multilingual-MiniLM-L12-v2`), un transformer MiniLM de 12 capas que proyecta cada mensaje a un vector de embedding; la model card especifica que los vectores se normalizan en L2 antes de clasificar. La segunda es un One-Class SVM de scikit-learn que modela la region del espacio de embeddings ocupada por consultas de viajes legitimas. La inferencia consiste en calcular `decision_function` sobre el embedding normalizado y aceptar el mensaje si el valor es igual o superior al umbral -0.014743.

El entrenamiento es de tipo one-class: solo se usan consultas in-scope, sin ejemplos negativos explicitos. El parametro nu 0.01 acota la fraccion esperada de outliers en el conjunto de entrenamiento, y gamma 8.0 controla la forma del kernel (la model card no especifica el tipo de kernel, habitualmente RBF en este tipo de configuracion). No se documentan en la informacion disponible el volumen del dataset, la composicion linguistica exacta ni si hubo aumentacion de datos. La validacion reportada es de 97.2% de consultas in-scope aceptadas y 89.4% de consultas fuera de tema rechazadas.

## Capacidades

- Clasificacion binaria de alcance: determina si un mensaje pertenece al dominio de una agencia de viajes.
- Filtrado multilingue en frances, ingles y arabe sobre un unico espacio de embeddings.
- Rechazo de consultas fuera de tema (off-topic) mediante deteccion de anomalias one-class.
- Puntuacion continua via `decision_function`, util para umbralizar dinamicamente o registrar la confianza.
- Integracion sencilla en pipelines Python por su formato joblib.
- No genera texto, no razona, no ejecuta tool calling ni soporta agentes multi-paso: es exclusivamente un gate de enrutamiento.

## Casos de uso

- Enrutamiento previo en un asistente de viajes: cada mensaje del usuario pasa primero por el gate; si se acepta, se envia al modelo generativo principal, y si se rechaza, se responde con un mensaje de derivacion. Reduce respuestas fuera de dominio y alucinaciones.
- Contencion de costes de inferencia: filtrar consultas irrelevantes antes de invocar un LLM grande evita gasto de tokens en peticiones que el asistente no debe atender.
- Moderacion de alcance en produccion: registrar la puntuacion de `decision_function` permite auditar la deriva de las consultas y ajustar el umbral sin reentrenar.
- Soporte multilingue en atencion al cliente: al cubrir fr/en/ar, un mismo gate sirve a usuarios de distintas regiones sin desplegar clasificadores separados.
- Segmentacion de conversaciones multi-turno: clasificar cada turno para decidir si se mantiene el contexto de viaje o se cierra el flujo cuando el usuario cambia de tema.
- Prototipado rapido de asistentes verticales: sirve como plantilla para construir gates de alcance en otros dominios (banca, salud, legal) sustituyendo el conjunto de entrenamiento in-scope.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Consultas in-scope aceptadas | 97.2% |
| Consultas off-topic rechazadas | 89.4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el encoder MiniLM-L12 (~118M parametros) cabe holgadamente en cualquier GPU consumer y el SVM es un artefacto joblib de pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU con latencia aceptable para clasificacion por mensaje.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en entornos sin GPU.
- Opciones de despliegue: inferencia directa con `sentence-transformers` + `joblib` en Python; servicio HTTP ligero con FastAPI o Flask; no aplican vLLM, llama.cpp ni Ollama porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del encoder, se espera del orden de milisegundos por mensaje en GPU y decenas de milisegundos en CPU, sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| travel-agent-scope-gate (este) | One-Class SVM + MiniLM | fr/en/ar | Apache 2.0 | Gate de alcance one-class |
| Clasificador zero-shot con NLI (p. ej. mDeBERTa) | Transformer NLI | multilingue | MIT/Apache segun variante | Clasificacion por etiquetas textuales, requiere definir categorias |
| Clasificador supervisado fine-tuned (p. ej. XLM-R) | Transformer encoder | multilingue | Apache/MIT segun variante | Requiere ejemplos positivos y negativos etiquetados |
| Deteccion de outliers con embeddings + Isolation Forest | Modelo clasico | depende del encoder | Apache 2.0 | Alternativa one-class sin SVM |

No se dispone de datos comparativos de rendimiento publicados entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo se entrena con ejemplos in-scope; el 89.4% de rechazo off-topic implica que aproximadamente 1 de cada 10 consultas fuera de tema podria colarse al modelo principal.
- El 97.2% de aceptacion in-scope implica que cerca de un 3% de consultas legitimas podrian rechazarse erroneamente, degradando la experiencia del usuario.
- Dependencia estricta de scikit-learn 1.9.1: cargar el joblib con otra version puede fallar o producir resultados inconsistentes.
- El encoder base trunca secuencias largas (habitualmente 128 tokens), por lo que mensajes extensos pueden perder informacion relevante para la clasificacion.
- Cobertura linguistica limitada a frances, ingles y arabe; otros idiomas no estan garantizados.
- Riesgo de deriva: si la distribucion de consultas cambia (nuevos destinos, jerga, temporadas), el umbral fijo puede volverse suboptimo y requerir recalibracion.
- Sin descargas ni validacion externa registradas: no hay evidencia de uso en produccion por terceros.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No sustituye a un sistema de moderacion de contenido: solo evalua pertenencia al dominio, no toxicidad ni seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/pinatcha/travel-agent-scope-gate
- Codigo del proyecto: https://github.com/taghoutii/multilingual-travel-assistant
- Encoder base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Commit del encoder: e8f8c211226b894fcb81acc59f3b34ba3efd5f42
