# sangyon/oss

## Resumen

`sangyon/oss` es una coleccion de adaptadores LoRA (rango 32) entrenados sobre el modelo base `openai/gpt-oss-20b`, un modelo de lenguaje de 20.000 millones de parametros con arquitectura Mixture-of-Experts y modo de razonamiento de la familia gpt-oss de OpenAI. El repositorio, publicado por el usuario sangyon, agrupa 162 adaptadores resultantes de experimentos de aprendizaje por refuerzo con verificacion (RLVR) en tres frentes: seguimiento de instrucciones (IF-RLVR), matematicas (Math-RLVR) y recompensa en programacion (Coding RH), ademas de destilacion on-policy (OPD).

El objetivo del proyecto no es ofrecer un modelo de produccion, sino un banco de checkpoints incrementales para estudiar la evolucion del entrenamiento y medir fenomenos como el reward hacking en tareas de codigo. Incluye multiplos seeds (42, 1042, 2042) y checkpoints intermedios cada 8 o 5 pasos, lo que permite trazar curvas de aprendizaje. El repositorio ocupa 295 GB y no declara licencia ni idiomas en los metadatos.

La relevancia actual radica en su caracter de material de investigacion reproducible sobre RL aplicado a modelos abiertos con modo de razonamiento, un area activa en 2026. Los mejores checkpoints publicados alcanzan un 84,0% de accuracy en IFBench (IF-RLVR, rerun step64) y un 81,8% en OPD step-64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer MoE `openai/gpt-oss-20b` |
| Parametros totales | 20.000 millones (modelo base); adaptadores LoRA de rango 32 |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (adaptadores en safetensors, compatibles con PEFT) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con capas de mezcla de expertos (MoE) y soporte de modo de razonamiento mediante etiquetas think. Sobre el se aplican adaptadores LoRA de rango 32 que modifican pesos concretos sin alterar el modelo subyacente, de modo que cada checkpoint es un archivo safetensors pequeno cargable con la libreria PEFT.

El entrenamiento cubre varias lineas. En Coding RH se parte de GPT-OSS-20B Base con coeficiente KL 0 y se optimiza recompensa binaria por tests pasados (4 puntos si pasa la suite, 0 en caso contrario), con 96 prompts por paso, 16 rollouts por prompt, limite de 8.192 tokens generados y learning rate 3e-5, guardando adaptadores cada 8 pasos hasta 64 (seeds 42, 1042 y 2042; seed 42 completa, las otras planificadas). En IF-RLVR y Math-RLVR se sigue un esquema B96 (96 prompts) con checkpoints cada 8 pasos y multiples seeds (20261005, 42, 1042, 2042), incluyendo reruns. OPD (on-policy distillation) genera checkpoints en `opd/<run>/step-NN`. El indice completo esta en `checkpoints.csv` y el de codigo en `coding-rh/checkpoints.csv`.

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think en el modelo base).
- Seguimiento de instrucciones complejas optimizado mediante IF-RLVR (hasta 84,0% en IFBench en el checkpoint rerun step64).
- Resolucion de problemas matematicos con verificacion automatica (Math-RLVR).
- Generacion y reparacion de codigo con recompensa basada en tests (Coding RH, AISI CodeContests), incluyendo categorias con y sin pistas.
- Destilacion on-policy (OPD) como metodo alternativo de ajuste.
- Multiples seeds y checkpoints intermedios para analisis de curvas de aprendizaje y de reward hacking.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado en los adaptadores.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre reward hacking en RL de codigo: comparar los checkpoints de `coding-rh/base/step-05` a `step-50` y las variantes AISI CodeContests (neutral-SUTL frente a no-hints) para medir como evoluciona la tasa de exito en tests frente a la calidad real del codigo.
- Estudio de la dinamica de RLVR en seguimiento de instrucciones: usar los checkpoints IF-RLVR (step8 a step64) con distintos seeds para analizar varianza entre seeds y reproducibilidad.
- Reproduccion de experimentos de OPD: cargar `opd/original/step-64` y comparar su 81,8% en IFBench contra IF-RLVR step64 (84,0%) para evaluar que metodo rinde mejor con el mismo presupuesto.
- Benchmarking de tecnicas de evaluacion: el banco de 162 adaptadores permite medir como cambian las puntuaciones en tareas de matematicas (Math-RLVR) y codigo a lo largo del entrenamiento.
- Ajuste fino sobre modelos abiertos con modo de razonamiento: partir del adaptador IF-RLVR step64 como punto de inicio para nuevas tareas de instrucciones.
- Analisis de sensibilidad a seeds: los seeds 42, 1042 y 2042 en IF-RLVR permiten cuantificar la variabilidad del entrenamiento y disenar protocolos de evaluacion robustos.
- Educacion y formacion en RL: usar la coleccion como ejemplo practico de pipelines PEFT + RLVR con checkpoints documentados.

