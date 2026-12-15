# ToPo-ToPo/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es una conversion a formato GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario ToPo-ToPo. El objetivo de esta publicacion no es ofrecer una nueva cuantizacion, sino reempaquetar los pesos oficiales para que puedan cargarse directamente en llama.cpp, incluyendo un fichero `mmproj` separado para la parte de vision. El repositorio ocupa 23,6 GB y contiene un unico fichero principal de 22,9 GB junto a un proyector multimodal de 0,64 GB.

El modelo base tiene 26.070.390.272 parametros segun los metadatos del Hub y una pipeline declarada de `image-text-to-text`, lo que indica que acepta imagenes y texto como entrada. La model card no documenta arquitectura interna, longitud de contexto, idiomas ni datos de entrenamiento, por lo que buena parte de las especificaciones de esta ficha queda como no disponible. La relevancia practica de este repositorio es que permite ejecutar un modelo de 26.000 millones de parametros con vision en entornos llama.cpp sin pasar por el proceso de conversion.

La licencia declarada es Apache 2.0, heredada del modelo original, lo que facilita el uso comercial. El repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no documentada) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 para los expertos, BF16 y F32 para el resto de pesos; las capas MXFP8 del modelo oficial se convierten a BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal NVFP4 y fichero `mmproj` para vision) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. Los metadatos y el proceso de conversion indican dos hechos tecnicos relevantes: el modelo emplea pesos en formato NVFP4 en los modulos de expertos, lo que sugiere una arquitectura de mezcla de expertos (MoE), y dispone de un proyector multimodal separado que se exporta como `mmproj` para el procesamiento de imagenes en llama.cpp. El resto de capas se mantiene en BF16 y F32, y las capas que el modelo oficial distribuia en MXFP8 se han convertido a BF16 durante el proceso.

La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp en la version b12977 (1.1.1), usando `--outtype auto` para el fichero principal y `--mmproj` para el proyector de vision. No se aplico ninguna cuantizacion adicional: los pesos son los oficiales reempaquetados. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`), mediante el fichero `mmproj-Inkling-2-Mini.gguf`.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Soporte de plantillas de chat mediante el flag `--jinja` de llama-server.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local de un modelo multimodal de 26.000 millones de parametros: el repositorio permite cargar el modelo en llama.cpp con `llama-server -m Inkling-2-Mini-NVFP4.gguf --mmproj mmproj-Inkling-2-Mini.gguf --jinja`, evitando la conversion manual desde el modelo original.
- Analisis de imagenes en entornos sin GPU de datacenter: al estar en GGUF y con pesos NVFP4 en los expertos, el modelo puede desplegarse en estaciones de trabajo con llama.cpp, siempre que se disponga de VRAM suficiente para 22,9 GB de pesos.
- Prototipado de asistentes conversacionales con entrada visual: la combinacion de etiqueta `conversational` y pipeline `image-text-to-text` encaja en demos de chat que reciben capturas o fotografias.
- Integracion en pipelines de servidor HTTP: llama-server expone una API compatible con endpoints, lo que facilita conectar el modelo a aplicaciones existentes que ya consumen APIs de chat.
- Evaluacion comparativa de modelos MoE multimodal: al conservar los pesos oficiales sin recuantizar, el repositorio sirve como referencia para medir el comportamiento del modelo base en llama.cpp frente a otras implementaciones.
- Despliegue en infraestructura con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,5 GB solo para pesos (22,9 GB del fichero principal mas 0,64 GB del proyector), a lo que hay que sumar la memoria para la cache KV y las activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, el modelo no cabe en GPUs consumer de 16 GB ni en RTX 4090 de 24 GB con margen para cache KV; encaja en GPUs de 40 GB o 80 GB (A100, H100) o en configuraciones multi-GPU.
- Cabe en consumer GPU: no con los 24 GB de una RTX 4090 sin recurrir a offload a CPU o a memoria del sistema.
- Opciones de despliegue: llama.cpp (b12611 o posterior) mediante `llama-server` con `--mmproj` y `--jinja`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria. La informacion disponible no incluye modelos comparables.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el contexto, los idiomas ni el entrenamiento del modelo base, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- Requiere llama.cpp b12611 o posterior; versiones anteriores no cargaran el modelo correctamente.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia de uso comunitario que valide la conversion.
- Los pesos NVFP4 de los expertos pueden no ser compatibles con todos los backends de llama.cpp; la informacion disponible no detalla los requisitos de hardware para NVFP4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ToPo-ToPo/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
