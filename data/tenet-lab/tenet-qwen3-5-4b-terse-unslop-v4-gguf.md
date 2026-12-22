# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B (Apache-2.0), publicada por tenet-lab. No es un modelo entrenado desde cero, sino un fine-tune/calibracion del Qwen3.5-4B original con una tecnica propia del autor denominada "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery", orientada a reducir la verbosidad y el exceso de rechazos (false-refusal calibration) manteniendo el rendimiento en tareas de codigo y matematicas.

El modelo conserva la torre de vision multimodal del original (pipeline image-text-to-text) mediante el proyector `mmproj-model-f16.gguf`, y mantiene el drafter NextN MTP del modelo base para decodificacion especulativa. Con 4.326.350.848 parametros (~4,3B), esta pensado para ejecucion en hardware de gama consumer y dispositivos moviles (2,44-4,29 GiB segun cuantizacion), con velocidades declaradas de ~62-66 tok/s.

Su relevancia actual radica en ofrecer una alternativa compacta, con licencia Apache-2.0 permisiva, para despliegues edge y entornos air-gapped de AppSec/DevSecOps, donde el autor reclama un rendimiento competitivo en HumanEval (90,00% pass@1 en Q4_K_M) y GSM8K (76,67-83,33%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B, con drafter NextN MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (2,62 GiB), CKA-Q8_0 (4,29 GiB), CKA-IQ4_XS (2,44 GiB); proyector de vision en F16 (641,3 MiB); imatrix.dat (6,26 MB) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, PocketPal) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y aplica una calibracion denominada por el autor "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery" (configuracion H23, `anchor_kl = 0.01525`, con una reduccion declarada del 13,2% de deriva KL frente a un control uniforme). Se trata de una intervencion sobre subespacios de pesos orientada a dos objetivos: reducir la verbosidad de las respuestas ("terse") y calibrar los falsos rechazos ("unslop"), es decir, disminuir el exceso de negativas innecesarias en el modelo.

La cuantizacion emplea una matriz de importancia multi-dominio (`imatrix.dat`) construida sobre 10 chunks de prosa, matematicas, AST de Python y unified-diff. Las capas de cabeza de salida (`output.weight`) y embeddings (`token_embd.weight`) se protegen a Q6_K/Q8_0 para preservar calidad. Se mantiene intacto el drafter NextN MTP del modelo base (decodificacion especulativa) y la torre de vision multimodal original via `mmproj-model-f16.gguf`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K).
- Generacion de codigo y tareas de programacion (evaluado en HumanEval).
- Capacidades multimodales de vision (image-text-to-text) mediante el proyector `mmproj-model-f16.gguf`.
- Modo "terse": respuestas concisas por diseno.
- Calibracion de rechazos (low-overrefusal / false-refusal calibration): menor tendencia a negarse ante peticiones legitimas.
- Decodificacion especulativa mediante drafter NextN MTP conservado del modelo base.
- Orientado a casos de uso de AppSec y DevSecOps (tags del autor).
- Compatibilidad con tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no detallado en la informacion disponible.
- Etiquetas think: la model card indica evaluacion en modo "non-thinking"; no se detalla el modo thinking.

## Casos de uso

- Asistente de codigo en local para desarrolladores: con 90,00% pass@1 en HumanEval (Q4_K_M) y 2,62 GiB de huella, puede ejecutarse en un portatil con 4-8 GB de VRAM para autocompletado, generacion de funciones y revision de parches sin conexion.
- Revision de seguridad de codigo en entornos air-gapped: el autor lo posiciona como base para su adaptador AppSec Pro v4 (83,3% vuln_pass@4 en SecGym v0.3), adecuado para pipelines de DevSecOps con requisitos de aislamiento de red.
- Analisis de imagenes y capturas en movil: gracias al proyector de vision F16 y la cuantizacion IQ4_XS (2,44 GiB), puede desplegarse en PocketPal (iOS/Android) para tareas de image-text-to-text en dispositivos de 4 GB.
- Atencion al cliente automatizada multilingue: soporta en, zh y ru, con respuestas concisas ("terse") y menor tasa de rechazos, adecuado para chatbots de soporte en entornos con recursos limitados.
- Generacion de documentacion y resumenes tecnicos: la matriz de importancia incluye prosa y diffs, lo que favorece tareas de resumen de cambios y documentacion de codigo.
- Prototipado rapido con Ollama/LM Studio: despliegue en un solo comando (`ollama run hf.co/tenet-lab/...`) para pruebas de concepto y evaluacion comparativa en equipos de investigacion.
- Razonamiento matematico asistido en entornos educativos: con 76,67-83,33% en GSM8K segun cuantizacion, util para tutoria de problemas aritmeticos basicos en local.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), medidos con llama.cpp CUDA, `temp=0`, modo non-thinking:

| Cuantizacion | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro |
|---|---|---|---|---|
| CKA-Q4_K_M | 2,62 GiB | 76,67% | 90,00% | 83,33% |
| CKA-Q8_0 | 4,29 GiB | 83,33% | 93,33% | 88,33% |
| CKA-IQ4_XS | 2,44 GiB | 83,33% | 88,33% | 85,83% |

## Requisitos de hardware

- VRAM estimada: 2,44 GiB (IQ4_XS), 2,62 GiB (Q4_K_M) y 4,29 GiB (Q8_0) para los pesos; anadir ~641,3 MiB si se usa el proyector de vision F16.
- GPU recomendadas: el autor indica 4-8 GB (portatil/Mac) para Q4_K_M, 8-16 GB (Mac/workstation) para Q8_0 y 4 GB edge/movil para IQ4_XS. No se citan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM para las cuantizaciones Q4/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, PocketPal (movil), y CLI `tenet-lab` v0.4.0+ (`tenet fit`, `tenet inspect`, `tenet compact`). No se mencionan vLLM ni TGI.
- Latencia y throughput: ~62-66 tok/s segun el autor; el hardware exacto de esa medicion no esta detallado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 (Q4_K_M) | ~4,3B | No disponible | Apache-2.0 | GSM8K 76,67%; HumanEval 90,00% | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4,3B | No disponible | Apache-2.0 | No disponible en la informacion | HF |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | No disponible | No disponible | Apache-2.0 | No disponible | GGUF en HF |
| Tenet-Qwen4-12B-A3B-UltraCompact | No disponible | No disponible | No disponible | No disponible | GGUF en HF (7,8 GiB) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tratarse como orientativos.
- El proceso de "subspace surgery" y calibracion de rechazos puede alterar el comportamiento del modelo base en dominios no evaluados; no hay evaluaciones independientes de seguridad o alineacion.
- El modelo esta calibrado para reducir rechazos ("low-overrefusal"), lo que puede aumentar el riesgo de responder a peticiones que el modelo base rechazaria; requiere supervision adicional en produccion.
- Idiomas soportados limitados a en, zh y ru; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B y hereda sus condiciones; conviene revisar la licencia del modelo base.
- El uso de vision requiere cargar el proyector F16 adicional, lo que incrementa el consumo de memoria.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de calibracion completo.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repo SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
