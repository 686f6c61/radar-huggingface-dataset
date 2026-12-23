# oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL

## Resumen

SenseNova-Loop-9B-DFlash2-DREAL es un modelo borrador (*drafter*) para decodificacion especulativa disenado especificamente para el modelo objetivo SenseNova Loop 9B (version `ca05fa026b14`), publicado por el usuario oneiron-dev. Se distribuye junto a un runtime en Python con kernels Triton y soporte de CUDA Graphs, orientado a acelerar la generacion del modelo objetivo en una unica RTX 4090.

El modelo no es un LLM autonomo: es un componente auxiliar que predice los siguientes tokens del modelo objetivo, los cuales se verifican en un solo paso. Segun las mediciones del autor, en BF16 sobre una RTX 4090 el drafter eleva el rendimiento de 32,99 tok/s (modelo nativo) a 117,96 tok/s, mas de tres veces mas rapido, con un pico de VRAM de 19,22 GiB. Con pesos cuantizados en modo Hybrid W4A16 All-Head el pico baja a 8,08 GiB y se alcanzan 318,32 tok/s.

Su relevancia radica en que demuestra una aceleracion sustancial de la inferencia en hardware de consumo (una sola GPU de gama alta para consumidores) mediante decodificacion especulativa entrenada a partir del drafter oficial DFlash2 de SenseNova, con licencia Apache 2.0 y runtime propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (*drafter*) para decodificacion especulativa, basado en DFlash2; el modelo objetivo emplea *looped transformers* (Qwen3) |
| Parametros totales | 967.264.768 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16; Hybrid W4A16 All-Head (w4a16); FP8 (etiqueta del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa entrenado a partir del DFlash2 oficial de SenseNova Loop 9B. Opera junto al modelo objetivo: propone K tokens candidatos (K=7, 11 o 15 en las configuraciones medidas) y el modelo objetivo los verifica en un unico paso, aceptando los que coinciden. El runtime asociado integra kernels Triton, soporte de CUDA Graphs y comparte el grafo CUDA entre el drafter y el modelo objetivo, lo que reduce la sobrecarga de lanzamiento de kernels.

El modelo objetivo SenseNova Loop 9B pertenece a la familia Qwen3 y utiliza arquitectura de *looped transformers*, con pesos disponibles en BF16 y en modos cuantizados (Hybrid W4A16 All-Head, FP8). El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal es la integracion de un drafter afinado con un runtime optimizado para una unica RTX 4090, con modos de cuantizacion que reducen el pico de VRAM de 19,22 GiB a 8,08 GiB.

## Capacidades

- Generacion de texto acelerada mediante decodificacion especulativa sobre SenseNova Loop 9B.
- Razonamiento y matematicas: evaluado en GSM8K y ARC-Challenge.
- Verificacion de multiples tokens candidatos en un solo paso del modelo objetivo.
- Integracion con CUDA Graphs y kernels Triton para reducir latencia de decodificacion.
- Carga de pesos del modelo objetivo en BF16, FP8 o Hybrid W4A16 All-Head.
- No es un modelo autonomo: no funciona con modelos distintos de SenseNova Loop 9B.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Aceleracion de inferencia en una RTX 4090: desplegar SenseNova Loop 9B con el drafter D-REAL para multiplicar por mas de tres la velocidad de decodificacion en BF16 (117,96 tok/s frente a 32,99 tok/s), manteniendo un pico de VRAM de 19,22 GiB.
- Servicio de generacion con restricciones de memoria: usar el modo Hybrid W4A16 All-Head (8,08 GiB de pico) para ejecutar el modelo en GPUs con menos VRAM, obteniendo 318,32 tok/s en las mediciones del autor.
- Evaluacion de razonamiento matematico: ejecutar preguntas de GSM8K con decodificacion greedy y comparar la precision del modelo nativo (0,8750 en GSM8K) frente a la version con drafter (0,8750 en GSM8K, 0,7292 global).
- Investigacion sobre decodificacion especulativa: emplear el drafter y su runtime como banco de pruebas para estudiar el compromiso entre velocidad, tasa de aceptacion (mean tau de 4,2444 con K=11) y fidelidad de la salida.
- Prototipado de pipelines de generacion en un unico nodo: integrar el runtime en Python en flujos de generacion de texto con batch size 1 y decodificacion greedy, escenario en el que se realizaron las mediciones.
- Comparacion de drafters: contrastar D-REAL (117,70 tok/s con K=11) frente al DFlash2 oficial (110,46 tok/s con K=7) en el mismo runtime para seleccionar la configuracion mas adecuada.

## Benchmarks y rendimiento

Mediciones del autor en una unica RTX 4090, 48 prompts retenidos (32 de GSM8K y 16 de ARC-Challenge), hasta 256 tokens generados por prompt, batch size 1, decodificacion greedy, incluyendo prefill (run `LP-085-sensenova-dflash2-v3-turbo-release`):

| Motor | Variante | Decode tok/s | Mean tau | Precision global | GSM8K | ARC | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|
| BF16 Turbo | Nativo | 32,99 | - | 0,7500 | 0,8750 | 0,5000 | 19,22 GiB |
| BF16 Turbo | DFlash2 oficial K=7 | 110,46 | 3,8561 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| BF16 Turbo | D-REAL K=11 | 117,70 | 4,2444 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| BF16 Turbo | D-REAL K=15 | 11... (dato truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Hybrid W4A16 All-Head | Nativo | 96,24 | no disponible | 0,8125 | no disponible | no disponible | 8,08 GiB |
| Hybrid W4A16 All-Head | D-REAL | 318,32 | no disponible | 0,8125 | no disponible | no disponible | 8,08 GiB |

El autor indica que no publica ratios de velocidad porque no son coherentes con las tasas medidas.

## Requisitos de hardware

- VRAM en BF16: 19,22 GiB de pico medidos (modelo objetivo mas drafter).
- VRAM en Hybrid W4A16 All-Head: 8,08 GiB de pico medidos, el modo mas rapido y con menor huella.
- GPU recomendada: RTX 4090, unica tarjeta medida y para la que esta ajustado el runtime.
- Otras GPUs pueden ejecutarlo, pero el ajuste de velocidad solo se realizo en RTX 4090.
- No cabe en GPUs de consumo con menos de 8 GiB en el modo cuantizado; en BF16 requiere mas de 19 GiB.
- Despliegue: runtime Python propio (`fast_serve_sensenova.py`) con PyTorch y Triton; no es un archivo compatible con llama.cpp.
- Throughput medido: 32,99 tok/s nativo en BF16; 117,96 tok/s con drafter en BF16; 96,24 tok/s nativo y 318,32 tok/s con drafter en Hybrid W4A16 All-Head.
- Latencia: no disponible (las cifras incluyen prefill y generacion de hasta 256 tokens).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SenseNova-Loop-9B-DFlash2-DREAL | Drafter especulativo | 967.264.768 | no disponible | 117,70 tok/s (K=11, BF16, RTX 4090) | Apache 2.0 | Hugging Face |
| SenseNova DFlash2 (oficial) | Drafter especulativo | no disponible | no disponible | 110,46 tok/s (K=7, BF16, RTX 4090) | no disponible | Hugging Face (sensenova/SenseNova-Loop-9B-DFlash2) |
| SenseNova Loop 9B (nativo) | LLM objetivo | no disponible | no disponible | 32,99 tok/s (BF16, RTX 4090) | no disponible | Hugging Face (sensenova/SenseNova-Loop-9B) |

## Limitaciones y advertencias

- Solo funciona con SenseNova Loop 9B en la revision concreta `ca05fa026b14`; no es compatible con otros modelos.
- Las mediciones se limitaron a una RTX 4090, batch size 1 y decodificacion greedy; no se midieron sampling, chat multi-turno ni batches.
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre tokens: en BF16 la salida coincidio exactamente con la del modelo nativo en aproximadamente dos tercios de los 48 prompts de prueba.
- Si se requiere exactamente el texto que produce SenseNova Loop 9B de forma nativa, debe omitirse el drafting.
- El modo Hybrid W4A16 All-Head modifica los pesos del modelo objetivo; el autor recomienda revisar las cifras de precision antes de confiar en el.
- El runtime esta ligado a una revision especifica del modelo objetivo y requiere PyTorch y Triton.
- No es un archivo GGUF ni compatible con llama.cpp.
- Sesgos conocidos, idiomas soportados y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo y el runtime tienen sus propias condiciones que deben verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-DFlash2
- Modelo objetivo: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL/resolve/main/oneiron-release.json
