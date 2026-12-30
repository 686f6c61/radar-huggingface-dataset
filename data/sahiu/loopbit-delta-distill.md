# Sahiu/LoopBit-Delta-Distill

## Resumen

LoopBit-Delta-Distill es un modelo de generacion de texto de investigacion desarrollado por el usuario Sahiu, que escala su arquitectura personalizada LoopBit-Delta hasta 99,3M de parametros unicos. Combina pesos ternarios nativos de 1,58 bits (82,8% de los parametros), atencion lineal recurrente con memoria de estado constante O(1) sin cache KV, y una arquitectura de transformer con profundidad en bucle (6 bloques unicos repetidos hasta R=3 veces, equivalentes a 18 capas). Se ha destilado a partir de 497 trazas reales (formato think + respuesta) generadas por el modelo profesor zai-org/GLM-4.7-Flash en BF16.

El problema que aborda es el despliegue de modelos de lenguaje en entornos extremadamente restringidos: el peso empaquetado ocupa 33,01 MiB y el proceso C++ puro en CPU alcanza un pico de 42,5 MiB de RAM con memoria de estado constante independiente de la longitud de secuencia. La relevancia actual reside en su propuesta de arquitectura alternativa (ternaria + recurrente + loops) para inferencia en CPU con presupuesto de memoria minimo.

