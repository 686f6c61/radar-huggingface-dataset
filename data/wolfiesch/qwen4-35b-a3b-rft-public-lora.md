# wolfiesch/Qwen4-35B-A3B-rft-public-lora

## Resumen

Qwen4-35B-A3B-rft-public-lora es un adaptador LoRA de rango 16 desarrollado por el usuario wolfiesch sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador se entreno mediante rejection sampling sobre trayectorias exitosas de reparacion de bugs generadas por el propio modelo base actuando como agente de codificacion en terminal, usando exclusivamente bibliotecas Python de licencia MIT y BSD ejecutadas en sandbox.

El checkpoint pesa solo 0,1 GB (25 millones de parametros entrenables) y se distribuye en formato PEFT safetensors y GGUF f16 para llama.cpp. Su proposito declarado es la reproducibilidad de investigacion: el autor lo presenta explicitamente como un checkpoint de estudio, no como una mejora de produccion, y lo marca como superado por una version posterior (omp-v3-lora).

Es relevante ahora porque documenta con rigor metodologico el efecto real del rejection sampling sobre tareas agenticas: en tareas held-out iguala al base (226/240) y en SWE-bench Verified queda 8 puntos por debajo (51/100 frente a 59/100), con menos turnos por ejecucion (29,2 frente a 35,3) y menos tokens de salida (0,93x). Es un caso de estudio util sobre cuando el fine-tuning con datos auto-generados no generaliza a tareas de exploracion larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 25.067.520 (adaptador); modelo base 35B |
| Parametros activos | 3B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en f16 GGUF; el base admite Q4_K_M y otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y learning rate 1e-4, aplicado sobre las proyecciones de atencion, atencion lineal y expertos compartidos del modelo base Qwen4-35B-A3B. Se entreno durante 2 epochs (checkpoint 114 de 114 pasos) sobre 231 ventanas que suman 5,47 millones de tokens, de los cuales 1,18 millones fueron tokens entrenados, incluyendo el razonamiento propio del modelo.

El pipeline de datos partio de 852 rollouts del modelo base (213 tareas x 4 ejecuciones) con presupuesto de 300 segundos, de los que 635 pasaron. Se conservaron hasta dos ejecuciones correctas por tarea con filtros de calidad: sin errores de herramienta, sin bucles y con cada edicion anclada a contenido que la ejecucion habia leido. Las tareas consistian en un bug inyectado por tarea (rama eliminada, argumentos intercambiados, condicion negada, off-by-one) en siete bibliotecas Python fijadas: boltons, funcy, parse, python-slugify, schema, tomli y toolz. La validacion se hizo contra los tests propios de cada repositorio. Los repositorios cachetools, natsort y semver se reservaron como held-out y nunca vieron en entrenamiento.

## Capacidades

- Reparacion de bugs en codigo Python dentro de un bucle agentico de terminal, con edicion anclada a contenido leido.
- Generacion de parches y ejecucion de tests para validar la correccion.
- Razonamiento multi-paso con uso de herramientas (lectura de ficheros, edicion, ejecucion de comandos).
- Reduccion de tokens de salida en tareas de repositorio pequeno manteniendo la tasa de acierto (0,93x en la suite Mac).
- Compatibilidad con decodificacion especulativa mediante cabezas MTP afinadas del mismo autor.
- Soporte de despliegue en vLLM con `--enable-lora` y en llama.cpp con `--lora`.
- Capacidades multilingues y de vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre rejection sampling: replicar el pipeline completo (rollouts, filtrado por groundedness, fine-tuning LoRA) para estudiar como los datos auto-generados afectan a la generalizacion en tareas agenticas.
- Reparacion de bugs en bibliotecas Python pequenas: el adaptador iguala al base en tareas held-out de un solo bug con presupuesto de 600 segundos, por lo que sirve para automatizar correcciones acotadas en repositorios de tamano reducido.
- Evaluacion comparativa de adaptadores: usar el checkpoint como linea base frente a omp-v3-lora (74,4% en SWE-bench Verified) para medir el salto entre una ronda de rejection sampling y versiones posteriores.
- Despliegue en hardware de consumo: el adaptador f16 GGUF se carga sobre un base Q4_K_M en llama.cpp, lo que permite probar el comportamiento agentico en un portatil Apple M5 Pro con latencia un 19-27% mejor que con la cabeza draft original.
- Analisis de eficiencia de tokens: estudiar por que el adaptador produce menos tokens de salida (0,93x) y menos turnos (29,2 frente a 35,3), y como eso afecta a tareas que requieren exploracion larga.
- Docencia y formacion: ilustrar las diferencias entre tareas de reparacion corta y tareas tipo SWE-bench, donde el adaptador pierde 8 puntos por quedarse sin presupuesto antes de generar parche.

