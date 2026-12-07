# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantizacion en 4 bits del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only de 3.212.749.824 parametros desarrollado por Meta, con una ventana de contexto de 128K tokens en su version original. Esta version cuantizada reduce el peso del repositorio a 1,9 GB, lo que permite ejecutar el modelo en equipos Mac con memoria unificada de 16 GB o superior.

La relevancia de esta ficha radica en que no se trata de una cuantizacion generica: Xylolabs aplica una calibracion basada en el metodo OBS (Optimal Brain Surgeon) con precision mixta (4/6/8 bits) y escalas, sesgos y normalizaciones en BF16. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegar el modelo.

El modelo esta pensado para inferencia local en macOS mediante la libreria mlx_lm, y se ofrece junto a una variante de 8 bits (Xylolabs/Llama-3.2-3B-MLX-8bit) para quienes priorizan fidelidad sobre tamano. La licencia es la Llama 3.2 de Meta, que impone restricciones de uso comercial y de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens segun la model card del autor (el modelo base soporta 128K) |
| Tipos de cuantizacion | 4-bit con precision mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (MLX), repositorio de 1,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B de Meta: un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado por Meta sobre un corpus multilingue y alineado mediante tecnicas de preferencia (RLHF/DPO) segun la documentacion publica del modelo base. Esta ficha no dispone de detalles adicionales sobre la composicion exacta del dataset ni el numero de tokens de entrenamiento, que corresponden a la model card original de Meta.

La innovacion tecnica de esta version concreta es el proceso de cuantizacion. Xylolabs aplica calibracion Hessiana OBS para asignar precision variable por capa (4, 6 u 8 bits) con grupos de 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que documenta la degradacion introducida por la cuantizacion. No se mencionan tecnicas de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en el formato estandar de Llama 3.2.
- Razonamiento, codigo y matematicas heredados del modelo base de Meta (no se documentan evaluaciones especificas en esta ficha).
- Soporte de tool calling y function calling segun el modelo base, aunque no se verifica en la model card de esta cuantizacion.
- Capacidades multilingues del modelo base, sin lista de idiomas confirmada en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking en esta version.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB de memoria unificada, con contexto de hasta 32K tokens, para prototipado y pruebas sin conexion.
- Asistente de escritura offline: generar borradores, resumir documentos y reescribir texto en un editor local, aprovechando que el modelo cabe en memoria unificada y no requiere GPU dedicada.
- Generacion de codigo en el portatil: autocompletar funciones y explicar fragmentos de codigo en un IDE local, con latencia aceptable en Apple Silicon gracias al formato MLX nativo.
- Clasificacion y extraccion de informacion: procesar lotes de documentos con prompts estructurados para extraer entidades o etiquetas, usando la ventana de 32K para contextos largos.
- Chatbot de soporte en prototipos: desplegar un asistente multi-turno en un Mac Studio para demos internas, con la advertencia de que la cuantizacion 4-bit introduce divergencia respecto al BF16.
- Evaluacion comparativa de cuantizaciones: usar esta version junto a la de 8 bits del mismo autor para medir el impacto de la precision en tareas concretas antes de elegir el despliegue.
- Educacion e investigacion: estudiar el efecto de OBS y precision mixta en la calidad de un modelo de 3B, con metricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 1,85 GB | 3,41 GB |
| WikiText-2 KL | 0,035929 | 0,0010348658259431806 |
| WikiText-2 top-1 | 90,18% | 97,68137254901961% |
| Held-out KL | 0,036630 | 0,0010924227811729015 |
| Held-out top-1 | 88,92% | 97,63725490196077% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,9 GB; con overhead de ejecucion en MLX, encaja en equipos de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en consumer GPU: si, en Mac con 16 GB o mas de memoria unificada; no aplica a GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tabla de compatibilidad del autor: MacBook Air/Mac mini 16 GB, MacBook Pro/Mac mini 24 GB, MacBook Pro 36 GB, MacBook Pro/Mac mini 48 GB, MacBook Pro/Mac Studio 64 GB, Mac Studio 128 GB, Mac Studio Ultra 256 GB, todos con contexto de 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3,21B | 32K (card) | MLX safetensors | llama3.2 | Hugging Face, 79 descargas |
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3,21B | 32K (card) | MLX safetensors | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B | 3,21B | 128K | safetensors BF16 | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia KL de 0,0359 y un acuerdo top-1 del 90,18% en WikiText-2 frente al BF16; para tareas sensibles a la fidelidad, la version de 8 bits reduce el KL a 0,00103.
- La model card indica contexto de 32K, inferior a los 128K del modelo base; no se aclara si es una limitacion del formato o de la configuracion de despliegue.
- Solo funciona con la libreria MLX en Apple Silicon; no es portable a CUDA, ROCm ni CPU generica sin conversion adicional.
- La licencia llama3.2 de Meta impone restricciones de uso comercial, redistribucion y politicas de uso aceptable; es necesario revisar los terminos antes de produccion.
- Riesgo de alucinacion inherente al modelo base de 3B, agravado por la cuantizacion; no se documentan evaluaciones de sesgo ni de seguridad en esta version.
- No se publica lista de idiomas soportados ni evaluaciones multilingues para esta cuantizacion.
- El repositorio tiene 79 descargas y 0 likes, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit/blob/main/BENCHMARKS.md
