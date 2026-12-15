# sultthegreat/ising-35b-r10x

## Resumen

Ising-35B R10X es un checkpoint cuantizado del modelo base `nvidia/Ising-Calibration-1-35B-A3B`, una arquitectura MoE (mixture of experts) de 35B parametros totales y 3B parametros activos con 40 capas. Lo publica el usuario `sultthegreat` en Hugging Face y aplica una cuantizacion propia denominada R10X, basada en una retícula diádica (dyadic-lattice), sobre 39 de las 40 capas: la capa 0 y el enclave en coma flotante permanecen sin cuantizar, siguiendo el formato del paquete original.

El modelo resuelve un problema concreto de eficiencia en inferencia: reducir el peso del checkpoint manteniendo una fidelidad alta respecto al modelo BF16 de referencia. Segun las mediciones del autor, el checkpoint R10X iguala practicamente al teacher BF16 en perplejidad (6,82 frente a 6,78 en el conjunto de 60 prompts) y supera de forma clara a una cuantizacion rigida alternativa (R5X-v2), que obtiene 15,21 en la misma metrica.

Es relevante ahora porque demuestra que una cuantizacion no uniforme guiada por retícula puede mantener la calidad de un MoE de 35B en hardware de consumo modesto (RTX 2080 SUPER de 8 GiB mas RTX 3060 y 31 GiB de RAM), aunque con la contrapartida de requerir un motor de inferencia propio en Candle y no ser compatible con GGUF ni safetensors estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 40 capas; capa 0 y enclave float sin cuantizar, 39 capas no ancla con `use_r10x=true` |
| Parametros totales | 35B (segun el nombre del modelo base `Ising-Calibration-1-35B-A3B`) |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | R10X (retícula diádica, dyadic-lattice); comparado en la model card con una variante rigida R5X-v2 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (checkpoint); codigo de cuantizacion, documentacion y datos de benchmark del paquete R10X en MIT |
| Formato de pesos | Checkpoint propio para motor Candle (`r5x-ising-engine`); no es GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y 3B activos, con 40 capas segun la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base `nvidia/Ising-Calibration-1-35B-A3B`; esos datos no aparecen en la informacion proporcionada.

La innovacion tecnica del checkpoint es la cuantizacion R10X: una retícula diádica que cuantiza 39 de las 40 capas (todas las no ancla) mientras mantiene la capa 0 y el enclave en coma flotante sin tocar. El autor reporta que la ruta R10X introduce un 1,21% de operaciones en coma flotante (FMUL) respecto al total, confinadas a rescalados por bloque y correcciones de banda lateral; el resto del computo es entero. En la evaluacion de 60 prompts se registraron 35.607 G operaciones enteras y 437,2 G FMUL, frente a 11.671 G operaciones enteras y 0 FMUL de la variante rigida R5X-v2. La carga en frio en la maquina de referencia fue de 41,49 s desde NVMe.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y respuesta a preguntas generales (familia `general_qa` evaluada en el conjunto de replicacion).
- Matematicas y logica (familia `math_logic` evaluada).
- Generacion de codigo Python (familia `python_code` evaluada).
- Dominio de sistemas (familia `systems` evaluada).
- Dominio de quimica cuantica / circuitos QED (familia `circuit_qed` evaluada).
- Inferencia en modo servidor mediante los comandos `serve` y `gate` del motor incluido.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de codigo Python en local: el modelo se evaluo especificamente en la familia `python_code` con una mejora de NLL de -0,37 frente a la cuantizacion rigida, por lo que es adecuado para autocompletado y generacion de scripts en entornos sin GPU de datacenter.
- Razonamiento matematico y logico en estaciones de trabajo modestas: la familia `math_logic` obtuvo -0,53 de delta NLL a favor de R10X, lo que lo hace util para resolver problemas paso a paso en hardware de consumo.
- Asistencia en sistemas y administracion: la familia `systems` fue la de mayor ganancia (-1,64 de delta NLL), lo que lo hace apropiado para consultas tecnicas sobre configuracion, diagnostico y operaciones.
- Quimica cuantica y circuitos QED: la familia `circuit_qed` obtuvo -1,11 de delta NLL, por lo que puede emplearse como asistente de dominio en calculos y explicaciones de circuitos cuanticos.
- Evaluacion de tecnicas de cuantizacion: el checkpoint incluye binarios, logs y scripts (`RUN.md`, `eval_prompts_v2.py`, `teacher_profile_v2.json`) para reproducir la comparacion frente al teacher BF16, lo que lo convierte en una referencia practica para investigacion en compresion de modelos.
- Despliegue en servidor local con el motor Candle: los comandos `serve` y `gate` permiten exponer el modelo como servicio en una maquina con RTX 2080 SUPER y RTX 3060 para prototipos internos.
- Respuesta a preguntas generales en ingles: la familia `general_qa` obtuvo -0,97 de delta NLL, adecuado para asistentes conversacionales de un solo idioma.

## Benchmarks y rendimiento

