# Xylolabs/gemma-4-12B-it-GGUF

## Resumen
`Xylolabs/gemma-4-12B-it-GGUF` es una coleccion de cuantizaciones GGUF de precision mixta del modelo `google/gemma-4-12B-it`, generadas por Xylolabs mediante optimizacion con OBS y GPTQ. El modelo base pertenece a la familia Gemma 4 de Google, con aproximadamente 11.907 millones de parametros en pesos completos, y esta orientado a generacion de texto conversacional en ingles y coreano.

La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 2,984 GB hasta Q8_0 de 12,655 GB), cada una acompanada de metricas objetivas de perdida (KL media frente al BF16 de referencia) y de ficheros `mmproj` para proyectores de vision y audio. Esto permite desplegar el modelo en hardware muy limitado sin renunciar a la multimodalidad, algo poco habitual en repositorios GGUF comunitarios.

El repo ocupa 106,7 GB en total y acumula mas de 30.000 descargas, lo que indica un uso extendido en entornos de inferencia local con llama.cpp. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de Google; arquitectura exacta no especificada en la informacion) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M-imat, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento
Esta ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El modelo base es `google/gemma-4-12B-it`, un modelo de instrucciones de la familia Gemma 4 con 11.907 millones de parametros. Xylolabs aplica cuantizacion de precision mixta combinando OBS (Optimal Brain Surgeon) y GPTQ para asignar tipos de tensor de forma optimizada, ajustando ademas el reparto de tipos al tamano de cuantizaciones publicas equivalentes (por ejemplo, Q4_K_M, Q8_0 o IQ3_XXS).

La model card reporta metricas de fidelidad frente al GGUF BF16 del mismo modelo: KL media sobre tres particiones de texto ponderadas por igual (`wiki`, `chat`, `held`) y tasa de coincidencia top-1. Los valores de KL media van desde 0,193 en Q8_0 hasta 8,894 en IQ2_XXS, pasando por 0,707 en Q4_K_M o 0,335 en Q5_K_M. Las cuantizaciones por debajo de 4,5 bpw estan marcadas como destinadas a entornos con memoria limitada. No se detallan datos de entrenamiento, RLHF/DPO ni innovaciones de atencion del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y respuesta a instrucciones (variante `-it`).
- Capacidades multimodales de vision y audio mediante los ficheros `mmproj` (proyector BF16 o Q8_0) usados con `llama-mtmd-cli`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecucion local con llama.cpp y `llama-cli`/`llama-mtmd-cli`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni otros modos especiales.

