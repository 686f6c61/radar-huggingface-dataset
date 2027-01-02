# Vecburn/VecitAI-V1-Mini

## Resumen

VecitAI-V1-Mini es un modelo de generacion de texto desarrollado por Vecburn, orientado a la interpretacion de resultados de ensayos de encendido en caliente (hot-fire) de motores cohete. Su proposito declarado es explicar en lenguaje llano esos resultados y sugerir que comprobar a continuacion, operando de forma totalmente offline y con permisos de solo lectura sobre los datos de ensayo. El modelo se distribuye bajo licencia Apache 2.0 y esta publicado en Hugging Face dentro de la libreria transformers con pesos en safetensors.

Con 99.011.328 parametros (aproximadamente 99 millones) y un tamano de repositorio de 0,4 GB, se trata de un modelo pequeno de la familia llama, disenado para ejecutarse en entornos locales sin conexion a internet. Su enfoque es de nicho: no es un asistente generalista, sino una herramienta conversacional especializada en analisis de datos de ensayos de propulsion.

Es relevante ahora porque los equipos de propulsion necesitan asistencia automatizada que no exfiltre datos sensibles de ensayos a servicios en la nube. Un modelo de ~99 M de parametros con licencia permisiva y despliegue local ofrece una alternativa de bajo coste de inferencia para ese caso concreto, aunque su reducido tamano y su domain-specific training implican limitaciones importantes fuera de ese ambito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia llama, segun tags) |
| Parametros totales | 99.011.328 (aprox. 99 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors, sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia llama, segun las etiquetas del Hub, con un total de 99.011.328 parametros. No se dispone de informacion publica sobre el numero de capas, dimensiones de atencion, cabezas, ni sobre el tamano de vocabulario. Tampoco se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion del corpus o si se aplicaron fases de RLHF o DPO.

La model card describe el proposito del sistema pero no detalla innovaciones tecnicas. Se indica que el modelo forma parte de un producto mayor de Vecburn que combina comprobaciones fisicas, patrones de fallo conocidos y comparacion con un ensayo normal; el modelo actua como capa de explicacion en lenguaje natural sobre esa salida estructurada, pero no se especifica si esos componentes estan integrados en los pesos o residen en el software cliente. El funcionamiento declarado es offline y de solo lectura sobre los datos de ensayo.

## Capacidades

- Generacion de texto conversacional en ingles orientada a explicar resultados de algun tipo de datos tecnicos (en concreto, ensayos hot-fire).
- Sugerencia de pasos de verificacion o comprobacion ("que comprobar a continuacion") a partir de los datos de ensayo.
- Capacidad declarada de leer datos de ensayo sin modificarlos (solo lectura).
- Ejecucion completamente offline, sin llamadas a servicios remotos.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni decodificacion especulativa.
- No se documenta soporte de codigo, matematicas ni generacion estructurada.

## Casos de uso

- Revision post-ensayo de motores cohete: el modelo recibe el resumen de un ensayo hot-fire y genera una explicacion en lenguaje llano de las anomalias detectadas, permitiendo que ingenieros no especializados en analisis de senales comprendan el estado del motor.
- Generacion de listas de comprobacion tras un fallo: dado un resultado anomalo, el modelo propone que componentes o subsistemas inspeccionar antes del siguiente ensayo, actuando como apoyo a la toma de decisiones del equipo de propulsion.
- Apoyo a la documentacion de informes: transformar salidas tecnicas estructuradas (provenientes de las comprobaciones fisicas de Vecburn) en parrafos redactados para incluir en informes internos o comunicaciones a direccion.
- Operacion en entornos air-gapped: instalado en el equipo de la sala de control sin conectividad externa, permite asistencia conversacional sin exponer datos sensibles de ensayos a servicios en la nube.
- Prototipo de interfaz conversacional interna: con ~99 M de parametros y 0,4 GB de pesos, sirve como base para construir un chatbot de soporte interno en la plataforma Vecburn (website/chat/demo declarados por el autor).
- Investigacion sobre modelos de dominio especifico: como ejemplo de ajuste de un transformer pequeno a una tarea vertical (analisis de ensayos), util para estudios sobre especializacion frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas del dominio de propulsion. Tampoco se proporcionan comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,45 GB solo para pesos (99 M x 4 bytes) mas overhead de activaciones y cache KV; en fp16/bf16, aproximadamente 0,22 GB.
- Cualquier GPU consumer moderna puede ejecutar el modelo: RTX 3060, RTX 4060, RTX 4090, etc., con margen amplio. Tambien es viable en CPU.
- GPU de centro de datos (A100, H100) no son necesarias; el modelo queda muy infrautilizado en ellas.
- Longitud de contexto no disponible: no se puede estimar el consumo de cache KV ni la memoria maxima requerida a contextos largos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag del Hub) y endpoints compatibles. No se ha publicado version GGUF, por lo que el despliegue en llama.cpp u Ollama requeriria conversion manual desde safetensors.
- Latencia y throughput: no disponibles. Por tamano, se espera inferencia subsegundo por token en GPU consumer, pero es una estimacion no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| VecitAI-V1-Mini (Vecburn) | ~99 M | no disponible | Apache-2.0 | Ensayos hot-fire de motores cohete | Hugging Face (145 descargas, 2 likes) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados para establecer una comparativa cuantitativa con alternativas de la misma categoria o tamano. La model card no cita modelos de referencia ni resultados frente a otros sistemas.

## Limitaciones y advertencias

- Tamano reducido (~99 M de parametros): la capacidad general de razonamiento, conocimiento factual y generacion de codigo sera muy limitada en comparacion con modelos de miles de millones de parametros.
- Dominio muy restringido: la model card define el modelo para explicar ensayos hot-fire. Su utilidad fuera de ese caso no esta documentada y no se recomienda como asistente generalista.
- Riesgo de alucinacion: con un modelo pequeno y sin benchmarks publicados, no hay garantia de precision en las explicaciones ni en las sugerencias de comprobacion; las salidas deberian ser validadas por ingenieros.
- Solo ingles documentado: no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible: se desconoce la ventana maxima y, por tanto, cuanta informacion de ensayo puede procesar en una sola interaccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones estandar de atribucion y reproduccion de la licencia; no se indica ningun uso adicional prohibido.
- Solo lectura: la model card afirma que el modelo lee datos de ensayo pero no los modifica, lo que debe tenerse en cuenta al integrarlo en flujos automaticos.
- Marca registrada: Vecburn y VecitAI son marcas de Vecburn segun la propia model card, lo que puede afectar a la redistribucion con nombre cambiado.
- Advertencia operativa: el modelo no sustituye las comprobaciones fisicas, patrones de fallo conocidos ni la comparacion con ensayos de referencia que menciona el producto Vecburn; es una capa de explicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vecburn/VecitAI-V1-Mini
- Website: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
- Banner (imagen): https://i.ibb.co/5hXYkLjv/banner.png
