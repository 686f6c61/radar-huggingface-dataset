# nerun/LFM3-1.7B-BR-GGUF

## Resumen

LFM3-1.7B-BR-GGUF es una colección de cuantizaciones GGUF del modelo fabriciocarraro/LFM3-1.7B-BR, un ajuste post-entrenamiento en portugués de Brasil sobre la base LFM3-1.7B de Liquid AI. El modelo original parte de la arquitectura LFM (Liquid Foundation Model) de Liquid AI, con aproximadamente 1.728 millones de parámetros, y ha sido adaptado para conversación, razonamiento y tool calling en portugués brasileño. Este repositorio, publicado por el usuario nerun, no entrena el modelo: se limita a generar cuantizaciones optimizadas para llama.cpp usando matrices de importancia (imatrix) calibradas con texto en inglés y portugués de Brasil.

La relevancia de esta ficha radica en que ofrece variantes de muy bajo peso (desde ~826 MB en IQ3_XS hasta ~3,5 GB en BF16/F16) pensadas para despliegue en hardware de gama baja, incluidos equipos con GPU de consumo de 8 GB de VRAM. El autor documenta métricas de divergencia KL frente a BF16 y pruebas de velocidad en una AMD RX 6600M de 8 GB, lo que facilita la selección de la cuantización adecuada según el equilibrio entre calidad y rendimiento.

El modelo está etiquetado con licencia lfm1.0 (licencia propia de Liquid AI, no estándar) y soporta etiquetas think, tool calling y razonamiento multi-paso, lo que lo orienta a asistentes conversacionales y agentes ligeros en portugués. No se dispone de información sobre la longitud de contexto nativa del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM (Liquid Foundation Model); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor reporta hasta 262.144 tokens en pruebas de inferencia con llama.cpp, pero no se confirma como contexto nativo del modelo) |
| Tipos de cuantizacion | i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, Q8_0, BF16, F16 |
| Idiomas soportados | Portugués de Brasil (principal); inglés (usado en calibración de imatrix); resto no disponible |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base fabriciocarraro/LFM3-1.7B-BR es un ajuste post-entrenamiento en portugués brasileño sobre LFM3-1.7B de Liquid AI. La arquitectura LFM de Liquid AI se describe en la documentación del fabricante, pero en la información proporcionada no se detallan los pormenores internos (tipo de atención, capas, mecanismos híbridos, etc.). El tamaño es de 1.728 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños orientados a edge y despliegue en dispositivos.

Este repositorio no entrena ni ajusta el modelo: realiza la conversión a BF16 con `convert_hf_to_gguf.py` (llama.cpp b12977) y genera las cuantizaciones con `llama-quantize --imatrix`. La matriz de importancia se calculó con `llama-imatrix` sobre una copia BF16, usando la calibración `calibration_datav3` de bartowski1182 concatenada con el dataset `nerun/ptbr-imatrix-calibration`. Las cuantizaciones se validaron con `llama-perplexity --kl-divergence` sobre texto portugués de Brasil reservado, eliminando aquellas con divergencia KL media superior a 0,35 o con coincidencia de token superior inferior al 65 % frente a BF16.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con soporte secundario de inglés.
- Razonamiento multi-paso, con soporte de etiquetas think según los tags del repositorio.
- Tool calling / function calling.
- Capacidades de agente y razonamiento secuencial (multi-step reasoning).
- Orientado a despliegue en edge y entornos con recursos limitados.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistente conversacional en portugués de Brasil para atención al cliente: el modelo puede gestionar diálogos multi-turno y mantener contexto amplio (hasta 262.144 tokens en pruebas con llama.cpp), adecuado para chatbots de soporte en empresas brasileñas.
- Agente ligero con tool calling: integrable en flujos que requieran invocar APIs o funciones externas (consultas a bases de datos, reservas, gestión de pedidos) gracias a su soporte de function calling.
- Despliegue en dispositivos de gama baja: con cuantizaciones de ~826 MB (IQ3_XS) a ~1,3 GB (Q6_K), puede ejecutarse en portátiles y mini-PC sin GPU dedicada, o en GPU de consumo de 8 GB.
- Prototipado rápido de aplicaciones en portugués: al ser GGUF compatible con llama.cpp, permite iterar localmente sin infraestructura cloud.
- Generación de texto y resumen en portugués brasileño: útil para procesamiento de documentos, correos y contenido en dicho idioma.
- Razonamiento asistido en matemáticas y ciencia: el autor recomienda ajustes de muestreo específicos (`--temp 1.0 --top-k 20`), lo que sugiere uso en tareas de razonamiento técnico.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL-divergence y throughput que permiten seleccionar la cuantización óptima para cada caso.