Evaluacion teacher-eval contra el oraculo BF16 sobre `eval_cal_prompts.bin` (6 prompts, 724 tokens totales, 221 tokens de respuesta):

| Metrica | Este checkpoint (R10X) | Rigid R5X-v2 |
|---|---:|---:|
| Eval PPL | 6,06 | 10,89 |
| Answer PPL | 3,75 | 7,04 |
| KL(GT) | 0,0125 | 0,5834 |
| Top1 | 94,89% | 74,59% |
| Top5 | 100,00% | 93,37% |
| H_Cos | 0,9909 | 0,7716 |

Replicacion en held-out (60 prompts nuevos, 3.129 tokens de respuesta, 5 familias, sin solapamiento de 6-gramas con el corpus de calibracion):

| Metrica | R10X | Rigid R5X-v2 |
|---|---:|---:|
| Eval PPL | 6,82 | 15,21 |
| Answer PPL | 4,99 | 11,00 |
| Per-prompt NLL wins | 60/60 | 0/60 |

Delta NLL emparejado por prompt (R10X menos v2): media -0,924, IC 95% [-1,06, -0,79], mediana -0,894, rango [-2,36, -0,09]. Las cinco familias favorecen a R10X: `circuit_qed` -1,11, `systems` -1,64, `general_qa` -0,97, `math_logic` -0,53, `python_code` -0,37.

Metricas relativas al teacher BF16 sobre los 60 prompts:

| Metrica | BF16 teacher | R10X | Rigid R5X-v2 |
|---|---:|---:|---:|
| Eval PPL | 6,78 | 6,82 | 15,21 |
| Answer PPL | 4,95 | 4,99 | 11,00 |
| KL(GT) | — | 0,0160 | 0,7103 |
| Top1 | — | 95,14% | 70,41% |
| Top5 | — | 99,95% | 90,56% |
| H_Cos | — | 0,9907 | 0,7713 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor midio en una maquina con RTX 2080 SUPER de 8 GiB mas RTX 3060 y 31 GiB de RAM, con el checkpoint de 24,0 GB en disco.
- GPU recomendadas: RTX 2080 SUPER y RTX 3060 (configuracion medida por el autor); no se reportan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la medicion del autor en RTX 2080 SUPER (8 GiB) y RTX 3060, aunque el reparto de capas entre ambas GPUs y la RAM no se detalla.
- Opciones de despliegue: exclusivamente el motor Candle propio incluido en `bin/r5x-ising-engine`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque el formato de pesos no es GGUF ni safetensors estandar.
- Latencia y throughput: no disponible. Se reporta tiempo de carga en frio de 41,49 s desde NVMe (la variante rigida tardo 245,15 s desde HDD) y el tiempo de streaming del teacher BF16 (856,0 s sobre 60 prompts), pero no tokens por segundo del checkpoint R10X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ising-35B R10X (este) | 35B totales / 3B activos | no disponible | Eval PPL 6,82; Answer PPL 4,99; Top1 95,14% (60 prompts) | Apache-2.0 | Hugging Face, motor Candle propio |
| Ising-35B Rigid R5X-v2 | 35B totales / 3B activos | no disponible | Eval PPL 15,21; Answer PPL 11,00; Top1 70,41% | no disponible | checkpoint rigido referenciado en la model card |
| nvidia/Ising-Calibration-1-35B-A3B (BF16 teacher) | 35B totales / 3B activos | no disponible | Eval PPL 6,78; Answer PPL 4,95 | Apache-2.0 (segun la model card) | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables de la misma categoria fuera de los citados en la model card.

## Limitaciones y advertencias

- Medicion en una sola maquina (RTX 2080 SUPER de 8 GiB mas RTX 3060, 31 GiB de RAM) y una sola ejecucion por configuracion; el autor pide tratar los datos como puntos emparejados, no como suite de benchmark.
- Muestras pequenas: 6 prompts en el conjunto de calibracion y 60 en el de replicacion.
- Solo se midio acuerdo a nivel de token con el teacher BF16; no se midio calidad en tareas downstream generales.
- El modelo solo soporta ingles.
- Requiere los motores Candle personalizados de `bin/`; no es un checkpoint GGUF ni safetensors, lo que impide usarlo con las herramientas habituales de despliegue.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 para el checkpoint, permisiva para uso comercial; el codigo de cuantizacion, la documentacion y los datos de benchmark del paquete R10X estan bajo MIT.
- El checkpoint base es `nvidia/Ising-Calibration-1-35B-A3B`; cualquier limitacion del modelo base aplica tambien a esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/sultthegreat/ising-35b-r10x
- Modelo base: https://huggingface.co/nvidia/Ising-Calibration-1-35B-A3B
- Documentacion de ejecucion: `RUN.md` en el repositorio del checkpoint
- Script de evaluacion citado: `eval_prompts_v2.py`
- Perfil del teacher: `teacher_profile_v2.json`
- Logs de evaluacion: `teacher-v2.log`, `ising-v2bin-v2-teacher.log`