## Casos de uso
- Inferencia local en portatiles y equipos de sobremesa: con Q4_K_M (7,122 GB) o IQ4_XS (6,376 GB) el modelo cabe en GPUs consumer de 8 GB y ofrece un equilibrio razonable entre calidad (KL 0,707 y 0,746) y huella de memoria.
- Despliegue en entornos con memoria muy restringida: las variantes IQ2_XXS (3,568 GB) o IQ1_M (3,203 GB) permiten ejecutar el modelo en GPUs de 4 GB o en CPU con RAM limitada, asumiendo mayor degradacion (KL 8,89 y 8,21 respectivamente).
- Asistentes conversacionales multilingues en ingles y coreano: el modelo base es de instrucciones y el repo incluye cuantizaciones listas para `llama-cli`, adecuadas para chatbots locales sin dependencia de la nube.
- Procesamiento multimodal local: combinando el GGUF de texto con `mmproj-gemma-4-12B-it-Q8_0.gguf` (0,159 GB) se pueden procesar imagenes y audio mediante `llama-mtmd-cli`, util para transcripcion o descripcion de contenido en equipos sin GPU de gran capacidad.
- Evaluacion de compromiso calidad/memoria: las metricas KL y top-1 publicadas permiten elegir la cuantizacion optima para un presupuesto de VRAM concreto en pipelines de investigacion.
- Integracion en herramientas compatibles con endpoints: el tag `endpoints_compatible` facilita servir el modelo a traves de interfaces tipo API local para prototipos de aplicaciones.
- Fine-tuning o evaluacion comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` como referencia para estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento
La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si metricas de fidelidad de cuantizacion frente al BF16 del mismo modelo:

| Cuantizacion | Tamano (GB) | KL media | Coincidencia top-1 |
|---|---:|---:|---|
| Xylolabs Q8_0 | 12,655 | 0,193365 | no disponible |
| Xylolabs Q6_K | 9,786 | 0,286293 | no disponible |
| Xylolabs Q5_K_M | 8,414 | 0,334839 | no disponible |
| Xylolabs Q4_K_M | 7,122 | 0,707407 | no disponible |
| Xylolabs Q4_K_S | 6,765 | 0,745448 | no disponible |
| Xylolabs IQ4_XS | 6,376 | 0,746079 | no disponible |
| Xylolabs IQ4_NL | 6,716 | 0,878855 | no disponible |
| Xylolabs Q3_K_M-imat | 6,023 | 1,057277 | no disponible |
| Xylolabs IQ3_M | 5,734 | 1,395971 | no disponible |
| Xylolabs IQ3_S | 5,528 | 1,707925 | no disponible |
| Xylolabs IQ3_XXS | 4,640 | 2,273622 | no disponible |
| Xylolabs Q2_K | 4,661 | 2,941595 | no disponible |
| Xylolabs IQ2_M | 4,213 | 3,335920 | no disponible |
| Xylolabs IQ2_S | 4,080 | 4,380593 | no disponible |
| Xylolabs IQ2_XS | 3,888 | 4,610915 | no disponible |
| Xylolabs IQ2_XXS | 3,568 | 8,894383 | no disponible |
| Xylolabs IQ1_M | 3,203 | 8,209888 | no disponible |
| Xylolabs IQ1_S | 2,984 | 12,668024 | no disponible |

Las cuantizaciones Q3_K_M-imat, IQ4_XS y Q5_K_M reportan ademas 7/7 respuestas correctas en la evaluacion de respuestas incluida en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~3 GB (IQ1_S) y ~13 GB (Q8_0), segun la cuantizacion elegida; el proyector multimodal anade ~0,16-0,18 GB.
- GPUs recomendadas: para Q8_0 o Q6_K, GPUs de 16 GB o superiores (RTX 4080/4090, A100, H100); para Q4_K_M o IQ4_XS, GPUs de 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB); para cuantizaciones IQ2/IQ1, GPUs de 4-6 GB o inferencia en CPU.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones; las variantes Q4_K_M e inferiores caben en GPUs de 8 GB y las IQ2/IQ1 en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal), y por formato GGUF es compatible con Ollama, LM Studio y otros frontends basados en llama.cpp; no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-GGUF | 11.907 M | no disponible | Apache 2.0 | GGUF | Cuantizaciones OBS+GPTQ con metricas KL y proyectores mmproj |
| google/gemma-4-12B-it | 11.907 M | no disponible | no disponible | safetensors (modelo base) | Modelo original de Google, sin cuantizar |
| Otras cuantizaciones GGUF de gemma-4-12B-it | 11.907 M | no disponible | Apache 2.0 (segun repo) | GGUF | La model card indica que los tipos de tensor se ajustan al tamano de cuantizaciones publicas equivalentes, pero no se identifican por nombre |

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Las cuantizaciones por debajo de 4,5 bpw (IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) presentan una degradacion notable: KL media de 2,27 a 12,67 frente a 0,19-0,33 en Q8_0/Q5_K_M. No son recomendables para tareas sensibles a la precision.
- Idiomas soportados limitados a ingles y coreano; no se declara soporte de castellano.
- No se especifica la longitud de contexto del modelo base, lo que impide garantizar ventanas largas en produccion.
- Riesgo de alucinacion propio de modelos de lenguaje de 12B; no se documentan mitigaciones especificas.
- La licencia Apache 2.0 se declara en el repo de cuantizacion, pero no se confirma en la informacion disponible que el modelo base `google/gemma-4-12B-it` comparta esa licencia; conviene verificar los terminos del modelo original antes de uso comercial.
- Al ser una cuantizacion comunitaria, no hay garantia de soporte ni mantenimiento continuado por parte de Google.
- Los ficheros `mmproj` requieren usar `llama-mtmd-cli` y no funcionan con `llama-cli` estandar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia mencionados en la model card: `BENCHMARKS.md` y `accuracy-by-size.csv` (dentro del repositorio de Hugging Face)