## Benchmarks y rendimiento

El autor publica métricas de inferencia en una GPU AMD RX 6600M de 8 GB VRAM, junto con divergencia KL frente a BF16 sobre texto portugués de Brasil reservado.

| Cuantización | Tok/s (media ± desv.) | Contexto en 8 GB VRAM | KLD media | KLD 99 % | Coincidencia top token | PPL(Q) |
|---|---|---|---|---|---|---|
| BF16 | 51,76 ± 0,15 | ~259.000 | 0 | 0 | 100 % | 47,5133 ± 0,80280 |
| Q8_0 | 87,37 ± 0,33 | 262.144 (máximo) | 0,003299 ± 0,000035 | 0,029970 | 96,292 ± 0,094 % | 47,5687 ± 0,80389 |
| Q6_K | 106,27 ± 0,33 | 262.144 | 0,014079 ± 0,000199 | 0,148960 | 92,838 ± 0,128 % | 47,6949 ± 0,80574 |
| Q5_K_M | 112,78 ± 0,39 | 262.144 | 0,030697 ± 0,000293 | 0,266413 | 89,213 ± 0,154 % | 48,7212 ± 0,82476 |
| Q4_K_M | 125,92 ± 0,25 | 262.144 | 0,092006 ± 0,000772 | 0,734126 | 82,110 ± 0,190 % | 49,8188 ± 0,84430 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~826 MB (i1-IQ3_XS) hasta ~3,5 GB (BF16/F16), pasando por ~1,1 GB (Q4_K_M) y ~1,4 GB (Q6_K).
- GPU recomendadas: el autor valida en AMD RX 6600M de 8 GB VRAM. Por tamaño, cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) usando cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 4-8 GB de VRAM, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-server), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, etc.). El autor indica que se requiere llama.cpp b12343 o superior; los archivos se generaron con b12977.
- Latencia y throughput: en AMD RX 6600M de 8 GB, entre ~52 tok/s (BF16) y ~126 tok/s (Q4_K_M), según la tabla del autor.
- Ajustes de muestreo recomendados: `--temp 0.1 --top-k 50 --repeat-penalty 1.1` para uso general; `--temp 1.0 --top-k 20` sin repeat-penalty para matemáticas y ciencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nerun/LFM3-1.7B-BR-GGUF | 1.728 M | no disponible (hasta 262.144 en pruebas) | lfm1.0 | GGUF | Cuantizaciones imatrix validadas con KL-divergence; enfoque pt-BR |
| fabriciocarraro/LFM3-1.7B-BR | 1.728 M | no disponible | lfm1.0 | safetensors | Modelo base del que derivan estas cuantizaciones |
| LFM3-1.7B (Liquid AI) | 1.728 M (aprox.) | no disponible | lfm1.0 | safetensors | Modelo original en inglés; referencia de arquitectura |

No se dispone de información sobre otros modelos comparables de la misma categoría (1-2B parámetros, portugués de Brasil) en la información proporcionada.

## Limitaciones y advertencias

- Licencia lfm1.0: es una licencia propia de Liquid AI, no estándar; es necesario revisar sus términos antes de uso comercial.
- El modelo es un ajuste en portugués de Brasil; su rendimiento en otros idiomas (incluido el español) no está documentado y probablemente sea limitado.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no apto para tareas que requieran alta fiabilidad factual sin verificación.
- Las cuantizaciones bajas (IQ3_XS, IQ3_S) degradan la calidad; el autor eliminó varias cuantizaciones por superar umbrales de KL-divergence.
- Requiere llama.cpp b12343 o superior; versiones anteriores pueden fallar al cargar los archivos.
- No se documentan sesgos específicos, pero al ser un ajuste en portugués brasileño puede reflejar sesgos culturales y lingüísticos de sus datos de entrenamiento.
- El contexto máximo real del modelo no está confirmado; las cifras de 262.144 tokens corresponden a pruebas de inferencia, no necesariamente al contexto nativo.
- El repositorio tiene 0 likes y 9.391 descargas en el momento de la consulta; es un proyecto de cuantización de un tercero, no oficial de Liquid AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/LFM3-1.7B-BR-GGUF
- Modelo base: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Dataset de calibración imatrix pt-BR: https://huggingface.co/datasets/nerun/ptbr-imatrix-calibration
- Calibración de bartowski1182: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Script del autor: https://github.com/nerun/imatrix-gguf-quantizer
- Resumen de KL-divergence: docs/kld_summary.md (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
