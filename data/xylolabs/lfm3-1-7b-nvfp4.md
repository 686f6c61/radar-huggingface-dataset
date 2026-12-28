# Xylolabs/LFM3-1.7B-NVFP4

## Resumen

LFM3-1.7B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de peso, 16 bits de activacion, W4A16) del modelo LiquidAI/LFM3-1.7B, publicada por Xylolabs. El modelo base es un generador de texto conversacional de Liquid AI con aproximadamente 1,7 mil millones de parametros, y esta variante reduce el peso en disco hasta 1,35 GB (1,4 GB de repo) manteniendo la fidelidad respecto al BF16 original.

La cuantizacion cubre 142 capas de atencion, convolucion y MLP con pesos de 4 bits, mientras que los embeddings (que actuan tambien como capa de salida), las convoluciones depthwise y 11 compuertas de atencion permanecen en BF16. El objetivo es habilitar el despliegue en vLLM con el backend modelopt_fp4 sobre GPUs de gama consumer y nodos compactos como el NVIDIA DGX Spark.

Es relevante porque demuestra una cuantizacion FP4 con degradacion medida y acotada (KL medio de 0,06680 y 87,50 % de acuerdo top-1 frente a BF16), lo que permite servir un contexto de hasta 32K tokens con menos de 8 GB de VRAM total. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente (28 de diciembre de 2026) con validacion limitada por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion, convolucion y MLP (lineage LFM3 de Liquid AI) |
| Parametros totales | Aproximadamente 1,7 mil millones (segun nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun comando de servicio de la model card) |
| Tipos de cuantizacion | NVFP4 peso-solo (W4A16); 142 capas en 4 bits, resto en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | LFM Open License v1.0 (licencia "other", fichero LICENSE) |
| Formato de pesos | Safetensors; cuantizacion compatible con vLLM (modelopt_fp4) |

Datos adicionales: tamano de pesos 1,35 GB; tamano del repo 1,4 GB; SHA del modelo base `f72dfe95`; biblioteca transformers; pipeline text-generation.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7B de parametros que, segun la card, combina capas de atencion, convolucion y MLP. La variante NVFP4 no altera el entrenamiento ni los datos: es una cuantizacion post-entrenamiento generada por Xylolabs que mantiene en BF16 los componentes sensibles (embeddings/head compartidos, convoluciones depthwise y 11 compuertas de atencion) y baja a 4 bits 142 capas de computo.

La card reporta mediciones de fidelidad frente al modelo BF16: KL divergence de 0,04155 en WikiText-2, 0,09182 en chat y 0,06704 en ventanas held-out (80, 39 y 40 ventanas de 512 tokens respectivamente), con 87,50 % de acuerdo top-1. En vLLM 0.34.0 la perplejidad resultante es 24,97 en WikiText-2 y 29,12 en held-out, frente a 24,43 y 28,88 del BF16. Una variante adicional con activaciones tambien en 4 bits empeora sensiblemente (KL medio 0,16531, perplejidad 26,38 y 31,55), por lo que se publica solo el fichero con pesos en 4 bits y activaciones en 16. No se detalla en la informacion disponible el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto monologica y conversacional (tag `conversational`).
- Ejecucion en vLLM con cuantizacion `modelopt_fp4`, pensada para acelerar inferencia en GPUs NVIDIA con soporte FP4.
- Contexto de hasta 32.768 tokens segun la configuracion recomendada.
- Compatibilidad con endpoints de varios proveedores (tag `endpoints_compatible`) y con la libreria transformers.
- Capacidades de codigo, matematicas, razonamiento o tool calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo de razonamiento extendido o "thinking": no disponible.

## Casos de uso

