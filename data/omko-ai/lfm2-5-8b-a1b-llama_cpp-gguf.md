# omko-ai/LFM2.5-8B-A1B-llama_cpp-GGUF

## Resumen
LFM2.5-8B-A1B-llama_cpp-GGUF es una cuantizacion GGUF de 5 bits en formato Q5_K_S del modelo LFM2.5-8B-A1B de LiquidAI, publicada por el usuario omko-ai para su uso directo con llama.cpp. El modelo base es un transformer de tipo mixture-of-experts (MoE) de 8.467.856.832 parametros totales, orientado a generacion de texto y conversacion, con un contexto de hasta 128.000 tokens segun la model card (32.768 tokens verificados en el benchmark de la cuantizacion).

Su relevancia practica reside en el equilibrio entre tamano (5,71 GB en disco), fidelidad frente al original BF16 (97,0% de mismo top token y una divergencia KLD media de 0,009 en 233.907 tokens) y compatibilidad con la API compatible con OpenAI de llama.cpp. La ficha no cubre el modelo base en si, sino esta cuantizacion concreta y sus implicaciones para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 8.467.856.832 (~8,47 B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128.000 tokens (32.768 verificados en el benchmark del autor) |
| Tipos de cuantizacion | Q5_K_S (5 bits), formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Omko Open Model License (OOML) v1.0 para esta cuantizacion; LFM Open License v1.0 para el modelo base |
| Formato de pesos | GGUF (archivo unico de 5,7 GB: `LFM2.5-8B-A1B-llama_cpp-OM-Q5_K_S-5.7GB.gguf`) |
| Runtime recomendado | llama.cpp build b13489 o superior |
| Entrada | Solo texto (sin vision, sin MTP) |
| Tamano del repositorio | 5,7 GB |

## Arquitectura y entrenamiento
El modelo base LFM2.5-8B-A1B, desarrollado por LiquidAI, es una red de mezcla de expertos (MoE) de 8,47 mil millones de parametros totales orientada a generacion de texto. La model card de esta cuantizacion no aporta detalles sobre disentranamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el numero de parametros activos o el mecanismo de enrutado, mas alla de confirmar su naturaleza MoE. Tampoco describe innovaciones como decodificacion especulativa o atencion lineal.

La cuantizacion en si aplica el esquema Omko Fit (receta documentada en el espacio de Hugging Face de omko-ai) para producir un checkpoint GGUF Q5_K_S. El autor reporta una evaluacion de fidelidad frente al BF16 original sobre 233.907 tokens correspondientes a respuestas del propio modelo a 193 prompts de datasets publicos de chat, codigo, uso de herramientas, matematicas y multilingue, ninguno empleado en la construccion de la cuantizacion.

## Capacidades
- Generacion de texto conversacional y continuacion de texto, con soporte para el template conversacional de LFM2.5.
- Uso previsto en escenarios de codigo, matematicas y tool-use, segun el conjunto de evaluacion empleado por el autor para medir la fidelidad de la cuantizacion.
- Capacidades multilingues: los prompts de evaluacion incluyen texto multilingue, aunque la model card no lista los idiomas soportados.
- Servidor compatible con OpenAI a traves de `llama-server`, lo que permite conectar agentes y aplicaciones que hablen la API de OpenAI.
- Ejecucion en GPU o CPU: cualquier backend que soporte llama.cpp (CUDA, Vulkan, etc.).
- Sin soporte de vision ni MTP (Multi-Token Prediction) en esta build.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto de hasta 128.000 tokens (32.768 verificados en la build), suficiente para historiales largos y documentacion de producto concatenada.
- Generacion de codigo en local: su tamano de 5,7 GB permite ejecutarse en estaciones de trabajo o GPUs de consumo, integrandose mediante la API compatible con OpenAI en editores o pipelines de CI/CD comomete.
- Asistentes de desarrollo con uso de herramientas: el modelo se entrena y evalua sobre prompts de tool-use, y la API de llama-server facilita exponerlo a frameworks de agentes que requieran function calling.
- Analisis de documentos largos en local: la ventana de contexto de hasta 128.000 tokens permite resumir o consultar contratos, informes o codigo fuente sin recurrir a servicios en la nube.
- Prototipado en entornos sin GPU dedicada: al ejecutarse en CPU via llama.cpp, sirve para pruebas y demos en portatiles o servidores sin acelerador.
- Despliegue en infraestructura con control de datos: al ser un checkpoint cuantizado ejecutable on-premise, encaja en escenarios con requisitos de privacidad o residencia de datos.
- Razonamiento matematico y generacion asistida: util como modelo de razonamiento compacto para problemas de matematica y explicaciones paso a paso en aplicaciones educativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica una comparativa de fidelidad de cuantizaciones frente al modelo BF16 original (sobre 233.907 tokens):

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| AlexAtomic UD-Q4_K_XL | 5,22 | 94,3% | 0,030 |
| w-ahmad MoQ-5.0 | 5,30 | 95,9% | 0,016 |
| Unsloth MXFP4_MOE | 5,35 | 93,3% | 0,042 |
| Unsloth UD-Q4_K_XL | 5,35 | 95,6% | 0,018 |
| Xylolabs Q4_K_M | 5,46 | 96,6% | 0,011 |
| Omko Q5_K_S (esta build) | 5,71 | 97,0% | 0,009 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6-7 GB con el archivo Q5_K_S de 5,71 GB (mas overhead de contexto KV; con 32.768 tokens de contexto el consumo adicional depende de la configuracion de llama.cpp).
- GPU verificada por el autor: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), con 32.768 tokens de contexto y todas las capas en GPU (`-ngl 99`).
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3070/4060 Ti 8 GB o superiores), siempre que se reduzca la longitud de contexto.
- Tambien ejecuta en CPU via llama.cpp (backend Vulkan o CPU puro), util para entornos sin GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) build b13489 o superior; la API compatible con OpenAI se expone en `http://localhost:8080/v1`. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que la evaluacion se realizo con un build y ajustes concretos de llama.cpp, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables de la misma categoria (mismas caracteristicas MoE y tamano) en la informacion proporcionada. La unica comparativa disponible es frente a otras cuantizaciones del mismo modelo base (ver tabla de benchmarks).

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; la cuantizacion Q5_K_S introduce una divergencia adicional respecto al BF16 original (KLD media de 0,009 y 97,0% de mismo top token en la evaluacion del autor).
- Limitaciones de idioma y contexto: los idiomas soportados no estan documentados; el contexto maximo de 128.000 tokens solo se ha verificado con 32.768 tokens en esta build.
- Restricciones de licencia: la cuantizacion se distribuye bajo Omko Open Model License v1.0, derivada del modelo base bajo LFM Open License v1.0. Conviene revisar ambos textos para uso comercial.
- Sin soporte de vision ni MTP en esta build.
- La cuantizacion esta pensada para llama.cpp b13489 o superior; versiones anteriores pueden no cargar el archivo correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Cuantizacion QNN para NPU Hexagon: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN
- Receta Omko Fit: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina del autor: https://omko.ai
