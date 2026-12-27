# xabarquti/Qwen2.5-1.5B-Instruct-zLLM

## Resumen

Qwen2.5-1.5B-Instruct-zLLM es un checkpoint cuantizado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario xabarquti, en el formato propietario `.zllm` v1 para el runtime standalone `zLLM` escrito en C y CUDA. El objetivo del release no es mejorar el modelo original, sino ofrecer una representacion extremadamente compacta (775,22 MiB frente a 1.065 MiB de `llama.cpp Q4_K_M`) mediante FFN en bit-plane de 3 planos (3,125 bits por peso) y atencion en INT4 simetrico agrupado de 32, con entrenamiento cuantizacion-consciente (QAT) de destilacion KL con profesor BF16 congelado durante 3.000 pasos y 12,29 millones de tokens de FineWeb-Edu.

El modelo conserva la arquitectura y las capacidades del Qwen2.5-1.5B-Instruct original (transformer denso BPE, instrucciones, tool calling basico), pero el ajuste QAT fue breve y solo para ingles, por lo que la calidad medida en WikiText-2 es notablemente inferior a FP16/BF16 (perplejidad 24,201 frente a 12,343 del profesor). Su interes ahora es tecnico: demuestra que un formato `.zllm` con `mmap` zero-copy y tokenizer BPE embebido puede inferir a 49,31 tok/s en CPU AVX2 y 151,06 tok/s en GPU consumer (RTX 4050) con tan solo 771 MiB de VRAM, sin SDK de CUDA.

