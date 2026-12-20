# prithivMLmods/OCRia-1-IQ-GGUF

## Resumen

OCRia-1-IQ-GGUF es la distribucion cuantizada en formato GGUF de OCRia-1, un modelo vision-language de 4B parametros desarrollado por LlamaIndex sobre la base de Qwen3.5-4B. Su proposito es el parseo de documentos de una sola pagina directamente desde imagenes, sin necesidad de motores OCR externos ni capas de texto, transcribiendo el contenido a Markdown estructurado. El modelo se distribuye en un repositorio de 44,5 GB con 14 variantes de cuantizacion que van desde 1,89 GB (IQ2_XXS) hasta 6,79 GB (Q8_K_XL).

La relevancia de esta ficha radica en que OCRia-1 se posiciona como el modelo open-weight lider en los benchmarks ParseBench 2 (85,24 de puntuacion global sobre 4.317 paginas) y ParseBench 1 (84,65 global sobre 2.078 paginas, con 82,47 en graficos). La version GGUF incorpora Multi-Token Prediction (MTP) con decodificacion especulativa integrada en los propios pesos, lo que acelera la inferencia local sin requerir un modelo draft separado.

La licencia es la OCRia-1 Model and Code License, gratuita para investigacion, uso personal y organizaciones no competidoras con menos de 2 millones de dolares de ingresos y financiacion anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5-4B, con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 4.962.050.048 (~4,96B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL |
| Idiomas soportados | Ingles (en) |
| Licencia | OCRia-1 Model and Code License (other) |
| Formato de pesos | GGUF (cuantizado); BF16 original de 10,35 GB en el modelo base |

## Arquitectura y entrenamiento

OCRia-1 se construye sobre Qwen3.5-4B como modelo base vision-language, con capacidad de procesar imagenes de pagina y generar Markdown estructurado. El entrenamiento se realizo sobre 100.979 paginas reales y sinteticas mediante una combinacion de supervised fine-tuning, GRPO (reinforcement learning con recompensas verificables especificas por dimension) y checkpoint averaging. El modelo base original se distribuye en BF16 (10,35 GB) para vLLM, Transformers y Ollama.

La version GGUF anade una extension tecnica destacable: MTP (Multi-Token Prediction) con repacking de pesos, que integra cabezas de prediccion adicionales en la arquitectura principal para predecir multiples tokens futuros en un solo forward pass. Esto habilita decodificacion especulativa sin modelo draft externo. Las cuantizaciones emplean tecnicas de importance matrix (imatrix) calibrada, lo que mejora la retencion de calidad en bits bajos respecto a cuantizaciones K-quant estandar. El modelo recomienda ejecutarse con reasoning desactivado (--reasoning off) y con el system message de prompt.txt sin texto adicional del usuario.

## Capacidades

- Transcripcion de documentos de una pagina a Markdown estructurado directamente desde imagen.
- Conversion de tablas complejas (multi-nivel, celdas combinadas con colspan/rowspan) a elementos HTML `<table>`.
- Conversion de graficos y plots a tablas HTML.
- Conversion de diagramas a bloques Mermaid.
- Reconocimiento de matematicas y escritura manuscrita a LaTeX.
- Deteccion de formato fino: tachado, subrayados, resaltados, checkboxes, elementos de pagina (page furniture) y marcas de agua, con etiquetas semanticas.
- Grounding visual opcional post-hoc mediante `ocria_grounding`.
- Soporte multimodal image-text-to-text.
- Compatibilidad con endpoints y text-generation-inference.
- Decodificacion especulativa via MTP integrado en los pesos GGUF.
- Modo de razonamiento desactivable (reasoning-off recomendado).

## Casos de uso

- Digitalizacion de facturas y documentos financieros: el modelo extrae tablas con celdas combinadas y las convierte a HTML `<table>`, permitiendo alimentar pipelines contables sin OCR externo ni capa de texto.
- Procesamiento de articulos cientificos con graficos: convierte plots y figuras en tablas HTML y formulas en LaTeX, facilitando la indexacion en bases de conocimiento para investigacion.
- Extraccion de diagramas tecnicos a Mermaid: transforma diagramas de arquitectura o flujo en bloques Mermaid renderizables, util para documentacion tecnica versionada en Git.
- Pipeline RAG sobre PDFs escaneados: al generar Markdown limpio con estructura semantica, se puede integrar con LlamaIndex para chunking y embeddings sobre documentos sin capa de texto.
- Digitalizacion de formularios con checkboxes y anotaciones manuscritas: detecta checkboxes, tachados y resaltados como etiquetas semanticas, util en procesos administrativos y legales.
- Procesamiento local en entornos con recursos limitados: las variantes IQ2/IQ3 (1,89-2,54 GB) permiten ejecutar el modelo en equipos consumer con poca VRAM, manteniendo calidad aceptable para documentos simples.
- Aceleracion de inferencia en produccion: el MTP integrado en GGUF acelera la generacion en despliegues locales con llama.cpp u Ollama sin necesidad de gestionar un modelo draft.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| ParseBench 2 | 85,24 (overall) | Sobre 4.317 paginas; top open-weight |
| ParseBench 1 | 84,65 (overall) | Sobre 2.078 paginas |
| ParseBench 1 (charts) | 82,47 | Subconjunto de graficos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de datos comparativos directos con modelos alternativos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ2_XXS ~1,9 GB, IQ3_M ~2,5 GB, IQ4_XS ~3,0 GB, Q4_K_XL ~3,9 GB, Q5_K_XL ~4,4 GB, Q6_K_XL ~4,5 GB, Q8_K_XL ~6,8 GB. A estos valores hay que sumar el overhead de contexto y del procesador de vision.
- GPU recomendadas: no disponible de forma explicita en la model card. Por tamano, las variantes Q4-IQ4 caben en GPUs consumer de 8 GB (RTX 3060/4060); Q6/Q8 requieren 8-10 GB (RTX 4070/4080); BF16 original (10,35 GB) requiere 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en todas las cuantizaciones IQ2 a Q8 con GPUs de 8 GB o superiores; el modelo BF16 original requiere 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para BF16), Transformers, text-generation-inference.
- Latencia y throughput: no disponible. El MTP integrado acelera la decodificacion especulativa en despliegues locales, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Los unicos datos de referencia son los rankings ParseBench 2 y ParseBench 1, donde OCRia-1 se posiciona como el modelo open-weight lider, pero no se detallan los modelos competidores ni sus puntuaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCRia-1-IQ-GGUF | ~4,96B | no disponible | OCRia-1 License | Hugging Face (GGUF) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos; en tareas de OCR puede producir texto plausible pero incorrecto en documentos de baja calidad o manuscritos complejos.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (en); el parseo de documentos en otros idiomas no esta garantizado. La longitud de contexto no esta especificada.
- Restricciones de licencia: la OCRia-1 Model and Code License es gratuita para investigacion, uso personal y organizaciones no competidoras con menos de 2 millones de dolares de ingresos y financiacion anuales. El uso comercial por encima de ese umbral o por organizaciones competidoras requiere licencia adicional.
- Caveats para produccion: se recomienda ejecutar con reasoning desactivado (--reasoning off) y usar el system message de prompt.txt sin texto adicional del usuario; desviarse de esta configuracion puede degradar la calidad de salida. Las cuantizaciones IQ2 e IQ3 introducen perdida de calidad notable segun la propia model card.
- El modelo esta disenado para paginas individuales; el parseo de documentos multipagina requiere orquestacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/OCRia-1-IQ-GGUF
- Modelo base OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Licencia: https://huggingface.co/llamaindex/OCRia-1/blob/main/LICENSE
- System prompt: https://huggingface.co/llamaindex/OCRia-1/blob/main/prompt.txt
