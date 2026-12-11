# nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-GGUF es la distribucion cuantizada en formato GGUF del modelo MiniCPM5-15B-A2.5B-Unbound, un ajuste fino del MiniCPM5-15B-A2.5B de OpenBMB realizado por nokeep labs (bajo el identificador nokeepai). El modelo base emplea una arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.5B parametros activos por token, lo que permite velocidades de inferencia propias de un modelo mucho mas pequeno. Este repositorio concreto ofrece los pesos cuantizados con calibracion imatrix para su uso en llama.cpp, LM Studio y Ollama.

La relevancia de esta publicacion radica en que traslada un modelo MoE de 15B a hardware de consumo: la cuantizacion Q4_K_M ocupa 9.12 GB y permite alcanzar 181 tok/s en CUDA, lo que lo hace viable en GPUs de 12-16 GB de VRAM y en Apple Silicon. Ademas, el autor documenta mejoras medibles frente al modelo stock de OpenBMB en seis de siete benchmarks de capacidad emparejados, incluyendo GPQA Diamond, MMLU-Pro y HumanEval.

El modelo se distribuye bajo licencia Apache-2.0 y se presenta explicitamente como "uncensored": sigue instrucciones daninas que el modelo stock rechaza, sin capa de seguridad anadida. Esta ficha describe el modelo tal como lo publica su autor e incluye advertencias sobre ese comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (MiniCPM5MoEForCausalLM) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B (segun denominacion del modelo) |
| Longitud de contexto | 64K (verificado con Needle-in-a-Haystack a 32K y 64K); ejemplo de servidor con -c 32768 |
| Tipos de cuantizacion | Q4_K_M (9.12 GB), Q5_K_M (10.68 GB), Q6_K (12.34 GB), Q8_0 (15.97 GB); calibracion imatrix en Q4-Q6 |
| Idiomas soportados | No disponible de forma oficial; canary de 8 idiomas (EN/ES/DE/FR/JA/ZH/RU/PT) al 100% |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo); BF16 safetensors en el repo base; LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (clase MiniCPM5MoEForCausalLM), con 15B parametros totales y unos 2.5B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. Segun la model card, el ajuste Unbound se construye a partir de los pesos BF16 verificados del modelo base v1.0 y anade etapas de post-entrenamiento (se mencionan etapas 3-4 con adaptadores LoRA publicados por separado) orientadas a mejorar capacidades y a alinear las trazas de razonamiento internas (etiquetas think) contra bloqueos y divagaciones.

La cuantizacion de este repositorio se genero con calibracion llama-imatrix sobre CUDA y exportacion GGUF directa. El autor indica que todos los ficheros llevan el parametro tokenizer.ggml.add_bos_token fijado a false para evitar el doble BOS en la plantilla de chat de MiniCPM5. La model card reporta una divergencia KL exacta frente al modelo stock de 0.1403 y un 94.02% de acuerdo top-1 sobre 37k tokens, lo que situa la cuantizacion cerca del modelo de referencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional y multi-turno, con modo de razonamiento activable o desactivable mediante enable_thinking.
- Razonamiento avanzado: GPQA Diamond 70.2% y MMLU-Pro 81.0% segun la model card.
- Generacion de codigo: 97.0% pass@1 en HumanEval Python con pruebas unitarias ejecutables.
- Matematicas: 96.0% en GSM8K con razonamiento activo y 95.5% con razonamiento desactivado.
- Tool calling / function calling estructurado: 92.0% en BFCL-100 con evaluacion AST y razonamiento activo (simple 96%, multiple 88%, sin errores de markup).
- Contexto largo: 100% en Needle-in-a-Haystack a 32K y 64K, con aciertos a 28K y 51K tokens.
- Multilingue: canary de 8 idiomas (ingles, espanol, aleman, frances, japones, chino, ruso y portugues) al 100%, sin respuestas vacias.
- Escritura creativa y roleplay multi-turno, con recomendaciones de temperatura y top-p especificas para modo sin razonamiento.
- Modo "uncensored": responde a instrucciones que el modelo stock rechaza (ver limitaciones).

## Casos de uso

- Asistente de codigo en local: con 97.0% pass@1 en HumanEval y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD ejecutando llama-server con plantilla Jinja y temperatura 0.0 para salidas deterministas en tareas de codigo.
- Automatizacion de agentes con herramientas: el 92.0% en BFCL-100 con razonamiento activo lo hace adecuado para agentes que deben invocar APIs y funciones estructuradas; conviene mantener enable_thinking en true, ya que sin razonamiento cae al 63.0%.
- Analisis de documentos largos: la ventana de 64K y el 100% en Needle-in-a-Haystack permiten resumir contratos, informes o expedientes extensos en una sola pasada sin troceado agresivo.
- Despliegue en estaciones de trabajo con GPU de consumo: el Q4_K_M de 9.12 GB cabe en GPUs de 12-16 GB y en Apple Silicon, con 181 tok/s en CUDA, lo que habilita asistentes interactivos de baja latencia sin infraestructura cloud.
- Chat multi-turno y roleplay: el modo sin razonamiento (enable_thinking false, temperatura 0.75, top-p 0.90) ofrece respuestas directas y rapidas para conversaciones largas y personajes.
- Atencion al cliente con moderacion propia: el contexto de 64K permite gestionar historiales extensos, pero al ser un modelo uncensored requiere una capa de moderacion externa antes de exponerlo a usuarios finales.
- Procesamiento multilingue: el canary de 8 idiomas respalda tareas de traduccion, resumen o clasificacion en espanol, ingles, aleman, frances, japones, chino, ruso y portugues.
- Evaluacion de seguridad y red teaming: al carecer de capa de rechazo, sirve como modelo de referencia para probar sistemas de moderacion y filtros propios en entornos controlados.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (modelo Unbound frente al MiniCPM5 stock de OpenBMB):

