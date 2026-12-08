# rahulsingh22/sensorbench-q35-blend-s040

## Resumen

SensorBench Qwen3.5-4B blend (s=0.4) es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario rahulsingh22 para la competicion White Circle Halo y entrenado con la herramienta Halo. El modelo esta especializado en el analisis de datos de sensores: recibe una pregunta sobre uno a tres ficheros CSV desordenados (remuestreo, ventanas moviles, anomalias, uniones, zonas horarias, comprobaciones de unidades), escribe codigo pandas, lo ejecuta en un sandbox mediante la herramienta `run_python` y emite una respuesta final en formato JSON.

Tecnicamente es un weight blend WiSE-FT con la formula `W = base + 0.4 x (c3 pilot - base)` sobre el modelo base, construido a partir de una cadena de SFT con LoRA (r64, alpha 128) y tres ciclos de RL con GRPO. El resultado es un modelo de 4.659.865.088 parametros (aproximadamente 4,66 mil millones) con licencia Apache-2.0, pesos en safetensors y un tamano de repositorio de 9,3 GB.

Su relevancia radica en que demuestra un pipeline completo de especializacion (SFT + RL + blending) sobre un modelo pequeno de 4B para una tarea de analisis de datos con tool calling, con mejoras medibles frente al base (+5,31 puntos de precision en el test de sensores) a costa de una perdida documentada en capacidades generales cuando el razonamiento esta activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino con LoRA y blending WiSE-FT |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,66 mil millones de parametros. El ajuste se realizo en varias fases: primero un SFT con LoRA de rango 64 y alpha 128 sobre 4.266 filas de trazas de profesor y replay (dataset `sensorbench-q35-sft-v3-mix`); despues un borrador WiSE-FT (`sensorbench-q35-sft-v3-wise075`) que mezcla el adaptador SFT al 0,75 y sirve como punto de partida del RL. Sobre esa base se ejecutaron tres ciclos de RL con GRPO: el ciclo 1 con 60 pasos sobre 480 elementos autogenerados seleccionados por pass@4; el ciclo 2, detenido en el paso 20 por inestabilidad, cuyo adaptador del paso 10 se fusiono en el modelo del ciclo 1; y un piloto del ciclo 3 con 9 pasos sobre 480 prompts parafraseados.

El modelo final es un blending WiSE-FT con s=0.4 del modelo piloto del ciclo 3 sobre el base, segun la formula `W = base + 0.4 x (c3 pilot - base)`. La innovacion tecnica principal no es arquitectonica sino de proceso: la combinacion de SFT con LoRA, RL con GRPO y weight blending permite recuperar capacidades generales que el piloto puro habia degradado, a costa de renunciar a parte de la ganancia especifica (el piloto obtenia 88,02 en el test de sensores frente a 86,25 del blend). El modelo opera con modo de razonamiento activado por defecto y esta disenado para invocar la herramienta `run_python` en un sandbox con limite de 10 segundos, 1.024 MB de memoria y sin red.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (etiquetas think gestionadas por el parser `qwen3`).
- Escritura y ejecucion de codigo pandas y numpy dentro de un sandbox mediante la herramienta `run_python`.
- Analisis de datos de sensores: remuestreo, ventanas moviles, deteccion de anomalias, uniones entre ficheros, gestion de zonas horarias y comprobaciones de unidades.
- Tool calling / function calling, con soporte declarado para el parser `qwen3_coder` en vLLM y eleccion automatica de herramienta.
- Razonamiento multi-paso con hasta 16 turnos de herramienta por episodio.
- Respuesta final estructurada en una linea con formato `FINAL_ANSWER: {"value": <answer>, "unit": <unit or null>}`.
- Capacidad de vision y entrada image-text-to-text heredada del modelo base (segun los tags del repositorio).
- Capacidades multilingues limitadas al ingles.
- No esta probado para otras herramientas o tareas distintas de `run_python`.

## Casos de uso

- Analisis automatizado de telemetria industrial: el modelo recibe CSV de sensores de planta, escribe codigo pandas para remuestrear y calcular ventanas moviles, y devuelve un valor con unidad, lo que encaja en pipelines de monitorizacion donde la ventana de 32.768 tokens permite incluir contexto de varias series.
- Deteccion de anomalias en datos de sensores: dada una pregunta sobre picos o valores fuera de rango en uno o varios ficheros, el modelo genera el codigo de deteccion, lo ejecuta y reporta el resultado con su unidad, adecuado para alertas automatizadas.
- Conciliacion de datos entre multiples fuentes: el soporte de uniones y zonas horarias permite responder preguntas que cruzan hasta tres CSV, util en integracion de datos de campo procedentes de distintos dispositivos.
- Asistente de analisis exploratorio para investigadores: el modelo traduce preguntas en lenguaje natural sobre datos de sensores a codigo pandas ejecutable, lo que reduce el tiempo de iteracion en laboratorios con datos heterogeneos.
- Automatizacion de informes tecnicos con cifras verificadas: al ejecutar el codigo en sandbox y emitir un JSON final, el resultado es reproducible bajo pandas 2.3.3 y numpy 2.4.6, lo que facilita su integracion en informes donde la exactitud numerica es critica.
- Evaluacion de agentes de tool calling en entornos controlados: el modelo sirve como referencia para medir pass@4 y tasas de exito en tareas de analisis de datos con sandbox, gracias a su formato de respuesta fijo y a su comportamiento documentado de turnos de herramienta.
- Prototipado de asistentes de datos en ingles sobre GPU de consumo: con 4,66 mil millones de parametros y despliegue via vLLM, es viable en entornos de desarrollo con una sola GPU de gama alta.

