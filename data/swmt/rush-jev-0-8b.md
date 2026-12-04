# swmt/Rush-Jev-0.8B

## Resumen

Rush-Jev-0.8B es un modelo de 0,8 mil millones de parametros especializado en "speech-to-decision": recibe audio de entrada y produce una decision discreta de 10 clases. Forma parte de la familia Rush, desarrollada por el autor swmt, y se apoya en el backbone de texto Qwen3.5-0.8B, que permanece congelado durante el entrenamiento. No es un modelo de dialogo hablado full-duplex, sino un clasificador de decisiones sobre senal de voz pensado para despliegue en el borde (edge).

El modelo utiliza una tecnica denominada residual DualFFN para proyectar las representaciones de audio hacia el espacio del backbone de texto congelado y, a partir de ahi, emitir la decision de 10 vias. La relevancia actual del proyecto radica en su objetivo de latencia: el autor reporta una latencia P50 de 137,3 ms para las diez decisiones sobre una RTX 4090 de consumo, con una precision del 96,35% y un consumo de 2,68 GB.

Es importante senalar que esta ficha describe un modelo cuyo nombre publico esta reservado pero cuyos pesos entrenados aun no se han subido a Hugging Face. Toda la informacion tecnica procede de la model card y de las mediciones del verificador del proyecto, que el propio autor indica que deben reproducirse de forma independiente. El codigo esta disponible en el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residual DualFFN sobre backbone de texto Qwen3.5-0.8B congelado (speech-to-decision) |
| Parametros totales | 0,8B (backbone base); parametros del adaptador de audio no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos aun no publicados) |

## Arquitectura y entrenamiento

La arquitectura combina un front-end de audio con un backbone de texto Qwen3.5-0.8B que se mantiene congelado. La innovacion declarada es el modulo residual DualFFN, que actua como puente entre las representaciones acusticas y el espacio latente del modelo de texto, y que finalmente produce una salida de decision de 10 clases. Al congelar el backbone, el entrenamiento se concentra en el adaptador de audio y en las capas de proyeccion, lo que reduce el coste computacional y facilita el despliegue en dispositivos de borde.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. El autor tampoco detalla el esquema de entrenamiento del modulo DualFFN mas alla de su caracter residual.

## Capacidades

- Clasificacion de audio en 10 clases de decision (speech-to-decision), no generacion de texto libre.
- Procesamiento de entrada de voz en ingles y chino.
- Inferencia de baja latencia orientada a despliegue en el borde.
- Integracion sobre un backbone de texto congelado, lo que preserva las representaciones linguisticas de Qwen3.5-0.8B.
- No es un modelo de dialogo hablado full-duplex; el autor lo distingue explicitamente de Rush-0.3B y Rush-0.8B.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues adicionales: no disponibles (solo en y zh declarados).
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Clasificacion de intenciones por voz en asistentes de borde: el modelo mapea el audio a una de 10 decisiones, lo que permite activar acciones concretas en dispositivos con recursos limitados sin enviar el audio a la nube.
- Enrutamiento de comandos en interfaces de voz: con una latencia P50 de 137,3 ms en RTX 4090, resulta adecuado para interacciones donde la respuesta debe percibirse como inmediata.
- Deteccion de eventos acusticos discretos: las 10 clases pueden entrenarse para distinguir categorias de sonido relevantes en un entorno controlado (por ejemplo, estados de una maquina o senales de alerta).
- Preprocesado de pipelines de dialogo hablado: al ser un modulo de decision, puede actuar como primera etapa que filtra o etiqueta el audio antes de pasarlo a un modelo full-duplex de la familia Rush.
- Despliegue en dispositivos de borde con presupuesto de memoria ajustado: el consumo reportado de 2,68 GB encaja en GPUs de consumo y en plataformas embebidas con aceleracion adecuada.
- Prototipado rapido de sistemas de decision por voz en investigacion: el codigo abierto en GitHub y la licencia Apache 2.0 permiten reproducir y extender el enfoque residual DualFFN.
- Aplicaciones bilingues ingles-chino: el soporte declarado de ambos idiomas permite usarlo en entornos de atencion o comandos en esas dos lenguas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Precision de 10 vias | 96,35% | Medicion del verificador del proyecto |
| Latencia P50 (10 decisiones) | 137,3 ms | RTX 4090 de consumo |
| Memoria | 2,68 GB | RTX 4090 de consumo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son mediciones del verificador del proyecto y el autor indica que deben reproducirse de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,68 GB segun la medicion del proyecto en RTX 4090.
- GPU recomendadas: RTX 4090 de consumo (medicion reportada); el resto de GPU no esta especificado.
- Cabe en GPU de consumo: si, segun el consumo de 2,68 GB reportado; no se detallan modelos concretos mas alla de la RTX 4090.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: latencia P50 de 137,3 ms para las diez decisiones; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Estado | Licencia |
|---|---|---|---|---|
| Rush-Jev-0.8B | Speech-to-decision | 0,8B | Nombre reservado; pesos pendientes | Apache 2.0 |
| Rush-Jev-0.3B | Speech-to-decision | 0,3B | Nombre reservado; pesos pendientes | no disponible |
| Rush-0.3B | Full-duplex speech | 0,3B | v0.1.0 lead | no disponible |
| Rush-0.8B | Full-duplex speech | 0,8B | Nombre reservado; pesos pendientes | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Las alternativas externas de la misma categoria (clasificacion de audio de baja latencia sobre backbone de texto) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Los pesos entrenados no estan subidos a Hugging Face; el modelo no es utilizable en produccion en el momento de redactar esta ficha.
- Las metricas de latencia, precision y memoria proceden del verificador del proyecto y no han sido reproducidas de forma independiente.
- El modelo no es un sustituto directo de los modelos full-duplex Rush-0.3B o Rush-0.8B; su tarea es la decision discreta, no el dialogo hablado.
- Solo se declaran los idiomas ingles y chino; el rendimiento en otros idiomas no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion (limitado por ser un clasificador de 10 clases) ni sobre el dominio de entrenamiento del audio.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar tambien la licencia del modelo base Qwen3.5-0.8B, tambien Apache 2.0.
- No se detallan requisitos de formato de pesos, cuantizacion ni herramientas de despliegue, lo que limita la planificacion de una integracion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-Jev-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo: https://github.com/Shiyao-Huang/rush
- Coleccion de la familia Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-Jev-0.3B: https://huggingface.co/swmt/Rush-Jev-0.3B
