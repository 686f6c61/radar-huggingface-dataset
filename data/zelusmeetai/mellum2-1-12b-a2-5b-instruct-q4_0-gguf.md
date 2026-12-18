# zelusmeetai/Mellum2.1-12B-A2.5B-Instruct-Q4_0-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Instruct-Q4_0-GGUF es una cuantizacion en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, publicada por el usuario zelusmeetai. Se trata de un modelo de lenguaje conversacional de arquitectura Mixture of Experts (MoE) con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun se deduce del sufijo A2.5B del nombre. El modelo base ha sido desarrollado por JetBrains y esta distribuido bajo licencia Apache-2.0.

La particularidad de esta publicacion es que mantiene todos los pesos cuantizables en un unico tipo Q4_0 puro, en lugar de mezclar tipos de cuantizacion como hacen los GGUF habituales. El autor indica que el backend Qualcomm Hexagon (NPU) de llama.cpp y su test automatico de GPU requieren bloques de pesos Q4_0 puros, por lo que esta variante esta pensada para despliegue on-device y ejecucion en NPU.

El repositorio ocupa 6,9 GB e incluye un unico fichero de 6.852.594.560 bytes con hash SHA-256 verificado. Es relevante ahora porque facilita la ejecucion local de un modelo MoE de 12B en hardware con memoria limitada, incluyendo aceleradores NPU que exigen formatos de cuantizacion homogeneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el sufijo A2.5B del nombre; detalles internos no disponibles |
| Parametros totales | 12.149.923.072 |
| Parametros activos | ~2.500 millones (inferido del sufijo A2.5B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos cuantizables en Q4_0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico, 6.852.594.560 bytes) |
| Libreria | gguf / llama.cpp |
| Modelo base | JetBrains/Mellum2.1-12B-A2.5B-Instruct |
| Relacion con el modelo base | Cuantizado (base_model_relation: quantized) |
| Tamano del repositorio | 6,9 GB |
| SHA-256 del fichero | e4d369cdbdf4a8604caeedc88facb47112b93e66a8d897aa68f98dfbe7c955bc |
| Metodo de cuantizacion | llama-quantize de llama.cpp release b13368 con `--allow-requantize --pure` |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; solo documenta el proceso de cuantizacion. Se sabe que el modelo base es JetBrains/Mellum2.1-12B-A2.5B-Instruct, un modelo conversacional de tipo Mixture of Experts con 12.149.923.072 parametros totales y, por la nomenclatura A2.5B, del orden de 2.500 millones de parametros activos por token. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas concretas.

El proceso de generacion de esta variante parte del GGUF Q4_0 de bartowski/Mellum2.1-12B-A2.5B-Instruct-GGUF (commit cb1e1bfdce9d7d92d2604f6fd639004d10c84419, SHA-256 d39e4ce95a2a60c1f32b07e31d28781429642b3c6a27867a6c9bf25a4b95ba54) y se re-cuantiza con la herramienta llama-quantize de llama.cpp (release b13368) usando los flags `--allow-requantize --pure` y tipo Q4_0. El objetivo es eliminar los tipos de cuantizacion mezclados presentes en los GGUF publicados y obtener bloques homogeneos Q4_0 que el backend Qualcomm Hexagon (NPU) y el test automatico de GPU de llama.cpp pueden consumir.

## Capacidades

- Generacion de texto conversacional: el sufijo Instruct y el tag conversational indican que el modelo esta ajustado para seguir instrucciones en dialogos multi-turno.
- Razonamiento y generacion de codigo: el modelo base procede de JetBrains, lo que sugiere orientacion a tareas de programacion, aunque la model card no lo detalla.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion on-device: disenado para despliegue local y en NPU Qualcomm Hexagon gracias a la cuantizacion Q4_0 pura.

## Casos de uso

- Inferencia local en portatiles con NPU Qualcomm: el formato Q4_0 puro permite ejecutar el modelo en el backend Hexagon de llama.cpp, aprovechando la NPU del dispositivo para reducir consumo energetico y latencia en aplicaciones de escritorio.
- Asistentes conversacionales on-device: con 12,1B parametros totales y unos 2,5B activos, el modelo cabe en memoria de un equipo de gama alta y puede gestionar conversaciones multi-turno sin conexion a la nube.
- Generacion y asistencia de codigo en IDE local: dado el origen JetBrains del modelo base, es adecuado para autocompletado y explicacion de codigo en entornos de desarrollo que no pueden enviar codigo a servicios externos.
- Prototipado rapido con llama.cpp: el fichero GGUF unico se carga directamente con llama.cpp, Ollama o servidores compatibles, lo que simplifica pruebas de concepto y evaluaciones comparativas.
- Despliegue en edge computing y dispositivos embebidos con aceleracion NPU: la homogeneidad de bloques Q4_0 evita conversiones adicionales en pipelines de cuantizacion para hardware especifico.
- Evaluacion de cuantizacion para investigacion: sirve como referencia para medir el impacto de la cuantizacion Q4_0 pura frente a cuantizaciones mixtas en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para el fichero Q4_0 de 6,85 GB, mas overhead de contexto KV; con contexto largo la VRAM necesaria puede superar los 8 GB.
- GPU recomendadas: no hay datos especificos; por tamano, el modelo cabe en GPU consumer de 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4080) y en GPU de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para contextos cortos.
- NPU: disenado especificamente para el backend Qualcomm Hexagon de llama.cpp.
- Opciones de despliegue: llama.cpp (principal, con soporte NPU Hexagon), Ollama y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct-Q4_0-GGUF (esta ficha) | 12,1B totales / ~2,5B activos | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantizacion pura para NPU Hexagon |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | 12,1B totales / ~2,5B activos | no disponible | safetensors (base) | Apache-2.0 | Modelo base sin cuantizar |
| bartowski/Mellum2.1-12B-A2.5B-Instruct-GGUF | 12,1B totales / ~2,5B activos | no disponible | GGUF con tipos mixtos | Apache-2.0 | Fuente de esta cuantizacion |
| Otros MoE de ~12B (p. ej. Mixtral 8x7B) | 46,7B totales / ~12,9B activos | 32K | GGUF, safetensors | Apache-2.0 | Mayor tamano y coste de inferencia |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada; solo se dispone de datos del ecosistema Mellum2.1.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido incorrecto.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar su comportamiento en contextos largos o en idiomas distintos del ingles.
- La cuantizacion Q4_0 introduce perdida de precision frente al modelo base en safetensors; no hay datos publicados sobre la degradacion de calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; el fichero LICENSE incluido es el texto canonico de Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del fichero mas alla del SHA-256 publicado.
- El uso del backend NPU Hexagon requiere versiones especificas de llama.cpp (release b13368 o posterior) y hardware Qualcomm compatible.
- Al ser una re-cuantizacion de una cuantizacion previa (doble cuantizacion), puede acumular mas error que una cuantizacion directa desde el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Mellum2.1-12B-A2.5B-Instruct-Q4_0-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Mellum2.1-12B-A2.5B-Instruct-GGUF
- llama.cpp (repositorio y releases): https://github.com/ggml-org/llama.cpp
