# ridloabelian/nusadoc-v3-qwen3-vl-8b-lora

## Resumen

NusaDoc v3.0 (`ridloabelian/nusadoc-v3-qwen3-vl-8b-lora`) es un adaptador LoRA sobre Qwen/Qwen3-VL-8B-Instruct publicado por ridloabelian el 11 de diciembre de 2026, pensado para extracción estructurada de información en documentos visuales del ecosistema administrativo indonesio. Cubre 12 géneros visuales: 9 géneros financieros y administrativos previos, más 3 géneros nuevos (formularios manuscritos, informes de laboratorio clínico y gráficos infográficos de la agencia estadística BPS).

El adaptador se distribuye en formato PEFT con pesos safetensors (0.4 GB) y licencia Apache-2.0, heredando la licencia del modelo base. Su relevancia radica en que mejora drásticamente la tasa de extracción exacta frente al modelo base (de 3,01 % a 95,14 % en el benchmark de 12 géneros) con un coste de entrenamiento muy contenido: LoRA r=32 sobre una única A100 de 40 GB durante 2 épocas.

El modelo forma parte de NusaStack v2.4 y NusaBench 1.0, descritos en el informe técnico arXiv:2612.31735, y cuenta con una versión GGUF multimodal independiente para despliegue en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3-VL-8B-Instruct (modelo base multimodal de tipo transformer vision-language) |
| Parametros totales | 8B en el modelo base (el adaptador LoRA añade r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; existe una versión GGUF Q4_K_M con mmproj-f16 |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal imagen-a-texto de 8 mil millones de parámetros. El LoRA se ha ajustado con rango 32 y alpha 64 en precisión `torch.bfloat16` sobre una NVIDIA A100-SXM4 de 40 GB (39,5 GB de VRAM ocupados), durante 2 épocas (270 pasos de optimizador, tamaño de lote efectivo 16, tasa de aprendizaje 0,0001), alcanzando una `val_loss` de 0,0007. El pipeline declarado es `image-text-to-text` con uso conversacional.

No se detalla en la información disponible la composición exacta del dataset de entrenamiento, aunque el benchmark asociado (`ridloabelian/nusadoc-v3-bench`) contiene 432 documentos no vistos × 12 géneros × 3 condiciones visuales. No se mencionan etapas de RLHF o DPO específicas para este adaptador; el ajuste es supervisado sobre pares imagen-respuesta estructurada.

## Capacidades

- Extracción de información estructurada de documentos administrativos y financieros indonesios con salida en formato estricto.
- Reconocimiento óptico (OCR) sobre documentos impresos y manuscritos (formularios manuscritos).
- Procesamiento de informes de laboratorio clínico.
- Interpretación de gráficos e infográficos de la agencia estadística BPS.
- Comprensión imagen-a-texto conversacional (pipeline `image-text-to-text`, uso conversacional).
- Soporte bilingüe indonesio-inglés en el prompt y la respuesta.
- Mejora de exactitud en extracción con detección de líneas de detalle (line items) en documentos financieros.
- No se indica soporte explícito de tool calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización masiva de facturas y recibos indonesios: el adaptador extrae campos y líneas de detalle con una tasa de exactitud del 95-99 % en el benchmark, adecuado para pipelines batch de contabilidad.
- Procesamiento de formularios manuscritos: la cobertura del género `formulir_tulisan_tangan` permite digitalizar inscripciones y solicitudes escritas a mano que otros modelos OCR fallan.
- Extracción de datos de informes de laboratorio: el género `hasil_lab_medis` permite estructurar tablas de resultados analíticos para integración con sistemas de historial clínico.
- Análisis de infográficos de BPS: la inclusión del género `grafik_infografis_bps` permite extraer valores y etiquetas de gráficos estadísticos oficiales para informes de investigación.
- Automatización de archivos administrativos públicos: el modelo se puede desplegar con la versión GGUF Q4_K_M en infraestructura local sin GPU de datacenter.
- Evaluación comparativa reproducible: el benchmark limpio con `test_sha256` fijado permite auditar modelos OCR en indonesio sobre los mismos 432 documentos y 12 géneros.
- Procesamiento conversacional de documentos en producción: el pipeline conversacional permite reformular consultas sobre un documento cargado sin reentrenar el adaptador.

## Benchmarks y rendimiento

Resultados publicados en el benchmark `ridloabelian/nusadoc-v3-bench` (432 documentos no vistos × 12 géneros × 3 condiciones visuales):

| Cakupan Uji | Muestras | Base Exact | NusaDoc v3.0 Exact | Base Field Acc | NusaDoc v3.0 Field Acc | Base Line Items | NusaDoc v3.0 Line Items |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall (12 géneros) | 432 | 3,01 % | 95,14 % (+92,13 pp) | 70,91 % | 99,52 % | 92,82 % | 99,31 % |
| Shared 9 géneros | 324 | 2,78 % | 94,44 % | 69,85 % | 99,44 % | 96,60 % | 99,07 % |
| Nuevos 3 géneros | 108 | 3,70 % | 97,22 % (+93,52 pp) | 74,11 % | 99,73 % | 81,48 % | 100,00 % |

Las métricas «Exact» se refieren a coincidencia exacta del documento estructurado; «Field Acc» a exactitud por campo; «Line Items» a la correctitud de las líneas de detalle.

## Requisitos de hardware

- El adaptador LoRA solo no ejecuta inferencia sin el modelo base Qwen3-VL-8B-Instruct; es necesario cargar el base en bf16 o cuantizado.
- El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB (39,5 GB de VRAM en bf16 con LoRA r=32).
- Para la versión GGUF Q4_K_M con mmproj-f16, el footprint aproximado del modelo base de 8B en Q4_K_M ronda los 5 GB, apto para GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090, Apple Silicon unificado).
- El adaptador PEFT en bf16 con el base cargado exige en torno a 16-20 GB de VRAM; recomendable RTX 4090, A10, L4 o superior para inferencia rápida.
- Opciones de despliegue: la versión GGUF con mmproj-f16 permite usar llama.cpp o Ollama; el adaptador PEFT se puede servir con vLLM o TGI cargando el base Qwen3-VL-8B-Instruct y el adaptador.
- Latencia y throughput no están disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Extracción exacta en NusaDoc v3-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **NusaDoc v3.0 LoRA** (este modelo) | 8B base + LoRA r=32 | No disponible | 95,14 % | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen3-VL-8B-Instruct (base) | 8B | No disponible | 3,01 % | Apache-2.0 | Hugging Face |
| Otros sistemas OCR indonesios | No disponible | No disponible | No disponible | No disponible | No disponible |

