# picuti-nckh/Ministral-3-8B-design-remix

## Resumen

Ministral-3-8B-design-remix es un ajuste fino (fine-tuning) del modelo Ministral 3 8B Instruct de Mistral AI, desarrollado por el usuario picuti-nckh para la competicion White Circle Halo (pista ft-mistral). El modelo resuelve una tarea muy concreta: editar un diseno grafico que no puede ver directamente, interpretandolo como un grafo cuyos nodos son textos, imagenes y formas, y cuyas aristas son relaciones espaciales y de estilo (arriba, abajo, izquierda, derecha, contenedor, mismo color, misma fuente). El modelo dispone de dos herramientas, `find(text)` e `inspect(id)`, que debe invocar dentro de un presupuesto de llamadas antes de emitir la edicion final en JSON.

La relevancia de este modelo es acotada pero instructiva: demuestra como un modelo de 8.900 millones de parametros puede adquirir una habilidad estructurada de uso de herramientas y razonamiento sobre grafos mediante LoRA SFT, pasando de una recompensa media de 0,234 en el modelo base a 0,969 en el ajustado sobre el split de test. Ademas, conserva e incluso mejora ligeramente sus capacidades generales (0,599 frente a 0,545 en MMLU-Pro), lo que sugiere que el ajuste no provoca olvido catastrofico apreciable.

El modelo hereda la arquitectura Mistral 3 del modelo base, con pesos en safetensors y licencia Apache 2.0. Esta pensado exclusivamente para la tarea de edicion de diseno descrita y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (heredada del modelo base) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer denso de Mistral AI. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA mediante el framework Halo, con rango 64, alpha 128, aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, durante 2 epocas, con tasa de aprendizaje 1e-4, schedule coseno y un lote de 32 conversaciones, entrenado en una sola GPU H100. El adaptador resultante se fusiono (merged) en los pesos base, de modo que el repositorio contiene el modelo completo.

Los datos de entrenamiento consisten en 5.924 conversaciones de referencia sobre los disenos de entrenamiento: para cada fila se registra el minimo numero de llamadas a herramientas que resuelve la tarea, las respuestas reales de las herramientas y la respuesta de referencia. De estas conversaciones, 1.216 contienen cadenas de 4 pasos. La tarea se define como un grafo de elementos de diseno con relaciones espaciales y de estilo, y el modelo debe localizar el objetivo mediante un texto de inicio y una cadena de pasos por las aristas, para luego emitir una de nueve posibles ediciones (recolorear, retextualizar, copiar estilo, alinear a la izquierda, colocar debajo, centrar, escalar fuente, recolorear un grupo de color o intercambiar dos textos) en formato JSON. En el 15% de las instrucciones un paso no tiene elemento y la respuesta correcta es no editar.

## Capacidades

- Razonamiento sobre grafos de diseno: interpreta textos, imagenes y formas como nodos y relaciones espaciales y de estilo como aristas.
- Uso de herramientas (tool calling): invoca `find(text)` e `inspect(id)` dentro de un presupuesto de llamadas para localizar elementos.
- Razonamiento multi-paso: resuelve cadenas de 1 a 4 pasos siguiendo relaciones entre elementos.
- Generacion de ediciones estructuradas en JSON: emite la edicion solicitada (recolorear, retextualizar, copiar estilo, alinear, colocar debajo, centrar, escalar fuente, recolorear grupo, intercambiar textos).
- Deteccion de imposibilidad: responde correctamente "sin edicion" cuando un paso de la cadena no tiene elemento (15% de los casos).
- Capacidades generales de lenguaje conservadas: mejora ligera en MMLU-Pro respecto al base (0,599 frente a 0,545).
- Comportamiento controlado en conversacion cotidiana: en 27 prompts de chat diario no realiza llamadas a herramientas ni emite JSON de edicion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Edicion automatizada de disenos graficos en herramientas de diseno generativo: el modelo recibe la descripcion del grafo del diseno y una instruccion en lenguaje natural, invoca las herramientas para localizar el elemento objetivo y devuelve la edicion en JSON que un motor de render aplicaria. Es adecuado porque la tarea esta definida formalmente y el modelo fue entrenado especificamente para ella.
- Integracion en pipelines de generacion de variantes de diseno: dado un diseno base y una cadena de instrucciones (por ejemplo, "recolorea el titulo del mismo color que el subtitulo"), el modelo produce la edicion estructurada que el sistema aplica y valida.
- Asistente de accesibilidad para edicion de documentos: traducir instrucciones verbales sobre elementos de un diseno (alinear, centrar, escalar) a operaciones JSON sobre un arbol de elementos.
- Automatizacion de tareas de maquetacion en entornos de competicion o evaluacion: el modelo sirve como referencia reproducible para medir la calidad de agentes que operan sobre grafos con presupuesto de llamadas.
- Investigacion en uso de herramientas y razonamiento multi-paso: el modelo es un caso de estudio de como un SFT con LoRA sobre 5.924 conversaciones puede elevar la recompensa de 0,234 a 0,969 sin degradar capacidades generales.
- Generacion de datos sinteticos de edicion de diseno: las respuestas JSON del modelo pueden usarse para ampliar datasets de entrenamiento de otros agentes de edicion.
- Evaluacion de robustez de agentes con herramientas: el split test_long (cadenas de 4 pasos) permite medir el comportamiento en razonamiento encadenado.