- Servicio conversacional de bajo coste en una GPU de 8 GB: con 1,35 GB de pesos y hasta 0,7 GB de KV cache para 32K tiradas, un modelo de 1,7B en FP4 cabe holgadamente en una RTX 4060 Ti o similar, sirviendo chat multi-turno local.
- Asistente embebido en aplicaciones de escritorio o edge: al ser un repo de 1,4 GB y una sola GPU, permite ejecutar un chat privado en el portatil o en un mini-PC con vLLM sin salir al exterior.
- Evaluacion rapida de prompts y prototipado de pipelines: la cuantizacion mantiene una KL media de 0,06680 frente a BF16, lo que permite iterar prompts a velocidad FP4 antes de pasar a produccion con el modelo BF16.
- Despliegue en nodos NVIDIA DGX Spark o GPUs con soporte FP4: la combinacion vLLM 0.34.0 + `--quantization modelopt_fp4` esta documentada especificamente para este hardware.
- Generacion de resumenes y redaccion asistida sobre documentos de hasta 32K tokens: la ventana completa cabe en un solo contexto, util para resumen de informes o transcripciones largas.
- Base para fine-tuning posterior o LoRA en entornos con poca VRAM: al liberar memoria en pesos, queda mas presupuesto para adaptadores y activaciones, aunque la cuantizacion complica el ajuste (este uso no esta soportado directamente por la card).
- Clasificacion y etiquetado de texto a gran escala: 1,7B quantizado en 4 bits con throughput alto en vLLM reduce latencia por token frente a variantes de mayor tamano.

## Benchmarks y rendimiento

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 referencia |
|---|---|---|
| Tamano de pesos | 1,35 GB | No disponible |
| WikiText-2 KL | 0,04155 | 0 (referencia) |
| Chat KL | 0,09182 | 0 (referencia) |
| Held-out KL | 0,06704 | 0 (referencia) |
| KL medio | 0,06680 | 0 (referencia) |
| Acuerdo top-1 | 87,50 % | 100 % |
| Perplejidad WikiText-2 (vLLM) | 24,97 | 24,43 |
| Perplejidad held-out (vLLM) | 29,12 | 28,88 |

Notas: los datos proceden de la model card del autor y corresponden a vLLM 0.34.0 sobre NVIDIA DGX Spark, con 16 ventanas de 512 tokens por texto para la perplejidad. La variante con activaciones en 4 bits empeora a KL medio 0,16531 y perplejidad 26,38/31,55. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,4 GB para pesos, hasta 0,7 GB de KV cache para un contexto de 32K, y unos 2,1 GB de overhead medido de vLLM; la card recomienda planificar para una GPU de 8 GB.
- GPU recomendadas: NVIDIA DGX Spark (configuracion validada en la card); cualquier GPU NVIDIA con soporte FP4 o, como minimo, soporte NVFP4 a traves de vLLM.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas de VRAM (por ejemplo RTX 4060 Ti, RTX 3070, RTX 2080) siempre que el backend soporte el formato NVFP4.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`. No se menciona soporte en llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|
| Xylolabs LFM3-1.7B-NVFP4 | ~1,7B (4 bits peso) | 32.768 | LFM Open License v1.0 | KL medio 0,06680 frente a BF16; 1,35 GB pesos |
| LiquidAI/LFM3-1.7B (BF16) | ~1,7B | 32.768 | LFM Open License v1.0 | Referencia; perplejidad 24,43/28,88 |
| Otras cuantizaciones de LFM3-1.7B | ~1,7B | 32.768 | Idem | Mencionadas en `accuracy-by-size.csv`, pero datos no disponibles en la informacion proporcionada |
| Alternativas de la misma categoria (1-3B) | No disponible | No disponible | No disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; con 1,7B de parametros es esperable una tasa alta de errores factuales.
- Sesgos: no disponibles en la informacion proporcionada; el modelo base no documenta revision de sesgos en el material dado.
- Idiomas soportados: no aparecen listados en el repo; se desconoce el alcance multilingue.
- Licencia: LFM Open License v1.0 no cubre uso comercial por parte de entidades legales (incluidas filiales) con ingresos anuales de 10 millones de dolares o mas. Revisar LICENSE antes de produccion.
- Compatibilidad restringida: la cuantizacion NVFP4 esta disenada para vLLM con `modelopt_fp4`; otros backends (llama.cpp, Ollama, TGI) no estan soportados segun la card.
- Perdida de fidelidad: 12,5 % de desacuerdo top-1 y perplejidad ligeramente superior al BF16; no usar como referencia academica.
- Repositorio sin traccion: 0 descargas y 0 likes; no hay validacion independiente de terceros.
- La card advierte que con activaciones en 4 bits la degradacion crece de forma notable, por lo que no se recomienda esa configuracion.
- No es un modelo multimodal ni dispone de tool calling documentado en la informacion disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Paper referenciado en tags: arxiv:2612.00514 (no se ha podido verificar contenido en la informacion proporcionada)
- Ficheros auxiliares del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `NOTICE`, `LICENSE` (enlazados desde la model card)