El base Qwen3-VL-8B-Instruct presenta 3,01 % de coincidencia exacta frente a 95,14 % del adaptador, lo que confirma que el fine-tuning LoRA es la fuente principal de la mejora y no el modelo base. No se aportan comparativas con otros modelos OCR indonesios o de extracción de documentos visuales en la información disponible.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en 12 géneros visuales indonesios; su rendimiento fuera de esos géneros no está caracterizado.
- Los idiomas declarados son indonesio e inglés; el rendimiento en otros idiomas no está documentado.
- El adaptador depende del modelo base Qwen/Qwen3-VL-8B-Instruct; cualquier cambio en el base (versión, cuantización bf16 vs GGUF) puede alterar el rendimiento observado.
- El benchmark se ha ejecutado en 3 condiciones visuales (fotografía, degradación y no especificadas) sobre 432 documentos; las métricas son elevadas pero el conjunto es relativamente pequeño para generalizaciones.
- No hay análisis de sesgos, tasa de alucinación en campos ausentes ni comportamiento con documentos fuera de distribución.
- La cuantización Q4_K_M del repositorio GGUF no está evaluada formalmente; el benchmark reportado es en bf16 nativo, por lo que la degradación con cuantización es desconocida.
- El tamaño reducido del repo (0,4 GB) confirma que se distribuye solo el adaptador; hay que descargar aparte el base Qwen3-VL-8B-Instruct.
- Aunque la licencia es Apache-2.0, se recomienda revisar los términos del base Qwen/Qwen3-VL-8B-Instruct por separado antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Repositorio GGUF: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v3-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- GitHub: https://github.com/ridloabelian/nusadoc
- NusaStack GitHub: https://github.com/ridloabelian/nusastack
- Informe técnico arXiv: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
