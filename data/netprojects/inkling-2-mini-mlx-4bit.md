# netprojects/Inkling-2-Mini-MLX-4bit

## Resumen

Inkling 2 Mini MLX 4-bit (LayerFit) es una cuantizacion para Apple Silicon del modelo multimodal Inkling 2 Mini de Thinking Machines, publicada por netprojects. El modelo original es un transformer de mezcla de expertos (MoE) con arquitectura "looped": 26,4B parametros totales, unos 3,4B activos por token, 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas de capa por token), entrada de texto e imagen y hasta 1M tokens de contexto.

Esta build concreta aplica una receta de cuantizacion por capas llamada LayerFit, que asigna formato y numero de bits a cada grupo de capas segun su sensibilidad medida. Los expertos enrutados de las capas 0-19 se conservan en NVFP4 nativo de MLX sin cambios; en las capas 20-23 pasan a 5 o 6 bits afines (grupo 64); atencion, embeddings y capa de salida quedan en 8 bits, y el codificador de vision en 4 bits. El resultado ocupa 16,5 GB mas 0,64 GB del borrador de decodificacion especulativa DSpark.

Es relevante porque permite ejecutar un MoE multimodal de 26,4B en Macs de 32 y 48 GB con una fidelidad al modelo original muy alta (98,6% de coincidencia en el siguiente token y KL de 0,0023 frente a la implementacion de referencia), cargando en MLX-VLM estandar sin runtime personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas ("looped"), 24 capas con las 12 centrales ejecutadas 3 veces (48 pasadas por token) |
| Parametros totales | 26,4B |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4-bit mixta (LayerFit): expertos NVFP4 nativos en capas 0-19, expertos 5/6-bit afines grupo 64 en capas 20-23, atencion/embeddings/salida 8-bit, encoder de vision 4-bit; tambien existen builds de 2, 2.5, 3 y 4/8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con borrador DSpark en `mtp.safetensors` |
| Tamano del repo | 17,2 GB (16,5 GB modelo + 0,64 GB borrador) |
| Libreria | mlx (compatible con MLX-VLM 0.8.1+) |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision `6e7c824`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE "looped" de Thinking Machines: 24 capas donde las doce centrales se aplican tres veces, lo que da 48 pasadas de capa por token con solo 26,4B parametros totales y unos 3,4B activos. Incluye un codificador de vision para entrada de imagen y texto, y un borrador de decodificacion especulativa DSpark (arquitectura MTP) empaquetado en `mtp.safetensors`.

La build de netprojects no reentrena el modelo: cuantiza los pesos liberados mediante LayerFit, una busqueda que mide el impacto de cada eleccion de formato y bits por grupo de capas y asigna los bits donde mas importan. Los expertos NVFP4 de las capas 0-19 se mantienen byte a byte en formato nvfp4 nativo de MLX, por lo que no anaden error. La receta completa por capa esta en `quant-recipe.json`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) con codificador de vision incluido.
- Soporte de tool calling / function calling en MLX-VLM 0.8.1+ de serie.
- Decodificacion especulativa opcional mediante el borrador DSpark incluido (runtime `inkling2-mlx` v0.2.9).
- Contexto largo de hasta 1M tokens.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Compatible con LM Studio y MLX-VLM.

## Casos de uso

- Asistente local en Mac para conversaciones multi-turno con documentos largos: el contexto de hasta 1M tokens permite cargar manuales o bases de codigo extensas sin trocear.
- Analisis de imagenes y documentos escaneados: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o PDF renderizados y responder preguntas sobre ellos.
- Automatizacion con herramientas en local: el soporte de tool calling en MLX-VLM permite integrar el modelo en flujos que llaman a APIs o ejecutan acciones, sin salir del equipo.
- Generacion de codigo asistida en IDE local: los ~3,4B parametros activos dan latencia baja en Apple Silicon y el modelo cabe en Macs de 32-48 GB.
- Prototipado de agentes multi-paso: el borrador DSpark acelera la decodificacion en tareas de razonamiento encadenado donde se generan respuestas largas.
- Evaluacion de investigacion sin GPU: permite reproducir experimentos con un MoE de 26,4B en hardware de consumo Apple, con fidelidad medida frente a la implementacion de referencia (98,6% de coincidencia en siguiente token).
- Despliegue en LM Studio para uso personal o interno: la build carga en stock MLX-VLM y en LM Studio sin runtime a medida.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no del modelo base):

