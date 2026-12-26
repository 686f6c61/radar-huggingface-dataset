# prithivMLmods/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 es un checkpoint multimodal unificado de 0,8 mil millones de parametros desarrollado por InclusionAI (1,75 GB en bfloat16) que fusiona 16 modelos especialistas de codigo abierto bajo licencia Apache 2.0 —10 generalistas y 6 verticales, tanto LLM como MLLM— construidos sobre Qwen/Qwen3.5-0.8B. La fusion se realiza mediante ModuleFit, un metodo de ajuste jerarquico de activaciones en FP64 que no requiere reentrenamiento ni introduce sobrecarga de inferencia.

La model card reporta que la fusion restaura la terminacion correcta de las etiquetas think (corrigiendo el bucle del modelo base bajo el protocolo de razonamiento por defecto) y alcanza una retencion del 123,81 % en el conjunto Common-8, con mejoras medias de +10,55 puntos en siete benchmarks. Cubre dominios heterogeneos: instrucciones y razonamiento, programacion, matematicas, uso de herramientas, grounding de interfaces graficas, OCR, decision visual, frances, lenguas africanas, medicina clinica, OCR en tailandes, comercio electronico y tareas espaciales encarnadas.

Esta variante GGUF, publicada por prithivMLmods, pone el modelo al alcance de equipos con poca memoria mediante cuantizaciones desde 3 hasta 16 bits, e incluye soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) integrado en los propios pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabezas MTP para decodificacion especulativa; fusion de 16 especialistas mediante ModuleFit |
| Parametros totales | 0,8B (etiqueta 0.8b; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 20.480 tokens (recomendado con `--max-model-len 20480` en vLLM) |
| Tipos de cuantizacion | BF16, F16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (calibradas con imatrix) |
| Idiomas soportados | Ingles, chino, multilingue (incluye frances, lenguas africanas y tailandes segun los dominios cubiertos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 17,1 GB); el modelo base se distribuye en safetensors para Transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y fusiona 16 especialistas de codigo abierto (10 generalistas y 6 verticales, repartidos entre LLM y MLLM) mediante ModuleFit, una tecnica de ajuste jerarquico de activaciones en precision FP64. Segun la model card, el proceso no implica reentrenamiento ni anade coste computacional en inferencia, lo que permite heredar capacidades de cada especialista en un unico checkpoint de 0,8B parametros. La fusion tambien corrige el problema de bucle del modelo base en el protocolo de pensamiento por defecto, restaurando el cierre correcto de las etiquetas think.

Los ficheros GGUF incorporan cabezas de Multi-Token Prediction (MTP) que predicen varios tokens futuros en un solo paso, habilitando decodificacion especulativa sin necesidad de un modelo borrador separado. La cuantizacion se ha calibrado con matrices de importancia (imatrix) generadas para este checkpoint. El trabajo se describe en el articulo arXiv:2612.38977.

## Capacidades

- Generacion de texto, razonamiento e instrucciones (IFEval, BBH, ARC-Challenge).
- Generacion de codigo y evaluacion de codigo en vivo (LiveCodeBench).
- Matematicas y razonamiento numerico (GSM8K, MATH-500 con 16K de contexto).
- Razonamiento cientifico de nivel avanzado (GPQA-Diamond).
- Comprension multimodal imagen-texto: MMBench-EN, MMMU, MMStar.
- OCR y analisis de documentos (incluye OCR en tailandes).
- Grounding de interfaces graficas (GUI) y uso de herramientas.
- Dominio clinico y sanitario (MedQA), comercio electronico chino (Chinese-EcomQA).
- Tareas espaciales encarnadas (EmbSpatial) y listas para IA embodied.
- Multilingue: ingles, chino, frances, lenguas africanas (AfriMMLU) y tailandes.
- Modo de pensamiento con etiquetas think, con terminacion restaurada respecto al modelo base.
- Compatibilidad con `AutoModelForImageTextToText` y `AutoProcessor` en Transformers, y con vLLM en BF16.

## Casos de uso

- Analisis de documentos y OCR en produccion: con contexto de hasta 20.480 tokens y soporte multimodal, permite extraer texto y estructura de facturas, formularios o documentos escaneados en un solo pase.
- Asistentes de atencion al cliente multilingues: cubre ingles, chino y lenguas africanas, con conversaciones multi-turno dentro de una ventana de 20K.
- Generacion de codigo asistida en editores: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para sugerencias y revision de codigo.
- Tutoria y resolucion de problemas matematicos: util para explicar pasos de razonamiento en plataformas educativas, apoyandose en GSM8K y MATH-500.
- Automatizacion de tareas en interfaces graficas: su capacidad de grounding GUI permite construir agentes que localizan y operan elementos de pantalla.
- Triaje clinico asistido: con MedQA como referencia, puede apoyar la recuperacion de informacion medica en aplicaciones de salud.
- Comercio electronico en chino: generacion de descripciones y respuestas a consultas de producto (Chinese-EcomQA).
- Robtica y agentes embodied: tareas espaciales y de navegacion (EmbSpatial) en plataformas con limites de VRAM.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados (base → fusion):

| Benchmark | Base | Fusion |
|---|---|---|
| ARC-Challenge | 43,43 | 66,30 |
| MMBench-EN | 62,70 | 80,20 |
| MMMU | 22,33 | 37,78 |
| BBH | 31,26 | 38,37 |
| IFEval | 52,50 | 57,30 |
| C-Eval | 42,35 | 46,73 |
| MMStar | 50,20 | 51,93 |
| GSM8K | 0,00 | 48,98 |
| MMLU | 3,86 | 52,84 |
| MATH-500 16K | 0,00 | 30,60 |
| EmbSpatial | 57,90 | 65,50 |
| AfriMMLU | 24,40 | 29,60 |
| ThaiOCRBench | 24,03 | 28,90 |
| MedQA | 38,65 | 41,95 |
| Chinese-EcomQA | 67,05 | 69,36 |
| LiveCodeBench | 0,00 | 6,29 |
| GPQA-Diamond | 0,00 | 4,04 |

Resumen global declarado: retencion Common-8 del 123,81 % (+10,55 de media en 7 benchmarks) y absorcion de especialistas del 91,73 % en 13 benchmarks.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 1,6 GB en BF16/F16; entre 416 MB y 532 MB en cuantizaciones de 3 y 4 bits.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; para BF16 con contexto de 20K, 8-12 GB recomendados (A10, L4, RTX 3060 12GB).
- Cabe en GPU de consumo: si, desde tarjetas integradas con 4-8 GB hasta modelos de gama media.
- Opciones de despliegue: llama.cpp (`llama-cli`), vLLM (BF16 con `--max-model-len 20480`), Transformers (`AutoModelForImageTextToText`), Ollama y text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada; se espera aceleracion por decodificacion especulativa MTP respecto a decodificacion estandar.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables. Las alternativas naturales de la misma categoria (modelos multimodales de 0,8B en GGUF) no figuran en la informacion disponible, por lo que no se incluye tabla comparativa con cifras no verificadas.

## Limitaciones y advertencias

- El rendimiento en LiveCodeBench (6,29) y GPQA-Diamond (4,04) es muy bajo incluso tras la fusion: no recomendado para programacion de nivel competitivo ni razonamiento cientifico avanzado.
- El recuento de parametros indicado (0,8B) no esta verificado por el autor, segun la metadata de Hugging Face.
- La fusion de 16 especialistas puede introducir sesgos y conflictos entre dominios no evaluados en la model card.
- Riesgo de alucinacion inherente a modelos de 0,8B; requiere validacion en dominios criticos como clinica o legal.
- El contexto maximo recomendado en vLLM es 20.480 tokens; ventanas mayores no estan garantizadas.
- Aunque la licencia es Apache 2.0, los modelos especialistas subyacentes pueden tener condiciones propias; conviene verificar la metadata de cada uno antes de uso comercial.
- El soporte de vision en GGUF depende del cliente (llama.cpp, Ollama); no todos los despliegues reconocen el proyector multimodal.
- Las cifras de benchmark son autoinformadas en la model card, sin reproduccion independiente.

## Enlaces

- [Hugging Face GGUF](https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF)
- [Modelo base en Hugging Face](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1)
- [Articulo arXiv:2612.38977](https://arxiv.org/abs/2612.38977)
- Repositorio `Uni-merge` (toolkit): enlace no disponible en la informacion proporcionada.
