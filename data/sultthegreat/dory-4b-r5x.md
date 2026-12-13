# sultthegreat/dory-4b-r5x

## Resumen

Dory-4B R5X es una cuantización experimental del modelo nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicada por el usuario sultthegreat. Se trata de un pack de pesos en formato propietario R5X (cuantización basada en retícula diádica, "dyadic-lattice") que reduce los pesos del modelo original de 6940 MiB en BF16 a 2403 MiB, manteniendo la arquitectura recurrente del modelo base de 72 capas con `n_loops=2` por defecto.

El modelo base es un transformer recurrente de 4B parámetros desarrollado por NVIDIA Nemotron Labs, orientado a razonamiento y generación de texto en inglés. La contribución de este pack no es un nuevo modelo, sino una compresión agresiva con corrección en un "float-enclave" calibrado contra el profesor BF16 sobre 128 secuencias de calibración disjuntas, con sideband Pareto completo para correcciones.

Es relevante porque demuestra una ruta de cuantización extrema (casi cero multiplicaciones de coma flotante en el núcleo, con 1.38e11 FMULs confinados a correcciones) que mantiene la perplejidad por debajo del profesor BF16 en la evaluación medida (14.61 frente a 15.16), aunque con un KL de 0.236 respecto al profesor. No es un checkpoint estándar GGUF/safetensors: requiere un motor candle personalizado incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (72 capas recurrentes, `n_loops` configurable) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | R5X (retícula diádica, 0-FMUL core con float-enclave calibrado) |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (motor y docs MIT) |
| Formato de pesos | R5X propietario (single-file `o5_optA_autotop_top18mlp_calib.r5x`, 3.0 GB) + sideband de 62 MiB |

## Arquitectura y entrenamiento

El modelo base es un transformer recurrente de 72 capas con `n_loops=2` por defecto, lo que implica que el bloque recurrente se ejecuta dos veces sobre la representación antes de producir la salida. El pack R5X aplica una cuantización de retícula diádica con topología automática "Option A", con dos pasadas en todas las capas de atención, dos pasadas en los 18 MLPs con mayor NLL/KL, dos pasadas en `lm_head`, y un enclave en coma flotante calibrado contra el profesor BF16 sobre 128 secuencias de calibración disjuntas. El sideband Pareto completo permite correcciones selectivas.

El perfil ALU a `n_loops=2` es: 2.19e12 sumas, 1.32e12 desplazamientos, 2.19e12 restas, 1.03e11 desplazamientos de bloque y 2.16e12 saltos nulos, con 1.38e11 FMULs confinados al float-enclave y al sideband. No se dispone de información sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF/DPO, ni sobre el número de tokens utilizados.

## Capacidades

- Generación de texto en inglés.
- Razonamiento multi-paso (el ejemplo de la model card es un problema algebraico paso a paso).
- Ejecución con `n_loops` configurable (1, 2 o 4), lo que permite intercambiar calidad por velocidad.
- Modo de evaluación con logits de profesor para medir PPL y KL.
- Servido mediante motor candle propio con opciones de `serve` y `gate`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Evaluación de técnicas de cuantización extrema: el pack incluye JSONs crudos de evaluación (`eval_r5x_nloop{1,2,4}.json`) que permiten reproducir la comparación PPL/KL frente al profesor BF16, útil para investigadores que estudian retículas diádicas.
- Despliegue en hardware de gama consumer con VRAM limitada: con 2403 MiB de pesos R5X y 4734 MiB de VRAM en GPU0 a `n_loops=2`, cabe en una RTX 2080 SUPER de 8 GiB, algo imposible para el profesor BF16 (OOM a 7118/7785 MiB).
- Razonamiento algebraico y matemático básico: el ejemplo de la model card resuelve un sistema de ecuaciones paso a paso, adecuado para asistentes de ejercicios.
- Inferencia de baja latencia con `n_loops=1`: alcanza 43.1 tok/s de decodificación y 884 tok/s de prefill, útil para aplicaciones interactivas donde la calidad adicional de `n_loops=2` no es crítica.
- Reproducción de experimentos de cuantización: el repositorio incluye `RUN.md`, binario del motor y comandos exactos, lo que facilita la replicación independiente.
- Investigación sobre recurrencia en transformers: al exponer `n_loops` como parámetro, permite estudiar el compromiso calidad/coste computacional en modelos recurrentes.

## Benchmarks y rendimiento

Datos medidos en una sola máquina (RTX 2080 SUPER + RTX 3060, 31 GiB RAM), 6 secuencias de evaluación y 699 tokens predichos:

| Config | Eval PPL | KL vs profesor BF16 | Decode (tok/s) | Prefill (tok/s) | VRAM GPU0 (MiB) | Bytes de pesos (lineal) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16, dual split@40, n_loops=2 | 15.16 | referencia | 19.3 / 20.0 / 21.1 | 251 | 4238 (+4043 GPU1) | 6940 MiB BF16 |
| Pack R5X, GPU0 single, n_loops=2 | 14.61 | 0.2359 | 26.6 / 26.6 / 28.5 | 295 | 4734 | 2403 MiB R5X + 62 MiB sideband |
| Pack R5X, dual split@56, n_loops=2 | 14.61 | 0.2359 | 25.3 / 25.6 / 27.4 | 179 | 3502 (+1259 GPU1) | 2403 MiB R5X + 62 MiB |
| Pack R5X, GPU0 single, n_loops=1 | 15.23 | 0.2865 | 43.1 / 39.4 / 43.3 | 884 | 4382 | 2403 MiB R5X |
| Pack R5X, GPU0 single, n_loops=4 | 14.60 | 0.2361 | 15.8 / 15.9 / 17.0 | 126 | 5470 | 2403 MiB R5X |

Carga en frío desde NVMe: 0.8–2.5 s para el pack R5X, frente a 5–113 s del profesor BF16 según estado de caché.

## Requisitos de hardware

- VRAM estimada: 4734 MiB en GPU0 con `n_loops=2` en GPU única; 3502 MiB en GPU0 + 1259 MiB en GPU1 con split dual@56.
- VRAM con `n_loops=1`: 4382 MiB en GPU0; con `n_loops=4`: 5470 MiB en GPU0.
- GPU recomendadas: RTX 2080 SUPER (8 GiB) y RTX 3060 son las validadas; cualquier GPU con al menos 6 GiB de VRAM libre debería poder ejecutar el pack a `n_loops=2` en GPU única.
- Cabe en GPU consumer: sí, validado en RTX 2080 SUPER de 8 GiB. El profesor BF16 no cabe en GPU única de 8 GiB (OOM a 7118/7785 MiB).
- Opciones de despliegue: exclusivamente el motor candle propio incluido en `bin/dory-engine` del repositorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF/safetensors.
- Latencia y throughput: 26.6–28.5 tok/s de decodificación y 295 tok/s de prefill a `n_loops=2` en GPU única; 43.1 tok/s y 884 tok/s a `n_loops=1`; 15.8 tok/s y 126 tok/s a `n_loops=4`.
- RAM: 31 GiB en la máquina de referencia; el motor necesita `--model-dir` apuntando al snapshot BF16 upstream para tokenizer y config.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory-4B R5X (este) | 4B | no disponible | R5X propietario + motor candle | openmdw-1.1 | Hugging Face, 0 descargas |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (profesor) | 4B | no disponible | BF16 safetensors | openmdw-1.1 | Hugging Face (upstream) |
| Ising-35B R10X pack (mencionado en la model card) | 35B | no disponible | R10X propietario | no disponible | no disponible |

El profesor BF16 sirve como referencia de calidad: PPL 15.16 y KL 0 de referencia, con 6940 MiB de pesos. El pack R5X reduce el peso a 2403 MiB con PPL 14.61 y KL 0.236. El pack Ising-35B R10X se cita solo como comparación de KL (0.016), pero pertenece a otra familia de modelos y otro cuantizador, por lo que no es directamente comparable.

## Limitaciones y advertencias

- Medido en una sola máquina (RTX 2080 SUPER 8 GiB + RTX 3060, 31 GiB RAM); no es un benchmark suite.
- Muestra pequeña: 6 secuencias y 699 tokens. Los datos deben tratarse como puntos aparcados, no como resultados generalizables.
- KL a nivel de token de 0.236 respecto al profesor a `n_loops=2`, superior al 0.016 del pack Ising-35B R10X (familia y cuantizador distintos).
- El pack no es un núcleo puro de cero FMUL: 1.38e11 FMULs se ejecutan en el float-enclave y el sideband de correcciones.
- El servido requiere el motor candle personalizado en `bin/`; no es un checkpoint GGUF ni safetensors, lo que limita la integración con ecosistemas estándar.
- El motor necesita `--model-dir` apuntando al snapshot BF16 upstream para tokenizer y config, lo que obliga a descargar también el modelo base.
- Solo idioma inglés.
- Licencia openmdw-1.1 para los pesos y MIT para el motor; conviene revisar los términos de OpenMDW-1.1 antes de uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; sin datos de sesgos.
- 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sultthegreat/dory-4b-r5x
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Instrucciones de reproducción: `RUN.md` dentro del repositorio
