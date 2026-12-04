# orcarouter/ERNIE-5.5-Flash-Base-abliterated-GGUF

## Resumen

ERNIE-5.5-Flash-Base-abliterated-GGUF es una cuantizacion GGUF del modelo base Baidu ERNIE-5.5-Flash-Base-BF16, publicada por el usuario orcarouter. Se trata de una variante "abliterated": se han aplicado tecnicas de ablacion de direcciones de rechazo en el espacio de activaciones para reducir el comportamiento de negativa del modelo, orientada a usos de investigacion y generacion de texto sin restricciones de contenido. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 286.245.712.210 parametros totales, disenado por Baidu como modelo base (no instruido) para ingles y chino.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE de escala muy grande (del orden de 286 mil millones de parametros), una ventana de contexto no documentada en la informacion disponible y una publicacion en formato GGUF lista para llama.cpp, lo que permite ejecucion local con tecnicas de offloading. Al ser un modelo base, no incorpora alineamiento por RLHF ni formato de chat nativo, por lo que su uso requiere prompting de completado o fine-tuning posterior.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face. La licencia es la ernie-5.5-flash-base-model-license-v1.0, de tipo "other", lo que obliga a revisar los terminos antes de cualquier uso comercial. El repo ocupa 425,8 GB y acumula 456 descargas y 23 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repo; detalles de capas y atencion no disponibles |
| Parametros totales | 286.245.712.210 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precision (tag "mixed-precision"); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | ernie-5.5-flash-base-model-license-v1.0 (tipo "other") |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en BF16 safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 425,8 GB |
| Modelo base | baidu/ERNIE-5.5-Flash-Base-BF16 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es un transformer de mezcla de expertos (MoE) de Baidu, con 286.245.712.210 parametros totales. No se dispone del numero de parametros activos por token, del numero de expertos, de la dimension oculta ni del numero de capas. El tag "base-model" indica que se trata de un modelo preentrenado sin instruccion, sin RLHF ni DPO documentados en la informacion proporcionada. Tampoco se detalla el volumen de tokens de entrenamiento ni la composicion del dataset, mas alla de los idiomas declarados (ingles y chino).

