# VillanovaAI/Villanova2-15B-A3B

## Resumen

Villanova2-15B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por VillanovaAI, una organizacion centrada en modelos abiertos de raiz europea. Con 15.496.409.024 parametros totales y una arquitectura derivada de la familia Qwen3 Next (etiqueta `qwen3_next`), el modelo se posiciona como una alternativa de tamano medio con activacion dispersa, orientada a generacion de texto, conversacion y uso de herramientas (tool calling). Su licencia Apache 2.0 y su publicacion como fine-tune de un modelo base propio lo hacen atractivo para despliegues comerciales sin las restricciones habituales de otros modelos abiertos.

El modelo llega con soporte declarado para cinco idiomas (ingles, italiano, aleman, espanol y frances) segun las etiquetas del repositorio, lo que refuerza su enfoque europeo y multilingue. Incluye etiquetas de compatibilidad con endpoints y capacidades de conversacion, ademas de referencias a dos articulos en arXiv (2610.22086 y 2610.37058) que, presumiblemente, documentan el entrenamiento y la evaluacion del modelo, aunque su contenido no esta disponible en la informacion proporcionada.

La relevancia actual de Villanova2-15B-A3B radica en su combinacion de arquitectura MoE eficiente, licencia permisiva y soporte multilingue europeo, en un momento en el que los equipos buscan alternativas abiertas a los modelos propietarios para tareas de agentes y tool calling. El acceso esta restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones en la plataforma antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3 Next (etiqueta `qwen3_next`) |
| Parametros totales | 15.496.409.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se desconoce si hay GGUF oficial) |
| Idiomas soportados | Ingles, italiano, aleman, espanol, frances (segun etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Villanova2-15B-A3B emplea una arquitectura de mezcla de expertos (MoE) heredada de la familia Qwen3 Next, segun la etiqueta `qwen3_next` del repositorio. Esto implica un transformer con capas MoE en las que solo se activa un subconjunto de expertos por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano total. El numero de parametros activos por token no se especifica en la informacion disponible, aunque el sufijo "A3B" del nombre sugiere del orden de 3.000 millones de parametros activos, si bien este dato no esta confirmado en la ficha oficial.

El modelo es un fine-tune del checkpoint base VillanovaAI/Villanova2-15B-A3B-Base, orientado a conversacion y tool calling. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los dos articulos en arXiv referenciados (2610.22086 y 2610.37058) probablemente contienen estos detalles, pero su contenido no esta accesible en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en cinco idiomas: ingles, italiano, aleman, espanol y frances.
- Soporte de tool calling / function calling, segun las etiquetas del repositorio.
- Orientado a casos de uso conversacionales y de agentes, con etiquetas `chat`, `conversational` y `tool-calling`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructuras compatibles con la API de transformers.
- Capacidades de razonamiento y codigo: no confirmadas explicitamente en la informacion disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en espanol, frances, italiano, aleman e ingles, lo que lo hace adecuado para empresas europeas con clientela multilingue. Su soporte de tool calling permite integrarlo con sistemas de ticketing o CRM.
- Agentes de automatizacion con tool calling: al estar etiquetado como `tool-calling`, puede emplearse en pipelines de agentes que necesiten invocar APIs, consultar bases de datos o ejecutar acciones estructuradas en varios pasos.
- Asistentes internos para equipos multilingues: su cobertura de cinco idiomas europeos permite desplegar un unico modelo para asistencia documental o resumen de reuniones en distintos paises sin necesidad de multiples modelos.
- Generacion de codigo asistida en entornos de desarrollo: aunque no hay benchmarks publicados, el modelo puede integrarse en asistentes de codigo dentro de IDE o pipelines de CI/CD mediante tool calling para consultar documentacion o ejecutar tests.
- Procesamiento de documentacion tecnica y legal en varios idiomas: su licencia Apache 2.0 permite su uso comercial en la extraccion y resumen de documentos en entornos regulados, sin las restricciones de licencias no comerciales.
- Chatbots de soporte en productos SaaS: el modelo puede desplegarse detras de una API compatible con transformers y endpoints, gestionando conversaciones con contexto conversacional y derivando a herramientas externas cuando sea necesario.
- Prototipado rapido de aplicaciones de IA generativa: al ser un MoE de 15B totales con pesos en safetensors y licencia permisiva, es una opcion viable para equipos que quieran experimentar con un modelo abierto europeo sin comprometerse con licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 15.500 millones de parametros en precision FP16 requiere aproximadamente 31 GB de VRAM solo para los pesos, lo que coincide con el tamano del repositorio (31,0 GB). En cuantizacion de 8 bits, la huella se reduciria a unos 15-16 GB; en 4 bits, a unos 8-9 GB, aunque no se confirma la disponibilidad de pesos cuantizados oficiales.
- GPU recomendadas: para FP16, se necesitan GPUs con 40 GB o mas de VRAM (A100 40GB, A100 80GB, H100). Para cuantizaciones de 8 o 4 bits, podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que existan pesos cuantizados compatibles.
- Cabe en consumer GPU: probablemente en RTX 4090 o RTX 3090 si se dispone de cuantizacion de 4 u 8 bits, aunque no se confirma la existencia de pesos GGUF oficiales.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Villanova2-15B-A3B | 15.496.409.024 | no disponible | Apache 2.0 | Hugging Face (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa detallada con parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede ralentizar la adopcion en produccion.
- Sesgos conocidos: no se documentan en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datos de entrenamiento, pero no hay confirmacion oficial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se recomienda validacion humana en aplicaciones criticas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible y los idiomas soportados se limitan a cinco (ingles, italiano, aleman, espanol y frances), sin confirmacion de cobertura mas alla de estos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero es recomendable revisar los terminos del modelo base y de los articulos asociados.
- Caveats para produccion: al no haber benchmarks publicados ni datos de rendimiento, se recomienda realizar una evaluacion propia antes de desplegarlo en entornos de produccion. La ausencia de confirmacion sobre pesos cuantizados oficiales limita las opciones de despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Articulo arXiv 2610.22086: https://arxiv.org/abs/2610.22086
- Articulo arXiv 2610.37058: https://arxiv.org/abs/2610.37058
