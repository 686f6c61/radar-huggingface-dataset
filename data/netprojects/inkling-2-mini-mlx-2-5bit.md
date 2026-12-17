# netprojects/Inkling-2-Mini-MLX-2.5bit

## Resumen

Inkling-2-Mini-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo Thinking Machines Inkling-2-Mini, publicada por netprojects y optimizada para Apple Silicon mediante la libreria MLX. El modelo original es un mixto de expertos (MoE) con 26.400 millones de parametros totales y unos 3.400 millones activos por token, con arquitectura de capas repetidas (loop) y soporte multimodal de texto e imagen.

Esta build emplea cuantizacion afina estandar de MLX con una receta por capas denominada LayerFit: cada grupo de capas recibe un numero de bits y un tamano de grupo distintos, elegidos midiendo la degradacion de salida. El resultado ocupa 10,8 GB (mas 0,64 GB del borrador de decodificacion especulativa DSpark) y esta pensado para Macs de 24 GB de memoria unificada.

Su relevancia practica es que permite ejecutar un MoE multimodal de 26,4B en hardware de consumo Apple con MLX-VLM 0.8.1+, conservando el 91,0 % de coincidencia de siguiente token respecto a la implementacion de referencia y con una divergencia KL de 0,0656 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas repetidas (inkling2_loop); 24 capas, las doce centrales se ejecutan tres veces (48 pasadas de capa por token) |
| Parametros totales | 26,4B (modelo base Inkling-2-Mini) |
| Parametros activos | Aproximadamente 3,4B por token |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | 2,5 bits efectivos con receta LayerFit mixta: expertos enrutados a 3 bits (grupo 128) en capas 0-17 y 20-23 (proyecciones gate de la capa 14 a 2 bits); capas 18-19 a 2 bits con down projections a 3 bits; atencion a 6 bits (grupo 64) en capas 6-8 y 12, 5 bits (grupo 64) en 0-17 y 4 bits (grupo 128) en 18-23; embeddings a 3 bits, capa de salida a 4 bits, encoder de vision a 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con borrador DSpark en `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixto de expertos con 24 capas, de las cuales las doce centrales se ejecutan tres veces por token, lo que da 48 pasadas de capa efectivas. Tiene 26,4B de parametros totales y aproximadamente 3,4B activos por token. Incluye encoder de vision para entrada de imagen y texto, y un modulo de decodificacion especulativa DSpark (borrador `mtp.safetensors`) que acelera la decodificacion.

Esta build concreta no entrena el modelo: lo cuantiza. Los expertos enrutados se recuantizan desde sus valores originales NVFP4/MXFP8 a 3 bits (grupo 128) en la mayoria de capas y a 2 bits en las capas 18-19. La receta completa por capa esta en `quant-recipe.json`. La cuantizacion es afina estandar de MLX, sin runtime personalizado, y se carga en MLX-VLM 0.8.1+ de PyPI. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante encoder de vision incluido, aunque cuantizado a 2 bits.
- Soporte de tool calling y function calling, segun la model card, con MLX-VLM 0.8.1+.
- Decodificacion especulativa con borrador DSpark incluido para acelerar la generacion.
- Contexto de hasta 1M tokens en el modelo base (no verificado en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en memoria unificada con 10,8 GB de pesos y 0,64 GB de borrador, permitiendo conversaciones privadas sin conexion con MLX-VLM o LM Studio.
- Analisis de imagenes en local: el encoder de vision permite describir, clasificar y responder preguntas sobre imagenes, adecuado para tareas donde la precision fina no es critica (la cuantizacion a 2 bits del encoder reduce la exactitud).
- Agentes con tool calling: la compatibilidad con function calling en MLX-VLM permite integrar el modelo en flujos de agentes que invocan APIs o herramientas locales.
- Prototipado de pipelines multimodales: util para desarrolladores que quieren probar un MoE de 26,4B con entrada de imagen en Apple Silicon antes de desplegar en infraestructura mayor.
- Generacion de codigo asistida en editor: con contexto largo y tool calling, puede integrarse en asistentes de programacion locales en Mac.
- Razonamiento matematico de uso general: en la evaluacion GSM8K de 50 preguntas obtiene 46/50, adecuado para tareas de aritmetica y problemas de varios pasos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion mixta frente a builds de 3 y 4 bits del mismo modelo.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (comparados con la implementacion de referencia de Thinking Machines en Transformers):

| Build | Tamano | Mismo siguiente token | KL vs referencia | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| MLX-4-8bit | 19,5 GB + 0,64 GB | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3-bit | 14,1 GB + 0,64 GB | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| **LayerFit 2.5-bit (esta build)** | **10,8 GB + 0,64 GB** | **91,0 %** | **0,0656** | **46/50** | **18,25 GB** |
| LayerFit 2-bit | 9,5 GB + 0,64 GB | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| LayerFit 4-bit | 16,5 GB + 0,64 GB | 98,6 % | 0,0023 | 48/50 | 23,6 GB |

Comparacion a igual tamano (10,8 GB): la build 2,5-bit plana anterior obtenia 87,5 % de coincidencia y KL 0,1899; esta LayerFit alcanza 91,0 % y KL 0,0656 (65 % menor).

## Requisitos de hardware

- Memoria pico medida con prompt de 8K tokens: 18,25 GB en esta build.
- Mac recomendado: 24 GB de memoria unificada (la build esta disenada para ese perfil).
- Mac de 16 GB: usar la build 2-bit (9,5 GB) con `sudo sysctl iogpu.wired_limit_mb=12800` y prompts cortos.
- Mac de 32 GB: builds de 3 bits (14,1 GB) o 4 bits (16,5 GB).
- Mac de 64 GB o mas: build 4/8-bit (19,5 GB) para menor error.
- Despliegue: MLX-VLM 0.8.1+ de PyPI (tool calls incluidos), LM Studio, y runtime opcional inkling2-mlx v0.2.9 para decodificacion mas rapida.
- No aplica a GPU NVIDIA: es una build MLX exclusiva para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MLX-2.5bit (esta build) | 26,4B totales, ~3,4B activos | Hasta 1M (base) | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini (original, thinkingmachines) | 26,4B totales, ~3,4B activos | Hasta 1M | Apache 2.0 | Hugging Face, Transformers |
| Inkling-2-Mini-LayerFit-MLX-4bit (netprojects) | 26,4B totales, ~3,4B activos | Hasta 1M (base) | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-LayerFit-MLX-2bit (netprojects) | 26,4B totales, ~3,4B activos | Hasta 1M (base) | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits reduce la fidelidad: 91,0 % de coincidencia de siguiente token y KL 0,0656 frente a la referencia, con perdida acumulada en generaciones largas.
- El encoder de vision esta cuantizado a 2 bits, por lo que las respuestas sobre imagenes son menos exactas: en la comprobacion de vision el modelo acerto colores y posiciones pero confundio un circulo con un ovalo.
- El contexto de 1M tokens corresponde al modelo base; no se ha verificado el comportamiento en esta cuantizacion con prompts muy largos.
- El uso en Mac de 24 GB exige margen de memoria: con prompts de 8K tokens la memoria pico es de 18,25 GB.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de precision de la cuantizacion deben considerarse en produccion.
- La build depende de MLX y Apple Silicon; no es portable a CUDA sin reconvertir.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-2.5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build 2-bit para 16 GB: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
