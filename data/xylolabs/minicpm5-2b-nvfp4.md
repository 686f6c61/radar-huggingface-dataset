# Xylolabs/MiniCPM5-2B-NVFP4

## Resumen
MiniCPM5-2B-NVFP4 es una cuantizacion de pesos en formato NVFP4 (W4A16) del modelo openbmb/MiniCPM5-2B (revision 42433e90dad9), publicada por Xylolabs. Se trata de una variante de 4 bits en grupos de 16 pesos obtenida mediante OBS/GPTQ con ModelOpt, pensada para servir el modelo con vLLM usando cuantizacion `modelopt_fp4` en GPUs NVIDIA recientes. El repositorio ocupa 2,2 GB y las proyecciones fusionadas por vLLM comparten sus escalas FP4 globales.

La relevancia de esta ficha es de caracter practico: permite desplegar un modelo de 2B parametros de la familia MiniCPM con ventana de contexto de 32 768 tokens en un entorno de unos 8 GB de VRAM, con una perdida de precision medida frente a BF16 (KL media de 0,04967 y 89,89 % de coincidencia top-1 sobre bloques de 512 tokens). Frente a BF16, la perplejidad en WikiText-2 pasa de 21,2 a 21,6 y en held-out de 23,9 a 24,5, tanto en NVIDIA H200 como en NVIDIA DGX Spark.

La informacion disponible sobre idiomas, parametros activos, arquitectura y datos de entrenamiento del modelo base no aparece en la model card del repositorio cuantizado; solo se enlaza la model card original de openbmb/MiniCPM5-2B. Por tanto, esos campos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `llama` (etiqueta `architectures` del repo); detalles internos del modelo base no disponibles |
| Parametros totales | 2B (segun nombre del modelo base; recuento de parametros del repo no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (valor usado en el comando de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16, cuantizacion en grupos de 16 pesos, generada con ModelOpt + OBS/GPTQ; pesos de 4 bits, activaciones de 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,2 GB) |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento de openbmb/MiniCPM5-2B en una revision concreta (42433e90dad95123ab87729fd7011e7110629556). El metodo es OBS/GPTQ aplicado en grupos de 16 pesos con el formato NVFP4 de ModelOpt (4 bits para los pesos, 16 bits para activaciones, W4A16). Las proyecciones que vLLM fusiona en tiempo de carga comparten escalas FP4 globales, de modo que el particionado de la cuantizacion esta disenado para la ruta de ejecucion de vLLM.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineamiento como RLHF o DPO) ni innovaciones de arquitectura especificas. Se conoce el resultado de la cuantizacion: frente a BF16, la divergencia KL media es de 0,04967 y la coincidencia top-1 del 89,89 %, medidos sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out, de 512 tokens y evaluando las posiciones 256 a 510 de cada bloque.

## Capacidades
- Generacion de texto conversacional (etiqueta `conversational` y `pipeline_tag: text-generation`).
- Inferencia compatible con Text Generation Inference (`text-generation-inference`, `endpoints_compatible`).
- Ejecucion optimizada en vLLM con `--quantization modelopt_fp4`.
- Contexto de hasta 32 768 tokens en la configuracion de referencia.
- Razonamiento, codigo, matematicas, tool calling o modo de razonamiento explicito: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es solo `text-generation`.
- Multilingue: no disponible (el campo `languages` no esta informado).

## Casos de uso
- Servicio de chat en produccion con vLLM: el modelo se puede levantar con `vllm serve Xylolabs/MiniCPM5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`, lo que da una API compatible con OpenAI sobre pesos de 2,2 GB y un cache de 1,4 GB para 32K de contexto.
- Despliegue en estaciones de trabajo con GPU de 8 GB: al ocupar los pesos 2,2 GB y el cache de contexto 1,4 GB, cabe en GPUs consumer de gama alta con margen para los buffers de vLLM y otras cargas.
- Prototipado de asistentes conversacionales sobre texto en entornos con memoria limitada: el modelo base esta etiquetado como conversacional, por lo que es adecuado para flujos de dialogo multi-turno mientras el contexto quepa en 32 768 tokens.
- Evaluacion de pipelines de inferencia cuantizada: el repositorio publica KL y perplejidad frente a BF16, lo que permite usar el modelo como caso de prueba para validar la precision de un despliegue NVFP4 antes de pasar a modelos mayores.
- Integracion en plataformas gestionadas compatibles con TGI: las etiquetas `text-generation-inference` y `endpoints_compatible` indican que el artefacto esta preparado para endpoints gestionados, no solo para ejecucion local.
- Banco de pruebas de cuantizacion para desarrolladores de infraestructura: al ser una cuantizacion de terceros sobre un modelo publico, sirve para reproducir la metodologia OBS/GPTQ con grupos de 16 pesos y escalas FP4 compartidas en proyecciones fusionadas.
- Ejecucion en dispositivos con memoria unificada como DGX Spark: la card reporta resultados equivalentes en H200 y DGX Spark (perplejidad de 21,6 en WikiText-2 y 24,5 en held-out), y recomienda `--gpu-memory-utilization 0.8` cuando la CPU comparte memoria con la GPU.

