# sachin-uel/retail-cleaner-llama3.2-3b-gguf

## Resumen

`retail-cleaner-llama3.2-3b-gguf` es una distribucion en formato GGUF de un ajuste fino LoRA sobre Llama 3.2 3B Instruct, publicado por el usuario sachin-uel. El modelo esta especializado en una tarea concreta: convertir titulos de producto de retail, habitualmente desordenados y con ruido, en JSON estructurado con los campos brand, product, size y category. La version GGUF incluida en este repositorio usa cuantizacion de 4 bits (Q4_K_M) y esta pensada para ejecucion en CPU con llama.cpp.

El ajuste base (retail-cleaner-llama3.2-3b-lora) se entreno con Unsloth y se convirtio a GGUF con la misma herramienta. El repositorio ocupa 4,0 GB e incluye un Modelfile para Ollama, lo que facilita su despliegue local sin GPU. Con 3.212.749.888 parametros, el modelo es pequeno y encaja en equipos de consumo.

Su relevancia es practica: demuestra como un modelo de 3B puede resolver tareas de normalizacion y extraccion de datos estructurados en entornos de retail con requisitos de privacidad y despliegue local, evitando depender de APIs externas. La informacion disponible en la model card es muy escasa, por lo que muchas especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, base del ajuste fino); detalles de capas y atencion no disponibles |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (herencia de Llama 3.2 3B Instruct, sin confirmar en la ficha) |
| Tipos de cuantizacion | Q4_K_M (4 bits) en GGUF |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Llama 3.2 (licencia comunitaria de Meta) |
| Formato de pesos | GGUF (archivo Llama-3.2-3B-Instruct.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer denso de 3.212.749.888 parametros. Sobre esa base se aplico un ajuste fino LoRA orientado a la tarea de limpieza y normalizacion de titulos de producto de retail, que produce salidas JSON con los campos brand, product, size y category. El entrenamiento y la conversion a GGUF se realizaron con Unsloth. El autor indica ademas que el comportamiento del token BOS se ajusto para garantizar la compatibilidad con GGUF.

No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste ni si se aplicaron tecnicas de RLHF o DPO posteriores. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras) mas alla del propio proceso de cuantizacion y conversion mediante Unsloth.

## Capacidades

- Generacion de texto orientada a la extraccion de entidades y datos estructurados: transforma titulos de producto desordenados en JSON con los campos brand, product, size y category.
- Conversacion en formato chat (el tag conversational esta presente en el repositorio) y ejecucion con plantilla Jinja en llama.cpp mediante la opcion `--jinja`.
- Ejecucion en CPU: la cuantizacion Q4_K_M esta disenada para minimizar requisitos de memoria y permitir inferencia local sin GPU.
- Despliegue sencillo en Ollama mediante el Modelfile incluido.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- El soporte multilingue no esta especificado en la informacion disponible; se recomienda asumir un uso predominantemente en ingles salvo validacion.

## Casos de uso

- Normalizacion de catalogos de e-commerce: procesar titulos de producto heterogeneos por lotes y convertirlos en fichas JSON con marca, producto, tamano y categoria, reduciendo el trabajo manual de data entry y mejorando la consistencia del catalogo.
- Enriquecimiento de feeds de proveedores: al recibir listados con formatos variados, el modelo extrae los campos estructurados necesarios para integrarlos en un PIM o base de datos interna antes de la publicacion.
- Validacion y deduplicacion de SKUs: usar la salida JSON para agrupar productos equivalentes con distintas denominaciones y detectar duplicados en el inventario.
- Despliegue local con requisitos de privacidad: al ejecutarse en CPU con GGUF, puede procesar datos de producto confidenciales sin salida a servicios externos, adecuado para minoristas con politicas estrictas de datos.
- Pipeline batch en servidores modestos: la cuantizacion Q4_K_M permite procesar miles de titulos por hora en maquinas sin GPU, integr_andolo en tareas nocturnas de limpieza de catalogo.
- Prototipado rapido de herramientas de extraccion estructurada: servir el modelo con llama.cpp u Ollama para crear una demo o API interna que convierta texto libre en JSON, como la demo publica del autor.
- Autocompletado en herramientas de gestion de inventario: generar sugerencias de marca y categoria para operarios que introducen productos manualmente, revisando el JSON propuesto antes de guardarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del modelo base (retail-cleaner-llama3.2-3b-lora) para ver resultados y detalles, pero no se incluyen metricas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M de un modelo de 3B ocupa aproximadamente 2 GB; el repositorio completo son 4,0 GB. Inferencia en CPU viable con 4-8 GB de RAM.
- GPU recomendadas: al estar en GGUF, funciona en GPU con llama.cpp; con 4 GB de VRAM es suficiente, por lo que cabe en tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090 (esta ultima con amplio margen).
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en practicamente cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf sachin-uel/retail-cleaner-llama3.2-3b-gguf --jinja`), Ollama mediante el Modelfile incluido, y servidores compatibles con endpoints tipo OpenAI (el tag endpoints_compatible esta presente). No se menciona soporte vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| retail-cleaner-llama3.2-3b-gguf | 3,21B | No disponible | Limpieza de titulos de producto a JSON | Llama 3.2 | GGUF en Hugging Face |
| Llama 3.2 3B Instruct | 3,21B | No disponible en esta ficha | Generico, multiuso | Llama 3.2 | Pesos oficiales de Meta |
| Qwen2.5 3B Instruct | 3,09B | No disponible en esta ficha | Generico, multiuso | Apache 2.0 (segun la familia) | Hugging Face |
| Mistral 7B Instruct | 7,24B | No disponible en esta ficha | Generico, multiuso | Apache 2.0 (segun version) | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han incluido por no estar en la informacion proporcionada; la comparativa es orientativa en cuanto a tamano, licencia y enfoque. La ventaja diferencial del modelo de esta ficha es su especializacion en extraccion JSON de productos de retail y su formato GGUF listo para CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al derivar de Llama 3.2 puede heredar sesgos del modelo base.
- Riesgo de alucinacion: no se ha evaluado publicamente; en tareas de extraccion estructurada conviene validar el JSON con un esquema y manejar salidas invalidas.
- Dominio restringido: el ajuste LoRA esta especializado en titulos de producto de retail; su rendimiento fuera de ese dominio probablemente sea inferior al del modelo base.
- Idiomas: no se especifican; no asumir buen rendimiento fuera del ingles sin pruebas.
- Licencia: Llama 3.2 comunitaria; las condiciones de uso comercial, atribucion y restricciones de la licencia deben revisarse antes de produccion.
- Caveat de compatibilidad: el autor ajusto el comportamiento del token BOS para GGUF; verificar la tokenizacion y las plantillas de chat en el stack elegido.
- Datos escasos: la model card no incluye metricas, tamano de dataset ni detalles del entrenamiento, lo que dificulta evaluar su calidad de forma objetiva.
- Popularidad baja: 264 descargas y 0 likes en el momento de la ficha; sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/sachin-uel/retail-cleaner-llama3.2-3b-gguf
- Modelo base LoRA: https://huggingface.co/sachin-uel/retail-cleaner-llama3.2-3b-lora
- Demo publica: https://sachin-uel--retail-cleaner-web.us-east.modal.run
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