No obstante, los resultados son honestos y limitados: en la suite de evaluacion de 16 tareas dificiles en zero-shot obtiene 0/16, y el propio autor recomienda usar otro modelo (Sahiu/GLM-4.7-Flash-CPU-GGUF) para calidad de asistente en produccion. Se trata de un artefacto de investigacion, no de un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con pesos ternarios 1,58-bit, atencion lineal recurrente y memoria de estado constante O(1) sin cache KV |
| Parametros totales | 99,3M unicos (82,8% ternarios nativos; 82.182.144 pesos ternarios empaquetados a 5 trits/byte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria de estado constante a 128 o 1.000.000 de tokens, sin limite especificado) |
| Tipos de cuantizacion | Ternario nativo 1,58-bit empaquetado a 1,600 bits/peso; embeddings int8 con pesos atados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | .lbit (binario empaquetado, 33,01 MiB) y .pt (checkpoint PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una variante no convencional: 6 bloques unicos que se ejecutan hasta 3 veces en bucle (R=3), dando 18 capas efectivas con los mismos pesos. Los pesos son ternarios nativos de 1,58 bits con distribucion balanceada (-1: 34,1%, 0: 31,9%, +1: 34,0%), empaquetados a 5 trits por byte. La atencion es lineal recurrente con memoria de estado constante, lo que elimina la cache KV y mantiene un uso de memoria independiente de la longitud de secuencia (5,13 MiB con R=3; 1,71 MiB con R=1). Los embeddings int8 estan atados con un error L2 relativo del 0,79%.

El entrenamiento consta de dos fases. La fase 1 (pretrain, model_s1.pt) ejecuta 1.500 pasos sobre 49,2M de tokens (seq_len=512) con supervision profunda 0,15/0,25/0,60 en los bucles R=1,2,3, usando FineWeb-Edu, codigo Python, matematicas GSM8K, tool calling Hermes/JSON y Alpaca. La fase 2 es destilacion con mezcla de replay: se generaron 497 trazas reales (think + respuesta) de GLM-4.7-Flash BF16 (886.398 caracteres: 135 matematicas, 133 instrucciones, 121 codigo Python, 108 tool calling JSON) mediante llama-server. El SFT puro con 6 epocas sobreajustaba (PPL total 13,56 a 27,75); la mezcla de replay (55% trazas del profesor enmascaradas por respuesta + 45% replay del pretrain, lr=8e-5, 3 epocas, mejor checkpoint en epoca 2) elimino el olvido catastrofico y mejoro la PPL en todos los dominios.

## Capacidades

- Generacion de texto autoregresiva en modo base (no es un asistente afinado al estilo chat convencional).
- Razonamiento estructurado: adopto el formato de razonamiento del profesor GLM-4.7-Flash con etiquetas think y respuesta estructurada (pasos "Analyze the Request", identificacion de herramienta, etc.).
- Generacion de codigo Python y matematicas a nivel basico (dominios presentes en el pretrain: codigo Python, GSM8K).
- Tool calling en formato JSON (dominio presente en los datos de entrenamiento, aunque con calidad muy limitada; ver benchmarks).
- Instrucciones restringidas y formateo de salida (presente en datos de entrenamiento).
- Profundidad de computo ajustable en inferencia (R=1,2,3,4) sin cambiar pesos ni memoria, permitiendo intercambiar velocidad por capacidad.
- No se documentan capacidades de vision, audio, agentes multi-paso ni multilingue. No hay evidencia de tool calling funcional en evaluacion zero-shot (0/16).

## Casos de uso

- Experimentacion en arquitecturas ternarias y recurrentes: el modelo sirve como bancodepruebas para investigar como se comportan pesos 1,58-bit, atencion lineal y transformers en bucle, dado que incluye todo el codigo de entrenamiento, exportacion y evaluacion.
- Inferencia en dispositivos con presupuesto de memoria extremo: el proceso C++ puro usa 42,5 MiB de RAM con R=3 y 39,0 MiB con R=1, lo que permite ejecutarlo en microcontroladores o sistemas embebidos con CPU generica sin GPU.
- Estudio de la relacion profundidad en bucle vs calidad: con los mismos pesos, el modelo permite medir el efecto de R=1 a R=4 (por ejemplo, PPL total de 16,61 en R=1 a 12,77 en R=4 extrapolado), util para investigar eficiencia computacional.
- Destilacion desde profesores grandes: el conjunto de 497 trazas de GLM-4.7-Flash incluido (glm47_teacher_traces.jsonl) puede reutilizarse para destilar otros modelos pequenos o estudiar tecnicas de replay-mixed distillation.
- Demos educativas de compresion de modelos: muestra de forma tangible como un modelo de 99M de parametros cabe en 33 MiB con cuantizacion ternaria y un embedding int8 atado.
- Evaluacion de tecnicas de formacion (deep supervision en bucles, response-masked SFT frente a replay-mixed distillation): los scripts y resultados comparativos incluidos sirven para reproducir y extender dichos metodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K. El autor si publica una evaluacion propia de perplejidad y una suite de 16 tareas:

| Checkpoint | all PPL | text PPL | code PPL | math PPL | tool PPL |
|---|---:|---:|---:|---:|---:|
| Stage 1 Base (model_s1.pt) | 15,40 | 64,09 | 9,93 | 9,40 | 4,50 |
| Naive Stage 2 (sin replay, 6 ep) | 27,75 | 146,12 | 19,97 | 23,05 | 9,37 |
| Replay-Mixed Distill (ep 2, publicado) | 13,85 | 62,81 | 8,61 | 9,92 | 4,64 |

Ablacion de profundidad en bucle (mismos pesos, cero RAM extra):

| Bucles R | Prof. efectiva | all PPL | code PPL | math PPL | tool PPL |
|---|---:|---:|---:|---:|---:|
| R = 1 | 6 capas | 16,61 | 9,97 | 10,62 | 4,94 |
| R = 2 | 12 capas | 16,09 | 9,69 | 10,29 | 4,81 |
| R = 3 (entrenado) | 18 capas | 17,19 | 8,00 | 10,10 | 4,84 |
| R = 4 (extrapolado) | 24 capas | 12,77 | 8,69 | 10,56 | 4,88 |

Suite de 16 tareas dificiles zero-shot (4 matematicas multi-paso, 4 algoritmos Python con tests unitarios, 4 tool calls JSON estrictos, 4 instrucciones restringidas):

| Modelo | Aciertos |
|---|---:|
| LoopBit_43M | 0/16 |
| LoopBit_100M_S1 (antes de destilar) | 0/16 |
| LoopBit_100M_Distill (tras destilar) | 0/16 |

La destilacion mejoro cualitativamente el formato (adopto el esquema de razonamiento del profesor y redujo la PPL total en -1,55 y la de codigo en -1,32), pero no logra resolver ninguna de las 16 tareas.

## Requisitos de hardware

- VRAM para inferencia: no aplica en inferencia CPU (el modelo corre sin GPU). El peso empaquetado son 33,01 MiB; si se cargara en GPU, cabria en cualquier GPU con mas de 50 MiB.
- Memoria de estado: constante O(1), 5,13 MiB con R=3 y 1,71 MiB con R=1, independiente de la longitud (128 o 1.000.000 de tokens).
- RAM total del proceso C++ (infer_cpu.cpp): 42,5 MiB con R=3 y 39,0 MiB con R=1.
- GPU recomendadas: ninguna (el modelo esta disenado para CPU pura). No hay datos de despliegue en GPU.
- Cabe en cualquier CPU consumer; no requiere GPU.
- Opciones de despliegue: runner C++ propio (infer_cpu.cpp, compilado con `g++ -O3 -march=native -fopenmp -std=c++17`) y checkpoint PyTorch (.pt). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento puro en CPU (C++ escalar portable, sin SIMD):
  - 4 nucleos: 2,54 t/s (R=3) / 7,62 t/s (R=1).
  - 20 nucleos: 10,92 t/s (R=3) / 35,28 t/s (R=1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopBit-Delta-Distill (este) | 99,3M unicos, 1,58-bit ternario, 6 bloques x 3 loops | Memoria constante O(1), sin limite documentado | 0/16 en suite propia; PPL total 13,85 | MIT | Hugging Face |
| Sahiu/LoopBit-Delta | 43,4M | Memoria constante O(1) | 0/16 en la misma suite | No disponible | Hugging Face |
| zai-org/GLM-4.7-Flash | 30B MoE | No disponible | Profesor de referencia, calidad asistente real | No disponible | Hugging Face |
| Sahiu/GLM-4.7-Flash-CPU-GGUF | No disponible (derivado de GLM-4.7-Flash) | No disponible | Recomendado por el autor para asistente real (16/16 o 13/16) | No disponible | Hugging Face |

No hay datos de comparacion con otros modelos ternarios o de arquitectura recurrente de la misma escala en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo no se ha evaluado en tareas de sesgo o seguridad.
- Riesgo de alucinacion muy alto: con 99,3M de parametros y 49,2M tokens de pretrain, la calidad generativa es de nivel de juguete; antes de destilar, los prompts de matematicas entraban en bucle y los de tool calling producian codigo Python en bruto.
- Limitacion de contexto y calidad: 0/16 en la suite zero-shot del autor; el propio autor indica que para uso real como asistente de calidad (16/16 o 13/16) se use otro modelo (Sahiu/GLM-4.7-Flash-CPU-GGUF) porque LoopBit-Delta-Distill esta ordenes de magnitud por debajo de GLM-4.7-Flash (30B MoE, billones de tokens).
- Idiomas y datos: no hay documentacion sobre los idiomas ni la cobertura; los datos de entrenamiento se limitan a FineWeb-Edu, codigo Python, GSM8K, Hermes/JSON y Alpaca.
- Licencia MIT: permite uso comercial, pero el estado real del modelo (0/16 en tareas dificiles) lo hace inadecuado para produccion.
- Caveats de produccion: depende de un runner C++ propio y del formato .lbit, sin integraciones estandar (no vLLM/llama.cpp/Ollama/TGI). El comportamiento bajo prompts largos no esta medido mas alla de la afirmacion de memoria constante.
- Riesgo de sobreajuste documentado: el SFT puro degradaba el modelo; debe mantenerse la mezcla de replay si se continua entrenando.
- Los resultados de R=4 son extrapolados (no entrenados) y no deben tomarse como rendimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sahiu/LoopBit-Delta-Distill
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Precursor (LoopBit-Delta 43,4M): https://huggingface.co/Sahiu/LoopBit-Delta
- Alternativa recomendada para asistente real en CPU: https://huggingface.co/Sahiu/GLM-4.7-Flash-CPU-GGUF
- No se encontraron otros enlaces (paper, blog, demo) en la informacion disponible.