## Benchmarks y rendimiento
La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de la cuantizacion frente a BF16 y perplejidad:

| Metrica | Valor |
|---|---|
| Tamano de los pesos | 2,18 GB |
| WikiText-2 KL (frente a BF16) | 0,03607 |
| Chat KL | 0,05870 |
| Held-out KL | 0,05425 |
| Mean KL | 0,04967 |
| Top-1 agreement | 89,89 % |

| Configuracion en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 21,6 | 24,5 |
| BF16, NVIDIA H200 | - | 21,2 | 23,9 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 21,6 | 24,5 |
| BF16, NVIDIA DGX Spark | - | 21,2 | 23,9 |

Nota de la card: con activaciones tambien en 4 bits, la perplejidad en DGX Spark fue de 23,4 y 27,4 en lugar de 21,6 y 24,5. Las metricas se midieron sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out de 512 tokens, evaluando las posiciones 256 a 510.

## Requisitos de hardware
- VRAM estimada para inferencia: 2,2 GB de pesos mas 1,4 GB de cache para un contexto de 32 768 tokens. Con los buffers de vLLM, la card recomienda planificar una GPU de 8 GB.
- GPUs recomendadas: NVIDIA H200 y NVIDIA DGX Spark (configuraciones verificadas). El formato NVFP4 depende de soporte de CUDA y de la ruta `modelopt_fp4` de vLLM.
- GPU consumer: si cabe en GPUs con al menos 8 GB de VRAM dedicada; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando de referencia probado en vLLM 0.35.0rc1.dev499) y endpoints compatibles con TGI, segun las etiquetas del repo. Otros motores (llama.cpp, Ollama) no estan indicados.
- Memoria unificada: en DGX Spark la card sugiere `--gpu-memory-utilization 0.8` para dejar memoria a la CPU, que comparte memoria con la GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision/cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-NVFP4 | 2B (segun nombre) | 32 768 | NVFP4 W4A16, 2,18 GB | Apache 2.0 | Perplejidad 21,6 (WikiText-2), 24,5 (held-out); Mean KL 0,04967 |
| openbmb/MiniCPM5-2B (BF16) | 2B (segun nombre) | no disponible en esta ficha | BF16 | Apache 2.0 (aparentemente, no verificado) | Perplejidad 21,2 (WikiText-2), 23,9 (held-out) |
| Otros modelos de 2B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion disponible es frente al modelo base en BF16: la cuantizacion anade 0,4 puntos de perplejidad en WikiText-2 y 0,6 en held-out, con una coincidencia top-1 del 89,89 %. No hay datos para comparar con otras familias de 2B.

## Limitaciones y advertencias
- Solo pesos cuantizados: requiere una ruta de ejecucion con soporte NVFP4, en la practica vLLM con `--quantization modelopt_fp4`; no es un checkpoint generico que se pueda cargar en cualquier motor.
- Perdida de calidad medible: 89,89 % de coincidencia top-1 y KL media de 0,04967 frente a BF16. Con activaciones de 4 bits adicionales la degradacion crece (perplejidad 23,4 y 27,4 en DGX Spark).
- La cuantizacion asume la fusion de proyecciones de vLLM: usar otro motor o cambiar el grafo de fusion puede romper la comparticion de escalas FP4 globales.
- Contexto: la longitud de 32 768 tokens corresponde a la configuracion usada en el comando de ejemplo; no se documenta la longitud nativa del modelo base.
- Idiomas, sesgos y riesgo de alucinacion: no hay informacion en la model card; al tratarse de un modelo de 2B, deben validarse en el dominio concreto antes de produccion.
- Datos de entrenamiento y alineamiento del modelo base no documentados en esta ficha; consultar la model card de openbmb/MiniCPM5-2B.
- Licencia Apache 2.0 declarada por el autor y heredada del proyecto upstream; revisar `NOTICE` y la licencia del modelo base antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; el tamano de 2B procede del nombre del modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Model card del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/blob/42433e90dad95123ab87729fd7011e7110629556/README.md
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados brutos: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/LICENSE y avisos: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/NOTICE
