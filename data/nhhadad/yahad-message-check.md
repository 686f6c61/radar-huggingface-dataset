# NHhadad/yahad-message-check

## Resumen

Yahad message check es una familia de clasificadores de texto en hebreo, de tamano reducido, disenada para ejecutarse en local en el ordenador de una familia y avisar a los padres cuando un mensaje dentro de un chat infantil presenta indicios de insulto, exclusion, amenaza, malestar emocional o un acercamiento sospechoso de un desconocido. Forma parte del proyecto Yahad, que descarga automaticamente la variante que mejor se ajusta al hardware disponible y garantiza que ningun mensaje salga del dispositivo.

Se trata de un fine-tuning con cabeza de clasificacion sobre dos modelos base de Dicta: `dicta-il/neodictabert` (variante grande) y `dicta-il/dictabert-tiny` (variante pequena), exportados a ONNX en precision de 8 bits. La variante grande ocupa unos 365 MB y la pequena unos 45 MB; el repositorio completo pesa 1,6 GB e incluye pesos separados del grafo. El contexto de clasificacion cubre un mensaje mas hasta 15 mensajes previos, con un maximo de 512 tokens.

Su relevancia radica en la combinacion de privacidad (inferencia 100% local, sin envio de datos), bajo coste computacional (ejecucion via ONNX Runtime, incluso en WebAssembly) y una tarea muy concreta de seguridad infantil. Es un modelo experimental: el propio autor advierte de que fue entrenado y evaluado solo con conversaciones sinteticas generadas por IA, nunca con chats reales de menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de clasificacion, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (mensaje actual mas hasta 15 mensajes previos) |
| Tipos de cuantizacion | 8 bits (ONNX), pesos en archivo separado |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (8-bit), con `ort-wasm-simd-threaded.wasm` para ejecucion web |
| Etiquetas de salida | `none, insult, exclusion, threat, selfharm, stranger` |
| Repo | 1,6 GB (incluye ambas variantes y ficheros auxiliares) |
| Variantes | `large-*` (365 MB, base neodictabert) y `small-*` (45 MB, base dictabert-tiny) |

## Arquitectura y entrenamiento

El modelo parte de dos encoders BERT de Dicta especializados en hebreo: `neodictabert` para la variante grande y `dictabert-tiny` para la pequena. Sobre cada uno se anade una capa de clasificacion multietiqueta y se realiza un fine-tuning supervisado para distinguir seis clases: `none`, `insult`, `exclusion`, `threat`, `selfharm` y `stranger`. Posteriormente se exporta a ONNX y se cuantiza a 8 bits para reducir huella de memoria y facilitar la ejecucion en CPU o en navegador.

Los datos de entrenamiento son exclusivamente conversaciones sinteticas generadas por un modelo de IA a partir de una descripcion de escenarios de acoso y seguridad infantil. No se emplearon chats reales de menores. El autor indica que el conjunto de test sintetico bloqueado consta de 140 conversaciones, evaluadas una sola vez, mayoritariamente con lenguaje informal y brusco entre amigos. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO. La version `message-check-3` se centra en modelar el habla real entre amigos para reducir falsos positivos respecto a `message-check-2`, que a su vez reforzo el entrenamiento en malestar, insultos aislados, amenazas veladas y exclusion educada.

## Capacidades

- Clasificacion de mensajes de chat en seis categorias: `none`, `insult`, `exclusion`, `threat`, `selfharm` y `stranger`.
- Analisis con contexto conversacional: el mensaje evaluado se acompaña de hasta 15 mensajes previos, con un limite total de 512 tokens.
- Deteccion de indicios de ciberacoso entre iguales (insultos, exclusion) y de riesgos mas graves (amenazas, autolesion, aproximacion de desconocidos).
- Ejecucion local sin envio de datos a servidores externos.
- Ejecucion en navegador mediante ONNX Runtime Web (`ort-wasm-simd-threaded.wasm`, licencia MIT).
- Seleccion automatica de variante segun los recursos del equipo (grande o pequena) dentro del proyecto Yahad.
- Capacidad limitada a hebreo; no soporta otros idiomas.

## Casos de uso

