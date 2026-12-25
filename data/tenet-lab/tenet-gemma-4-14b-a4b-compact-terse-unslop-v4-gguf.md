# tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF es una distribución cuantizada en formato GGUF de un modelo derivado de `google/gemma-4-26B-A4B-it`, publicada por `tenet-lab` (usuario `mrAndreyIsachenko`). El autor aplica una compactación MoE mediante poda de expertos con calibración de activaciones (REAP, de 128 a 72 expertos enrutados en las 30 capas) y destilación forward-KL de top-64 profesores, reduciendo el total de parámetros de 25,81B a 15,81B (-38,74 %) manteniendo una configuración de 4B por token activo (A4B / top-8). El resultado son ficheros de 9,66 GiB (Q4_K_M) y 7,37 GiB (IQ3_M) pensados para GPUs de 12–16 GB y Macs de Apple Silicon con 16 GB.

La relevancia para desarrolladores es doble: por un lado, ofrece un modelo multimodal (pipeline `image-text-to-text`, con proyector de visión `mmproj-model-f16.gguf`) ejecutable en hardware de consumo sin offload por PCIe; por otro, apunta a usos de ciberseguridad y DevSecOps (tags `appsec`, `devsecops`, `low-overrefusal`, `false-refusal-calibration`) y a una licencia Apache-2.0 compatible con gobernanza empresarial en EE. UU. y la UE. El autor declara 95,83 % y 96,67 % de macro media en GSM8K y HumanEval según cuantización.