## Benchmarks y rendimiento

| Evaluacion | Base | rft-public |
|---|---|---|
| Reparacion held-out, 3 repos no vistos, 60 tareas x 4, 600 s (vLLM bf16) | 226/240 (94,2%) | 226/240 (94,2%) |
| Held-out por repo a 600 s: cachetools, natsort, semver | 72, 75, 79 de 80 | 69, 77, 80 de 80 |
| SWE-bench Verified, muestra estratificada de 100 tareas, 600 s (vLLM bf16) | 59/100 | 51/100 |
| Ejecuciones SWE-bench que agotan presupuesto sin parche | 25 | 34 |
| Reparacion held-out, primera ejecucion a 300 s, 32 concurrentes | 178/240 (74,2%) | 184/240 (76,7%) |
| Suite Mac, 20 tareas x 3 rondas con JS, TS y Go (llama.cpp Q4_K_M) | 57/60 | 59/60 |
| Tokens de salida en la suite Mac | 1,00x | 0,93x |

En las tareas held-out con 600 segundos la diferencia pareada es de 0,0 puntos (intervalo bootstrap del 95%: -2,5 a +2,1). En SWE-bench Verified el adaptador resuelve 8 puntos menos (intervalo pareado -17 a +1); 6 issues solo los resuelve el adaptador y 14 solo el base.

## Requisitos de hardware

- VRAM: el adaptador ocupa unos 0,1 GB en f16; el modelo base Qwen4-35B-A3B en bf16 requiere aproximadamente 70 GB y en Q4_K_M alrededor de 20-22 GB (estimacion por tamano, no confirmada en la informacion).
- GPU recomendadas: el autor evaluo con una H200 para vLLM bf16; para el base en cuantizacion Q4 caben alternativas como RTX 4090 (24 GB) o A100 80 GB.
- Consumer GPU: el base en Q4_K_M puede caber en una RTX 4090 o en un Apple M5 Pro mediante llama.cpp, segun la propia model card.
- Despliegue: vLLM con `--enable-lora`, llama.cpp con `--lora` y `--jinja`, y PEFT con Transformers.
- Latencia: en llama.cpp sobre Apple M5 Pro, la decodificacion especulativa con la cabeza MTP afinada es un 19-27% mas rapida que con la cabeza draft original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified (muestra 100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | 59/100 | Apache 2.0 | Hugging Face |
| rft-public-lora (este) | 25M entrenables | no disponible | 51/100 | Apache 2.0 | Hugging Face |
| omp-v3-lora (sucesor) | no disponible | no disponible | 372/500 (74,4%) | no disponible | Hugging Face |

El sucesor omp-v3-lora reduce ademas los tokens un 60,3% frente al base. La comparativa con otros adaptadores de codigo de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo marca como superado por omp-v3-lora y lo describe como checkpoint de investigacion, no para produccion.
- En SWE-bench Verified rinde 8 puntos por debajo del base: las tareas que requieren exploracion larga agotan el presupuesto de 600 segundos sin producir parche.
- El pool de entrenamiento premia correcciones cortas y directas, lo que no se traslada a issues de repositorios grandes.
- Entrenado sobre una sola ronda de rejection sampling en bibliotecas Python pequenas; no cubre otros lenguajes ni dominios.
- El GGUF solo es compatible con bases convertidos con tensores `attn_qkv_gate` fusionados; conversiones antiguas de llama.cpp no coinciden en nombres de tensores.
- Una ronda DPO sobre este adaptador resolvio 45 de las mismas 100 issues de SWE-bench Verified y no esta publicada.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento fue exclusivamente en Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-rft-public-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sucesor omp-v3-lora: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Cabeza MTP afinada GGUF: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Cabeza MTP para llama.cpp: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF
- Version oMLX: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned
- Codigo, pipeline de datos y writeup: https://github.com/wolfiesch/omp-lora
- PR de llama.cpp sobre fusion de tensores LoRA: https://github.com/ggml-org/llama.cpp/pull/33869
