# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF es una compilación cuantizada del modelo Qwen3.5-4B de Alibaba (licencia Apache-2.0), publicada por el laboratorio independiente tenet-lab. No se trata de un modelo entrenado desde cero, sino de un derivado que aplica una técnica propia de calibración denominada "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery", orientada a reducir la deriva KL respecto a una línea base uniforme (según el autor, un -13,2 % de deriva KL frente al control) y a preservar la torre de visión multimodal original. El resultado se distribuye en formato GGUF con varias cuantizaciones optimizadas para ejecución local en CPU/GPU de gama baja.

El modelo conserva la arquitectura del Qwen3.5-4B base (transformer denso de aproximadamente 4.326 millones de parámetros, con torre de visión para entrada image-text-to-text) e incorpora un drafter de decodificación especulativa NextN MTP, además de una matriz de importancia (imatrix) multi-dominio de 10 fragmentos que protege las cabeceras de salida y los embeddings a Q6_K/Q8_0. Su propuesta de valor es doble: por un lado, un modelo de 4B que cabe en 2,44-4,29 GiB de VRAM con velocidades declaradas de 62-66 tok/s; por otro lado, una base para el adaptador de seguridad AppSec Pro v4 (SwiGLU) orientado a parcheo de vulnerabilidades.

La relevancia actual del modelo reside en su enfoque de "edge AI" y DevSecOps: apunta a entornos con GPU de 4-8 GB, Mac y dispositivos móviles (PocketPal), y a flujos de auditoría de seguridad en air-gapped. Los benchmarks declarados por el autor (GSM8K 76,67 % en Q4_K_M, HumanEval 90,00 % en Q4_K_M) son notables para un modelo de este tamaño, aunque no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B) con torre de vision multimodal y drafter NextN MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (aprox. 4,33 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | CKA-Q4_K_M, CKA-Q8_0, CKA-IQ4_XS; proyector de vision en F16; imatrix.dat |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio, Jan, PocketPal |

## Arquitectura y entrenamiento

El modelo parte del Qwen3.5-4B base, un transformer denso de aproximadamente 4,33 mil millones de parámetros con capacidad multimodal (image-text-to-text). Sobre esa base, tenet-lab aplica una intervención de calibración denominada "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery", que actúa sobre un subespacio concreto (identificado como H23, con anchor_kl = 0,01525) para reducir la deriva KL respecto a un control uniforme. No se trata de un reentrenamiento completo ni de un fine-tuning supervisado clásico, sino de una cirugía de subespacio combinada con cuantización calibrada.

La cuantización emplea una matriz de importancia (imatrix.dat) construida con 10 fragmentos multi-dominio que combinan prosa, matemáticas, código Python (AST) y diffs unificados. Las cabeceras de salida (output.weight) y los embeddings de tokens (token_embd.weight) se protegen a Q6_K/Q8_0 para preservar calidad. Se conserva el drafter NextN MTP del modelo original, lo que habilita decodificación especulativa, y la torre de visión se mantiene intacta en mmproj-model-f16.gguf. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático (GSM8K) y generación de código (HumanEval) con resultados declarados altos para su tamaño.
- Capacidad multimodal image-text-to-text gracias a la torre de visión preservada (mmproj-model-f16.gguf).
- Decodificación especulativa mediante el drafter NextN MTP, orientada a acelerar la inferencia.
- Calibración de rechazos ("low-overrefusal", "false-refusal-calibration" según etiquetas del autor), pensada para reducir falsos rechazos en tareas legítimas.
- Enfoque en coding y AppSec: sirve como base para el adaptador Tenet Edge-4B AppSec Pro v4 (SwiGLU) de parcheo de seguridad.
- Soporte de despliegue en Ollama, LM Studio, llama.cpp, Jan y PocketPal (móvil).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking; las etiquetas mencionan "conversational" y "text-generation" pero no agentes.

## Casos de uso

- Asistente de código en portátil: con la cuantización Q4_K_M (2,62 GiB) el modelo cabe en una GPU integrada o de 4-8 GB y permite autocompletado, explicación y refactorización de código en local sin conexión, aprovechando su Pass@1 declarado del 90 % en HumanEval.
- Auditoría de seguridad en entornos air-gapped: el modelo sirve como base del adaptador AppSec Pro v4 para detectar y parchear vulnerabilidades (vuln_pass@4 del 83,3 % declarado), lo que encaja en flujos DevSecOps sin exposición a internet.
- Razonamiento matemático asistido: con GSM8K del 76,67 % (Q4_K_M) y 83,33 % (Q8_0), es adecuado para resolver problemas aritméticos de varios pasos en herramientas educativas o de cálculo en local.
- Procesamiento de documentos con imagen: la torre de visión permite extraer información de capturas, diagramas o formularios escaneados en aplicaciones de escritorio o móviles.
- Despliegue móvil: la cuantización IQ4_XS (2,44 GiB) está pensada para PocketPal en iOS/Android, habilitando asistentes conversacionales offline en el dispositivo.
- Traducción y atención al cliente multilingüe: con soporte de en, zh y ru, puede gestionar conversaciones multi-turno en centros de soporte con requisitos de privacidad (datos que no salen del equipo).
- Prototipado rápido en Mac: la variante Q8_0 (4,29 GiB) ofrece calidad cercana a BF16 en equipos Apple Silicon de 8-16 GB, útil para demos y validación de ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor (llama.cpp CUDA, temp=0, modo no-thinking; no verificados de forma independiente):

| Cuantizacion | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro |
|---|---|---|---|---|
| CKA-Q4_K_M | 2,62 GiB | 76,67 % | 90,00 % | 83,33 % |
| CKA-Q8_0 | 4,29 GiB | 83,33 % | 93,33 % | 88,33 % |
| CKA-IQ4_XS | 2,44 GiB | 83,33 % | 88,33 % | 85,83 % |

El autor declara además una velocidad de 62-66 tok/s en las configuraciones probadas, y un rendimiento del adaptador AppSec Pro v4 de 83,3 % vuln_pass@4 y 100,0 % Paired-SAFE sobre SecGym v0.3. No se han publicado resultados independientes de MMLU, MMLU-Pro ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2,44 GiB (IQ4_XS), 2,62 GiB (Q4_K_M), 4,29 GiB (Q8_0); añadir ~641 MiB si se carga el proyector de visión F16.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB (GTX 1650, RTX 3050/4060, RTX 4090 para mayor throughput); Apple Silicon de 8-16 GB para Q8_0; A100/H100 solo si se busca máximo throughput en batch.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas de 4 GB o más con las cuantizaciones IQ4_XS y Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, PocketPal (móvil); el autor menciona compatibilidad con endpoints.
- Rendimiento declarado: 62-66 tok/s (sin especificar hardware exacto); la decodificación especulativa vía NextN MTP puede incrementar el throughput efectivo.
- El paquete tenet-lab (pip install -U tenet-lab) ofrece comandos `tenet fit`, `tenet inspect` y `tenet compact` para dimensionar VRAM y podar checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 | ~4,33 B | no disponible | Apache-2.0 | GGUF | Multimodal, decodificacion especulativa, calibracion Terse-Unslop |
| Qwen3.5-4B (base) | ~4,33 B | no disponible | Apache-2.0 | safetensors/GGUF | Modelo original de Alibaba; referencia de calidad |
| Gemma-4-E4B (Tenet) | no disponible | no disponible | Apache-2.0 | GGUF | Alternativa del mismo autor, 5,0 GiB, enfocada a edge |
| Qwen3.6-16B-A3B (Tenet Compact) | 16 B (A3B, MoE) | no disponible | no disponible | GGUF | Alternativa mayor del mismo autor, 9,7 GiB, para GPU de 4-16 GB |

La comparación con modelos de otros fabricantes del mismo tamaño (p. ej. Llama-3.2-3B, Phi-3.5-mini) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (GSM8K, HumanEval) están declarados por el autor y marcados como no verificados; deben tomarse con cautela hasta que existan evaluaciones independientes.
- El término "Unslop" y la calibración de falsos rechazos implican un ajuste deliberado del comportamiento de rechazo; en aplicaciones sensibles conviene validar que el modelo sigue rechazando contenido dañino.
- La longitud de contexto no se especifica en la información disponible; no asumir ventanas largas sin comprobarlo.
- El soporte multilingüe declarado se limita a en, zh y ru; el rendimiento en castellano no está documentado.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo deriva de Qwen3.5-4B y conviene revisar los términos del modelo base y de los datos de entrenamiento originales.
- El adaptador AppSec Pro v4 se distribuye aparte (paquete de pago de 49 USD según la model card); el GGUF por sí solo no incluye esas capacidades de parcheo.
- La cuantización IQ4_XS, pese a su menor huella, muestra en los datos del autor un GSM8K superior al de Q4_K_M (83,33 % frente a 76,67 %), lo que sugiere variabilidad en la medición; conviene replicar los benchmarks en el hardware objetivo.
- El ecosistema de herramientas (tenet-lab, comandos fit/inspect/compact) es propio del autor y añade dependencia de su cadena de software.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Modelo hermano Qwen4-16B-A3B Compact: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Qwen3.6-16B-A3B Compact: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-14B-A4B Compact: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