| Build | Tamano | Coincidencia siguiente token vs codigo de Thinking Machines | KL vs su codigo | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens |
|---|---|---|---|---|---|
| 4/8-bit | 19,5 GB + 0,64 GB | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3-bit | 14,1 GB + 0,64 GB | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2.5-bit | 10,8 GB + 0,64 GB | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2-bit | 9,5 GB + 0,64 GB | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| **LayerFit 4-bit (esta build)** | **16,5 GB + 0,64 GB** | **98,6%** | **0,0023** | **48/50** | **23,6 GB** |

Comparacion a igual tamano (16,5 GB): un 4-bit plano obtiene 95,9% de coincidencia y KL 0,0291, frente al 98,6% y KL 0,0023 de LayerFit (92% menor). No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria pico con prompt de 8K tokens: 23,6 GB para esta build de 4-bit; 27,8 GB para la de 4/8-bit; 17,05-21,4 GB para las de 2 a 3 bits.
- Mac recomendados segun el autor: 32 y 48 GB para esta build de 4-bit (la mas rapida); 64 GB o mas para la de 4/8-bit (menor error); 32 GB para 3-bit; 24 GB para 2.5-bit; 16 GB en modo "stretch" para 2-bit.
- No cabe en GPUs NVIDIA consumer ni de datacenter: es un formato MLX exclusivo para Apple Silicon.
- Despliegue: MLX-VLM 0.8.1+ (PyPI), runtime opcional `inkling2-mlx` v0.2.9 para decodificacion especulativa, LM Studio.
- En Macs de 16 GB el autor sugiere cerrar aplicaciones, limitar prompts a unos miles de tokens y ampliar la memoria cableada con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini MLX 4-bit (esta build) | 26,4B totales / ~3,4B activos | 1M | Texto + imagen | Apache 2.0 | Hugging Face, MLX-VLM, LM Studio |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B / ~3,4B activos | 1M | Texto + imagen | No disponible en la informacion | Hugging Face (Transformers) |
| Inkling 2 Mini MLX 4/8-bit (netprojects) | 26,4B / ~3,4B activos | 1M | Texto + imagen | Apache 2.0 | Hugging Face (19,5 GB) |
| Qwen3.8-27B LayerFit MLX 4-bit (netprojects) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a llama.cpp/GGUF.
- La cuantizacion introduce desviacion respecto al modelo original: KL 0,0023 y 1,4% de tokens distintos en esta build, mayor en las builds de menos bits (hasta KL 0,1066 en 2-bit).
- El contexto de 1M tokens es nominal del modelo base; en Macs de 32 GB la memoria pico con prompts de 8K ya alcanza 23,6 GB, por lo que contextos muy largos no son practicos en esa configuracion.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue fuera del ingles.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones publicadas de seguridad o sesgos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Thinking Machines y conviene verificar sus terminos adicionales.
- La build se actualizo el 29 de noviembre de 2026 reemplazando los archivos por LayerFit v0.7; fijar revision si se necesita reproducibilidad.
- El borrador DSpark anade 0,64 GB y requiere el runtime `inkling2-mlx` para la decodificacion especulativa; sin el, la decodificacion es mas lenta.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Runtime de decodificacion especulativa: https://github.com/internet-projects/inkling2-mlx
- Perfil del autor: https://huggingface.co/netprojects
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