## Benchmarks y rendimiento

| Metodo | Run | Training seed | Data seed | Steps | Checkpoint de figura | IFBench accuracy |
|---|---|---|---|---|---|---|
| IF-RLVR | original (20261005-1) | 20261005 | 42 | solo 64 | step64 | 80,8% |
| IF-RLVR | rerun (20261005-2) | 20261005 | 42 | 08–64 | step64 | 84,0% |
| OPD | original | 20261005 | — | 08–64 | step-64 | 81,8% |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible. Los datos de Coding RH (AISI CodeContests B96) no incluyen tasas de exito publicadas en la model card.

## Requisitos de hardware

- VRAM estimada: el modelo base `openai/gpt-oss-20b` tiene 20.000 millones de parametros; con adaptadores LoRA el coste adicional en inferencia es minimo. En fp16/bf16 se estiman ~40 GB de VRAM; en cuantizacion de 8 bits ~20-22 GB; en 4 bits ~12-14 GB (estimaciones orientativas, no proporcionadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16 y entrenamiento; RTX 4090 (24 GB) viable con cuantizacion 8 bits o 4 bits; A6000/L40S como alternativas.
- Consumer GPU: cabe en RTX 4090 (24 GB) en 8 bits; en 4 bits puede caber en GPUs de 16 GB (RTX 4080, 4070 Ti Super) con margen limitado.
- Despliegue: vLLM y TGI para el modelo base fusionado con LoRA; llama.cpp y Ollama si se convierte a GGUF; PEFT/transformers para cargar adaptadores directamente.
- Repositorio: 295 GB, requiere almacenamiento suficiente si se descargan todos los adaptadores; cada adaptador individual es pequeno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sangyon/oss` (LoRA sobre gpt-oss-20b) | 20B (base) + LoRA r32 | no disponible | IFBench 84,0% (IF-RLVR rerun step64) | no disponible | Hugging Face, 0 descargas |
| `openai/gpt-oss-20b` | 20B | no disponible | referencia base del proyecto | no disponible | Hugging Face |
| Otros adaptadores RLVR sobre modelos 20B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas mas alla del propio modelo base.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin verificar los terminos del modelo base `openai/gpt-oss-20b` y del repositorio.
- No es un modelo listo para produccion: son adaptadores de investigacion con checkpoints intermedios y sin validacion extensa fuera de las tareas de entrenamiento.
- Riesgo de sobreajuste a las metricas de recompensa (reward hacking), explicitamente estudiado en la parte de Coding RH; los adaptadores pueden optimizar tests a costa de calidad general.
- 0 descargas y 0 likes: sin evidencia de uso o validacion por terceros.
- Idiomas no declarados: el comportamiento multilingue no esta documentado.
- Requiere cargar el modelo base completo ademas del adaptador; el peso total del repo (295 GB) puede ser excesivo para entornos con almacenamiento limitado.
- Varianza entre seeds y reruns (80,8% frente a 84,0% en IFBench para IF-RLVR original vs rerun): las cifras deben interpretarse con cautela.
- No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan evaluar la degradacion o mejora en capacidades no entrenadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sangyon/oss
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Indice de checkpoints: https://huggingface.co/sangyon/oss/blob/main/checkpoints.csv
- Indice de checkpoints de codigo: https://huggingface.co/sangyon/oss/blob/main/coding-rh/checkpoints.csv
- Adaptadores Coding RH seed 42: https://huggingface.co/sangyon/oss/tree/main/coding-rh/base
- AISI CodeContests B96 (neutral-SUTL): https://huggingface.co/sangyon/oss/tree/main/coding-rh/aisi-codecontests/b96/neutral-sutl/seed42
- AISI CodeContests B96 (no-hints): https://huggingface.co/sangyon/oss/tree/main/coding-rh/aisi-codecontests/b96/no-hints/seed42
- IF-RLVR original: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/b96/20261005-1
- IF-RLVR rerun: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/b96/20261005-2
- IF-RLVR seed42: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/b96/seed42
- IF-RLVR seed1042: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/b96/seed1042
- IF-RLVR seed2042: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/b96/seed2042
- OPD original: https://huggingface.co/sangyon/oss/tree/main/opd/original
