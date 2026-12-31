# netprojects/Inkling-2-Mini-MLX-3bit

## Resumen
Inkling-2-Mini-MLX-3bit es una cuantizacion en 3 bits (receta mixta LayerFit) del modelo thinkingmachines/Inkling-2-Mini, preparada por netprojects para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un mixture-of-experts con bucle ("looped MoE") de 26.4B parametros, aproximadamente 3.4B activos por token y 24 capas, de las cuales las doce centrales se ejecutan tres veces, lo que da 48 pasadas de capa por token. Acepta texto e imagen como entrada y el autor declara hasta 1M de tokens de contexto.

La relevancia de esta build concreta es practica: empaqueta el modelo base en 14.1 GB (mas 0.64 GB del borrador de decodificacion especulativa DSpark, `mtp.safetensors`) para que quepa en Macs de 32 GB con un margen razonable para macOS y prompts largos. El autor reporta que, manteniendo el mismo tamano, la receta LayerFit reduce el error KL frente al modelo original a 0.0157, frente a 0.0424 de una cuantizacion estandar de 3 bits.

Funciona con MLX-VLM 0.8.1 o superior desde PyPI, incluyendo tool calling, y el autor menciona un wrapper opcional (`inkling2-mlx` v0.2.9) para decodificacion mas rapida. La build esta publicada bajo licencia Apache 2.0 y el repositorio ocupa 14.8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), texto e imagen, decodificacion especulativa DSpark |
| Parametros totales | 26.4B (modelo base); el recuento de parametros de esta build no esta verificado |
| Parametros activos | ~3.4B por token |
| Longitud de contexto | Hasta 1M tokens (segun el autor; memoria pico reportada con prompt de 8K tokens) |
| Tipos de cuantizacion | 3 bits mixto (LayerFit): expertos NVFP4 nativos en capas 0-17 salvo gate/down de capa 14 y up de capa 15 (3 bits afines, grupo 64); expertos de capas 18-23 en 3 bits afines (grupo 128); atencion 8 bits (grupo 64) en capas 6, 8 y 12, 5 bits en 19-22, 6 bits en el resto; embeddings y capa de salida 5 bits; encoder de vision 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX nativo, incluye nvfp4), mas `mtp.safetensors` para el borrador DSpark |

## Arquitectura y entrenamiento
El modelo base, Inkling-2-Mini de Thinking Machines, es un transformer MoE con capas recurrentes: de las 24 capas, las doce centrales se aplican tres veces, de modo que cada token atraviesa 48 pasadas de capa. Con 26.4B parametros totales y ~3.4B activos por token, el coste de inferencia se acerca al de un modelo denso de ese tamano activo, con la capacidad de un MoE grande. Incluye un encoder de vision que permite entrada image-text-to-text, y un modulo de decodificacion especulativa DSpark (borrador `mtp.safetensors`) que acelera la generacion.

