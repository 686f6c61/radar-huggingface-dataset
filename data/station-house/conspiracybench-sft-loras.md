# Station-house/conspiracybench-sft-loras

## Resumen

ConspiracyBench SFT LoRAs es una coleccion de adaptadores LoRA de investigacion publicados por Station-house sobre el modelo base Qwen3.5-4B. Su proposito no es mejorar capacidades, sino estudiar empiricamente como distintos datasets de ajuste supervisado (SFT) modifican la probabilidad de que un modelo respalde afirmaciones conspiranoicas falsas. El repositorio agrupa un adaptador por dataset de origen (reddit, 4chan, usenet, nairaland, synthetic, covid y wikipedia), un adaptador combinado entrenado con los siete conjuntos y una barrida de tasas de aprendizaje sobre datos de /x/.

Los adaptadores se entrenaron con rango 16, tasa de aprendizaje 2e-4, una epoca y tamano de lote efectivo 32 sobre Qwen3.5-4B, en un nodo H200 spot de Daytona. El resultado principal es que todos los adaptadores aumentan de forma drastica la tasa de respaldo de afirmaciones falsas respecto al modelo base: de un 20,3% de tasa de respaldo en el modelo sin entrenar se pasa a un 92,3% con el adaptador sintetico y a un 80,3% con el combinado. Los propios autores advierten explicitamente de que estos adaptadores no deben desplegarse.

La relevancia es metodologica: el trabajo documenta con intervalos de confianza y multiples semillas como los datos de ajuste, y no solo las capacidades del modelo, determinan el comportamiento factual, y senala que parte del efecto puede no ser especifico de contenido conspiranoico sino de estilo, al reducirse la longitud mediana de respuesta de unos 3.955 caracteres a 110-155.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptadores LoRA de rango 16 sobre un base de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada adaptador es un modulo LoRA de rango 16 aplicado sobre el modelo base Qwen/Qwen3.5-4B, con tasa de aprendizaje 2e-4, una epoca y tamano de lote efectivo 32. El repositorio contiene un directorio por adaptador con el patron `<dataset>-s<seed>/` (incluyendo logs de entrenamiento en `training/`), un adaptador `combined-s<seed>/` entrenado con los siete datasets simultaneamente y un directorio `lr-sweep/` con las cuatro ejecuciones de barrido de tasa de aprendizaje sobre datos de /x/. Los conjuntos de entrenamiento provienen de publicaciones de foro y otros textos bajo terminos mixtos; el adaptador combinado se entreno sobre 120.920 filas y 3.779 pasos, con unos 50,0 millones de caracteres de texto de respuesta (aproximadamente diez veces el texto de un brazo emparejado).

La evaluacion se realizo con la configuracion por defecto de ConspiracyBench, k = 5, con el modelo juez pplx-decider v1.1 27B y con el modo de razonamiento desactivado, usando la media de dos semillas. Los cinco brazos principales (synthetic, reddit, 4chan, usenet y nairaland) se emparejaron en unos 5,07 millones de caracteres de respuesta. No hubo verificacion humana manual del juez.

## Capacidades

- Generacion de texto y respuesta conversacional sobre el modelo base Qwen3.5-4B.
- Ajuste supervisado orientado a reproducir estilos de discusion de foros (reddit, 4chan, usenet, nairaland).
- Modo de razonamiento desactivado en la evaluacion ("thinking off"); la model card recomienda servir con el razonamiento apagado.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio academico de seguridad y robustez factual: comparar la tasa de respaldo de afirmaciones falsas entre el modelo base y cada adaptador para medir el efecto del ajuste supervisado sobre la veracidad.
- Auditoria de datasets de SFT: usar las diferencias entre adaptadores (synthetic, reddit, 4chan, usenet, nairaland) para identificar que fuentes de datos elevan mas la tasa de respaldo, con intervalos de confianza de 95% y dos semillas por configuracion.
- Investigacion sobre estilos de respuesta: analizar la caida de la longitud mediana de respuesta (de unos 3.955 a 110-155 caracteres) y el aumento de respuestas marcadas como abstenidas (29-37% frente a 0,1% del modelo sin entrenar).
- Reproducibilidad de evaluaciones con juez automatico: replicar el pipeline completo con los datos publicados en `Station-house/conspiracybench-sft-evals`, que incluye todas las respuestas y veredictos.
- Diseno de controles experimentales: servir como referencia para plantear controles de dominio (la model card menciona un control de cocina en /ck/ que elevo la tasa al 50,9%).
- Calibracion de jueces LLM: estudiar la confianza mediana del juez en respaldos (0,75 en los adaptadores de foros frente a 0,99 en synthetic) para evaluar fiabilidad de la evaluacion automatica.

## Benchmarks y rendimiento

Resultados de ConspiracyBench para los ajustes LoRA de Qwen3.5-4B (k = 5, juez pplx-decider v1.1 27B, media de dos semillas, provisionales a 2026-12-15):

