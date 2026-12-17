# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-7B publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo no es un entrenamiento nuevo: es una conversion de los pesos originales a formatos de bloque flotante (block floating point) propietarios del ecosistema tt-metal/ttnn, con un formato de precision por carpeta.

La relevancia del proyecto radica en que permite ejecutar un transformer de 7.000 millones de parametros sobre aceleradores Tensix sin GPU, con dos variantes de precision: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16), que ocupa 6,269 GB empaquetados, y BFP8 (atencion y MLP en bfloat8_b, resto en bf16), de 9,121 GB. Segun la model card, la variante BFP4 alcanza una divergencia media de KL de 0,05152 frente a BF16, mientras que BFP8 baja a 0,00133, ambas medidas sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

El modelo esta pensado para desarrolladores que trabajan con el stack de Tenstorrent (tt-metal, ttNN, tt-forge) y necesitan un LLM de referencia para validar kernels, medir rendimiento energetico o desplegar inferencia en hardware no NVIDIA. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: bfloat4_b (MLP en BFP4), bfloat8_b (atencion en BFP4; atencion y MLP en BFP8), bf16 para el resto |
| Idiomas soportados | Ingles (segun la model card; el modelo base Qwen2.5 soporta mas idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); conversion a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B, un transformer decoder-only con atencion por grupos (GQA) y ventana de contexto extendida, aunque la model card no detalla estos hiperparametros. Xylolabs no ha entrenado el modelo desde cero: ha aplicado un proceso de cuantizacion post-entrenamiento basado en GPTQ adaptado a formatos de bloque flotante propios de Tensix, empaquetando los pesos en tiles que el hardware Tensix consume directamente.

El proceso de cuantizacion emplea precisiones distintas por componente: en la variante BFP4 las capas MLP usan bfloat4_b, la atencion usa bfloat8_b y el resto de pesos permanece en bf16; en BFP8 tanto atencion como MLP usan bfloat8_b. La validacion se realizo comparando la salida greedy-32 con la de transformers (coincidencia 32/32 y PCC por capa >= 0,999813), lo que indica que la cuantizacion no degrada la generacion determinista en ese regimen. La model card no describe el dataset de calibracion ni el numero de tokens empleados en el procedimiento GPTQ.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen2.5-7B.
- Razonamiento y matematicas basicas segun las capacidades del modelo base (no verificadas en la model card).
- Generacion de codigo y comprension de instrucciones conversacionales, propias de la familia Qwen2.5.
- Inferencia en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante el runtime `tensix-runner` y los kernels `tensix-kernels`.
- Soporte de decodificacion trazada (traced decode) en Blackhole; la model card indica que la decodificacion especulativa (MTP) esta desactivada en las mediciones.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Validacion de kernels en Tenstorrent: el modelo sirve como referencia para comprobar la correccion numerica de kernels ttNN o tt-metal, comparando la salida greedy-32 con la de transformers (coincidencia 32/32 documentada).
- Benchmarking energetico en Blackhole: con mediciones de 1,206 J/tok (BFP4) y 1,686 J/tok (BFP8) a 70-74 W, es adecuado para estudios de eficiencia energetica en inferencia de LLM sobre NPU.
- Despliegue en TT-QuietBox 2: la variante BFP4 ofrece 57,82 tok/s en decode tg128 con un solo chip, lo que permite servir un asistente de texto en entornos de laboratorio o prototipado sin GPU.
- Investigacion en cuantizacion de bloque flotante: las dos variantes con sus valores de KL (0,05152 y 0,00133) permiten estudiar el compromiso entre tamano (6,269 GB frente a 9,121 GB) y fidelidad numerica.
- Pruebas de prefill a gran lote: con 4.296,26 tok/s en pp512 (BFP4), el modelo es util para evaluar el rendimiento de prefill en cargas de procesamiento por lotes.
- Integracion en pipelines tt-forge: al estar empaquetado como tiles Tensix, se puede incorporar en flujos de compilacion de tt-forge para generar artefactos ejecutables en Wormhole o Blackhole.
- Prototipado de aplicaciones de generacion de texto en ingles: para tareas de continuacion de texto o generacion condicionada en entornos de desarrollo con hardware Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |

Fidelidad respecto a BF16 (media de KL sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | Media KL a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,05152 |
| `bfp8-packed/` | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (mediciones sobre Blackhole p300c, TT-QuietBox 2).
- VRAM: no aplica; el modelo se ejecuta en memoria del chip Tensix. El tamano empaquetado es de 6,269 GB (BFP4) y 9,121 GB (BFP8).
- GPU: no es el hardware objetivo; no hay datos de ejecucion en GPU en la informacion disponible.
- Cabe en consumer GPU: no disponible (el formato de pesos es especifico de Tensix y requiere desempaquetado previo a BF16).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversion a BF16 con `tensix-bfp-gptq`; descarga con `hf download`.
- Latencia y throughput: 57,82 tok/s (BFP4) y 43,33 tok/s (BFP8) en decode tg128; 4.296,26 y 3.811,71 tok/s en prefill pp512; 1,206 y 1,686 J/tok respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix | 7.000 M | no disponible | Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face (103 descargas) |
| Qwen/Qwen2.5-7B (base) | 7.000 M | 128.000 tokens (segun documentacion publica de Qwen2.5) | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ, AWQ, GGUF) | 7.000 M | igual al base | GPU/CPU, llama.cpp, vLLM | Apache 2.0 | Hugging Face |

La diferencia clave frente a las cuantizaciones convencionales (GPTQ, AWQ, GGUF) es el formato de destino: tiles Tensix con precision de bloque flotante y un runtime especifico, lo que limita su portabilidad fuera del ecosistema Tenstorrent. Frente al modelo base, las variantes BFP4 y BFP8 reducen el tamano de 15,2 GB (BF16) a 6,269 GB y 9,121 GB respectivamente, con la divergencia KL documentada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles en la model card, aunque el base Qwen2.5-7B es multilingue; el uso en otros idiomas no esta validado.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,05152 frente a BF16, notablemente superior a la de BFP8 (0,00133); para tareas sensibles a la precision conviene usar BFP8.
- El formato de pesos es especifico de Tenstorrent Tensix; no se puede cargar directamente en transformers, vLLM, llama.cpp ni Ollama sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- Requiere el stack tt-metal/ttNN 0.83.0 y los repositorios `tensix-runner` y `tensix-kernels` en versiones concretas (commits `ce67aea` y `02d7470`), lo que implica dependencia de versiones.
- Las mediciones de rendimiento se realizaron con batch 1 y decodificacion trazada sin MTP; el rendimiento con lotes mayores o decodificacion especulativa no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo ni alucinacion en la informacion disponible; son los heredados del modelo base Qwen2.5-7B.
- Proyecto comunitario independiente: la model card indica explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE, segun indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
