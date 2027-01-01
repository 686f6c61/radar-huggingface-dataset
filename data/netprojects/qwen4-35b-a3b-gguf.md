# netprojects/Qwen4-35B-A3B-GGUF

## Resumen
Qwen4-35B-A3B-GGUF es un conjunto de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicado por netprojects el 5 de diciembre de 2026 y pensado para su uso con llama.cpp. El modelo original es un Mixture of Experts (MoE) de 56.376 millones de parámetros totales con 35B denotados en el nombre y 3B de activación aproximada por token (según la nomenclatura MoE A3B), orientado a tareas conversacionales multimodal de texto e imagen (pipeline image-text-to-text).

La relevancia de esta publicación radica en su enrutamiento quirúrgico de cuantización por tensor y en la medición sistemática de fidelidad frente a Q8_0 y BF16 (KL divergence, coincidencia de top token y evaluación GSM8K). Además incluye el head MTP (Multi-Token Prediction) de Qwen dentro de los ficheros, lo que permite decodificación especulativa nativa en llama.cpp y ganancias medidas de hasta ~2x en吞吐 de tool calls. El repositorio ocupa 472,1 GB y contiene 9 variantes GGUF (desde IQ2_M hasta Q8_0) más un proyector multimodal BF16 de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer segun el nombre A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (segun denominacion "A3B"); no disponible el desglose exacto |
| Longitud de contexto | Hasta 131K tokens citados en pruebas de cache (se ejecuta con `-c 32768`; contexto maximo completo no disponible) |
| Tipos de cuantizacion | IQ2_M, LayerFit-Q2_K_XL, IQ3_XXS, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL (recomendado), Q5_K_XL, Q6_K_XL, Q8_0 |
| Idiomas soportados | No disponibles (la evaluacion KL de BF16 uso textos de 5 idiomas, incluido griego) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF BF16 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE multimodal (texto e imagen) desarrollado por Qwen. Esta publicación no es un entrenamiento nuevo sino una recuantizacion GGUF del checkpoint original: cada tensor recibe un tipo de cuantizacion distinto segun su sensibilidad (medida con imatrix), buscando menor divergencia KL frente al modelo original que un build estándar de `llama-quantize` del mismo tipo. Los ficheros se actualizaron el 8 de diciembre de 2026 para incorporar los pesos MTP publicados por Qwen el 7 de diciembre; el resto de pesos quedó sin cambios.

El detalle de datos de entrenamiento (tokens totales, composición de dataset, RLHF/DPO) del modelo base no está disponible en la información proporcionada. La innovación destacable en esta publicación es la cuantización heterogénea (LayerFit) validada frente a Q8_0 y BF16 con KLD de 16×512 tokens en calibración y 49 ventanas de 512 tokens en 8 dominios y 5 idiomas, junto con la integración del head MTP que permite decodificación especulativa con `--spec-type draft-mtp` en llama.cpp.

## Capacidades
- Generación de texto conversacional multi-turno, con caché KV y modo thinking (evaluado con GSM8K con thinking desactivado en los tests del autor).
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Razonamiento matemático: 48/50 respuestas correctas en GSM8K en las variantes cuantizadas medidas (Q2_K_XL, Q3_K_XL, Q4_K_M, Q5_K_XL, Q6_K_XL), sin modo thinking.
- Tool calling y function calling: cada fichero superó una prueba de `llama-server` que incluía una llamada a herramienta.
- Multi-step reasoning y agentes soportados por la naturaleza conversacional del modelo base y la compatibilidad con `--jinja` de llama-server.
- Decodificación especulativa nativa vía MTP head integrado en los ficheros.
- Capacidades multilingües (validación KL con textos en cinco idiomas, incluido griego); lista completa de idiomas no disponible.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 131K tokens con caché q8_0) usando `Q4_K_XL` en un servidor llama.cpp con `--jinja`.
- Generación de código y copiloto en desarrollo con llamadas a herramientas: la combinación de MTP + dos drafts acelera las tool calls de 92 a 157 tokens/s (y hasta 199 con 4 drafts) en M5 Max, medido por el autor.
- Pipelines de CI/CD con razonamiento determinista: con KLD de BF16 de 0,060 en Q4_K_M y 48/50 en GSM8K, apto para tareas de generación estructurada con verificación posterior.
- Asistente multimodal de escritorio con entrada de imagen: el proyector BF16 de 0,9 GB se carga junto a cualquier fichero GGUF y funciona con builds recientes de llama.cpp.
- Despliegue en hardware de 48 GB: `Q6_K_XL` (44,5 GB) alcanza 97,33% de fidelidad total y permite mantener el contexto en q8_0 reduciendo el consumo en ~1,6 GB a 131K tokens.
- Agentes de larga duración con caché KV comprimida: `-fa on -ctk q8_0 -ctv q8_0` reduce el uso de memoria a la mitad en ficheros hasta LayerFit-Q3_K_XL.
- Evaluación comparativa de cuantizaciones / investigación de compresión: el repo publica métricas por fichero (KLD vs Q8_0, coincidencia top token, KL vs BF16, GSM8K) que permiten elegir la variante según presupuesto de VRAM.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (no son benchmarks generales del modelo base):

