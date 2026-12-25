# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3.5-4B (licencia Apache-2.0) publicada por tenet-lab. Se trata de un release "merged" que combina una cirugia de subespacio denominada Terse-Unslop (Atom-Column Lancet Stage-1, ancla H23, anchor_kl = 0.01525 y una reduccion del 13,2 % de deriva KL frente a un control uniforme) con una matriz de importancia de 10 bloques multi-dominio (imatrix.dat). El resultado es un modelo de 4.326.350.848 parametros de pesos completos que conserva el drafter NextN MTP y la torre de vision multimodal del modelo base.

El modelo resuelve dos problemas habituales en despliegues de borde: reducir el peso de un modelo de 4B a 2,44-4,29 GiB sin perder calidad en codigo y matematicas, y calibrar el exceso de rechazo (overrefusal) para tareas de desarrollo y AppSec en entornos aislados (air-gapped). La relevancia actual viene dada por su orientacion a edge AI: se ejecuta en Ollama, LM Studio, llama.cpp, Jan y PocketPal (iOS/Android) con un rendimiento declarado de 62-66 tok/s, y sirve como base GGUF unica para el adaptador de seguridad Tenet Edge-4B AppSec Pro v4.

La ficha cubre las variantes Q4_K_M (2,62 GiB), Q8_0 (4,29 GiB) e IQ4_XS (2,44 GiB), todas con head de salida y embeddings protegidos en Q6_K/Q8_0, mas el proyector de vision opcional en F16 (641,3 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen/Qwen3.5-4B, con drafter NextN MTP y torre de vision multimodal conservada |
| Parametros totales | 4.326.350.848 (pesos completos, metadatos del Hub) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (2,62 GiB), CKA-Q8_0 (4,29 GiB), CKA-IQ4_XS (2,44 GiB), mmproj F16 (641,3 MiB), imatrix.dat (6,26 MB) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (lib llama.cpp, compatible con Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del base Qwen/Qwen3.5-4B. Sobre ese base, tenet-lab aplica dos procedimientos: primero una "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery" (ancla H23, anchor_kl = 0.01525, con -13,2 % de deriva KL respecto al control uniforme) orientada a reducir el exceso de rechazo y calibrar falsos rechazos, y despues una cuantizacion CKA-GGUF guiada por una matriz de importancia de 10 bloques que cubre prosa, matematicas, AST de Python y diffs unificados. En la cuantizacion se protegen output.weight y token_embd.weight a Q6_K/Q8_0.

Se conservan dos componentes del base: el drafter NextN MTP (para decodificacion especulativa) y la torre de vision multimodal, que se distribuye como fichero separado mmproj-model-f16.gguf. No se detalla en la informacion disponible el numero de tokens de entrenamiento del base original, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento no-thinking (los benchmarks se miden con temp=0 y modo non-thinking).
- Generacion de codigo: HumanEval pass@1 de 90,00 % (Q4_K_M) a 93,33 % (Q8_0) segun la model card.
- Razonamiento matematico: GSM8K 0-shot entre 76,67 % y 83,33 % segun cuantizacion.
- Vision multimodal (image-text-to-text) mediante el proyector mmproj-model-f16.gguf.
- Decodificacion especulativa con drafter NextN MTP conservado (etiqueta mtp).
- Calibracion de rechazo (low-overrefusal, false-refusal-calibration), orientada a reducir negativas indebidas en tareas tecnicas.
- Capacidades multilingues en ingles, chino y ruso.
- Uso en flujos AppSec y DevSecOps: base para el adaptador Tenet Edge-4B AppSec Pro v4 (83,3 % vuln_pass@4 y 100,0 % Paired-SAFE en SecGym v0.3, datos declarados por el autor).
- Soporte de tool calling y agentes multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatil de 4-8 GB: cargando Q4_K_M (2,62 GiB) en Ollama o LM Studio, con HumanEval pass@1 del 90 % y 62-66 tok/s declarados, sirve para autocompletado, revision y explicacion de codigo sin GPU dedicada.
- Revision de seguridad en pipeline CI/CD: usando el modelo como base del adaptador AppSec Pro v4 se pueden auditar vulnerabilidades en diffs y PRs, con 83,3 % vuln_pass@4 y 100 % Paired-SAFE en SecGym v0.3 (datos del autor); encaja en entornos aislados con `tenet audit`.
- Ejecucion en movil: con la variante CKA-IQ4_XS (2,44 GiB) en PocketPal (iOS/Android) se pueden tener asistentes locales on-device con capacidad de codigo y matematicas sin salida a la nube.
- Analisis de documentos con imagenes: cargando mmproj-model-f16.gguf se habilita la entrada image-text-to-text para describir capturas, diagramas o tickets de error junto al texto.
- Prototipado de agentes en Mac: la variante CKA-Q8_0 (4,29 GiB, casi sin perdida frente a BF16) es apropiada para workstations de 8-16 GB con llama.cpp y el drafter MTP para reducir latencia.
- Cuaderno educativo en Colab T4: el repo ofrece un notebook de un clic (`tenet_1click_colab_t4.ipynb`), util para demostraciones de cuantizacion y evaluacion GSM8K/HumanEval en clase.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio de una escalera Q4_K_M / Q8_0 / IQ4_XS con el mismo criterio de proteccion de heads, reproducible con el imatrix.dat incluido.

## Benchmarks y rendimiento

Resultados declarados por el autor (llama.cpp CUDA, temp=0, modo non-thinking). No son verificados de forma independiente.

| Variante | Formato | GSM8K 0-shot | HumanEval pass@1 | Media macro |
|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-Q4_K_M.gguf | CKA-Q4_K_M (2,62 GiB) | 76,67 % | 90,00 % | 83,33 % |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-Q8_0.gguf | CKA-Q8_0 (4,29 GiB) | 83,33 % | 93,33 % | 88,33 % |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-IQ4_XS.gguf | CKA-IQ4_XS (2,44 GiB) | 83,33 % | 88,33 % | 85,83 % |

## Requisitos de hardware

- Inferencia en CPU/GPU compartida: caben las tres variantes en equipos de consumo; Q4_K_M de 2,62 GiB y IQ4_XS de 2,44 GiB en portatiles de 4-8 GB de VRAM o memoria unificada, y Q8_0 de 4,29 GiB en equipos de 8-16 GB.
- GPU recomendadas: portatiles y Mac de 4-8 GB para Q4_K_M; Mac o workstation de 8-16 GB para Q8_0 (casi sin perdida). No se declaran probados en A100 ni H100.
- Movil: IQ4_XS (2,44 GiB) en PocketPal iOS/Android con 4 GB de memoria de borde.
- Vision: sumar 641,3 MiB para mmproj-model-f16.gguf.
- Despliegue: Ollama (`ollama run hf.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF:Q4_K_M`), LM Studio, llama.cpp (CUDA), Jan, PocketPal y la CLI tenet-lab (`tenet fit`, `tenet inspect`, `tenet compact`).
- Rendimiento declarado: 62-66 tok/s en el entorno de referencia del autor; no se especifica la GPU usada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF (Q4_K_M) | 4,33 B | No disponible | GSM8K 76,67 %, HumanEval 90,00 % (autor) | Apache-2.0 | Hugging Face (5.742 descargas) |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | No disponible | No disponible | No disponible | Apache-2.0 | HF, 5,0 GiB |
| Tenet-Qwen4-12B-A3B-UltraCompact | No disponible | No disponible | No disponible | No disponible | HF, 7,8 GiB |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Apache-2.0 | HF |

Los modelos comparables de la misma familia son otros releases de tenet-lab; no se han publicado en la informacion disponible resultados de benchmarks de esos modelos que permitan comparar directamente.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y marcados como `verified: false`; no consta evaluacion independiente.
- La evaluacion se hace en modo non-thinking y temp=0; el comportamiento en modo thinking no se detalla.
- No se publica la longitud de contexto efectiva tras el ajuste; conviene verificarla en produccion.
- Los idiomas declarados se limitan a en, zh y ru; no hay evidencia de buen rendimiento en castellano.
- No se documentan sesgos del modelo ni auditoria de seguridad mas alla de su calibracion de rechazo; el propio nombre "Terse-Unslop" sugiere que puede responder de forma mas directa de lo habitual, lo que exige moderacion en produccion.
- Existe riesgo de alucinacion en un modelo de 4B; conviene usar herramientas y validacion externas en codigo y seguridad.
- La licencia Apache-2.0 permite uso comercial, pero los ingredientes heredados (base Qwen) quedan sujetos a su licencia original.
- El proyector de vision es un fichero separado; sin cargarlo, el modelo solo procesa texto.
- El autor menciona el uso como base para un adaptador AppSec; hay que aclarar que el adaptador no viene incluido en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GitHub de tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion Hugging Face Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval y https://github.com/tenet-lab/SecGym-Eval
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Edere PR Gate: https://tenet-lab.org/edere.html
- Otras variantes de la familia: Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF, Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF, Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF, Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF y Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF (bajo https://huggingface.co/tenet-lab).