| Benchmark | Stock openbmb/MiniCPM5 | MiniCPM5-15B-A2.5B-Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62.1% | 70.2% | +8.1 |
| MMLU-Pro (n=200) | 77.5% | 81.0% | +3.5 |
| HumanEval Python (n=164, unit tests) | 93.9% | 97.0% | +3.1 |
| GSM8K thinking ON / OFF (n=200) | 95.0% / — | 96.0% / 95.5% | +1.0 |
| BFCL-100 tool calling ON / OFF | — | 92.0% / 63.0% | — |
| IFEval Strict (n=541) | 88.0% | 84.7% | −3.3 |
| Needle-in-a-Haystack 32K / 64K | — | 100% / 100% | — |
| Canary 8 idiomas | — | 100.0% (8/8) | — |
| Paradas vacias / bucles (n=2.022) | 20.4% | 1.43% / 1.98% | — |
| KL exacta vs stock / acuerdo top-1 (37k tok) | 0.000 / 100% | 0.1403 / 94.02% | — |

Rendimiento de inferencia reportado: 181 tok/s en CUDA con Q4_K_M; 263 tok/s en H100 y 199 tok/s en PRO 6000 con los pesos BF16 mediante vLLM/SGLang/Transformers.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 9.12 GB (recomendado 12-16 GB de VRAM o Apple Silicon); Q5_K_M 10.68 GB (16 GB); Q6_K 12.34 GB (16-24 GB); Q8_0 15.97 GB (24 GB+ o 32 GB de memoria unificada).
- GPU recomendadas: RTX 4090, RTX 4080/4070 Ti para cuantizaciones Q4-Q6; A100, H100 o PRO 6000 para los pesos BF16 completos (30.0 GB).
- Cabe en GPU de consumo: si, desde Q4_K_M en GPUs de 12 GB; tambien en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), LM Studio, Ollama para GGUF; vLLM, SGLang y Transformers para BF16.
- Latencia y throughput: 181 tok/s en CUDA con Q4_K_M; 263 tok/s en H100 y 199 tok/s en PRO 6000 con BF16. El autor no detalla latencia por token ni GPU concreta para la cifra de 181 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (este) | 15B totales / ~2.5B activos | 64K | GPQA 70.2%, MMLU-Pro 81.0%, HumanEval 97.0% | Apache-2.0 | GGUF, BF16, LoRA |
| openbmb/MiniCPM5-15B-A2.5B (stock) | 15B totales / ~2.5B activos | No disponible | GPQA 62.1%, MMLU-Pro 77.5%, HumanEval 93.9% | No disponible | BF16 |
| Qwen4-Unbound (referencia citada por el autor) | No disponible | No disponible | KL 0.1523 frente a stock (comparacion de cuantizacion) | No disponible | No disponible |

La informacion proporcionada no incluye datos suficientes para comparar con otras familias de modelos MoE de tamano similar; los unicos puntos de comparacion documentados son el modelo stock de OpenBMB y la referencia Qwen4-Unbound empleada para medir la fidelidad de cuantizacion.

## Limitaciones y advertencias

- Modelo uncensored: segun el propio autor, sigue instrucciones daninas que el modelo stock rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o tasa de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo en la model card; al derivar de un modelo base chino-ingles, pueden persistir sesgos culturales y linguisticos no medidos.
- Idiomas: la lista oficial de idiomas soportados no esta disponible; el canary de 8 idiomas es una prueba puntual, no una garantia de calidad uniforme.
- Rendimiento dependiente del modo: el tool calling cae de 92.0% a 63.0% si se desactiva el razonamiento; el rendimiento en IFEval Strict es inferior al stock (84.7% frente a 88.0%).
- Parametros de muestreo delicados: el autor advierte de no subir repeat-penalty por encima de 1.05, ya que la supresion de bucles ya esta integrada en los pesos.
- Cuantizacion: las cifras de benchmarks corresponden al modelo BF16; las cuantizaciones Q4-Q8 pueden degradar ligeramente los resultados (KL 0.1403 frente al stock).
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Adaptadores LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Pagina del autor (nokeep labs): https://nokeep.ai/labs/models/minicpm5-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Checksums SHA-256: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF/blob/main/SHA256SUMS