| Fichero | Tamano | KLD vs Q8_0 | Acierto top token vs Q8_0 | KL vs BF16 (8 dominios) | GSM8K (correctas de 50) |
|---|---|---|---|---|---|
| IQ2_M | 27.1 GB | 0.0964 | 87.5% | – | – |
| LayerFit-Q2_K_XL | 28.0 GB | 0.0778 | 88.1% | 0.151 | 48 |
| IQ3_XXS | 28.7 GB | 0.0673 | 89.1% | – | – |
| LayerFit-Q3_K_XL | 30.9 GB | 0.0482 | 90.6% | 0.094 | 48 |
| Q4_K_M | 35.2 GB | – | – | 0.060 | 48 |
| Q4_K_XL (recomendado) | 38.8 GB | 0.0236 | 93.8% | – | – |
| Q5_K_XL | 39.4 GB | – | – | 0.044 | 48 |
| Q6_K_XL | 44.5 GB | 0.0157 | 95.4% | – | – |
| Q8_0 | 60.0 GB | 0.0124 | 95.4% | – | – |

Throughput de LayerFit-Q2_K_XL en M5 Max (llama.cpp commit f35cbca, 1 prompt por tipo, 400 tokens, temperature 1.0, top-p 0.95, top-k 20):

| Tipo de prompt | Sin MTP (tok/s) | 2 drafts (tok/s) | 4 drafts (tok/s) |
|---|---|---|---|
| Código | 91 | 108 | 102 |
| Texto en inglés | 91 | 104 | 91 |
| Texto en griego | 91 | 107 | 93 |
| Tool call | 92 | 157 | 199 |

No se han publicado benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware
- VRAM/ memoria mínima: ~27-28 GB para IQ2_M / LayerFit-Q2_K_XL; 35-39 GB para Q4_K_M/Q4_K_XL; 44,5 GB para Q6_K_XL; 60 GB para Q8_0. Añadir 0,9 GB si se usa el proyector de imagen.
- GPU recomendadas: GPUs de 48 GB (A6000, L40S, RTX 6000 Ada) para Q6_K_XL con fidelidad del 97,33%; GPUs de 24-32 GB con descarga parcial (`-ngl`) o ficheros Q2/Q3; H100/A100 80 GB con holgura para contextos largos.
- Consumer GPU: RTX 4090 (24 GB) no carga completo ni IQ2_M (27,1 GB) sin offload a RAM; en Mac Studios con memoria unificada de 48 GB o superior funciona completa con `-ngl 99`. El autor midió en M5 Max con `-fa on -ctk q8_0 -ctv q8_0`.
- Motores de despliegue: llama.cpp (llama-server, builds b12974 y posteriores; commit f35cbca para MTP), Ollama si acepta GGUF, y cualquier frontend compatible con GGUF (endpoints_compatible). No se menciona soporte en vLLM/TGI en la información disponible.
- Latencia/throughput: 91 tok/s base y hasta 199 tok/s en tool calls con MTP y 4 drafts en M5 Max; no hay más datos de latencia publicados.

## Comparativa con modelos similares
La información proporcionada no detalla modelos comparables de otros autores; la comparación disponible es interna entre cuantizaciones del mismo modelo base Qwen4-35B-A3B.

| Fichero (mismo modelo) | Tamano | KLD vs Q8_0 | KL vs BF16 | Fidelidad (QuantMark) |
|---|---|---|---|---|
| LayerFit-Q2_K_XL | 28.0 GB | 0.0778 | 0.151 | no disponible |
| Q4_K_XL | 38.8 GB | 0.0236 | – | no disponible |
| Q6_K_XL | 44.5 GB | 0.0157 | – | 97.33% (mejor en clase 48 GB) |
| Q8_0 | 60.0 GB | 0.0124 | – | 97.58% |

## Limitaciones y advertencias
- No se trata de un modelo nuevo sino de cuantizaciones GGUF; el comportamiento final depende del checkpoint base Qwen4-35B-A3B y no de netprojects.
- No hay datos publicados sobre sesgos del modelo base en la información proporcionada.
- Riesgo de alucinación no cuantificado; los benchmarks de razonamiento son limitados (GSM8K de 50 preguntas, sin thinking).
- Idioma: aunque se evalúa en cinco idiomas, no hay lista oficial de idiomas soportados ni evaluaciones en castellano.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantía de idoneidad en producción ni de seguridad de contenido.
- Los ficheros de cuantización baja (IQ2_M, Q2_K_XL) degradan la fidelidad (KLD 0,08-0,10 frente a Q8_0) y pueden incrementar artefactos en contexto largo.
- Las mediciones de throughput son de un solo MAX y una sola ejecución por tipo, por lo que no deben extrapolarse sin validar en el propio hardware.
- Confusión habitual de nombres: "35B-A3B" alude a parámetros activos aproximados, pero el checkpoint completo contiene 56,4B parámetros; el consumo de disco y VRAM debe calcularse sobre el tamaño total.
- Compatibilidad: requiere llama.cpp reciente (b12974 o posterior) para los pesos MTP; versiones antiguas pueden ignorar el head MTP o fallar en el proyector.

## Enlaces
- Hugging Face del modelo cuantizado: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Proyector multimodal: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Rama de ficheros antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF/tree/older-files
- QuantMark (evaluación independiente): https://kindlingai.github.io/quantmark/models/qwen4/
- Web del autor: https://netprojects.com