Es relevante para desarrolladores interesados en LLMs locales con hardware muy limitado, en la investigacion de esquemas de cuantizacion agresiva (bit-plane de 3 planos, INT4 de atencion) y en runtimes minimalistas en C como alternativa a llama.cpp. Con 0 descargas y 0 likes desde su publicacion el 2026-12-27, hay que tratarlo como un experimento temprano en estado pre-release, no como sustituto listo para produccion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2.5-1.5B-Instruct, cuantizado a formato `.zllm` v1 con FFN bit-plane de 3 planos y atencion INT4) |
| Parametros totales | 1,5 mil millones (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens; el runtime documenta `--doc` con KV-page SSD) |
| Tipos de cuantizacion | Formato `.zllm` v1: FFN 3-plane dyadic bit-plane (3,125 bits/peso, tiles de 16 filas, group-128), atencion INT4 simetrico group-32, embeddings/`lm_head` INT8 atado con screening 1-bit Plane-0 en `lm_head` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zllm` v1 (alineado a 64 bytes, `mmap` zero-copy, tokenizer BPE embebido); tamano de fichero 775,22 MiB; repo 0,8 GB |

## Arquitectura y entrenamiento

El modelo parte del Qwen2.5-1.5B-Instruct, un transformer denso estilo decoder-only con RoPE y GQA que el autor reentrena bajo un esquema de cuantizacion-consciente (frozen-teacher BF16 KL-divergence QAT). El profesor es el modelo original en BF16 congelado; el estudiante trabaja con FFN en bit-plane de 3 planos (3,125 bits/peso, tiles de 16 filas y group-128) y atencion en INT4 simetrico con group-32. Los embeddings y el `lm_head` van atados y cuantizados en INT8 por fila, con un screening de 1 bit de Plane-0 sobre el `lm_head`.

El presupuesto de QAT fue de 3.000 pasos, equivalentes a 12,29 millones de tokens de FineWeb-Edu, en una sola A100-80GB durante 66,8 minutos. No se mencionan RLHF, DPO, SFT adicional ni receta de alineamiento posterior al QAT: el autor declara explicitamente que se trata de un lanzamiento temprano de QAT, y que las ejecuciones mas largas (50M-200M tokens) y modelos de 3B y 7B estan en curso. El checkpoint resultante se serializa en `.zllm` v1 (alineacion 64 bytes, `mmap` zero-copy y tokenizer BPE embebido) para ser consumido por el runtime `zLLM` v0.8.1, escrito en C y CUDA.

## Capacidades

- Generacion de texto en ingles coherente.
- Aritmetica sencilla (el autor cita el ejemplo "60 km/h * 2,5 h = 150 km").
- Extraccion de hechos en tareas de RAG: 66,7 % (2/3) de acierto en RAG QA y 50,0 % (1/2) en Math QA.
- Dialogo multiturno en modo `--chat` (interfaz interactiva con `--steps 64` y `-i` en CPU).
- Modo documento con memoria KV persistente en SSD mediante `--doc` y `--save-kv`/`--load-kv` (carga de 7,25 ms, 28x mas rapida que el prefill en frio).
- Soporte de inferencia nativa en GPU NVIDIA via CUDA sin necesidad de instalar el CUDA SDK (flags `--gpu`).
- Capacidades heredadas del modelo base que no han sido verificadas para este checkpoint: se desconoce si conservan tool calling, funcion calling o razonamiento multi-paso tras 12,29M tokens de QAT (no disponible).
- Capacidades multilingues: practicamente limitadas al ingles; el autor no reporta cobertura de otros idiomas.

## Casos de uso

- Inferencia local en portatiles sin GPU dedicada: el modelo se ejecuta con `zllm-run` a 49,31 tok/s en un Intel Core i5-13420H con AVX2 de 8 hilos y consume 775,2 MiB de RAM, lo que permite integrarlo en herramientas de escritorio y CLI sin recursos de servidor.
- Inferencia local en GPU consumer de gama media-baja: 151,06 tok/s y 771,1 MiB de VRAM en una RTX 4050 de 6 GB, adecuado para chats interactivos y prototipado rapido con hardware modesto.
- Busqueda factual sobre documentos largos: el flujo `--doc dossier.txt --save-kv dossier.kvr2` permite preprocesar un documento una sola vez y reutilizar el estado KV (7,25 ms de carga, 28x mas rapido que el prefill en frio) para consultas RAG sucesivas.
- Prototipado y validacion de runtimes C: el repo `zLLM` y el `.zllm` v1 sirven como banco de pruebas para evaluar `mmap` zero-copy, tokenizer embebido y kernels CUDA en C sin dependencias de PyTorch.
- Investigacion en cuantizacion agresiva: comparar bit-plane de 3 planos + atencion INT4 frente a Q4_K_M de llama.cpp en calidad (PPL 24,201 frente a 12,343 BF16) y en tamano (775,22 MiB frente a 1.065 MiB).
- Asistentes ligeros integrados en CI o herramientas internas donde no se requiere razonamiento complejo pero si respuesta rapida en ingles y baja huella de memoria.
- Educacion y demostraciones de tecnicas QAT con profesor congelado: el presupuesto de 3.000 pasos y 12,29M tokens en 66,8 minutos permite reproducir el pipeline completo en una sola A100.

## Benchmarks y rendimiento

| Metrica | Modelo | Base (BF16) | Otro | Notas |
|---|---:|---:|---:|---|
| WikiText-2 PPL (test) | 24,201 | 12,343 | 1.550,14 (PTQ 0 pasos) | Reduccion de 64,1x frente a PTQ |
| RAG QA | 66,7 % (2/3) | no disponible | no disponible | Muy pocas muestras |
| Math QA | 50,0 % (1/2) | no disponible | no disponible | Muy pocas muestras |
| Velocidad CPU (i5-13420H, AVX2, 8 hilos) | 49,31 tok/s | no disponible | 39,49 tok/s (`llama.cpp b13717 Q4_K_M`, 1.065 MiB) | `zllm-run` |
| Velocidad GPU (RTX 4050 6 GB) | 151,06 tok/s | no disponible | 144,56 tok/s (`llama.cpp b13717 Q4_K_M`, 1.065 MiB) | Modo `--gpu` |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 771,1 MiB en GPU (medido en RTX 4050 6 GB, modo `--gpu`); 775,2 MiB de RAM en CPU (medido con `zllm-run`, AVX2 de 8 hilos).
- GPU recomendadas: RTX 4050 6 GB es la unica medida; no se han reportado pruebas en A100, H100 u otras tarjetas.
- Cabe en GPU consumer: si, con solo 771,1 MiB de VRAM es compatible con cualquier GPU NVIDIA moderna.
- Opciones de despliegue: exclusivamente el runtime `zLLM` v0.8.1 (`zllm-run`, compilacion `make build` en el repo `github.com/MuhammadSadiyev/zllm`); no hay soporte de vLLM, llama.cpp, Ollama, TGI ni transformers para este formato.
- Latencia y throughput: 49,31 tok/s en CPU (i5-13420H, 8 hilos AVX2) y 151,06 tok/s en GPU (RTX 4050 6 GB); carga de memoria KV desde SSD en 7,25 ms (28x mas rapida que prefill en frio).
- Extra: soporte de documento largo mediante `--doc` y ficheros KV `--save-kv`/`--load-kv`, sin GPU dedicada obligatoria.

## Comparativa con modelos similares

| Criterio | Qwen2.5-1.5B-Instruct-zLLM | Qwen2.5-1.5B-Instruct (BF16) | Qwen2.5-1.5B-Instruct Q4_K_M (llama.cpp) |
|---|---|---|---|
| Parametros | 1,5B | 1,5B | 1,5B |
| Contexto | no disponible (base: 32.768 tokens) | 32.768 tokens | 32.768 tokens |
| Formato | `.zllm` v1 | safetensors BF16 | GGUF Q4_K_M |
| Tamano | 775,22 MiB | no disponible (aprox. 3 GB) | 1.065 MiB |
| PPL WikiText-2 | 24,201 | 12,343 (profesor) | no disponible |
| Velocidad CPU | 49,31 tok/s | no disponible | 39,49 tok/s |
| Velocidad GPU | 151,06 tok/s | no disponible | 144,56 tok/s |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Ecosistema | solo `zLLM` (C/CUDA) | transformers/vLLM | llama.cpp/Ollama/vLLM |

No se dispone de comparaciones frente a otros modelos de 1,5B (Qwen2.5-1.5B-Instruct en GGUF, Llama-3.2-1B-Instruct, SmolLM2-1.7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad reducida: la PPL en WikiText-2 es 24,201 frente a 12,343 del profesor BF16, y el autor reconoce que el razonamiento multi-paso y el conocimiento del mundo quedan por debajo de FP16/Q4_K_M.
- Evaluacion minima: solo tres ejemplos de RAG QA y dos de Math QA; las cifras de 66,7 % y 50,0 % no son estadisticamente significativas.
- Un solo idioma: el modelo solo esta entrenado y etiquetado para ingles; el uso en castellano no esta verificado y previsiblemente degradara la calidad.
- Sesgos y alucinaciones: no se han publicado analisis de sesgo ni de tasa de alucinacion; con un QAT de solo 12,29M tokens la perdida de fidelidad es mayor que en FP16.
- Ecosistema muy restringido: requiere compilar y usar `zLLM` (C/CUDA); no hay compatibilidad con transformers, vLLM, llama.cpp, Ollama o TGI, ni con safetensors/GGUF.
- Repositorio sin traccion: 0 descargas y 0 likes; es un experimento temprano del autor, sin garantias de mantenimiento ni actualizaciones.
- Licencia Apache-2.0: permite uso comercial, pero conviene auditar el modelo base y cualquier artefacto asociado antes de ponerlo en produccion.
- Runtime experimental: el propio autor indica que las ejecuciones largas de QAT y los modelos 3B/7B estan en progreso, por lo que caben cambios de formato `.zllm` sin garantias de retrocompatibilidad.
- Tool calling y function calling no han sido verificados para este checkpoint cuantizado; no deben asumirse en diseños de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/xabarquti/Qwen2.5-1.5B-Instruct-zLLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Runtime zLLM (GitHub): https://github.com/MuhammadSadiyev/zllm
- Dataset de QAT: FineWeb-Edu (referenciado en la model card, sin enlace directo disponible)
- Paper: no disponible
- Blog o demo: no disponible