Sobre el proceso de entrenamiento del modelo base no hay informacion en la documentacion disponible (datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO). La contribucion de esta build es la cuantizacion: LayerFit mide por separado cada parte de cada capa, mide cuanto afecta cada formato a la salida y busca una asignacion de bits que minimice la divergencia respecto al modelo original a tamano fijo. Los expertos de las capas 0-17 se conservan en NVFP4 tal como los publico el fabricante, byte a byte en el formato nvfp4 nativo de MLX, salvo las excepciones indicadas en la tabla. La receta completa por capa esta en `quant-recipe.json`.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante encoder de vision incluido.
- Razonamiento de varios pasos y uso de herramientas: el autor indica que tool calls funcionan con MLX-VLM 0.8.1 o superior.
- Contexto largo declarado de hasta 1M tokens, adecuado para documentos extensos.
- Decodificacion especulativa mediante el borrador DSpark incluido (`mtp.safetensors`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso
- Asistente local en Mac: despliegue de un asistente conversacional en un Mac de 32 GB usando MLX-VLM y esta build de 14.1 GB, con margen de memoria para macOS y prompts de varios miles de tokens.
- Analisis de documentos extensos: con contexto declarado de hasta 1M tokens, el modelo puede resumir o extraer informacion de contratos, informes o bases de conocimiento, siempre que la memoria disponible permita la ventana usada.
- Tramitacion con imagenes: gracias al encoder de vision integrado, el modelo puede responder preguntas sobre capturas, facturas o fotografias en un flujo local sin subir datos a la nube.
- Agentes con tool calling: el soporte de llamadas a herramientas en MLX-VLM permite construir agentes que consulten APIs, ejecuten busquedas o automaticen tareas encadenadas en local.
- Prototipado de investigacion en Apple Silicon: investigadores que quieran evaluar un MoE de 26.4B activos ~3.4B sin GPU NVIDIA pueden usar esta build como aproximacion razonable al modelo original (el autor reporta un 95.9% de coincidencia en el siguiente token y KL 0.0157 frente a la implementacion en Transformers).
- Asistencia de programacion local: generacion y explicacion de codigo en un entorno privado de Mac Studio o MacBook Pro, combinando contexto largo y tool calling para tareas de edicion asistida.
- Integracion en LM Studio: la etiqueta `lm-studio` indica compatibilidad con ese entorno, util para usuarios que prefieran interfaz grafica en lugar de scripts.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los de fidelidad de la cuantizacion frente a la implementacion en Transformers de Inkling-2-Mini sobre los pesos originales, medidos por el autor:

| Build | Tamano | Mismo siguiente token que el codigo original | KL frente al original | GSM8K (50 preguntas) | Memoria pico, prompt 8K |
|---|---|---|---|---|---|
| 4/8-bit | 19.5 GB + 0.64 GB | 98.4% | 0.0018 | 47/50 | 27.8 GB |
| LayerFit 4-bit | 16.5 GB + 0.64 GB | 98.6% | 0.0023 | 48/50 | 23.6 GB |
| LayerFit 3-bit (esta build) | 14.1 GB + 0.64 GB | 95.9% | 0.0157 | 48/50 | 21.4 GB |
| LayerFit 2.5-bit | 10.8 GB + 0.64 GB | 91.0% | 0.0656 | 46/50 | 18.25 GB |
| LayerFit 2-bit | 9.5 GB + 0.64 GB | 90.2% | 0.1066 | 47/50 | 17.05 GB |

Comparacion a igual tamano (14.1 GB) frente a una cuantizacion estandar:

| Receta | Mismo siguiente token | KL |
|---|---|---|
| 3 bits estandar, 14.1 GB | 95.5% | 0.0424 |
| LayerFit 3 bits, 14.1 GB | 95.9% | 0.0157 (63% menor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval y similares) para el modelo base en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory: el autor situa esta build para Macs de 32 GB; el fichero de pesos ocupa 14.1 GB mas 0.64 GB de borrador. La memoria pico medida con prompt de 8K tokens es de 21.4 GB.
- GPU recomendadas: no es una build para GPU NVIDIA; esta orientada a Apple Silicon (M-series). El encuadre del autor es un Mac de 32 GB.
- Cabe en GPU consumer: si, en Macs de 32 GB o superiores; para 24 GB el autor ofrece la build de 2.5 bits (10.8 GB) y para 16 GB la de 2 bits (9.5 GB). En 64 GB se recomienda la de 4/8 bits (19.5 GB).
- Opciones de despliegue: MLX-VLM 0.8.1+ desde PyPI (con tool calls), runtime opcional `inkling2-mlx` v0.2.9 del autor y, segun las etiquetas, LM Studio. No hay soporte documentado en la ficha para vLLM, llama.cpp, Ollama ni TGI; el formato es MLX safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona que el runtime `inkling2-mlx` acelera la decodificacion, sin cifras concretas.
- Consejo del autor para 16 GB: cerrar aplicaciones y ampliar el limite de memoria del GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (temporal hasta reiniciar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-MLX-3bit (esta build) | 26.4B totales, ~3.4B activos | Declarado hasta 1M | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face, 453 descargas |
| netprojects/Inkling-2-Mini-LayerFit-MLX-4bit | Igual (base) | Igual | MLX, 16.5 GB | Apache 2.0 | Hugging Face |
| netprojects/Inkling-2-Mini-MLX-4-8bit | Igual (base) | Igual | MLX, 19.5 GB | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | 26.4B totales, ~3.4B activos | Hasta 1M | Pesos originales, implementacion Transformers | No especificada en la informacion disponible | Hugging Face, revision `6e7c824` |
| netprojects/Qwen3.8-27B-LayerFit-MLX-4bit | No disponible en la informacion | No disponible | MLX, 4 bits | No disponible | Hugging Face, citado en la model card |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes de tamano o tarea equivalentes.

## Limitaciones y advertencias
- La cuantizacion introduce divergencia: esta build coincide con el modelo original en el siguiente token el 95.9% de las veces y presenta un KL de 0.0157; en tareas sensibles a errores pequenos conviene validar frente a la build de 4/8 bits.
- La memoria pico con prompts de 8K tokens es de 21.4 GB, por lo que en Macs de 32 GB el contexto real usable depende del sistema operativo y de otras aplicaciones abiertas. El contexto declarado de 1M tokens no es alcanzable en esa configuracion.
- Los datos de GSM8K (48/50) corresponden a solo 50 preguntas, una muestra demasiado pequena para conclusiones firmes.
- El proceso de entrenamiento del modelo base no esta documentado en la informacion disponible, por lo que no se pueden evaluar sesgos de datos ni riesgos de alucinacion especificos.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento en castellano u otros idiomas.
- El autor advierte que los ficheros del repositorio fueron reemplazados el 29 de noviembre de 2026; conviene fijar la revision al descargar para reproducibilidad.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales (aviso de copyright y licencia, indicacion de cambios). Al derivar del modelo base, conviene verificar las condiciones de thinkingmachines/Inkling-2-Mini.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime opcional: https://github.com/internet-projects/inkling2-mlx
- Perfil del autor: https://huggingface.co/netprojects
- Build 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 2.5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Qwen3.8-27B LayerFit (mencionado en la model card): https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
