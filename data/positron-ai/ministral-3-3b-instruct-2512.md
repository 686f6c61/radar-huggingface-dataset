# positron-ai/Ministral-3-3B-Instruct-2512

## Resumen

Ministral-3-3B-Instruct-2512 es un modelo de lenguaje de tipo transformer denso con aproximadamente 3.850 millones de parametros, desarrollado originalmente por Mistral AI. El repositorio analizado aqui (`positron-ai/Ministral-3-3B-Instruct-2512`) no es un modelo propio de Positron AI, sino un espejo (mirror) inmutable y byte a byte identico del modelo original de Mistral AI, publicado para uso interno en pipelines de integracion continua y generacion de trazas de ingesta automatizada. Su relevancia practica radica en que sirve como fuente fijada y verificable del modelo original, no como un modelo nuevo ni evaluado de forma independiente.

El modelo base pertenece a la familia Ministral de Mistral AI, orientada a despliegues con requisitos moderados de computo. Con 3.849.090.048 parametros reales (segun los tensores en safetensors) y un tamano de repositorio de 9,4 GB, se situa en la gama de modelos pequenos-medios aptos para inferencia en GPU de consumo con cuantizacion. La arquitectura declarada en los tags de Hugging Face es `mistral3`, y el repositorio incluye `tekken.json`, lo que indica el uso del tokenizador Tekken de Mistral.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion con atribucion. No obstante, la model card del espejo advierte explicitamente de que no debe citarse como fuente de procedencia: los pipelines internos deben adquirir el modelo desde el repositorio canonico de Mistral AI. Esta ficha describe las caracteristicas tecnicas deducibles de los metadatos y del contenido del repositorio; los detalles de entrenamiento, benchmarks y capacidades no estan documentados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `mistral3`); detalles internos no disponibles |
| Parametros totales | 3.849.090.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (tag `quantized`); otras no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `consolidated.safetensors`); tokenizador Tekken (`tekken.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Mistral 3, con 3.849 millones de parametros y pesos distribuidos en dos ficheros safetensors (`model.safetensors` y `consolidated.safetensors`). El repositorio incluye `params.json`, `config.json`, `generation_config.json`, `processor_config.json`, `chat_template.jinja` y `SYSTEM_PROMPT.txt`, lo que confirma que se distribuye con plantilla de chat y prompt de sistema propios. El tag `quantized` junto con `fp8` sugiere que la version alojada esta en formato FP8, aunque no se especifica si es la unica variante o si existe una version en BF16 en el repositorio upstream.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del espejo no incluye datos de entrenamiento y remite al repositorio original de Mistral AI, cuyo contenido no forma parte de la informacion proporcionada. La unica modificacion respecto al upstream es la sustitucion de `README.md` por `README.upstream.md` y la adicion de un fichero `LICENSE` con el texto de Apache 2.0; el resto de ficheros son byte a byte identicos al revision `b35d4dfe56c142746f54dbd64f579faab2744308`.

## Capacidades

- Generacion de texto instruccional: el sufijo `Instruct` y la presencia de `chat_template.jinja` indican ajuste para seguir instrucciones en formato conversacional.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo Instruct de la familia Mistral, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el tag `mistral3` no aclara si hay componentes multimodales.

## Casos de uso

- Integracion continua y testing de pipelines de ingesta: el repositorio esta disenado como fuente fijada e inmutable para generar trazas de ingesta automatizadas, gracias a su revision fijada y a los hashes sha256 publicados de cada fichero.
- Verificacion de procedencia y reproducibilidad: los hashes sha256 de los 13 ficheros permiten comprobar que una copia local coincide exactamente con la revision upstream, util en auditorias de cadena de suministro de modelos.
- Prototipado de asistentes conversacionales: al ser un modelo Instruct con plantilla de chat, puede emplearse para construir prototipos de atencion al cliente o asistentes internos en entornos con GPU de gama media.
- Generacion de codigo en herramientas de desarrollo: un modelo de 3,8B en FP8 puede desplegarse en estaciones de trabajo para autocompletado o generacion de fragmentos de codigo, aunque su rendimiento no esta verificado.
- Despliegue en entornos con recursos limitados: con cuantizacion FP8 y 3,8B de parametros, es candidato para inferencia en GPU de consumo, lo que facilita pruebas locales sin infraestructura dedicada.
- Base para fine-tuning ligero: la licencia Apache 2.0 y el tamano moderado lo hacen adecuado como punto de partida para ajustes especificos de dominio con LoRA o QLoRA.
- Evaluacion comparativa interna: util como referencia fija en experimentos de evaluacion, al disponer de una revision inmutable con hashes verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo indica explicitamente que no incluye resultados de evaluacion y que no es un modelo propio de Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo denso de 3,8B en FP8 requiere aproximadamente 4 GB para los pesos, mas memoria para el contexto y el runtime (no confirmado en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de 3,8B y el formato FP8 sugieren viabilidad en GPU de consumo con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: no disponibles; el tag `inference: false` en la model card indica que no se declara un pipeline de inferencia en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (este mirror) | 3.849.090.048 | No disponible | Apache 2.0 | Hugging Face (mirror CI) |
| mistralai/Ministral-3-3B-Instruct-2512 (upstream) | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face (canonico) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es un espejo de CI, no un modelo de Positron AI; no debe citarse como fuente de procedencia ni como identidad de origen en pipelines de procesamiento.
- No incluye resultados de evaluacion, benchmarks ni documentacion de sesgos; no hay evidencia publicada en la informacion disponible sobre su comportamiento en produccion.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo con garantias.
- El tag `quantized` y `fp8` indican que los pesos publicados estan cuantizados; puede haber perdida de precision respecto a una version en BF16, aunque no se cuantifica.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente a Mistral AI como autor original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de este modelo en la informacion proporcionada.
- El tag `inference: false` sugiere que el repositorio no esta configurado para inferencia directa en la plataforma de Hugging Face.

## Enlaces

- Repositorio del mirror: https://huggingface.co/positron-ai/Ministral-3-3B-Instruct-2512
- Repositorio upstream: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Model card original preservada: `README.upstream.md` dentro del repositorio del mirror
- Revision upstream fijada: `b35d4dfe56c142746f54dbd64f579faab2744308`