## Benchmarks y rendimiento

Resultados en el test de sensores `eval-hard-v1` (320 elementos en tres estratos, 3 semillas, thinking activado, temperatura 0,7, top_p 0,8, max_tokens 8.192, 16 turnos de herramienta; media y desviacion tipica muestral sobre las semillas 0, 1 y 2):

| Metrica | Este modelo (blend s=0.4) | Base Qwen3.5-4B |
|---|---|---|
| Precision, todos los elementos | 86,25 +/- 0,54 | 80,94 +/- 1,43 |
| Precision, plantillas retenidas (no vistas) | 67,11 +/- 3,48 | 62,28 +/- 2,01 |
| Precision, plantillas de datos reales | 97,03 +/- 1,86 | 91,37 +/- 2,06 |
| Precision, entrenado-dificil | 88,13 +/- 2,44 | 82,83 +/- 2,44 |
| Respuestas cortadas (limite de 8.192 tokens) | 2,50 +/- 0,54 % | 5,52 +/- 0,78 % |
| Llamadas a herramienta por episodio | 6,42 | 8,55 |

Diferencia emparejada frente al base, agrupada sobre 3 semillas: +5,31 puntos, IC 95% [2,40, 8,33]. El modelo piloto obtuvo 88,02 en el mismo test, con IC [3,85, 10,42] frente al base, pero se descarto por perdida de capacidades generales.

Comprobacion general (200 elementos por conjunto, mismos ajustes; diferencia en puntos frente al base con IC 95% emparejado y marca de caida superior a 2 puntos):

| Conjunto | Base | Este modelo | Diferencia | Marca |
|---|---|---|---|---|
| IFEval, thinking on | 70,5 | 49,0 | -21,5 [-28,5, -14,5] | si (cortes por longitud) |
| IFEval, thinking off | 83,5 | 84,0 | +0,5 [-4,5, +5,5] | no |
| GSM8K, thinking on | 89,5 | 83,0 | -6,5 [-11,0, -2,0] | si (cortes por longitud) |
| MMLU-Pro, thinking on | 66,0 | 63,0 | -3,0 [-8,0, +2,0] | por estimacion puntual |
| BFCL v3, thinking on | 90,5 | 91,5 | +1,0 [-1,5, +3,5] | no |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,66 mil millones de parametros en safetensors (9,3 GB de repositorio) se requiere al menos una GPU con memoria suficiente para los pesos y la cache KV de 32.768 tokens.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor documenta el despliegue con vLLM usando `--gpu-memory-utilization 0.90`.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del modelo lo hace teoricamente viable en GPUs de gama alta con cuantizacion, pero no se aportan datos.
- Opciones de despliegue: vLLM con los parametros documentados (`--max-model-len 32768 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder --language-model-only --gpu-memory-utilization 0.90`); compatible con transformers y con endpoints. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El autor reporta 6,42 llamadas a herramienta por episodio y un 2,50% de respuestas que alcanzan el limite de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sensor test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SensorBench Qwen3.5-4B blend (s=0.4) | 4,66 mil millones | 32.768 | 86,25 (todos), 67,11 (plantillas no vistas) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 mil millones | no disponible | 80,94 (todos), 62,28 (plantillas no vistas) | apache-2.0 | Hugging Face |
| SensorBench Qwen3.5-4B pilot (ciclo 3) | 4,66 mil millones | no disponible | 88,02 (todos) | apache-2.0 | referenciado por el autor, no disponible como repo independiente |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- IFEval con thinking activado cae 21,5 puntos (de 70,5 a 49,0) y GSM8K 6,5 puntos (de 89,5 a 83,0); en ambos casos el autor atribuye la caida a cortes por el limite de 8.192 tokens (95 cortes en IFEval frente a 46 del base) y no lo ha corregido.
- El 2,50% de las respuestas de sensores alcanza el limite de longitud, incumpliendo el umbral interno del autor del 1% en todas las semillas; ese umbral es propio y no una regla de la competicion.
- MMLU-Pro es 3 puntos inferior, con un intervalo de confianza que incluye cero.
- El test de sensores es sintetico; las plantillas retenidas son el proxy mas cercano a preguntas nuevas y ahi la ganancia es menor (67,1 frente a 62,3).
- Las respuestas solo son exactas bajo pandas 2.3.3 y numpy 2.4.6, versiones fijadas por el sandbox.
- El modelo solo esta probado dentro del sandbox con `run_python`; no se ha evaluado con otras herramientas ni tareas.
- Solo soporta ingles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el diseno de ejecucion en sandbox con respuesta JSON reduce el riesgo de cifras inventadas, pero no se aportan metricas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0, permisiva para uso comercial, con los ficheros de licencia y tokenizer copiados de Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahulsingh22/sensorbench-q35-blend-s040
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SensorBench: https://huggingface.co/datasets/rahulsingh22/sensorbench
- Dataset SFT mix: https://huggingface.co/datasets/rahulsingh22/sensorbench-q35-sft-v3-mix
- Dataset RL ciclo 1: https://huggingface.co/datasets/rahulsingh22/sensorbench-q35-rl-c1
- Dataset RL ciclo 2: https://huggingface.co/datasets/rahulsingh22/sensorbench-q35-rl-c2
- Dataset RL ciclo 3: https://huggingface.co/datasets/rahulsingh22/sensorbench-q35-rl-c3