Conviene tener presente que se trata de una compresión no oficial de un modelo base, con benchmarks solo en dos tareas y sin verificación independiente por parte de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma-4) con compactación REAP: 128 a 72 expertos enrutados en 30 capas; activación de 4B por token (top-8); proyector de visión multimodal |
| Parametros totales | 15,81B tras compactación (25,81B en el modelo base); metadatos del Hub: 15.236.790.926 |
| Parametros activos | 4B (A4B, top-8) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: CKA-Q4_K_M (9,66 GiB), CKA-IQ3_M (7,37 GiB); routers en F32, proyecciones densas GeGLU fijadas a Q8_0; proyector de visión F16 (1,11 GiB) |
| Idiomas soportados | Inglés (`en` en la model card; campo de idiomas del Hub no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un MoE multimodal con 26B de parámetros totales y 4B activos por token. El proceso de Tenet consiste en una poda de expertos guiada por perfiles de activación REAP (identificador `K=72`, con `reap_activation_profile.json` incluido en el repositorio) junto con una destilación forward-KL de top-64 usando el modelo original como profesor, más una cuantización "CKA-GGUF" con matriz de importancia (`imatrix.dat`). Se conservan los 30 routers de capa en F32 y se fija el MLP denso GeGLU a Q8_0 para evitar degradaciones de precisión en las partes más sensibles.

No se detallan en la información disponible la composición del dataset de destilación, el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO adicionales. La model card describe un ajuste "terse-unslop" con calibración de falsos rechazos (`false-refusal-calibration`), orientado a reducir negativas injustificadas y a producir salidas concisas, además de una configuración de razonamiento desactivada (`--reasoning off`) para los benchmarks declarados.

## Capacidades

- Generación de texto conversacional en inglés, con modo "terse" de respuestas concisas.
- Comprensión multimodal de imagen y texto (`image-text-to-text`), mediante el proyector de visión `mmproj-model-f16.gguf`.
- Razonamiento matemático y resolución de problemas de aritmética con enunciado (GSM8K).
- Generación de código (HumanEval pass@1 declarado).
- Enfoque declarado en seguridad de aplicaciones y DevSecOps: auditoría de código, análisis de configuración y flujos AppSec.
- Menor tasa de rechazo injustificado según el autor ("low-overrefusal"), útil en tareas legítimas de seguridad ofensiva/defensiva.
- No se documenta en la información disponible soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta explícitamente modo thinking; en los benchmarks se ejecuta con razonamiento desactivado y escribe "etiquetas think" cuando procede.

## Casos de uso

- Auditoría de código en local para AppSec: el modelo cabe en 12–16 GB de VRAM con Q4_K_M (9,66 GiB) y permite revisar repositorios sin enviar código a la nube, lo que encaja con el tagging `appsec`/`devsecops` del autor.
- Triaje de hallazgos de seguridad en pipelines CI/CD: con salida concisa ("terse") y baja tasa de falsos rechazos, puede clasificar alertas de SAST y proponer parches sin bloquear análisis legítimos.
- Asistente de programación en estaciones de trabajo con GPU única: HumanEval pass@1 declarado del 96,67 % en CKA-Q4_K_M y 96,67 % en IQ3_M lo sitúan como opción local para autocompletado y refactorización en un entorno con 12–16 GB.
- Razónamiento matemático para desarrolladores: GSM8K 95 % 0-shot en Q4_K_M con solo 4B activos permite usar el modelo para problemas aritméticos de negocio sin depender de una API externa.
- Análisis de capturas y diagramas de red: gracias al proyector de visión multimodal (`mmproj-model-f16.gguf`, 1,11 GiB), puede describir capturas de errores, diagramas de arquitectura o pantallas de consola, algo útil en soporte técnico de seguridad.
- Cumplimiento y gobernanza Apache-2.0: para empresas en EE. UU. y la UE que necesitan un modelo con licencia permisiva y despliegue on-premise, esta compresión hereda la licencia Apache-2.0 del modelo base y evita restricciones de uso comercial.
- Despliegue en Mac de 16 GB Apple Silicon: la cuantización IQ3_M (7,37 GiB) permite trabajo interactivo en portátiles con memoria unificada, sin necesidad de offload a disco.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (llama.cpp CUDA, `temp=0`, `--reasoning off`):

| Cuantizacion | Tamano en disco | GSM8K (0-shot) | HumanEval (pass@1) | Macro media | Throughput (H200, 1 slot) |
|---|---|---|---|---|---|
| CKA-Q4_K_M | 9,66 GiB | 95,00 % | 96,67 % | 95,83 % | 50,5 tok/s |
| CKA-IQ3_M | 7,37 GiB | 96,67 % | 96,67 % | 96,67 % | 47,4 tok/s |

En el model-index del Hub solo aparecen las métricas de la cuantización CKA-Q4_K_M (95 en GSM8K y 96,67 en HumanEval). El resto de cifras proviene de la tabla de la model card. No se han publicado en la información disponible resultados de MMLU, MMLU-Pro, AIME, LiveCodeBench ni comparativas con el modelo base sin comprimir. Todos los números están sin verificar (`verified: false`) y no se comparan contra `google/gemma-4-26B-A4B-it` original.

## Requisitos de hardware

- VRAM estática estimada: 9,66 GiB para Q4_K_M y 7,37 GiB para IQ3_M; añadir 1,11 GiB si se carga el proyector de visión F16. Los pesos totales del repositorio suman 34,6 GB, por lo que conviene descargar solo el fichero GGUF y el `mmproj` necesarios.
- GPU recomendadas: H200 o A100 para producción con alta concurrencia (el autor reporta 50,5 tok/s con un solo slot en H200); RTX 4090/4080/4070 Ti de 16 GB o superior y RTX 3060/4060 Ti de 12–16 GB para uso local.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB con IQ3_M (7,37 GiB) y en 16 GB con Q4_K_M (9,66 GiB) más el proyector de visión; también en Mac de 16 GB Apple Silicon con memoria unificada.
- Opciones de despliegue: `llama.cpp` (cliente `llama-server` y CLI), Ollama (`ollama run hf.co/tenet-lab/...:Q4_K_M`), LM Studio, y mediante la propia herramienta `tenet-lab` (v0.4.0+ con subcomandos `fit`, `inspect` y `compact`).
- Latencia y throughput: únicamente se informa de 50,5 tok/s (Q4_K_M) y 47,4 tok/s (IQ3_M) en H200; no hay datos para GPUs de consumo ni para batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmark declarado | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B-Compact (este) | 15,81B totales / 4B activos | No disponible | Apache-2.0 | GSM8K 95-96,67 % / HumanEval 96,67 % | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,81B totales / 4B activos | No disponible | Apache-2.0 | No disponible en esta ficha | Pesos originales en Hugging Face |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | No disponible | No disponible | Apache-2.0 | No disponible | GGUF (5,0 GiB) |
| Tenet-Qwen3.6-16B-A3B-Compact | No disponible (A3B) | No disponible | No disponible | No disponible | GGUF (9,7 GiB) |

No se dispone de comparativas independientes ni de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran capacidades en inglés; el uso en castellano no está evaluado pese a la licencia permisiva.
- Los benchmarks provienen exclusivamente de dos tareas (GSM8K y HumanEval) ejecutadas con razonamiento desactivado y a `temp=0`; no hay mediciones verificadas por terceros ni de contexto largo, multimodalidad ni seguridad.
- La poda de expertos (128 a 72) puede afectar a capacidades no medidas, especialmente en dominios raros, idiomas distintos del inglés o tareas de razonamiento multi-paso.
- El ajuste "unslop" busca reducir falsos rechazos; esto puede implicar una menor probabilidad de negarse a peticiones sensibles en escenarios de seguridad, lo que exige controles propios en producción.
- La cuantización CKA-GGUF mezcla Q4_K_M/IQ3_M con routers F32 y proyecciones densas Q8_0; conviene validar en el dominio propio antes de desplegar y no asumir equivalencias exactas con el modelo base.
- No se documentan soporte de function calling, agentes ni uso comercial restringido; la licencia Apache-2.0 sí permite uso comercial, pero la responsabilidad de que el modelo derivado cumpla los términos del base recae en el usuario.
- Los datos de latencia solo existen para H200 y un único slot; no hay garantías de rendimiento en GPUs de consumo.
- Los enlaces de la búsqueda web devuelven resultados sobre la película *Tenet* y no están relacionados con el modelo; se omiten en la sección de enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub (tenet-lab): https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab (T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry (recetas REAP y auditoría offline): https://foundry.tenet-lab.org
- Colección Tenet v4 en Hugging Face: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset/benchmark SecGym-Eval (Hugging Face): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset/benchmark SecGym-Eval (GitHub): https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Modelo hermano Tenet-Qwen4-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Qwen4-12B-A3B UltraCompact: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Gemma-4-14B-A4B (no cuantizado en el enlace citado): https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Perfil de kernels CUDA/Metal del autor: https://huggingface.co/tenet-lab
- Wikipedia sobre la película *Tenet* (resultado de búsqueda no relacionado): https://en.m.wikipedia.org/wiki/Tenet
- Wikipedia en francés sobre la película (no relacionado): https://fr.m.wikipedia.org/wiki/Tenet_(film)
- AlloCiné (no relacionado): https://www.allocine.fr/film/fichefilm_gen_cfilm=251315.html
- IMDb (no relacionado): https://m.imdb.com/title/tt6723592/
- Explication de Film (no relacionado): https://explicationdefilm.com/2020/08/26/tenet/
