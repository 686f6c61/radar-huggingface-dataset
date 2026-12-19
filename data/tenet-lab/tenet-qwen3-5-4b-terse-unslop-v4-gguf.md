# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF publicada por tenet-lab sobre el modelo base Qwen/Qwen3.5-4B (licencia Apache-2.0), con 4.326.350.848 parametros. El autor aplica una tecnica propia denominada "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery" (referencia H23, anchor_kl = 0.01525, con una reduccion declarada del 13,2 % de deriva KL frente a un control uniforme) y genera los pesos con una importance matrix de 10 fragmentos que cubre prosa, matematicas, AST de Python y unified diffs. El resultado es un paquete orientado a inferencia local en llama.cpp, Ollama, LM Studio, Jan y PocketPal.

El modelo conserva el torre de vision multimodal del base mediante el proyector `mmproj-model-f16.gguf` (641,3 MiB) y el drafter NextN MTP para decodificacion especulativa. Se distribuye en tres cuantizaciones principales (CKA-Q4_K_M, CKA-Q8_0 y CKA-IQ4_XS) con huellas de 2,44 a 4,29 GiB, lo que permite ejecutarlo en equipos de 4 a 16 GB de VRAM o en movil. El autor declara entre 62 y 66 tok/s y lo presenta como base para un adaptador SwiGLU de parcheo de seguridad (Tenet Edge-4B AppSec Pro v4).

