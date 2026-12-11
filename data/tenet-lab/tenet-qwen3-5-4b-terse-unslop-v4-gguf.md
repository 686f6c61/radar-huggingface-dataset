# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen3.5-4B de Alibaba, publicada por el laboratorio independiente tenet-lab. Se trata de un finetune orientado a reducir la verbosidad y el exceso de rechazos ("unslop"), calibrado mediante una tecnica propia denominada Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery, que segun el autor reduce la deriva KL un 13,2 % frente a un control uniforme. El modelo base conserva su torre de vision multimodal y su cabecera de decodificacion especulativa NextN MTP.

El resultado es un modelo de 4.326.350.848 parametros (4,3 mil millones) empaquetado en cuantizaciones que van de 2,44 GiB a 4,29 GiB, lo que lo situa en el rango de ejecucion en hardware de consumo, moviles y equipos de gama baja. La publicacion incluye una matriz de importancia multdominio de 10 fragmentos (prosa, matematicas, AST de Python y diffs unificados) que protege las capas de embedding y la cabeza de salida a Q6_K/Q8_0.

Su relevancia actual radica en que combina vision, decodificacion especulativa y un perfil de rechazo calibrado en un artefacto unico de menos de 5 GiB, con licencia Apache-2.0 y soporte directo en Ollama, LM Studio, llama.cpp y PocketPal. El autor declara ademas un adaptador LoRA de seguridad de aplicaciones (AppSec Pro v4) que se apoya en este mismo GGUF como base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con torre de vision multimodal y cabecera NextN MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (4,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | CKA-Q4_K_M (2,62 GiB), CKA-Q8_0 (4,29 GiB), CKA-IQ4_XS (2,44 GiB); proyector vision F16 (641,3 MiB) |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `imatrix.dat` y `mmproj-model-f16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4,3 mil millones de parametros con capacidad multimodal imagen-texto. Sobre esa base, tenet-lab aplica un proceso de calibracion denominado Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery, que segun el autor modifica un subespacio de pesos para reducir la verbosidad y el exceso de rechazos, con un ancla de divergencia KL de 0,01525 y una reduccion del 13,2 % de deriva KL respecto a un control uniforme. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset de ajuste.

La cuantizacion emplea una matriz de importancia de 10 fragmentos multdominio (prosa, matematicas, AST de Python y diffs unificados) que protege `output.weight` y `token_embd.weight` a Q6_K/Q8_0. Se preservan tanto la cabecera NextN MTP (usada para decodificacion especulativa) como la torre de vision, distribuida como proyector F16 separado. El autor publica ademas dos DOI de Zenodo que documentan el metodo y un informe de sistemas.

## Capacidades

- Generacion de texto conversacional multturno en ingles, chino y ruso.
- Razonamiento matematico: 76,67 % en GSM8K 0-shot con CKA-Q4_K_M y 83,33 % con Q8_0 e IQ4_XS.
- Generacion de codigo: 90,00 % pass@1 en HumanEval con Q4_K_M y 93,33 % con Q8_0.
- Vision imagen-texto: la torre multimodal se conserva intacta y se sirve mediante `mmproj-model-f16.gguf` para capturas de pantalla y diagramas.
- Perfil "terse-unslop": respuestas mas concisas y menor tasa de rechazos espurios (calibracion de falsos rechazos).
- Decodificacion especulativa mediante la cabecera NextN MTP preservada.
- Soporte de adaptadores LoRA externos, en particular el AppSec Pro v4 para parcheo de vulnerabilidades.
- Compatibilidad con tool calling y function calling heredada del modelo base Qwen3.5 (no se detalla en la model card).
- No se documenta modo thinking explicito ni capacidades de audio.

## Casos de uso

- Asistente de codigo en portatil: con 2,62 GiB en Q4_K_M y 90 % pass@1 en HumanEval, puede integrarse en editores o terminales locales sin GPU dedicada de gama alta.
- Revision de seguridad en entornos aislados (air-gapped): combinado con el LoRA AppSec Pro v4, permite parcheo de vulnerabilidades sin conexion, con 83,3 % vuln_pass@4 declarado.
- Atencion al cliente en movil: la variante IQ4_XS de 2,44 GiB cabe en PocketPal (iOS/Android) y permite conversaciones multturno en dispositivo.
- Analisis de capturas y diagramas: la torre de vision con `mmproj-model-f16.gguf` permite interpretar imagenes tecnicas junto a texto en el mismo flujo.
- Generacion de parches y diffs: el imatrix incluye diffs unificados, lo que favorece tareas de generacion de parches de codigo en pipelines de CI/CD.
- Prototipado rapido con Ollama o LM Studio: un unico comando (`ollama run hf.co/...:Q4_K_M`) levanta el modelo para pruebas de concepto.
- Traduccion y asistencia multilingue limitada a ingles, chino y ruso.
- Despliegue en estaciones de trabajo de 8-16 GB con Q8_0 para tareas que requieren mayor fidelidad numerica.

## Benchmarks y rendimiento

Datos declarados por el autor (llama.cpp CUDA, `temp=0`, modo no-thinking, no verificados de forma independiente):

| Cuantizacion | Huella | GSM8K 0-shot | HumanEval pass@1 | Media macro |
|---|---|---|---|---|
| CKA-Q4_K_M | 2,62 GiB | 76,67 % | 90,00 % | 83,33 % |
| CKA-Q8_0 | 4,29 GiB | 83,33 % | 93,33 % | 88,33 % |
| CKA-IQ4_XS | 2,44 GiB | 83,33 % | 88,33 % | 85,83 % |

No se han publicado resultados de MMLU ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,44 GiB (IQ4_XS), 2,62 GiB (Q4_K_M) y 4,29 GiB (Q8_0), mas 641,3 MiB si se activa el proyector de vision.
- GPU recomendadas: no se especifican modelos concretos; el autor cita rangos de 4-8 GB (portatil, Mac, uso diario), 8-16 GB (Mac, estacion de trabajo) y 4 GB para edge movil.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB o mas (por ejemplo, RTX 3050/4060 en adelante); no se confirma compatibilidad con modelos concretos.
- Opciones de despliegue: Ollama, LM Studio, llama.cpp (`llama-server`), Jan y PocketPal; tambien `tenet-lab` CLI (v0.3.11+) para inspeccion y auditoria.
- Throughput declarado: aproximadamente 62-66 tok/s en el hardware de referencia del autor (no especificado).
- Contexto de ejemplo: `-c 16384` en `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 | 4,3 B | No disponible | Apache-2.0 | GGUF | Vision, MTP, perfil unslop |
| Qwen3.5-4B (base) | 4,3 B | No disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar |
| Alternativas de ~4 B (p. ej. Llama 3.2 3B, Phi-3.5-mini) | 3-4 B | No disponible | Licencias variables | GGUF/safetensors | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de comparativas verificadas con otros modelos en la informacion disponible; la comparacion con el base Qwen3.5-4B es la unica referencia directa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El ajuste "unslop" reduce rechazos; en produccion esto puede traducirse en menor cautela ante solicitudes sensibles y requiere evaluacion propia.
- Idiomas soportados limitados a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- No se documenta la longitud de contexto nativa; el ejemplo usa 16384 tokens, pero el maximo real no se confirma.
- Riesgo de alucinacion inherente a modelos de 4 B, especialmente en tareas de razonamiento largo o dominios especializados.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador AppSec Pro v4 se distribuye como producto de pago (49 USD) y su licencia no se detalla.
- El modelo se distribuye unicamente en GGUF; no hay pesos safetensors en este repositorio.
- La model card incluye enlaces promocionales y de afiliacion; conviene tratarlos con cautela.
- No se detallan sesgos conocidos ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
