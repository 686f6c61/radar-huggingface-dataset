# ObscuroStudio/Burg-2-Nano-GGUF

## Resumen

Burg-2-Nano-GGUF es la publicacion oficial de pesos cuantizados en formato GGUF del modelo Burg-2-Nano, desarrollado por Obscuro Studio. El modelo base es un modelo de generacion de texto de arquitectura transformer con 3.973.556.832 parametros (aproximadamente 4.000 millones) y una ventana de contexto de 256.000 tokens, orientado a tareas conversacionales y de razonamiento.

Esta release facilita el despliegue local del modelo mediante llama.cpp y Ollama, ofreciendo dos cuantizaciones (Q4_K_M de 2,66 GB y Q6_K de 3,66 GB) que permiten ejecutarlo en GPU de consumo de 8 GB o superiores. El modelo esta publicado bajo la NVIDIA Open Model License y soporta ingles e hindi, lo que lo hace relevante para desarrolladores que necesitan un modelo compacto, cuantizado y ejecutable en hardware modesto sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, atencion hibrida (sliding window de 512 tokens + capa de atencion completa cada 6 capas) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (2,66 GB) y Q6_K (3,66 GB); otras cuantizaciones (IQ4_XS, Q5_K_M, Q8_0, BF16) disponibles en el repo del modelo base |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Burg-2-Nano emplea una arquitectura transformer decoder-only con atencion hibrida: combina capas de atencion local con ventana deslizante de 512 tokens y capas de atencion completa intercaladas cada seis capas. Segun la documentacion del modelo base, el entrenamiento se realizo en dos fases: una fase inicial de preentrenamiento de 31,9 billones de tokens con contexto de 65.536 tokens, seguida de una fase de extension de contexto de 4,5 billones de tokens usando un enfoque de escalado de RoPE a 256.000 tokens, manteniendo la longitud de ventana deslizante en 512.

El modelo incorpora las siguientes innovaciones tecnicas: atencion lineal para el decodificador con capas lineales recurrentes (gated deltaNet) combinadas con capas de atencion, y una cabeza de salida de 131.072 tokens (incluyendo 2.560 control tokens). Ninguna de las dos fases de entrenamiento emplea RLHF ni DPO. La model card del modelo base no detalla la composicion exacta del dataset ni el uso de datos sinteticos.

La informacion sobre el entrenamiento del modelo base de 3,97B parametros no esta disponible en la model card de esta release GGUF; los detalles provienen de la documentacion publicada del modelo base ObscuroStudio/Burg-2-Nano.

## Capacidades

- Generacion de texto conversacional y de uso general.
- Soporte de system prompts y modo de pensamiento (etiquetas think en la model card del modelo base).
- Razonamiento de multiples pasos con un presupuesto de "thinking tokens".
- Capacidad de tool calling / function calling.
- Capacidades de agente y ejecucion multi-turno.
- Capacidades multilingues limitadas a ingles e hindi.
- Contexto largo de hasta 256.000 tokens (en el modelo base) y 1.000.000 de tokens en el modelo base completo.
- Soporte de modo de pensamiento opcional con presupuesto de tokens configurable.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256.000 tokens, manteniendo el hilo de la conversacion en soporte tecnico o comercial en ingles e hindi.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar fragmentos de codigo con asistencia de funciones externas.
- Procesamiento de documentos extensos: con contexto de 256.000 tokens, puede resumir, extraer informacion o responder preguntas sobre informes, contratos o manuales tecnicos completos sin trocear el documento.
- Agentes autonomos de bajo coste: la cuantizacion Q4_K_M (2,66 GB) permite desplegar el modelo en GPU de consumo de 8 GB para tareas de agente con multiples pasos, como busqueda web, lectura de archivos o ejecucion de herramientas.
- Aplicaciones embebidas y locales: mediante llama.cpp u Ollama, se puede integrar en aplicaciones de escritorio o desarrollo que necesiten un asistente de texto sin conexion a internet.
- Analisis de conversaciones en hindi: es uno de los pocos modelos compactos con soporte nativo de hindi, adecuado para clasificacion de sentimiento, resumen o generacion de respuestas en ese idioma.
- Generacion aumentada por recuperacion (RAG): el contexto largo y el soporte de tool calling permiten construir pipelines de RAG sobre bases documentales extensas con un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para Q4_K_M y 4 GB para Q6_K (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para la cuantizacion Q4_K_M; la Q6_K requiere al menos 8 GB para contexto moderado.
- Opciones de despliegue: Ollama (`ollama run hf.co/ObscuroStudio/Burg-2-Nano-GGUF:Q4_K_M`), llama.cpp, llama-cpp-python, y servidores compatibles con endpoints OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ObscuroStudio/Burg-2-Nano-GGUF | ~4B | 256.000 | no disponible | NVIDIA Open Model License | Hugging Face, Ollama |
| Qwen2.5-3B-Instruct | ~3B | 32.768 | benchmarks publicados (MMLU, GSM8K, HumanEval) | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Llama-3.2-3B-Instruct | ~3B | 131.072 | benchmarks publicados | Llama 3.2 Community License | Hugging Face, Ollama |
| Gemma-2-2B-it | ~2,6B | 8.192 | benchmarks publicados | Gemma Terms of Use | Hugging Face, Ollama |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse en ingles e hindi, el modelo puede presentar sesgos culturales y linguisticos propios de esos idiomas.
- Riesgo de alucinacion: como modelo generativo de 4B parametros, presenta riesgo de alucinacion, especialmente en tareas de razonamiento complejo o con preguntas ambiguas.
- Limitaciones de contexto o idioma: solo soporta ingles e hindi; el contexto maximo de 256.000 tokens puede degradarse en posiciones extremas (la longitud de ventana deslizante es de 512 tokens, por lo que la atencion local es limitada).
- Restricciones de licencia: NVIDIA Open Model License permite uso comercial, pero impone condiciones de atribucion y restricciones sobre uso malicioso; es necesario revisar los terminos completos antes de desplegar en produccion.
- Caveat para produccion: el modelo no es un modelo instruct con RLHF/DPO, por lo que puede ser necesario aplicar prompting cuidadoso o fine-tuning para tareas especificas; la cuantizacion Q4_K_M puede introducir perdidas de precision en tareas de razonamiento.
- La release GGUF no incluye benchmarks propios; el rendimiento depende de la cuantizacion y del contexto utilizado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ObscuroStudio/Burg-2-Nano-GGUF
- Modelo base: https://huggingface.co/ObscuroStudio/Burg-2-Nano
- Documentacion de atribucion: `docs/NOTICE` (en el repositorio)
- Modelfile opcional para Ollama: `ollama/Modelfile` (en el repositorio)
- Repositorio en GitHub: https://github.com/microsoft/bitnet (referenciado en la model card del modelo base)
- Articulo tecnico (bitnet.cpp): https://arxiv.org/abs/2501.13956 (referenciado en la model card del modelo base)
- Guia de inferencia (Llama.cpp): https://github.com/ggml-org/llama.cpp/discussions/4167 (referenciado en la model card del modelo base)
- Guia de cuantizacion 1.58bit: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-gguf/blob/main/README.md#quantization (referenciado en la model card del modelo base)