## Benchmarks y rendimiento

Resultados publicados en la model card. Recompensa media sobre 3 semillas, 4 muestras por fila, temperatura 0,7. Todos los splits usan disenos de test no vistos.

| Split | Filas | Modelo base | Este modelo |
|---|---|---|---|
| test (1 a 3 pasos) | 329 | 0,234 | 0,969 |
| test_long (4 pasos) | 126 | 0,199 | 0,968 |
| seed1_test (filas nuevas, 1 a 3 pasos) | 317 | 0,261 | 0,963 |
| seed1_test_long (filas nuevas, 4 pasos) | 120 | 0,177 | 0,954 |

Evaluacion de capacidades generales: MMLU-Pro con 1.400 preguntas (100 por asignatura, 3 semillas): 0,599 para este modelo frente a 0,545 del modelo base. En 27 prompts de chat cotidiano el modelo no realiza llamadas a herramientas ni emite JSON de edicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 8.918 millones de parametros, en BF16 requiere aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits unos 9 GB; en 4 bits unos 5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: el autor entreno en una H100. Para inferencia en BF16 se recomienda A100 40 GB, H100 o L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16; en RTX 3090 (24 GB) tambien en BF16; en GPUs de 8-12 GB requeriria cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM (usado en los scripts de evaluacion del autor), llama.cpp, Ollama, TGI y transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-design-remix | 8.918 M | no disponible | 0,969 (test), 0,968 (test_long) | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8.918 M | no disponible | 0,234 (test), 0,199 (test_long) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos ajustados para esta tarea especifica de edicion de diseno mediante grafos y herramientas, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Modelo especializado: esta disenado exclusivamente para la tarea de edicion de diseno descrita (grafo de elementos, dos herramientas, nueve tipos de edicion); fuera de ese dominio su utilidad es limitada.
- Idioma: solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Alucinacion: el modelo puede emitir ediciones JSON sintacticamente validas pero incorrectas si la cadena de pasos se interpreta mal; el autor reporta una recompensa de 0,969, lo que implica aproximadamente un 3% de fallos en el split de test.
- Dependencia del formato del grafo: el modelo espera que el diseno se represente como grafo con las relaciones espaciales y de estilo definidas; desviaciones en el esquema de entrada pueden degradar el rendimiento.
- Presupuesto de llamadas: el rendimiento se mide bajo un presupuesto de llamadas a herramientas; sin ese limite o con herramientas distintas, el comportamiento no esta validado.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo base de Mistral AI, puede heredar sesgos de sus datos de preentrenamiento.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo solo es adecuado para la tarea especifica; no hay garantias de calidad fuera de ella.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/picuti-nckh/Ministral-3-8B-design-remix
- Dataset de entrenamiento: https://huggingface.co/datasets/picuti-nckh/halo-design-remix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
