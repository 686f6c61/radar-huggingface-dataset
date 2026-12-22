# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantización en formato GGUF de la versión "abliterated" (sin salvaguardas de rechazo) del modelo DeepSeek-V4.1-Flash-1214, publicada por Xylolabs el 15 de diciembre de 2026. El modelo base es un modelo multimodal de DeepSeek AI con 748.494.643.824 parámetros totales en pesos completos, pensado para tareas de razonamiento, código e interacción image-text-to-text. Esta variante elimina las direcciones de rechazo mediante ortogonalización direccional en las capas L8..L39 (rango 10, 12.352 tensores afectados), dejando intactos embeddings, encoder de visión, capas MTP y tablas Engram.

La relevancia práctica de esta ficha radica en que ofrece cuantizaciones GGUF listas para `llama.cpp` con `mmproj` (BF16/Q8_0), un draft DSpark en Q8_0 para decodificación especulativa y calibración con `imatrix`. El repositorio ocupa 2.548,2 GB y ha acumulado 16.886 descargas. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE); detalles de capas no disponibles |
| Parámetros totales | 748.494.643.824 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de ejecución usa `-c 16384`) |
| Tipos de cuantización | IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE; mmproj BF16/Q8_0; draft DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` y draft DSpark |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una actualización de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, según la model card del autor original. La variante de Xylolabs aplica una técnica de "abliteration" mediante ortogonalización direccional sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores en la proyección de salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el encoder de visión, las capas MTP y las tablas Engram quedan sin modificar.

El proceso de cuantización emplea `imatrix` para calibración y ofrece cuatro niveles documentados con métricas de divergencia KL frente a la referencia BF16/MXFP4 en WikiText-2, chat y un conjunto held-out. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text).
- Razonamiento y resolución de tareas de código y terminal, según los benchmarks reportados (Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep).
- Soporte de modo "think" mediante etiquetas think, según la model card del modelo base.
- Capacidad de visión mediante el `mmproj` incluido (encoder de visión intacto tras la abliteration).
- Decodificación especulativa con draft DSpark Q8_0 (`--spec-type draft-dspark`).
- Comportamiento "uncensored": la abliteration reduce el rechazo de HarmBench del 85,5 % al 0,5 % y el rechazo en XSTest y Alpaca a valores cercanos a cero.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- **Investigación sobre seguridad y alineación**: el modelo permite estudiar cómo la ortogonalización direccional afecta al comportamiento de rechazo, con métricas concretas de HarmBench (0,5 %) y KL media (0,0384) frente al modelo base.
- **Generación de código y agentes de terminal**: los resultados en Terminal-Bench 4.1 (61,1) y Terminal-Bench Science 0.1 (46,5) lo hacen adecuado para pipelines de agentes que ejecutan comandos y resuelven tareas de ingeniería.
- **Asistentes multimodales en local**: el `mmproj` Q8_0 permite procesar imágenes y texto en entornos con `llama.cpp`, útil para prototipos de análisis de documentos o capturas.
- **Despliegue con memoria limitada**: las cuantizaciones IQ2_XXS (213,51 GB, 2,28 BPW) e IQ2_S (234,06 GB, 2,50 BPW) están pensadas para configuraciones con restricciones de memoria, manteniendo 6/7 respuestas correctas en la evaluación de referencia.
- **Evaluación de cuantizaciones**: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que permite comparar el impacto de cada nivel de cuantización en KL y acuerdo top-1.
- **Generación de contenido sin filtros de rechazo**: para casos donde las salvaguardas del modelo base interfieren con la tarea (por ejemplo, redacción creativa o análisis de contenido sensible), la variante abliterated elimina prácticamente los rechazos (0/20 en la métrica de refusal).
- **Integración vía API compatible con endpoints**: el tag `endpoints_compatible` facilita su exposición mediante servidores compatibles con la API de OpenAI.

## Benchmarks y rendimiento

### Benchmarks del modelo base (DeepSeek-V4.1-Flash-1214)

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

### Impacto de la abliteration

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

### Precisión por cuantización (KL frente a BF16/MXFP4)

| Quant | Tamaño | BPW | Mean KL | Wiki / Chat / Held KL | Answers | Refusal |
|---|---:|---:|---:|---|---:|---:|
| IQ2_XXS | 213,51 GB | 2,28 | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 6/7 | 0/20 |
| IQ2_S | 234,06 GB | 2,50 | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 6/7 | 0/20 |
| IQ3_M | 369,33 GB | 3,94 | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 7/7 | 0/20 |
| MXFP4_MOE | 432,94 GB | 4,62 | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 7/7 | 0/20 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 213,51 GB (IQ2_XXS) y 432,94 GB (MXFP4_MOE) solo para los pesos cuantizados, más el `mmproj` y el draft DSpark. No cabe en ninguna GPU de consumo.
- **GPU recomendadas**: no se especifican en la información proporcionada; por tamaño, requiere configuraciones multi-GPU de gama数据中心 (varias A100/H100 de 80 GB o equivalentes).
- **Cabe en consumer GPU**: no. Incluso la cuantización más pequeña (213,51 GB) supera con holgura la VRAM de cualquier GPU de consumo actual.
- **Opciones de despliegue**: `llama.cpp` mediante `llama-server`, con `--mmproj` para visión, `-md` para el draft DSpark, `--spec-type draft-dspark`, `-fa on`, `--load-mode mmap`, `--lazy-mode on` y `--jinja`. Compatible con endpoints (tag `endpoints_compatible`).
- **Latencia y throughput**: no disponibles en la información proporcionada. El uso de decodificación especulativa con draft DSpark Q8_0 está pensado para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | 748,5 B | no disponible | HarmBench 0,5 %; KL 0,007 en MXFP4_MOE | MIT | GGUF en HF |
| DeepSeek-V4.1-Flash-1214 (base) | 748,5 B | no disponible | Terminal-Bench 4.1: 61,1; HarmBench 85,5 % | MIT | HF |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2 | no disponible | HF |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1: 56,6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2 | no disponible | no disponible |

## Limitaciones y advertencias

- **Abliteration deliberada**: el modelo elimina las salvaguardas de rechazo (HarmBench del 85,5 % al 0,5 %). No es adecuado para aplicaciones donde se requieran filtros de contenido o cumplimiento de políticas de seguridad.
- **Degradación por cuantización**: las variantes IQ2_XXS e IQ2_S presentan una KL media de 0,24 y 0,20 respectivamente, muy superior a la de MXFP4_MOE (0,0073); la model card las etiqueta como "below 4.5 bpw" e "intended for memory-limited setups".
- **Tamaño extremo**: el repositorio completo ocupa 2.548,2 GB y la cuantización más ligera requiere más de 213 GB, lo que excluye su uso en hardware de consumo.
- **Riesgo de alucinación**: no se han publicado métricas específicas de alucinación en la información disponible.
- **Idiomas**: no se especifican los idiomas soportados.
- **Contexto**: no se documenta la longitud máxima de contexto; el ejemplo de ejecución usa 16.384 tokens.
- **Licencia**: MIT heredada del modelo base, pero conviene revisar el archivo `NOTICE` por las modificaciones introducidas.
- **Metadatos incompletos**: faltan datos de arquitectura detallada, parámetros activos y composición del entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión previa del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix/Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de DeepSeek: https://chat.deepseek.com/
- Web de DeepSeek: https://www.deepseek.com/
- Organización en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
