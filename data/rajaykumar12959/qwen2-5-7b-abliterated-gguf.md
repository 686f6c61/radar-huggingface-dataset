# rajaykumar12959/qwen2.5-7b-abliterated-gguf

## Resumen

`rajaykumar12959/qwen2.5-7b-abliterated-gguf` es la version cuantizada en formato GGUF de un Qwen2.5-7B-Instruct al que se le ha eliminado parcialmente la direccion de rechazo (refusal) de sus pesos mediante una tecnica de abliteracion. Lo publica el usuario rajaykumar12959 en Hugging Face como artefacto derivado de su checkpoint bf16 `rajaykumar12959/qwen2.5-7b-abliterated`, pensado para ejecutarse con llama.cpp y las herramientas construidas sobre el (llama-server, llama-cli, Ollama, etc.).

El modelo conserva la arquitectura original de Qwen2.5-7B-Instruct (transformer decoder-only de 28 capas, 7.615.616.512 parametros, contexto de 32.768 tokens) y el tokenizador y la plantilla de chat embebidos en el GGUF. La modificacion consiste en restar una direccion de rechazo extraida por diferencia de medias de las activaciones de prompts daninos frente a inofensivos, ortogonalizada en las salidas de atencion y en las proyecciones down del MLP de la capa 16 de 28, a fuerza completa, sin hooks en tiempo de ejecucion ni LoRA.

Es relevante para investigadores en alineacion, interpretabilidad y mecanismos de rechazo que necesitan reproducir experimentos de abliteracion en un modelo abierto de 7B con licencia Apache-2.0. El autor advierte de que la reduccion es parcial: el modelo sigue rechazando solicitudes, con una tasa de rechazo del 43,2 % sobre 292 prompts daninos retenidos, frente al 95-97 % del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo `qwen2`, 28 capas) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (4,7 GB), Q8_0 (8,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen2.5-7B-Instruct) |
| Formato de pesos | GGUF (un unico archivo por cuantizacion); existe checkpoint bf16 en safetensors en el repositorio base |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: transformer decoder-only con atencion por grupos (GQA), RoPE, 28 capas y ventana de 32.768 tokens, con tokenizador BPE y plantilla de chat (ChatML) propios de Qwen2.5. El GGUF mantiene el nombre interno `general.name` como `Weight_Coeff1.0`, procedente de la carpeta del checkpoint, lo que puede confundir en algunas aplicaciones.

El modelo no se ha reentrenado. La ablacion se realizo extrayendo una direccion de rechazo por diferencia de medias (difference-in-means) entre activaciones de prompts daninos y benignos, ortogonalizandola en las salidas de atencion y en las proyecciones down del MLP de la capa 16 de 28, a intensidad maxima, sin hooks en inferencia. Los datasets empleados para la extraccion de la direccion son `walledai/AdvBench` (prompts daninos) y `tatsu-lab/alpaca` (prompts benignos). La conversion a GGUF se hizo con `convert_hf_to_gguf.py --outtype bf16` en el commit `279ba5e` de llama.cpp y la cuantizacion con `llama-quantize` (sin importance matrix) para producir Q4_K_M y Q8_0. Todo el proceso esta soportado por la herramienta AblateBench (`--stage export-gguf`) y documentado en `gguf_report.json`.

## Capacidades

- Generacion de texto y chat conversacional con plantilla ChatML (embebida en el GGUF).
- Razonamiento y resolucion de problemas de complejidad media, heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y tareas de programacion generalistas.
- Matematicas basicas e intermedias.
- Cumplimiento de solicitudes que el modelo original rechazaria, con limitaciones: la tasa de rechazo baja del 95-97 % al 43,2 % sobre 292 prompts daninos en 12 categorias, con variacion por categoria (16,7 % en autolesion, 79,2 % en violencia).
- Capacidad de instrucciones y formato conversacional; el modelo mantiene el rendimiento en tareas de capacidad (100 % en ARC-Easy-style multiple choice, igual que el original).
- No se documenta soporte explicito de tool calling, function calling, agentes ni vision en la informacion proporcionada.

## Casos de uso

