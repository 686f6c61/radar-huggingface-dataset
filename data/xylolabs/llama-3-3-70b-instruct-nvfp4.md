# Xylolabs/Llama-3.3-70B-Instruct-NVFP4

## Resumen

Llama-3.3-70B-Instruct-NVFP4 es una cuantizacion de 4 bits del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs. El checkpoint original en BF16 ocupa 141,11 GB y se reduce a 42,71 GB repartidos en 9 shards de safetensors, aplicando NVFP4 con formato `compressed-tensors` y esquema `W4A16` (pesos de 4 bits, activaciones de 16 bits). Los 560 pesos lineales de atencion y MLP se cuantizan a 4 bits E2M1 con micro-escalas E4M3 y `group_size=16`, mientras que los embeddings de tokens, `lm_head` y las capas RMSNorm se mantienen en BF16 exacto.

El modelo hereda las capacidades conversacionales y de razonamiento del Llama 3.3 70B Instruct original, pero con un requisito de memoria notablemente menor, lo que permite desplegarlo en GPUs de 80 GB o incluso en configuraciones multi-GPU de consumo. Es relevante ahora porque NVFP4 es el formato de cuantizacion nativo de las GPUs Blackwell de NVIDIA, y este build muestra una ruta practica para servir modelos de 70B con precision efectiva cercana al BF16.

Advertencia importante del propio autor: este build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; el autor indica que hay una build corregida en camino y recomienda usar el modelo original mientras tanto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (Llama 3.3), cuantizado a NVFP4 |
| Parametros totales | 70B (modelo base); recuento del checkpoint cuantizado no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits E2M1 con micro-escalas E4M3, `group_size=16`), formato `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (9 shards, 42,71 GB) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.3-70B-Instruct de Meta, un transformer denso de 70B parametros con atencion multi-cabeza agrupada (GQA) y MLP con SwiGLU. Esta build no reentrena el modelo: aplica cuantizacion post-entrenamiento NVFP4 sobre los pesos lineales de atencion y MLP, manteniendo en BF16 los embeddings, `lm_head` y todas las RMSNorm. La cuantizacion usa el formato `compressed-tensors` de la libreria `llm-compressor`, con pesos de 4 bits en formato E2M1 y micro-escalas E4M3 por grupo de 16 elementos.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion proporcionada. El autor publica una evaluacion comparativa frente al modelo BF16 en una GPU NVIDIA H200 SXM, midiendo divergencia KL y acuerdo Top-1 sobre conjuntos de evaluacion de wiki, chat y held-out.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredado de Llama-3.3-70B-Instruct.
- Razonamiento multi-paso y matematicas, segun las capacidades del modelo base.
- Generacion y comprension de codigo.
- Soporte de tool calling y function calling (capacidad del modelo base).
- Uso en agentes y pipelines multi-paso (capacidad del modelo base).
- Capacidades multilingues del modelo base (idiomas exactos no disponibles).
- No incluye vision, audio ni modo thinking segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en modo instruct; su tamano de 70B le da capacidad de seguir instrucciones complejas, y la cuantizacion NVFP4 reduce el coste de servir cada sesion frente al BF16.
- Generacion de codigo asistida: el modelo base soporta tool calling, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Analisis y resumen de documentos largos: el modelo base tiene ventana de contexto amplia (no confirmada en esta ficha), adecuada para resumir informes o extraer datos estructurados.
- Prototipado de agentes en GPUs Blackwell: NVFP4 es el formato nativo de las GPUs Blackwell de NVIDIA, por lo que este build permite probar agentes de 70B con menor huella de memoria.
- Evaluacion de cuantizacion en produccion: util para equipos que quieran medir el impacto real de NVFP4 frente a BF16 en sus propios datos, usando las metricas KL y Top-1 publicadas como referencia.
- Despliegue en infraestructura con VRAM limitada: al ocupar 42,71 GB, el modelo cabe en una sola GPU de 48 GB o 80 GB, o en configuraciones multi-GPU de consumo, algo inviable con el BF16 de 141 GB.
- Servicio de generacion de texto con TGI: el checkpoint incluye el tag `text-generation-inference` y `endpoints_compatible`, pensado para despliegue con Text Generation Inference.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en una NVIDIA H200 SXM frente al modelo BF16 (`meta-llama/Llama-3.3-70B-Instruct` @ `6f6073b42301`):

| Precision | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Mean Top-1 | Greedy Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16 NVFP4 | 42,71 GB | 0,0789 | 0,0186 | 0,0281 | 0,0419 | 93,50% | 33/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 42,71 GB en disco; en inferencia hay que sumar KV cache y overhead, por lo que se recomienda al menos 48 GB de VRAM.
- GPUs recomendadas: NVIDIA H200 SXM (usada en la evaluacion del autor), B200/GB200 (Blackwell, con soporte nativo NVFP4), H100 80 GB.
- Cabe en GPU de consumo: no en una sola GPU de 24 GB; si en configuraciones multi-GPU o en GPUs profesionales de 48 GB.
- Opciones de despliegue: Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), transformers con `compressed-tensors`. El autor advierte de problemas de precision en vLLM con este build concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.3-70B-Instruct-NVFP4 | 70B | No disponible | NVFP4 W4A16 (42,71 GB) | Llama 3.3 Community | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct | 70B | No disponible | BF16 (141,11 GB) | Llama 3.3 Community | Hugging Face |
| Otras cuantizaciones de Llama-3.3-70B (GGUF, AWQ, GPTQ) | 70B | No disponible | 4-8 bits | Llama 3.3 Community | Hugging Face |

La ventaja principal de este build frente al BF16 es la reduccion de 141,11 GB a 42,71 GB con una divergencia KL media de 0,0419 y un 93,50% de acuerdo Top-1. No hay datos comparativos publicados frente a otras cuantizaciones de 4 bits en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que este build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; recomienda usar el modelo original hasta que publique una build corregida.
- Al ser una cuantizacion de 4 bits, existe degradacion respecto al BF16 (Mean KL de 0,0419, Top-1 del 93,50%).
- Riesgo de alucinacion heredado del modelo base; no se ha medido especificamente tras la cuantizacion.
- Restricciones de licencia: Llama 3.3 Community License con Acceptable Use Policy; hay que revisar los terminos para uso comercial y redistribucion.
- Idiomas soportados no confirmados en la informacion disponible.
- Longitud de contexto no confirmada en la informacion disponible.
- El checkpoint solo es practico en GPUs con soporte NVFP4 o en entornos que lo emulen; en hardware sin soporte nativo el rendimiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos CSV: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/USE_POLICY.md