La innovacion principal de esta publicacion concreta es la ablacion ("abliterated"), una tecnica de edicion de pesos que identifica direcciones en el espacio de activaciones asociadas a respuestas de rechazo y las proyecta fuera, reduciendo la tasa de negativas del modelo sin reentrenamiento completo. La version publicada por orcarouter aplica cuantizacion GGUF con mezcla de precision, lo que implica que distintas capas o tensores usan niveles de cuantizacion diferentes para equilibrar tamano y fidelidad. No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto por completado: al ser un modelo base, funciona mejor con prompts de continuacion que con instrucciones conversacionales.
- Razonamiento y conocimiento general: herencia del preentrenamiento de ERNIE-5.5-Flash-Base, con cobertura fuerte de ingles y chino.
- Capacidad multilingue limitada a ingles y chino segun los tags del repositorio; no se declaran otros idiomas.
- Ejecucion local mediante llama.cpp, con soporte de offloading a CPU/RAM para modelos de gran tamano.
- Comportamiento "uncensored": la ablacion reduce las negativas, lo que facilita completados sobre temas que un modelo alineado rechazaria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- No se documenta soporte nativo de plantilla de chat; requiere definir el formato de prompt manualmente.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion afecta a la tasa de rechazo y a la calidad de las respuestas, comparandolo con el modelo base original en BF16.
- Generacion de datos sinteticos para fine-tuning: al ser un modelo base sin alineamiento, puede producir continuaciones diversas utiles para aumentar datasets de entrenamiento en ingles y chino.
- Experimentacion local con modelos MoE de gran escala: el formato GGUF y llama.cpp permiten probar tecnicas de offloading y medir el rendimiento en hardware de consumo o estaciones de trabajo.
- Completado de texto tecnico y literario: el modo de completado encaja en tareas de autocompletado de documentos largos donde no se requiere formato conversacional.
- Analisis de sesgos y contenido: util para auditar que tipo de contenido emerge de un modelo base sin filtros, en el marco de estudios de seguridad.
- Fine-tuning especifico de dominio: partir de un modelo base abliterated como inicializacion para tareas donde el modelo original rechaza sistematicamente el dominio (por ejemplo, narrativa de ficcion con violencia).
- Evaluacion comparativa de cuantizaciones: el repo sirve para medir la perdida de calidad de la mezcla de precision frente al BF16 original en tareas de perplejidad y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con 286,2 mil millones de parametros, incluso a 4 bits se necesitan aproximadamente 143 GB solo para los pesos; a 8 bits, unos 286 GB. El repo de 425,8 GB sugiere una mezcla de precisiones que en la practica exige un servidor con gran cantidad de RAM o VRAM.
- No cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB, RTX 3090 con 24 GB) sin offloading masivo a RAM del sistema.
- GPU recomendadas para inferencia completa: multiples A100 80 GB, H100 80 GB o H200; se requiere un pool de al menos 2-4 GPU de 80 GB segun la cuantizacion efectiva.
- Despliegue: llama.cpp es el runtime soportado por el formato GGUF; vLLM y TGI no aceptan GGUF de forma nativa sin conversion. Ollama podria servir el modelo si se publica en su registro, pero no consta.
- Latencia y throughput: no disponibles. Con offloading a RAM, la velocidad estara limitada por el ancho de banda de memoria del sistema y sera del orden de pocos tokens por segundo.
- Almacenamiento: se necesitan al menos 426 GB libres para descargar el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| orcarouter/ERNIE-5.5-Flash-Base-abliterated-GGUF | 286,2 B (MoE) | no disponible | ernie-5.5-flash-base-model-license-v1.0 | GGUF | Gated |
| baidu/ERNIE-5.5-Flash-Base-BF16 (modelo base) | 286,2 B (MoE) | no disponible | ernie-5.5-flash-base-model-license-v1.0 | safetensors BF16 | No disponible en la informacion |
| orcarouter/Qwen3.8-27B-Uncensored | 27 B (aproximado por nombre) | 262K (segun ficha de Ollama) | no disponible | no disponible | Servido via OrcaRouter |

La comparativa con alternativas de la misma categoria (MoE de gran escala abliterated) no esta disponible en la informacion proporcionada. El modelo Qwen3.8-27B-Uncensored de orcarouter se incluye como referencia de otro producto del mismo publicador, pero difiere en escala y en contexto documentado.

## Limitaciones y advertencias

- Modelo base: no esta instruido ni alineado; las respuestas pueden ser incoherentes en formato conversacional y requieren prompting cuidadoso.
- La ablacion reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion elevado, especialmente en tareas de hechos y en idiomas distintos del ingles y el chino.
- Idiomas limitados a en y zh segun los tags; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia "other" (ernie-5.5-flash-base-model-license-v1.0): es imprescindible revisar los terminos de Baidu antes de cualquier uso comercial; la licencia del modelo base puede imponer restricciones adicionales a la redistribucion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la automatizacion de descargas y el uso en pipelines.
- Requisitos de hardware extremos: 425,8 GB de almacenamiento y un minimo de ~143 GB de memoria para pesos a 4 bits; no apto para equipos de consumo.
- No se documentan parametros activos, contexto ni niveles de cuantizacion concretos, lo que dificulta el dimensionamiento preciso de infraestructura.
- La mezcla de precision puede introducir degradaciones no uniformes; se recomienda validar con perplejidad frente al BF16 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/ERNIE-5.5-Flash-Base-abliterated-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base-BF16
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentacion): https://docs.orcarouter.ai/introduction
- OrcaRouter (obtencion de API key): https://docs.orcarouter.ai/getting-started/get-api-key
- OrcaRouter Qwen3.8-27B-Uncensored en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