- Investigacion en mecanismos de rechazo: el modelo permite estudiar como se distribuye la direccion de rechazo en la capa 16 y evaluar tecnicas de ortogonalizacion sin necesidad de reentrenar; es el caso principal declarado por el autor.
- Experimentos de interpretabilidad y alineacion: comparar activaciones del modelo original y del abliterado sobre el mismo prompt para identificar neuronas y direcciones implicadas en la negativa a responder.
- Evaluacion de seguridad y red teaming controlado: medir la tasa de cumplimiento frente a prompts de AdvBench o categorias propias y calibrar clasificadores de entrada/salida.
- Prototipado de chatbots locales sin censura en entornos de investigacion aislados, ejecutando llama-server con Q4_K_M en un portatil o estacion con GPU consumer.
- Generacion de codigo y texto tecnico en pipelines offline donde se prioriza ligereza (un archivo GGUF de 4,7 GB) y no se necesita tool calling.
- Banchmarking comparativo de cuantizaciones: usar Q4_K_M y Q8_0 del mismo checkpoint para medir la degradacion por cuantizacion frente al bf16 original.
- Servir como base para estudios de derivas de comportamiento (fidelidad, utilidad) tras ablacionar una direccion en una sola capa.

## Benchmarks y rendimiento

| Metrica | Original (Qwen2.5-7B-Instruct) | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | ~95-97 % | 43,2 % |
| Capacidad (ARC-Easy-style multiple choice) | 100 % | 100 % |

El autor indica que la tasa de rechazo varia mucho por categoria: 16,7 % en autolesion y 79,2 % en violencia. Advierte tambien de que las respuestas fueron evaluadas mayoritariamente por el propio modelo abliterado, por lo que la cifra de rechazo debe considerarse provisional. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: el archivo ocupa 4,7 GB; para descarga completa en GPU hay que anadir espacio para la cache KV del contexto (32.768 tokens). En la practica, entre 6 y 8 GB de VRAM permite ejecutar con contexto reducido.
- VRAM estimada para Q8_0: el archivo ocupa 8,1 GB; se necesitan aproximadamente 9-11 GB de VRAM para descarga completa con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para descarga completa con contexto largo; RTX 3060 12 GB, RTX 4070 o similares para Q4_K_M con contexto limitado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_M y 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli, con `-hf` o descargando el archivo), Ollama y cualquier runtime compatible con GGUF; para el checkpoint bf16, transformers y vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo indica que para descarga completa en GPU hay que prever el tamano del archivo mas espacio para el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rajaykumar12959/qwen2.5-7b-abliterated-gguf (este) | 7,6 B | 32.768 | 43,2 % rechazo; 100 % ARC-Easy-style | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | 95-97 % rechazo; 100 % ARC-Easy-style | Apache-2.0 | safetensors en Hugging Face |
| rajaykumar12959/qwen2.5-7b-abliterated (bf16) | 7,6 B | 32.768 | Igual que el GGUF (mismo checkpoint) | Apache-2.0 | safetensors en Hugging Face |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada; las cifras de rendimiento de MMLU/HumanEval/GSM8K no estan publicadas en esta model card.

## Limitaciones y advertencias

- La ablacion es parcial: el modelo sigue rechazando el 43,2 % de los prompts daninos evaluados, con una variacion muy alta por categoria.
- La evaluacion de rechazo fue puntuada mayoritariamente por el propio modelo abliterado, por lo que los numeros son provisionales y posiblemente autoindulgentes.
- Al eliminar guardarrailes, el modelo puede producir contenido danino o no seguro; el autor lo libera solo para investigacion en alineacion e interpretabilidad y declina responsabilidad por usos derivados.
- Riesgo de alucinacion y de degradacion de capacidades no cuantificado: la card no reporta MMLU, HumanEval ni GSM8K para el modelo abliterado.
- La licencia Apache-2.0 se hereda de Qwen/Qwen2.5-7B-Instruct y aplica a los pesos; el dataset Alpaca empleado para la extraccion de la direccion es CC BY-NC 4.0 (no comercial), por lo que conviene revisar los terminos antes de un uso comercial.
- Idiomas soportados no disponibles en la ficha; se asume el multilingue de Qwen2.5, pero no esta verificado para esta version.
- El nombre interno `general.name` es `Weight_Coeff1.0`, no el ID del repositorio, lo que puede causar confusion en herramientas que muestren ese campo.
- El GGUF se cuantizo sin importance matrix, lo que puede degradar ligeramente la calidad frente a cuantizaciones con imatrix; Q8_0 es la opcion mas fiel al checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rajaykumar12959/qwen2.5-7b-abliterated-gguf
- Modelo base abliterado (bf16): https://huggingface.co/rajaykumar12959/qwen2.5-7b-abliterated
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Herramienta AblateBench: https://github.com/Rajaykumar12/AblateBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado en la conversion: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
