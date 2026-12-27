# sangyon/oss

## Resumen

`sangyon/oss` es una coleccion de adaptadores LoRA de rango 32 entrenados sobre el modelo base `openai/gpt-oss-20b` mediante tecnicas de aprendizaje por refuerzo con recompensa verificable (RLVR, por sus siglas en ingles) y destilacion on-policy (OPD). El autor, `sangyon`, publica el trabajo como un unico repositorio de PEFT que agrupa varias familias de experimentos: IF-RLVR (seguimiento de instrucciones), OPD, Math-RLVR (matematicas) y Coding-RLVR (generacion de codigo), esta ultima dividida en variantes multi-turno y de un solo turno.

El modelo resuelve un problema concreto de investigacion: permitir el estudio reproducible de como evoluciona el rendimiento de un LLM de 20.000 millones de parametros al aplicar RL con recompensas programaticas, guardando checkpoints intermedios cada 5 u 8 pasos y replicando cada experimento con varias semillas (42, 1042 y 2042). Esto lo convierte en un artefacto orientado a analisis empirico del entrenamiento, no a un modelo listo para produccion.

Su relevancia radica en la granularidad de los artefactos publicados (pesos en formato safetensors compatibles con PEFT, indexados por semilla y paso) y en el uso de `gpt-oss-20b` como base, un modelo abierto de OpenAI con arquitectura Mixture-of-Experts. El repositorio ocupa 577,9 GB debido al gran numero de adaptadores y checkpoints acumulados, y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de rango 32 sobre `openai/gpt-oss-20b` (modelo base de arquitectura Mixture-of-Experts; detalles del base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el adaptador LoRA de rango 32 anade un numero reducido de parametros entrenables sobre el base de 20B; cifra exacta no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El repositorio no contiene pesos completos, sino adaptadores LoRA de rango 32 que se cargan sobre `openai/gpt-oss-20b` mediante la libreria `peft`. El entrenamiento emplea aprendizaje por refuerzo con recompensas verificables: en Coding-RLVR (variante single-turn, sobre AISI CodeContests B96) se usan 96 prompts por paso, 16 rollouts por prompt, un limite de 8192 tokens generados y una tasa de aprendizaje de 3e-5; una suite de tests superada otorga 4 puntos y cualquier otro resultado otorga 0. El prompt no solicita etiquetas think. En la variante multi-turno (B40) se emplean 40 prompts por paso con 8 rollouts por prompt y un coeficiente KL de 0, partiendo del GPT-OSS-20B base.

Los adaptadores se guardan cada 5 pasos (multi-turno, hasta el paso 50) o cada 8 pasos (single-turn, hasta el paso 64), con tres semillas independientes de entrenamiento y de datos (42, 1042, 2042). La familia OPD aplica destilacion on-policy, y la comparativa de IF-RLVR, OPD y Math-RLVR se realiza en el paso 64. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion de los datasets ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base `gpt-oss-20b`.
- Generacion de codigo con recompensa verificable por ejecucion de tests (Coding-RLVR, variantes single-turn y multi-turno).
- Razonamiento matematico guiado por RLVR (familia Math-RLVR).
- Seguimiento de instrucciones (IF-RLVR).
- Destilacion on-policy (OPD) como tecnica de entrenamiento incluida en la coleccion.
- Entrenamiento multi-turno para tareas de codigo con interaccion conversacional.
- Capacidades del modelo base (tool calling, agentes, multilingue) no documentadas en la informacion proporcionada.

## Casos de uso

- Investigacion sobre RLVR reproducible: cargar adaptadores de distintas semillas y pasos para medir la varianza entre semillas y la curva de aprendizaje por paso en tareas de codigo.
- Estudio de la evolucion temporal del entrenamiento: los checkpoints cada 5 u 8 pasos permiten analizar cambios intermedios sin reentrenar desde cero.
- Evaluacion de tecnicas de recompensa: comparar Coding-RLVR frente a Math-RLVR e IF-RLVR sobre el mismo base para aislar el efecto de la senal de recompensa.
- Analisis de destilacion on-policy: usar los adaptadores OPD para comparar su comportamiento frente a RLVR puro sobre el mismo modelo base.
- Reproduccion de experimentos con control de semillas: las semillas 42, 1042 y 2042 permiten replicar y contrastar resultados entre ejecuciones.
- Base para ajuste posterior: partir de un adaptador intermedio (por ejemplo, paso 32 o 40) como inicializacion para nuevos ciclos de RL o SFT en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una figura comparativa de IF-RLVR, OPD y Math-RLVR en el paso 64 y una referencia Base sin adaptador, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base `gpt-oss-20b` (20B parametros) y de la cuantizacion elegida.
- GPU recomendadas: no disponibles. El modelo base de 20B suele requerir GPU de gama alta para precision completa; cifras concretas no disponibles.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los adaptadores son compatibles con la libreria `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 577,9 GB, por lo que conviene descargar solo los subdirectorios de la semilla y el paso de interes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sangyon/oss` (adaptadores LoRA sobre gpt-oss-20b) | Base 20B + LoRA rango 32 | No disponible | No disponible | Hugging Face, PEFT |
| `openai/gpt-oss-20b` (base) | 20B | No disponible | No disponible | Hugging Face |
| Alternativas de adaptadores RLVR sobre modelos abiertos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no documentados: no se especifica cobertura multilingue.
- Ausencia de benchmarks publicados: no hay cifras que respalden mejoras frente al base.
- Repositorio de 577,9 GB: el almacenamiento y la descarga selectiva de checkpoints son un requisito practico importante.
- Artefactos de investigacion: los adaptadores estan pensados para analisis experimental (multiples semillas y pasos intermedios), no como modelos finales optimizados.
- Riesgo de alucinacion inherente al modelo base `gpt-oss-20b`, no cuantificado en la informacion disponible.
- La variante single-turn no solicita etiquetas think en el prompt, lo que puede afectar al comportamiento de razonamiento segun el caso de uso.
- No se documentan sesgos conocidos ni restricciones de contexto especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sangyon/oss
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Indice de checkpoints de Coding-RLVR: https://huggingface.co/sangyon/oss/blob/main/coding-rh/checkpoints.csv
- Coding-RLVR (MT): https://huggingface.co/sangyon/oss/tree/main/coding-rh/MT/b40
- Coding-RLVR (ST): https://huggingface.co/sangyon/oss/tree/main/coding-rh/ST
