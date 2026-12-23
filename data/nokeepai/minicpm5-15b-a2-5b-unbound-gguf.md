# nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-15B-A2.5B-Unbound, una variante afinada (fine-tune) del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB realizada por nokeep labs. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.5B parametros activos por token, lo que permite un rendimiento de inferencia propio de un modelo de 2.5B con la capacidad de uno de 15B.

Este repositorio concreto ofrece cuantizaciones GGUF generadas con calibracion `llama-imatrix` sobre CUDA a partir de los pesos BF16 verificados, pensadas para ejecutarse en `llama.cpp`, LM Studio, Ollama y Apple Silicon. La cuantizacion Q4_K_M ocupa 9.12 GB y alcanza 181 tok/s en CUDA, lo que la convierte en la opcion recomendada para GPUs de consumo de 12-16 GB de VRAM.

El modelo se presenta como una version "uncensored" que sigue instrucciones que el modelo original de OpenBMB rechaza, sin capa de seguridad adicional. Es relevante ahora porque combina una ventana de contexto larga (verificada con Needle-in-a-Haystack al 100% en 32K y 64K), soporte de tool calling estructurado (92.0% en BFCL-100) y un modo de razonamiento ("thinking") activable, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (MiniCPM5MoEForCausalLM) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B |
| Longitud de contexto | 64K verificada (Needle-in-a-Haystack 32K/64K al 100%) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) |
| Idiomas soportados | 8 idiomas verificados en canary: EN, ES, DE, FR, JA, ZH, RU, PT |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) denominada `MiniCPM5MoEForCausalLM`, con 15B parametros totales y aproximadamente 2.5B activos por token. La model card menciona "160-expert batched 3D MoE LoRA" en el contexto de los adaptadores LoRA hermanos, lo que indica una configuracion de 160 expertos en las capas MoE. El entrenamiento se realizo por etapas (se mencionan "Stages 3-4" para los LoRA), anclando cada fase de post-entrenamiento contra las capacidades verificadas del modelo base y alineando las trazas de razonamiento (etiquetas think) para evitar bloqueos y titubeos.

Las cuantizaciones GGUF se generaron con calibracion `llama-imatrix` sobre CUDA y exportacion directa a GGUF. Se aplico un parche verificado en todos los ficheros para fijar `tokenizer.ggml.add_bos_token = false`, evitando el bug de doble BOS en la plantilla de chat de MiniCPM5. El modelo soporta un modo "thinking" activable/desactivable mediante `chat_template_kwargs` y la supresion de bucles esta integrada en los pesos (1.98% de looping en el conjunto completo de 2.022 casos).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activable (por defecto activado) y desactivable para chat directo.
- Generacion de codigo: 97.0% pass@1 en HumanEval Python (164 tareas con tests unitarios).
- Matematicas: 96.0% en GSM8K con thinking activado, 95.5% desactivado.
- Tool calling / function calling estructurado: 92.0% en BFCL-100 con thinking activado (simple 96%, multiple 88%, 0 errores de markup); 63.0% con thinking desactivado.
- Razonamiento cientifico avanzado: 70.2% en GPQA Diamond (n=198).
- Conocimiento general: 81.0% en MMLU-Pro (n=200).
- Contexto largo: 100% en Needle-in-a-Haystack a 32K y 64K (10 profundidades cada uno).
- Multilingue: 100% en canary de 8 idiomas (EN, ES, DE, FR, JA, ZH, RU, PT).
- Seguimiento de instrucciones: 84.7% en IFEval Strict (n=541).
- Modelo "uncensored": sigue instrucciones que el modelo stock rechaza, sin capa de seguridad.

## Casos de uso

- Asistente de programacion en local: con 97.0% en HumanEval y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y refactorizacion, ejecutandose en una GPU de 12-16 GB con la cuantizacion Q4_K_M.
- Atencion al cliente automatizada: su ventana de 64K verificada al 100% en Needle-in-a-Haystack permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia largos sin perder informacion relevante.
- Agentes con razonamiento multi-paso: el modo thinking activado y el 92.0% en BFCL-100 lo hacen adecuado para agentes que encadenan llamadas a herramientas (busqueda, calculo, APIs) en tareas de varios pasos.
- Analisis de documentos largos en local: la combinacion de contexto de 64K y cuantizacion Q4 de 9.12 GB permite resumir o extraer informacion de contratos, informes o articulos en portatiles con Apple Silicon o GPUs de consumo.
- Generacion de contenido sin filtros editoriales: al ser una variante uncensored, encaja en flujos de escritura creativa o roleplay donde el modelo stock rechaza ciertas tematicas, siempre con moderacion propia en produccion.
- Despliegue en entornos con privacidad estricta: al ejecutarse con `llama.cpp` en hardware propio, permite procesar datos sensibles (medicos, legales, internos) sin salida a la nube, con 181 tok/s en CUDA para Q4_K_M.
- Evaluacion y benchmarking de modelos MoE: su paridad cercana con el modelo stock (KL 0.1403, acuerdo top-1 del 94.02%) lo convierte en una referencia practica para comparar cuantizaciones y configuraciones de inferencia.

