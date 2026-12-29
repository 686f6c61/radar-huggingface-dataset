# zelusmeetai/Ametrine-8B-Q4_0-GGUF

## Resumen
Ametrine-8B-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo base Ametrine-8B publicado por 0xA50C1A1, realizada por el usuario zelusmeetai. El artefacto contiene 8.489.553.920 parametros de pesos completos segun los metadatos del Hub y un unico fichero de 4.784.245.312 bytes (4,8 GB en el repositorio), pensado para inferencia con llama.cpp.

La razon de existir de esta cuantizacion es tecnica: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas automaticas de GPU del autor requieren bloques de pesos homogeneos en Q4_0, y los GGUF publicados del modelo base mezclan otros tipos de cuantizacion. Esta version fuerza Q4_0 en todos los bloques cuantizables para garantizar compatibilidad con esos caminos de ejecucion.

Es relevante ahora por su enfoque en despliegue on-device y en aceleradores heterogeneos, aunque el modelo apenas tiene traccion en el Hub (0 descargas, 0 likes en el momento de la consulta) y la informacion publicada sobre arquitectura, entrenamiento y evaluaciones es minima.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ametrine-8B; la model card no detalla la arquitectura) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Ametrine-8B-Q4_0.gguf`, 4.784.245.312 bytes) |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura del modelo base Ametrine-8B ni su proceso de entrenamiento: no se indica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo RLHF o DPO. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico documentado es el proceso de cuantizacion: se parte de `0xA50C1A1_Ametrine-8B-Q8_0.gguf` del repositorio bartowski/0xA50C1A1_Ametrine-8B-GGUF (commit `4b533ad307ad7be3da180ae8af8a56c12e09d83d`, SHA-256 `f7f30ada19e0f6bc77c56c69da0ed33d8494a194c755dc238ec8d7c896e48e40`) y se ejecuta `llama-quantize --allow-requantize --pure` con la herramienta de llama.cpp release b13368 para obtener un Q4_0 homogeneo. La etiqueta `imatrix` aparece en los tags del Hub, aunque la model card no describe el uso de una matriz de importancia en el comando.

## Capacidades
- Generacion de texto conversacional: el tag del Hub incluye `conversational` y la cuantizacion procede de un modelo afinado para dialogo.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el artefacto puede servirse mediante endpoints compatibles con llama.cpp.
- Ejecucion on-device: los tags `on-device`, `llama.cpp` y `q4_0` indican que el fichero esta pensado para inferencia local y para el backend NPU Qualcomm Hexagon.
- Razonamiento, codigo, matematicas y vision: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, audio, vision): no disponible.

## Casos de uso
- Inferencia local en portatiles y equipos de sobremesa: al ser un GGUF Q4_0 de 8,5 mil millones de parametros y 4,8 GB, puede cargarse con llama.cpp en memoria unificada o en GPU consumer, lo que permite ejecutar un asistente conversacional sin conexion.
- Despliegue en dispositivos con NPU Qualcomm Hexagon: es el caso de uso que motivo la cuantizacion; los bloques Q4_0 puros son el requisito del backend Hexagon de llama.cpp, por lo que el modelo sirve para prototipos en moviles o SoC Snapdragon.
- Validacion de pipelines de cuantizacion: al ser un Q4_0 puro y reempaquetable, resulta util como referencia para comparar calidad frente a mezclas de tipos (Q4_K_M, Q4_0_4_4, etc.) y para pruebas de regresion de llama.cpp.
- Servidor de chat ligero autoalojado: mediante `llama-server` con `endpoints_compatible` activo, puede exponer una API conversacional para equipos con un solo acelerador de gama media y sin requisitos de alta concurrencia.
- Prototipado de asistentes integrados: por su tamano cabe en imagenes de contenedor pequenas y en flujos de CI que necesitan un modelo conversacional rapido para pruebas de integracion, sin depender de pesos de mayor precision.
- Evaluacion de calidad tras cuantizacion: permite medir la perdida de calidad entre Q8_0 (origen) y Q4_0 (destino) en la tarea concreta del usuario, algo relevante antes de adoptar Q4_0 en produccion.
- Base para fine-tuning ligero o pruebas A/B de prompts: el fichero conversacional puede emplearse para iterar plantillas de chat y comparar respuestas antes de pasar a un modelo de mayor precision.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero pesa 4.784.245.312 bytes (4,46 GiB); con overhead de contexto y cache KV se situa en torno a 5-6 GB, dependiendo de la longitud de contexto elegida (valor no documentado).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPUs con 6-8 GB o mas (clase RTX 4060 Ti / RTX 4080 / A10), aunque no hay datos del autor.
- Cabe en GPU consumer: si, previsiblemente en cualquier tarjeta con 6-8 GB de VRAM o superior; confirmacion no disponible.
- Opciones de despliegue: llama.cpp (autor declarado), llama-server y endpoints compatibles; backend NPU Qualcomm Hexagon de llama.cpp; otras herramientas GGUF (Ollama, LM Studio, TGI) no estan documentadas para este fichero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/Ametrine-8B-Q4_0-GGUF | 8,49 B | no disponible | Q4_0 puro GGUF | Apache-2.0 | Hugging Face (repo propio) |
| 0xA50C1A1/Ametrine-8B | no disponible | no disponible | pesos completos (formato no indicado) | Apache-2.0 | Hugging Face (base) |
| bartowski/0xA50C1A1_Ametrine-8B-GGUF | no disponible | no disponible | Q8_0 y otras mezclas | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Informacion tecnica escasa: no se documentan contexto, idiomas, arquitectura ni evaluaciones, por lo que no es posible valorar la calidad del modelo a partir de esta ficha.
- Sesgos conocidos: no disponibles; al no publicarse detalles del dataset de entrenamiento no se puede estimar su comportamiento fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion: no disponible; como cualquier modelo conversacional cuantizado, puede generar contenido incorrecto, agravado por la cuantizacion a 4 bits, aunque no hay mediciones publicadas.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; conviene revisar la licencia del modelo base y de los datos asociados.
- Traccion nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion externa.
- Reempaquetado por terceros: el fichero proviene de una nueva cuantizacion (Q8_0 a Q4_0) realizada con `llama-quantize --pure`; no hay pruebas de equivalencia numerica ni trazabilidad de calidad.
- Compatibilidad verificada solo para el caso del autor: la model card menciona el backend Hexagon y pruebas de GPU, pero no un listado completo de versiones de llama.cpp soportadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zelusmeetai/Ametrine-8B-Q4_0-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ametrine-8B
- GGUF de origen (bartowski): https://huggingface.co/bartowski/0xA50C1A1_Ametrine-8B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