Su relevancia actual radica en el enfoque de "unslop" y calibracion de falsos rechazos: busca reducir la verbosidad y las negativas innecesarias en un modelo de 4B con vision, manteniendo un perfil de codigo competitivo (90 % pass@1 en HumanEval con la cuantizacion Q4_K_M, segun el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B, con drafter NextN MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (2,62 GiB), CKA-Q8_0 (4,29 GiB), CKA-IQ4_XS (2,44 GiB); proyector de vision en F16 (641,3 MiB); imatrix.dat (6,26 MB) |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo es un finetune/cuantizacion del Qwen3.5-4B de Qwen, por lo que hereda su arquitectura transformer multimodal con torre de vision y capacidad de procesamiento image-text-to-text. Sobre esa base, tenet-lab aplica una intervencion de subespacio ("Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery", etiqueta H23) orientada a compactar el comportamiento verboso y a calibrar los rechazos falsos, con un valor declarado de anchor_kl = 0.01525 y una reduccion del 13,2 % de deriva KL respecto al control uniforme.

La cuantizacion se realiza con una importance matrix de 10 fragmentos que combina prosa, matematicas, AST de Python y unified diffs, protegiendo la cabeza de salida (`output.weight`) y los embeddings (`token_embd.weight`) en Q6_K/Q8_0. Se preserva el drafter NextN MTP del base para decodificacion especulativa y se mantiene intacta la torre de vision, servida como `mmproj-model-f16.gguf`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en un modelo compacto de 4B.
- Generacion de codigo: el autor reporta 90,00 % pass@1 en HumanEval con la cuantizacion Q4_K_M y 93,33 % con Q8_0.
- Razonamiento matematico: 76,67 % de accuracy 0-shot en GSM8K con Q4_K_M y 83,33 % con Q8_0 e IQ4_XS.
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-model-f16.gguf`.
- Decodificacion especulativa con el drafter NextN MTP preservado del modelo base.
- Perfil "terse" y "unslop": respuestas mas concisas y menor tasa de rechazos innecesarios (calibracion de falsos rechazos).
- Soporte multilingue declarado en ingles, chino y ruso.
- Uso como base para el adaptador de seguridad Tenet Edge-4B AppSec Pro v4 (83,3 % vuln_pass@4 y 100,0 % Paired-SAFE en SecGym v0.3, segun el autor).
- Compatibilidad con tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatil: con la cuantizacion Q4_K_M (2,62 GiB) el modelo cabe en GPUs de 4-8 GB y ofrece 90 % pass@1 en HumanEval, adecuado para autocompletado, generacion de funciones y revision de parches en un equipo de desarrollo personal.
- Analisis de imagenes en local: el proyector `mmproj-model-f16.gguf` habilita tareas image-text-to-text (descripcion de capturas, extraccion de texto de imagenes) sin salir del equipo, util en entornos con requisitos de privacidad.
- Revisión de seguridad de codigo (AppSec): el autor lo presenta como base del adaptador Tenet Edge-4B AppSec Pro v4, orientado a detectar y parchear vulnerabilidades en pipelines DevSecOps; el modelo base sirve para triaje inicial de hallazgos.
- Despliegue en movil: la variante IQ4_XS (2,44 GiB) esta pensada para PocketPal en iOS y Android, permitiendo asistentes conversacionales offline en dispositivos de 4 GB.
- Atencion al cliente con respuestas concisas: el ajuste "terse" reduce la verbosidad, lo que encaja en chats de soporte donde se busca respuesta directa y bajo coste por token.
- Generacion de codigo en pipelines CI/CD: la combinacion de pass@1 alto en HumanEval y el formato GGUF permite integrarlo en llama.cpp dentro de runners con GPU modesta para generar tests o parches automaticos.
- Procesamiento multilingue en ingles, chino y ruso: util para equipos que necesitan un unico modelo local cubriendo esos tres idiomas sin depender de APIs externas.
- Prototipado de agentes con decodificacion especulativa: el drafter NextN MTP preservado acelera la generacion en llama.cpp, adecuado para iteraciones rapidas en desarrollo.

## Benchmarks y rendimiento

Datos declarados por el autor (llama.cpp CUDA, temp=0, modo non-thinking, no verificados):

| Cuantizacion | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro |
|---|---|---|---|---|
| CKA-Q4_K_M | 2,62 GiB | 76,67 % | 90,00 % | 83,33 % |
| CKA-Q8_0 | 4,29 GiB | 83,33 % | 93,33 % | 88,33 % |
| CKA-IQ4_XS | 2,44 GiB | 83,33 % | 88,33 % | 85,83 % |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, GPQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,44 GiB (IQ4_XS), 2,62 GiB (Q4_K_M) y 4,29 GiB (Q8_0) para los pesos; sumar el proyector de vision (641,3 MiB) si se usa multimodalidad y el overhead de contexto KV cache.
- GPU recomendadas: el autor indica 4-8 GB para Q4_K_M (portatil, Mac, uso diario), 8-16 GB para Q8_0 (Mac o workstation) y 4 GB para IQ4_XS en movil.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB en adelante (por ejemplo, RTX 3050/4060, Apple Silicon con 8 GB unificados).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, PocketPal (iOS/Android) y el CLI `tenet-lab` (v0.3.16+).
- Latencia y throughput: el autor declara aproximadamente 62-66 tok/s en el rango de cuantizaciones indicado; no se especifica la GPU empleada en esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 (Q4_K_M) | 4,33 B | No disponible | 76,67 % | 90,00 % | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible | No disponible | No disponible | Apache-2.0 | Safetensors |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | No disponible | No disponible | No disponible | No disponible | Apache-2.0 | GGUF |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 | No disponible | No disponible | No disponible | No disponible | No disponible | GGUF |

La comparativa se limita a los modelos de la misma familia publicados por tenet-lab y al base Qwen3.5-4B; no se han encontrado en la informacion disponible datos de benchmarks de los modelos alternativos para contrastar de forma cuantitativa.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K, HumanEval) no estan verificados y proceden del propio autor; deben tomarse como indicativos.
- El ajuste "unslop" y la calibracion de rechazos falsos pueden aumentar la probabilidad de respuestas a peticiones sensibles que otros modelos rechazarian; conviene evaluar el comportamiento en el caso de uso concreto.
- El modelo esta disenado y evaluado principalmente en ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no se puede garantizar el comportamiento en ventanas largas.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; el autor reporta caidas de 6,66 puntos en GSM8K y 3,33 puntos en HumanEval respecto a Q8_0.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el proyector de vision deben cumplir sus propias condiciones; conviene revisar la model card del base.
- El modelo se distribuye solo en GGUF; para fine-tuning o despliegue con vLLM/TGI seria necesario convertir o partir del base en safetensors.
- Riesgo de alucinacion propio de un modelo de 4B: no se han publicado evaluaciones de factualidad ni de calibracion de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Modelo hermano Qwen4-16B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Qwen4-12B: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo hermano Qwen3.6-16B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-14B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
