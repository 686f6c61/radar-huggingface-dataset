# tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF es una publicacion de cuantizacion GGUF derivada de `google/gemma-4-E4B-it` (Apache-2.0), distribuida por `tenet-lab`. No es un modelo entrenado desde cero: el autor parte de los pesos oficiales de Gemma 4 E4B instruct y aplica una calibracion propia denominada Stage-1 `Lancet` Terse-Unslop (subspace surgery con preset `terse-think`), junto con una matriz de importancia (`imatrix.dat`) construida en 10 bloques sobre dominios de prosa, matematicas, codigo Python y diffs unificados.

El objetivo declarado es doble: reducir el fenomeno de rechazos espurios ("unslop", calibracion de falsos rechazos) y comprimir el modelo para ejecucion en dispositivos de borde, con foco en portatiles de 6-8 GB, Apple Silicon y moviles mediante PocketPal, Ollama, LM Studio y llama.cpp. El resultado son tres variantes cuantizadas (CKA-Q4_K_M, CKA-Q8_0 y CKA-IQ4_XS) que ocupan entre 4,72 y 7,45 GiB, manteniendo el proyector multimodal de vision (`mmproj-model-f16.gguf`, 944,5 MiB) sin tocar.

Su relevancia practica radica en que ofrece una alternativa Apache-2.0 de baja huella de memoria con vision y codigo para entornos con restricciones de gobernanza en EE. UU. y la UE, con throughput declarado de ~70-72 tok/s en una H200 y metricas de GSM8K y HumanEval publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con Per-Layer Embeddings (PLE) en 42 capas; derivado de Gemma 4 E4B |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible (el autor no declara configuracion MoE para esta variante E4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (4,97 GiB), CKA-Q8_0 (7,45 GiB), CKA-IQ4_XS (4,72 GiB); proyector de vision en F16 (944,5 MiB) |
| Idiomas soportados | Ingles (`en` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`), compatible con llama.cpp, Ollama, LM Studio y PocketPal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-E4B-it`, un transformer multimodal con Per-Layer Embeddings (PLE) repartidos en 42 capas. El autor indica que las proyecciones PLE (`embed_tokens_per_layer`, `per_layer_input_gate`, `per_layer_projection`), asi como la cabeza de salida y los embeddings de tokens, se protegen durante la cuantizacion mediante una matriz de importancia de 10 bloques que cubre prosa, matematicas, codigo Python y diffs unificados. El proyector de vision se mantiene intacto en F16.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion declarada del release es el procedimiento `Lancet` Terse-Unslop con preset `terse-think`, que segun el autor produce `0.0` de deriva en las proyecciones PLE a lo largo de las 42 capas y busca calibrar los falsos rechazos ("low-overrefusal", "false-refusal-calibration"). Se incluyen artefactos de trazabilidad (`tenet_report.json`, `lancet_recipe.json`) para verificar la receta aplicada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico y resolucion de problemas matematicos (evaluado en GSM8K).
- Generacion de codigo (evaluado en HumanEval con pass@1).
- Vision imagen-texto: el repositorio incluye `mmproj-model-f16.gguf` para entrada de imagenes en pipelines multimodales.
- Enfoque en seguridad de aplicaciones y DevSecOps (etiquetas `appsec`, `devsecops`).
- Calibracion de rechazos: el ajuste Terse-Unslop busca reducir negativas innecesarias en consultas legitimas.
- Modo de razonamiento controlable: los benchmarks se reportan con `--reasoning off` en llama.cpp, lo que implica soporte de etiquetas think en el modelo base.
- Compatibilidad con entornos de ejecucion local: llama.cpp, Ollama, LM Studio y PocketPal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatil de 6-8 GB: con la variante CKA-Q4_K_M (4,97 GiB) el modelo cabe en GPUs consumer y Macs de gama media, permitiendo autocompletado, explicacion de funciones y generacion de tests sin depender de la nube.
- Revision de codigo en pipelines de DevSecOps: las etiquetas `appsec` y `devsecops` y el ajuste de falsos rechazos lo orientan a analisis de diffs y deteccion de patrones inseguros en entornos air-gapped donde no se permite enviar codigo a servicios externos.
- Analisis de capturas y diagramas: gracias al proyector de vision F16 incluido, puede procesar imagenes junto a texto, por ejemplo para extraer informacion de diagramas de arquitectura o capturas de errores en soporte tecnico.
- Asistente conversacional en movil: la variante CKA-IQ4_XS (4,72 GiB) esta pensada para PocketPal en dispositivos de borde, con respuestas concisas y baja huella de memoria.
- Automatizacion de tareas matematicas y contables: los resultados de GSM8K (83,33%-86,67%) lo hacen util para calculos encadenados en asistentes financieros o de inventario en local.
- Evaluacion de gobernanza y cumplimiento: al ser Apache-2.0 y ejecutarse en local, encaja en organizaciones con requisitos de residencia de datos en la UE o EE. UU. que necesitan trazabilidad (los JSON de receta y reporte permiten auditar la cuantizacion).
- Prototipado rapido de agentes con vision: la combinacion de vision, codigo y contexto conversacional permite construir demos de agentes que interpretan pantallas y generan scripts de automatizacion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), medidos con llama.cpp CUDA, `temp=0` y `--reasoning off`:

| Variante | GSM8K (0-shot) | HumanEval (pass@1) | Macro Avg | Throughput (H200, 1 slot) |
|---|---:|---:|---:|---:|
| CKA-Q4_K_M | 83,33 % | 91,67 % | 87,50 % | 72,1 tok/s |
| CKA-Q8_0 | 86,67 % | 91,67 % | 89,17 % | 72,1 tok/s |
| CKA-IQ4_XS | 85,00 % | 96,67 % | 90,83 % | 69,9 tok/s |

No se han publicado en la informacion disponible resultados de MMLU, MMMU ni otros benchmarks de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,7-5,0 GiB con CKA-IQ4_XS o CKA-Q4_K_M; ~7,5 GiB con CKA-Q8_0. Sumar ~0,95 GiB si se activa el proyector de vision F16.
- GPU recomendadas: H200 para el throughput maximo declarado (~70-72 tok/s); cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; 10-16 GB para Q8_0.
- Cabe en GPU consumer: si, en tarjetas de 8 GB (RTX 3060/4060, RTX 3070) con Q4_K_M o IQ4_XS; en Apple Silicon de 8-16 GB unificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, PocketPal; tambien puede servirse mediante endpoints compatibles segun la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: 72,1 tok/s (Q4_K_M y Q8_0) y 69,9 tok/s (IQ4_XS) en H200 con un solo slot; no se proporcionan cifras para GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | 7,52 B | No disponible | Apache 2.0 | GGUF | Vision, calibracion de rechazos, 3 cuantizaciones |
| google/gemma-4-E4B-it (base) | 7,52 B | No disponible | Apache 2.0 | Safetensors (oficial) | Sin ajuste Terse-Unslop ni cuantizacion CKA |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | No disponible | No disponible | No disponible | GGUF | Variante mayor del mismo autor (~9,7 GiB) |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | No disponible | No disponible | No disponible | GGUF | Alternativa mas ligera (~2,6 GiB) del mismo autor |

No se dispone de datos comparativos con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse como orientativos.
- Idioma: solo se declara ingles (`en`); el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: no se puede asumir una ventana concreta sin consultar la model card de Gemma 4 E4B.
- El ajuste "Terse-Unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas a consultas sensibles que el modelo base rechazaria; conviene revisar politicas de seguridad en produccion.
- Riesgo de alucinacion inherente a modelos de 7,5 B, especialmente en tareas de codigo y matematicas fuera de distribucion.
- Las metricas de HumanEval (hasta 96,67 %) son inusualmente altas para este tamano y proceden de una unica fuente; se recomienda validacion propia.
- La cuantizacion CKA modifica proyecciones PLE; aunque el autor reporta 0,0 de deriva, no hay evaluacion independiente de su efecto en vision o en tareas fuera de GSM8K/HumanEval.
- Uso comercial permitido por Apache 2.0, pero el modelo base Gemma tiene sus propios terminos que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
