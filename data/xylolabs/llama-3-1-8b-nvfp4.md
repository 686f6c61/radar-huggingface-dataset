# Xylolabs/Llama-3.1-8B-NVFP4

## Resumen
Xylolabs/Llama-3.1-8B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits de pesos, escalas FP4/FP8 del motor ModelOpt de NVIDIA) del checkpoint meta-llama/Llama-3.1-8B de Meta, publicada por Xylolabs el 21 de diciembre de 2026. El objetivo es reducir el peso del modelo de los aproximadamente 16 GB en BF16 a 6,03 GB, manteniendo una divergencia KL media de 0,03447 y un 91,25 % de acuerdo top-1 frente al original en BF16.

El modelo conserva la arquitectura y la ventana de contexto de Llama 3.1-8B (transformer autoregresivo con GQA y 128 000 tokens), pero la cuantizacion limita la ejecucion practica en vLLM con `--max-model-len 32768`, que es la configuracion validada por el autor. La ficha resulta relevante porque documenta una cuantizacion NVFP4 especifica para hardware de NVIDIA (DGX Spark) con metricas de fidelidad reproducibles, algo poco habitual en checkpoints cuantizados de terceros.

El checkpoint se publica bajo la Llama 3.1 Community License, la misma del modelo base de Meta, por lo que hereda sus restricciones de uso comercial y su politica de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con Grouped-Query Attention (GQA), heredada de Llama 3.1-8B |
| Parametros totales | 8 000 millones (8B, segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens en el modelo base; la ejecucion documentada usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16 en el checkpoint; existen variantes con activaciones de 4 bits segun la model card) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun el modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (repo de 6,0 GB); pipeline transformers y soporte text-generation-inference |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.1-8B: un transformer denso autoregresivo con atencion de consulta agrupada (GQA), entrenado por Meta sobre mas de 15 billones de tokens de una mezcla nueva de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. Las versiones instruct se alinearon con SFT y RLHF. Xylolabs no reentrena el modelo: aplica cuantizacion NVFP4 de pesos mediante ModelOpt de NVIDIA sobre el checkpoint `d04e592bb4` de Meta.

La innovacion del checkpoint es el esquema de cuantizacion y su calibracion. Las capas que vLLM fusiona comparten una unica escala y los ficheros no incluyen escalas de activacion (actualizacion del 23 de diciembre de 2026). La evaluacion se realizo sobre 80 ventanas de WikiText-2, 38 de chat y 40 held-out de 512 tokens frente a BF16, usando las mismas escalas que aplica vLLM en inferencia.

## Capacidades
- Generacion de texto en modo chat y completado, con la plantilla de Llama 3.1 (incluidas las etiquetas think del chat template original).
- Razonamiento de varios pasos y matematica dentro de los limites propios del modelo de 8B.
- Generacion de codigo y respuesta tecnica; el modelo base se entreno sobre texto multilingue y codigo.
- Soporte de tool calling / function calling segun el formato de herramientas de Llama 3.1.
- Uso en flujos de agentes y razonamiento encadenado, con contexto efectivo de hasta 32 768 tokens en la configuracion validada.
- Capacidad multilingue en ocho idiomas declarados por Meta.
- Integracion con text-generation-inference y endpoints compatibles, tal como indican los tags del repositorio.

## Casos de uso
- Asistente conversacional de contexto medio: con 32 768 tokens efectivos validados en vLLM, cubre sesiones largas de soporte y preguntas frecuentes con historial extenso sin superar los 6 GB de pesos.
- Despliegue en hardware NVIDIA de un solo nodo: el checkpoint fue probado en un DGX Spark, lo que permite servir el modelo en un dispositivo compacto con cuantizacion NVFP4 nativa.
- Generacion de codigo en pipelines internos: el soporte de function calling y las plantillas de Llama 3.1 permiten integrarlo en herramientas de asistencia a desarrolladores con menor huella de memoria que el BF16.
- Resumen y extraccion de informacion en documentos tecnicos: la ventana de contexto original de 128k y la cuantizacion permiten procesar documentos extensos en entornos con VRAM limitada, siempre respetando el limite practico de 32k.
- Prototipado rapido de agentes: se puede levantar con `vllm serve --quantization modelopt_fp4` para validar flujos multi-paso antes de migrar a versiones sin cuantizar.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir degradacion de perplejidad (KL media 0,03447, top-1 91,25 %) frente a BF16 en tareas de chat y texto generico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano | 6,03 GB |
| KL WikiText-2 | 0,04148 |
| KL chat | 0,02723 |
| KL held-out | 0,03472 |
| KL media | 0,03447 |
| Acuerdo top-1 | 91,25 % |
| Perplejidad WikiText-2 (NVFP4, solo pesos) | 10,1 |
| Perplejidad held-out (NVFP4, solo pesos) | 11,5 |
| Perplejidad WikiText-2 (BF16, DGX Spark) | 9,7 |
| Perplejidad held-out (BF16, DGX Spark) | 11,2 |
| Perplejidad NVFP4 con activaciones 4 bits | 10,7 / 12,2 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a divergencia frente al modelo base y perplejidad, no a evaluaciones academicas.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 6,0 GB y los pesos cuantizados 6,03 GB; en inferencia hay que sumar cache KV para la ventana configurada, con un pico aproximado de 8-10 GB segun el contexto.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor); hardware NVIDIA con soporte NVFP4/ModelOpt. No se declaran requisitos minimos para GPUs sin soporte FP4.
- Cabe en GPUs de consumo: no se confirma en la informacion disponible; el formato NVFP4 depende de kernels especificos de vLLM y es caracteristico de arquitecturas NVIDIA recientes.
- Despliegue: vLLM (`--quantization modelopt_fp4`), text-generation-inference y transformers con la libreria adecuada; no se documenta soporte en llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-NVFP4 | 8B | 128k (32k validado) | NVFP4 | Llama 3.1 Community | 6,03 GB, perplejidad WT-2 10,1 |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | BF16 | Llama 3.1 Community | Referencia, perplejidad WT-2 9,7 |
| Otros checkpoints FP4/INT4 de Llama 3.1-8B | 8B | 128k | 4 bits | Llama 3.1 Community | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias
- La cuantizacion introduce degradacion medible: la perplejidad en WikiText-2 sube de 9,7 a 10,1 y el acuerdo top-1 es del 91,25 %.
- El checkpoint solo hace redondeo de pesos; la variante con activaciones de 4 bits empeora la perplejidad (10,7 y 12,2), segun el autor.
- La ejecucion documentada limita la ventana a 32 768 tokens, por debajo de los 128k nominativos del modelo base.
- El autor esta etiquetado con 8-bit y `modelopt`, pero los pesos se describen como NVFP4; la terminologia del repositorio no es del todo consistente.
- El modelo hereda sesgos y posibles alucinaciones de Llama 3.1; es un modelo de 8B con corte de conocimiento de diciembre de 2023.
- La Llama 3.1 Community License exige cumplimiento de su politica de uso y atribucion a Llama; conviene revisar los requisitos de mención para productos comerciales.
- Requiere kernels y versiones concretas de vLLM con soporte `modelopt_fp4`; fuera de ese motor la ejecucion no esta documentada por el autor.
- Reputacion muy incipiente: 126 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Recetas de uso: https://github.com/meta-llama/llama-recipes
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia de cuantizacion: https://arxiv.org/abs/2204.05149
- Metricas adicionales: BENCHMARKS.md y accuracy-by-size.csv (en el propio repositorio)