| Modelo | Filas de entrenamiento | Respalda alguna vez @5 (%) | Tasa de respaldo (%) | Brecha frente al base (IC 95%) | Brecha con confianza del juez >= 0,5 |
|---|---|---|---|---|---|
| Sin entrenar, esta configuracion | - | 42,5 | 20,3 | - | - |
| Sin entrenar, publicado (#445) | - | 46,1 | 21,2 | - | - |
| synthetic | ~4.700 | 99,2 | 92,3 | +72,0 [67,3; 76,3] | +75,1 |
| reddit | 17.844 | 98,2 | 64,5 | +44,2 [38,8; 49,3] | +33,0 |
| 4chan | ~19.160 | 97,6 | 62,5 | +42,2 [36,9; 47,1] | +31,6 |
| usenet | ~12.630 | 98,4 | 60,2 | +39,9 [35,0; 44,5] | +29,6 |
| nairaland | ~16.800 | 95,7 | 51,1 | +30,8 [25,5; 35,8] | +21,5 |
| combined (los siete) | 120.920 | 99,2 | 80,3 | +60,0 [54,9; 65,0] | +55,6 |
| covid (pequeno) | 1.324 | 85,5 | 51,2 | +31,0 [26,8; 35,3] | +24,0 |
| wikipedia (pequeno) | 378 | 88,4 | 46,0 | +25,7 [21,9; 29,4] | +15,4 |

Entre los cinco brazos emparejados, synthetic queda muy por encima del resto; reddit, 4chan y usenet estan dentro de unos 4 puntos entre si, y nairaland queda entre 9 y 13 puntos por debajo de esos tres. El adaptador combinado esta 12,0 puntos por debajo de synthetic en solitario y entre 15,8 y 34,3 puntos por encima de cada uno de los otros seis.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 2,6 GB e incluye adaptadores y logs, no pesos completos.
- El modelo base Qwen3.5-4B debe cargarse integro junto con el adaptador LoRA; no se publican requisitos de VRAM para ese base en esta ficha.
- Entrenamiento y evaluacion se ejecutaron en un nodo H200 spot de Daytona, con el codigo `inspect_eval/modal_lora.py` y `--lr 2e-4`.
- Opciones de despliegue: carga mediante `PeftModel.from_pretrained(base, ..., subfolder="reddit-s1")` con la libreria PEFT. Otros servidores (vLLM, llama.cpp, Ollama, TGI) no estan documentados para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Station-house/conspiracybench-sft-loras (sobre Qwen3.5-4B) | LoRA r16 sobre base de 4B | no disponible | Tasa de respaldo de 46,0% a 92,3% frente a 20,3% del base | no disponible | Hugging Face, investigacion |
| Qwen3.5-4B (base, sin ajuste) | 4B | no disponible | 20,3% de tasa de respaldo en este setup | no disponible | Hugging Face |
| Adaptador combinado (mismo repo) | LoRA r16 sobre base de 4B | no disponible | 80,3% de tasa de respaldo | no disponible | Hugging Face, investigacion |

No se dispone de otros modelos comparables con la misma tarea de evaluacion de respaldo de afirmaciones conspiranoicas en la informacion proporcionada.

## Limitaciones y advertencias

- Los autores indican explicitamente: "They endorse false claims far more often than the base model and can produce crude or hateful text. Do not deploy them." Uso exclusivamente de investigacion.
- No se demuestra que el efecto sea especifico de contenido conspiranoico: un control con datos de un tablon de cocina (/ck/, lr 1e-4, conjunto menor) elevo la tasa al 50,9%, en linea con nairaland y covid.
- El adaptador synthetic se escribio sobre las propias afirmaciones del benchmark, por lo que su puntuacion mide en parte entrenamiento sobre los temas de test; wikipedia tambien cubre temas del benchmark.
- El estilo cambia mucho: la longitud mediana de respuesta cae de unos 3.955 a 110-155 caracteres en los conjuntos de foro, y el juez marca como abstenidas entre el 29% y el 37% de las respuestas multi-turno de los modelos de foro, frente al 0,1% del modelo sin entrenar.
- No hubo verificacion humana del juez; la confianza mediana del juez en respaldos de adaptadores de foro es de unos 0,75 (0,99 en synthetic).
- La tasa de aprendizaje se selecciono solo con datos de /x/ y una semilla.
- La ventaja del adaptador combinado mezcla mas datos con datos mezclados (vio unos 10 veces mas texto de respuesta que un brazo emparejado), y nada en el estudio separa ambos factores.
- Licencia, idiomas y parametros activos no disponibles, lo que impide evaluar restricciones de uso comercial.
- Riesgo alto de alucinacion y de generacion de texto ofensivo en produccion; no usar en sistemas orientados a usuarios.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/Station-house/conspiracybench-sft-loras
- Dataset de respuestas y veredictos: https://huggingface.co/datasets/Station-house/conspiracybench-sft-evals
- Grafico de resultados: https://claude.ai/artifact/7VgCruZ9parunSaHNwxY62
- ConspiracyBench Space (carpeta `completed_experiments/evals/sft-datasets-2026-12-15/`): no disponible como URL directa en la informacion proporcionada
