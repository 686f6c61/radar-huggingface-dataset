# VADITYA307/quarks-base-0-1

## Resumen

Quarks Base 0.1 es un modelo de lenguaje de tipo base (no instruido) publicado por el usuario VADITYA307 en Hugging Face, orientado a generacion de codigo y entrenado desde cero con una arquitectura personalizada. Cuenta con aproximadamente 31,2 millones de parametros totales segun los metadatos del Hub y se distribuye en formato safetensors con un tamano de repositorio de unos 0,1 GB, lo que lo situa en la categoria de modelos muy pequenos, aptos para experimentacion y prototipado en entornos con recursos limitados.

El modelo se presenta como un proyecto de investigacion ("from-scratch", "custom-architecture", "base-model") mas que como un producto listo para produccion. Su relevancia actual es limitada pero util para quienes quieran estudiar arquitecturas alternativas a los transformers estandar, reproducir entrenamientos pequenos o disponer de una base sobre la que aplicar fine-tuning especifico de codigo. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La informacion publica disponible es escasa: no se detallan licencia, idiomas soportados, longitud de contexto ni datos de entrenamiento, por lo que varias especificaciones de esta ficha figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom-architecture), no especificada en detalle |
| Parametros totales | 31.190.408 (~31,2 M) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a FP16/BF16/INT8/INT4 no documentada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated) en Hugging Face |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se etiqueta como "from-scratch" y "custom-architecture", lo que indica que no parte de un checkpoint preentrenado de una familia conocida (Llama, Mistral, Qwen, etc.) sino de un diseno propio. Sin embargo, la model card no proporciona detalles sobre el tipo de bloque (transformer, SSM, hibrido u otro), el numero de capas, la dimension del modelo ni la cabeza de atencion. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; al tratarse de un "base-model", lo esperable es que no haya pasado por fases de instruccion o alineacion.

No hay informacion publica sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.). Dado el tamano (~31 M de parametros) y el enfoque de investigacion, es razonable asumir un entrenamiento de escala reducida, pero esto es una inferencia y no un dato confirmado por el autor.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Generacion de codigo: el modelo esta etiquetado con "code" y "code-generation", por lo que su entrenamiento se ha orientado, al menos parcialmente, a producir codigo.
- Modelo base: no se ha sometido a instruccion, por lo que no cabe esperar un comportamiento fiable de chat, seguimiento de instrucciones ni formato conversacional sin fine-tuning adicional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; un modelo base de este tamano no suele ofrecer estas capacidades de forma nativa.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponibles.

## Casos de uso

- Experimentacion academica con arquitecturas personalizadas: el modelo sirve como banco de pruebas para estudiar el comportamiento de un diseno propio "from-scratch" a escala pequena, comparando curvas de perdida y calidad de generacion frente a transformers estandar del mismo orden de parametros.
- Fine-tuning para autocompletado de codigo en dominios concretos: al ser un modelo base de ~31 M de parametros, puede ajustarse con datasets pequenos de un lenguaje o framework especifico (por ejemplo, scripts de configuracion o plantillas internas) para tareas de autocompletado muy acotadas.
- Prototipado de pipelines de generacion de texto en CPU: su reducido tamano (~0,1 GB en safetensors) permite cargarlo y ejecutarlo en maquinas sin GPU, lo que facilita pruebas de integracion de la libreria transformers o de servidores de inferencia ligeros.
- Educacion y docencia: util para ilustrar el ciclo completo de entrenamiento, publicacion y despliegue de un modelo de lenguaje, incluyendo el flujo de acceso gated en Hugging Face.
- Generacion de codigo de bajo riesgo en entornos de desarrollo interno: para sugerencias de fragmentos cortos en herramientas de edicion, siempre con revision humana, dado que no hay garantias de correccion ni de licencia clara.
- Base para investigacion en tecnicas de cuantizacion: al ser pequeno, permite medir el impacto de FP16, INT8 o INT4 en calidad de generacion con coste computacional minimo.
- Evaluacion comparativa de tokenizadores y arquitecturas: puede emplearse como referencia en estudios sobre eficiencia de tokenizacion en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,06 GB en FP32 (31,2 M x 4 bytes), ~0,03 GB en FP16/BF16 y ~0,015 GB en INT8. En la practica, el cuello de botella sera el overhead del runtime (PyTorch, transformers) mas que los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU sin problemas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en Raspberry Pi o portatiles sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch) es la via natural dado el formato safetensors; llama.cpp, Ollama, vLLM o TGI requeririan conversion o soporte especifico de la arquitectura personalizada, que no esta documentado.
- Latencia y throughput estimados: no disponibles. Con 31 M de parametros, en CPU moderna se esperan decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quarks Base 0.1 | ~31,2 M | No disponible | No disponible | Gated en HF | Arquitectura personalizada, base model |
| GPT-2 small | 124 M | 1024 tokens | MIT | Abierto | Referencia clasica de modelos pequenos |
| TinyLlama 1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Abierto | Modelo pequeno instruido, muy usado |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Abierto | Alternativa moderna de ~135 M |
| CodeParrot small | 110 M | 1024 tokens | Apache 2.0 | Abierto | Orientado a generacion de codigo |

Quarks Base 0.1 es entre 3 y 35 veces mas pequeno que las alternativas de la tabla, lo que reduce drasticamente su calidad esperada en generacion de codigo y texto. Su principal diferencia es la arquitectura propia y el caracter de investigacion; sus desventajas son la ausencia de licencia declarada, el acceso restringido y la falta de documentacion sobre contexto e idiomas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso, lo que impide determinar si el uso comercial esta permitido. En produccion, esto es un bloqueo legal.
- Acceso gated: es necesario aceptar condiciones en Hugging Face; no es un modelo de descarga inmediata.
- Modelo base sin alineacion: no sigue instrucciones de forma fiable, no tiene formato de chat y puede generar texto incoherente o repetitivo.
- Riesgo de alucinacion elevado: con ~31 M de parametros y sin datos de entrenamiento publicados, la probabilidad de generar codigo incorrecto o texto factualmente falso es alta.
- Contexto desconocido: no se documenta la longitud maxima de secuencia, por lo que no se puede planificar su uso en tareas que requieran ventanas largas.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de calidad en castellano.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o dominio.
- Documentacion insuficiente para produccion: faltan detalles de arquitectura, tokenizador, datos y evaluaciones; se recomienda tratarlo como material de investigacion y no como componente de sistemas en produccion sin validacion exhaustiva.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/VADITYA307/quarks-base-0-1
- DOI asociado: doi:10.57967/hf/11807