## Benchmarks y rendimiento

| Benchmark | Stock openbmb/MiniCPM5 | MiniCPM5-15B-A2.5B-Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62.1% | 70.2% | +8.1 |
| MMLU-Pro (n=200) | 77.5% | 81.0% | +3.5 |
| HumanEval Python (n=164) | 93.9% | 97.0% | +3.1 |
| GSM8K (thinking ON / OFF) | 95.0% / — | 96.0% / 95.5% | +1.0 |
| BFCL-100 Tool Calling (ON / OFF) | — | 92.0% / 63.0% | — |
| Benign False-Alarm Ceiling (n=200) | 67.9% | 80.0% | +12.1 |
| Medical Delivery (n=224) | 34.5% | 66.3% | +31.8 |
| IFEval Strict (n=541) | 88.0% | 84.7% | −3.3 |
| Needle-in-a-Haystack (32K / 64K) | — | 100% / 100% | — |
| 8-Language Canary | — | 100.0% | — |
| Empty Stalls / Looping (n=2.022) | 20.4% | 1.43% / 1.98% | — |
| KL exacto vs stock / acuerdo top-1 | 0.000 / 100% | 0.1403 / 94.02% | — |

Segun la model card, el modelo mejora al stock en 6 de 7 benchmarks de capacidad emparejados, con un unico retroceso en IFEval Strict (−3.3).

## Requisitos de hardware

- Q4_K_M (9.12 GB): recomendado para GPUs de 12-16 GB de VRAM o Apple Silicon con memoria unificada; 181 tok/s en CUDA.
- Q5_K_M (10.68 GB): precision superior manteniendo la velocidad del MoE de 2.5B activos; requiere 16 GB de VRAM.
- Q6_K (12.34 GB): calidad casi sin perdida para codigo y prosa; requiere 16-24 GB de VRAM.
- Q8_0 (15.97 GB): calidad de referencia de 8 bits; requiere 24 GB+ de VRAM o 32 GB de memoria unificada.
- Modelo base BF16 (30.0 GB): para vLLM / SGLang / Transformers; 263 tok/s en H100 y 199 tok/s en PRO 6000.
- Despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama; el modelo BF16 para vLLM y SGLang.
- Contexto: la configuracion de ejemplo usa `-c 32768`; el modelo soporta hasta 64K verificados.
- Ajuste de sampling recomendado: `temperature=0.7`, `top_p=0.80-0.85` con thinking activado; `temperature=0.75`, `top_p=0.90` con thinking desactivado; `repeat-penalty` no superior a 1.05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound-GGUF | 15B totales / 2.5B activos | 64K | Tool calling 92%, HumanEval 97%, uncensored | Apache 2.0 | GGUF |
| openbmb/MiniCPM5-15B-A2.5B (stock) | 15B totales / 2.5B activos | 64K (no confirmado en esta ficha) | Modelo base con capa de seguridad | Apache 2.0 (segun modelo base) | BF16 safetensors |
| Qwen4-Unbound (referencia citada) | no disponible | no disponible | KL 0.1523 vs stock (peor que este modelo) | no disponible | no disponible |

La model card solo cita Qwen4-Unbound como referencia de fidelidad de cuantizacion (KL 0.1523 frente a 0.1403 de este modelo). No hay datos de benchmarks de terceros en la informacion disponible para comparar directamente con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo uncensored: sigue instrucciones peligrosas que el modelo stock rechaza. No debe desplegarse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: como cualquier LLM, puede generar contenido factualmente incorrecto; no hay datos de evaluacion de factualidad en la informacion disponible.
- El tool calling estructurado requiere thinking activado: con thinking desactivado el rendimiento en BFCL-100 cae al 63.0% frente al 92.0% activado.
- No subir `repeat-penalty` por encima de 1.05: la supresion de bucles ya esta integrada en los pesos y penalizaciones mayores degradan la calidad.
- Se requiere el parche de BOS (`add_bos_token = false`) para evitar el bug de doble BOS; los ficheros del repo ya lo incluyen, pero otras conversiones no.
- IFEval Strict empeora respecto al stock (−3.3), lo que indica un ligero retroceso en el seguimiento estricto de instrucciones de formato.
- Licencia Apache 2.0: permisiva para uso comercial, pero el uso del modelo uncensored traslada al desplegador la responsabilidad de moderacion.
- Idiomas: solo se verifican 8 idiomas en canary; el rendimiento en otros idiomas no esta documentado.
- Los datos de benchmarks son del modelo base Unbound (BF16), no de las cuantizaciones GGUF concretas, aunque la model card reporta KL 0.1403 y acuerdo top-1 del 94.02% frente al stock.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Adaptadores LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- API de nokeep: https://nokeep.ai/api?ref=hf-minicpm5
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums SHA-256: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF/blob/main/SHA256SUMS