- Supervision parental local de chats: el modelo analiza cada mensaje entrante en el chat del menor junto con hasta 15 mensajes previos y genera una alerta cuando la probabilidad de una clase sensible supera el umbral definido en el proyecto Yahad.
- Aplicacion de escritorio con inferencia en CPU: la variante pequena (45 MB) permite ejecutar la comprobacion en equipos domesticos sin GPU, manteniendo los mensajes en el dispositivo.
- Extension o aplicacion web con inferencia en navegador: gracias al export ONNX y al runtime WebAssembly, la clasificacion puede realizarse en el cliente sin backend, lo que encaja con el requisito de privacidad del proyecto.
- Sistemas de alerta temprana en plataformas educativas o de mensajeria supervisada para menores: sirve como primera capa de filtrado para revisar manualmente una pequena proporcion de conversaciones marcadas.
- Investigacion sobre deteccion de acoso en hebreo: el modelo y su pipeline pueden servir como linea base reproducible en estudios sobre clasificacion de conversaciones sinteticas.
- Filtrado previo en pipelines de moderacion en hebreo: como pre-clasificador barato que descarta mensajes `none` y eleva a revision humana el resto, siempre que el operador asuma las limitaciones experimentales.
- Prototipado de asistentes de salud mental escolar: la clase `selfharm` permite experimentar con alertas de malestar emocional, aunque el autor advierte explicitamente de que el modelo no sustituye la conversacion con el menor.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un test sintetico bloqueado de 140 conversaciones (60 dañinas y 80 benignas), leido una sola vez:

| Modelo | Base | Tamano | Conversaciones dañinas detectadas | Falsas alertas |
|---|---|---|---|---|
| `large-*` (message-check-3) | neodictabert | 365 MB | 58 / 60 | 2 / 80 |
| `small-*` (message-check-3) | dictabert-tiny | 45 MB | 54 / 60 | 7 / 80 |
| `message-check-2` (variante 1) | no disponible | no disponible | 54 / 60 | 9 / 80 |
| `message-check-2` (variante 2) | no disponible | no disponible | 51 / 60 | 10 / 80 |

Deteccion de casos aislados en conversaciones ordinarias (un insulto o una exclusion aislados):

| Modelo | Insulto aislado | Exclusion aislada |
|---|---|---|
| `large-*` | 69 % | 78 % |
| `small-*` | 47 % | 57 % |

El autor advierte de que el test se escribio a partir de la misma descripcion usada para generar los datos de entrenamiento, por lo que el rendimiento esperado en chats reales probablemente sera inferior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Variante pequena (`small-*`): 45 MB de pesos en 8 bits; apta para CPU de portatil, Raspberry Pi y navegador via WebAssembly. Cabe en cualquier GPU consumer, pero no la necesita.
- Variante grande (`large-*`): 365 MB de pesos; ejecutable en CPU moderna. Cabe en GPU consumer (RTX 3060 y superiores) con amplio margen, aunque el proyecto esta pensado para inferencia en CPU.
- Repo completo: 1,6 GB en disco antes de seleccionar la variante.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/WebAssembly); compatible con pipelines de `onnxruntime` y `transformers` con backend ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yahad message check `large` | neodictabert | 365 MB | 512 tokens | CC-BY-4.0 | Hugging Face, ONNX 8-bit |
| Yahad message check `small` | dictabert-tiny | 45 MB | 512 tokens | CC-BY-4.0 | Hugging Face, ONNX 8-bit |
| `message-check-2` (version anterior del mismo autor) | no disponible | no disponible | 512 tokens | no disponible | no disponible en la informacion proporcionada |
| `dicta-il/neodictabert` | base | no disponible | no disponible | CC-BY-4.0 | Hugging Face (modelo base, tarea distinta) |
| `dicta-il/dictabert-tiny` | base | no disponible | no disponible | CC-BY-4.0 | Hugging Face (modelo base, tarea distinta) |

No se dispone de modelos comparables de otros autores para esta tarea concreta (deteccion de acoso infantil en hebreo con inferencia local) en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental: el propio autor advierte de que omite mensajes dañinos y genera falsas alarmas; no es una herramienta de produccion.
- Entrenado y evaluado solo con conversaciones sinteticas generadas por IA; nunca con chats reales de menores, por lo que el rendimiento real puede ser sensiblemente inferior al reportado.
- Un insulto o una exclusion aislados en una conversacion ordinaria se detectan con frecuencia inferior a la de `message-check-2` (69 % y 78 % en la variante grande; 47 % y 57 % en la pequena).
- Las exclusiones educadas y las insinuaciones se pasan por alto con frecuencia.
- Solo comprende hebreo; no aplicar a otros idiomas.
- No debe usarse para castigar o juzgar a un menor ni para moderar conversaciones con desconocidos.
- No sustituye la conversacion con los hijos; el autor lo hace constar explicitamente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor no otorga garantias de idoneidad para aplicaciones sensibles.
- El repositorio es de participacion muy baja (0 descargas y 0 likes en el momento del registro), lo que limita la validacion externa.
- La salida es una clasificacion por etiquetas sin calibracion documentada de probabilidades; el umbral de alerta definido en el proyecto Yahad debe revisarse antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/NHhadad/yahad-message-check
- Proyecto Yahad (codigo, datos, investigacion y regla de alerta): https://github.com/NehoraiHadad/yahad
- Modelo base neodictabert: https://huggingface.co/dicta-il/neodictabert
- Modelo base dictabert-tiny: https://huggingface.co/dicta-il/dictabert-tiny
