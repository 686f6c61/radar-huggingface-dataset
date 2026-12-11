# tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF del modelo google/gemma-4-E4B-it, publicada por tenet-lab bajo licencia Apache-2.0. El autor aplica una tecnica propia denominada "Stage-1 Lancet Terse-Unslop subspace surgery" (preset terse-think) que, segun la model card, no introduce deriva (0.0 de drift) en las proyecciones Per-Layer Embedding (PLE) a lo largo de las 42 capas del modelo. El resultado es un checkpoint orientado a entornos de borde y despliegue en dispositivo, con pesos cuantizados en formato CKA-GGUF y una matriz de importancia (imatrix.dat) construida a partir de diez fragmentos multidominio (prosa, matematicas, AST de Python y diffs unificados).

El modelo conserva el proyector multimodal de vision en F16 (mmproj-model-f16.gguf), por lo que mantiene la capacidad image-text-to-text del modelo base de Google. Esta pensado para portatiles de 6 a 8 GB de VRAM, Apple Silicon y moviles mediante PocketPal, Ollama, LM Studio o llama.cpp, con un throughput declarado de aproximadamente 70-72 tok/s en una H200 con un solo slot.

La relevancia actual reside en que ofrece una alternativa Apache-2.0 (uso comercial sin restricciones adicionales) para inferencia local con vision y contexto conversacional, con una calibracion de rechazos ("low-overrefusal", "false-refusal-calibration") que el autor orienta a tareas de AppSec y DevSecOps. No obstante, los benchmarks publicados son declarados por el autor y no estan verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma-4-E4B-it), con Per-Layer Embeddings (PLE) en 42 capas; cuantizacion CKA-GGUF |
| Parametros totales | 7.518.069.290 (~7.5 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (4.97 GiB), CKA-Q8_0 (7.45 GiB), CKA-IQ4_XS (4.72 GiB); proyector de vision en F16 (944.5 MiB) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo google/gemma-4-E4B-it, un transformer multimodal de aproximadamente 7.5 mil millones de parametros que incorpora Per-Layer Embeddings (PLE) en sus 42 capas. Sobre esa base, tenet-lab aplica una intervencion de subespacio denominada Terse-Unslop (preset terse-think) que, segun el autor, preserva la integridad de las proyecciones PLE sin deriva medible y ajusta el comportamiento de rechazo del modelo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el proceso descrito es de calibracion y cuantizacion sobre el checkpoint ya entrenado, no un reentrenamiento desde cero.

La innovacion tecnica destacable es la construccion de una imatrix.dat multidominio a partir de diez fragmentos de prosa, matematicas, codigo Python (AST) y diffs unificados, utilizada para proteger el cabezal de salida, los embeddings de tokens y las proyecciones PLE durante la cuantizacion. El autor empaqueta ademas un proyector de vision en F16 sin tocar, lo que mantiene la modalidad image-text-to-text. La model card menciona recetas reproducibles REAP y utilidades de auditoria en el repositorio tenet-lab, pero no se aportan detalles adicionales sobre la decodificacion especulativa ni sobre mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto conversacional multirround en ingles, con contexto heredado del modelo base Gemma-4-E4B-it.
- Razonamiento matematico y resolucion de problemas aritmeticos (evaluado en GSM8K).
- Generacion de codigo (evaluado en HumanEval con pass@1) y trabajo con diffs unificados.
- Capacidad multimodal image-text-to-text gracias al proyector de vision F16 incluido.
- Orientacion a tareas de AppSec y DevSecOps, con calibracion de falsos rechazos ("false-refusal-calibration", "low-overrefusal").
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo de razonamiento controlable mediante el preset terse-think y el flag --reasoning off en llama.cpp.

## Casos de uso

- Asistente de codigo en portatil: con la cuantizacion CKA-Q4_K_M (4.97 GiB) cabe en equipos de 6-8 GB de VRAM y permite autocompletado, generacion de funciones y revision de diffs en local, sin depender de la nube.
- Revision de seguridad de codigo (AppSec): la calibracion de rechazos y el entrenamiento con AST de Python y diffs lo hacen adecuado para analizar parches y detectar patrones inseguros en pipelines de CI/CD.
- Inferencia en movil con PocketPal: la variante IQ4_XS (4.72 GiB) esta pensada para dispositivos de borde y permite asistentes conversacionales sin conexion.
- Procesamiento de documentos con imagenes: el proyector de vision F16 habilita tareas image-text-to-text como descripcion de capturas, extraccion de texto de imagenes o respuesta a preguntas sobre figuras.
- Razonamiento matematico asistido: los resultados declarados en GSM8K (83,33%-86,67% segun cuantizacion) lo hacen util para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Despliegue en Mac Apple Silicon: la variante Q8_0 (7.45 GiB) ofrece calidad cercana a BF16 en estaciones de trabajo con 10-16 GB de memoria unificada, para tareas de desarrollo y analisis.
- Automatizacion de soporte tecnico en ingles: su naturaleza conversacional y su ventana de contexto (no especificada) permiten gestionar dialogos multi-turno en ingles para helpdesk.

## Benchmarks y rendimiento

Resultados declarados por el autor (llama.cpp CUDA, temp=0, --reasoning off), no verificados por terceros:

| Cuantizacion | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Throughput (H200, 1 slot) |
|---|---|---|---|---|---|
| CKA-Q4_K_M | 4.97 GiB | 83,33% | 91,67% | 87,50% | 72,1 tok/s |
| CKA-Q8_0 | 7.45 GiB | 86,67% | 91,67% | 89,17% | 72,1 tok/s |
| CKA-IQ4_XS | 4.72 GiB | 85,00% | 96,67% | 90,83% | 69,9 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, GPQA u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4.72 GiB (IQ4_XS), 4.97 GiB (Q4_K_M) y 7.45 GiB (Q8_0), mas 944.5 MiB del proyector de vision si se usa la modalidad multimodal.
- GPU recomendadas: H200 para los benchmarks declarados; en consumo, portatiles con 6-8 GB de VRAM para Q4_K_M e IQ4_XS, y 10-16 GB (Mac o estacion de trabajo) para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB para las cuantizaciones de 4 bits y en equipos de 10-16 GB para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, PocketPal (movil) y entornos compatibles con endpoints (tag endpoints_compatible).
- Latencia y throughput: aproximadamente 70-72 tok/s en H200 con un solo slot; no se dispone de cifras para hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | ~7.5 B | no disponible | Apache-2.0 | GGUF | Cuantizacion calibrada con imatrix multidominio y vision |
| google/gemma-4-E4B-it | ~7.5 B | no disponible | Apache-2.0 (segun model card) | safetensors | Modelo base sin cuantizar ni calibracion Terse-Unslop |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 | no disponible | no disponible | no disponible | GGUF | Alternativa del mismo autor, 2.6 GiB |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | no disponible | no disponible | no disponible | GGUF | Alternativa mayor del mismo autor, 9.7 GiB |

No se dispone de datos de rendimiento verificados de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tomarse con cautela.
- El modelo esta entrenado y evaluado principalmente en ingles; no se garantiza un rendimiento fiable en castellano u otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- La cuantizacion a 4 bits puede degradar tareas distintas de GSM8K y HumanEval; no hay evaluaciones publicadas en otros dominios.
- La calibracion "unslop" y de rechazos puede alterar el comportamiento de seguridad del modelo base; conviene validar en produccion antes de desplegar en dominios sensibles.
- Al ser una modificacion no oficial del modelo base, no cuenta con el respaldo de Google; los fallos o regresiones son responsabilidad del autor de la cuantizacion.
- El proyector de vision en F16 anade casi 1 GiB de memoria; en dispositivos de 6 GB con vision activa el margen es muy ajustado.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base google/gemma-4-E4B-it mantiene efectivamente esa licencia y no impone terminos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
