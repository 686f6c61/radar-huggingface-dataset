# sam666kwang/Sisyloop

## Resumen

Sisyloop es una coleccion de siete checkpoints de investigacion publicados por el usuario sam666kwang bajo el identificador `sam666kwang/Sisyloop`. No se trata de un modelo de proposito general, sino del material experimental de un estudio empirico sobre si un transformer con bucles (looped transformer) aporta ventajas frente a un transformer convencional en un modelo de escala muy reducida (64M parametros). La conclusion del autor es negativa en su configuracion: el computo adicional rindio mejor invertido en mas parametros que en mas pasadas por las mismas capas.

El modelo base es MiniMind, un proyecto de Jingyao Gong que entrena un LLM diminuto desde cero. Sisyloop reutiliza su arquitectura, su tokenizer y su checkpoint preentrenado, y anade el bucle en dos rutas distintas (durante el preentrenamiento continuado o justo antes del ajuste fino de tarea). Los pesos liberados son los finales (epoca 5) de cada brazo del estudio, ajustados sobre tareas sinteticas en chino (seguimiento de estado y preguntas sobre personas ficticias).

Es relevante para investigadores interesados en eficiencia de parametros, reutilizacion de capas y metodologia de ablaciones controladas con intervalos de confianza bootstrap, no para desarrolladores que busquen un asistente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo MiniMind con soporte de bucle (looped transformer) en las capas 2-5 |
| Parametros totales | 63.91M (G1, referencia), 63.92M (G2 y G2-R, pesos compartidos), 93.42M (G4, segunda pasada con copia propia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp16 en `model.pth` y safetensors) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `state_dict` (`.pth`), mas `model.pth.json` con config y ajustes de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado de MiniMind. El estudio introduce variantes: G1 es el modelo plano de referencia; G2 ejecuta dos veces las capas 2-5 compartiendo pesos (dos pasadas, mismos parametros); G2-R es como G2 pero entrenado con entre 1 y 4 pasadas aleatorias; G4 realiza la segunda pasada con una copia independiente de las capas 2-5, lo que eleva el recuento a 93.42M parametros. La ruta 1 anade el bucle durante el preentrenamiento continuado y la ruta 2 lo anade sobre un modelo plano ya entrenado, justo antes del ajuste fino de tarea. Dentro de cada ruta, todos los brazos comparten datos, orden, semilla y tasa de aprendizaje.

El ajuste fino se realizo sobre tareas sinteticas en chino (seguimiento de estado y preguntas sobre personas ficticias). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El estudio se limita a una sola semilla de entrenamiento y evaluacion sobre conjunto de desarrollo, por lo que el propio autor califica los resultados de exploratorios.

## Capacidades

- Generacion de texto en chino dentro del dominio de las tareas sinteticas de ajuste (seguimiento de estado y preguntas sobre personas ficticias).
- Ejecucion configurable del bucle mediante el argumento `num_loop_iters` en el `forward()` de los brazos con bucle; por defecto usa el numero de pasadas con el que fue entrenado.
- No es un modelo de chat general: la model card lo declara explicitamente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al chino segun el campo `language` del repositorio.

## Casos de uso

- Reproduccion de la ablacion: cargar los siete checkpoints y reejecutar `scripts/eval_benchmark.py` sobre `dataset/dev2` para verificar los resultados publicados en `results/preds/`.
- Investigacion sobre reutilizacion de capas: comparar G2 (pesos compartidos) frente a G4 (copia independiente) para estudiar el equilibrio entre profundidad efectiva y recuento de parametros en modelos de menos de 100M.
- Estudio de rutas de insercion del bucle: usar las rutas 1 y 2 para analizar si anadir el bucle antes o despues del ajuste de tarea cambia el comportamiento, manteniendo datos, semilla y tasa de aprendizaje constantes.
- Docencia y divulgacion: emplear el codigo y los checkpoints como ejemplo minimo y reproducible de entrenamiento de un LLM desde cero con infraestructura modesta.
- Metodologia estadistica: reutilizar el esquema de intervalos de confianza bootstrap emparejados del estudio como plantilla para evaluar diferencias entre variantes de modelos pequenos.
- Analisis de tareas sinteticas de seguimiento de estado: usar los checkpoints como banco de pruebas controlado para medir degradacion con la longitud de la secuencia o el numero de pasadas.

## Benchmarks y rendimiento

Los unicos resultados publicados son diferencias en puntos porcentuales frente a G1 en la zona de cuello de botella prebloqueada de `dataset/dev2`, con intervalos de confianza bootstrap emparejados al 95%:

| Ruta | Comparacion | Resultado (pp) |
|---|---|---|
| 1 | G2 − G1 | −2.2 [−5.3, +0.9] |
| 1 | G2-R − G1 | +0.3 [−2.6, +3.2] |
| 2 | G2 − G1 | −0.4 [−3.2, +2.4] |
| 1 | G2 − G4 | −8.4 [−11.8, −5.2] |
| 2 | G2 − G4 | −6.4 [−9.4, −3.4] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los intervalos incluyen el cero en las comparaciones G2/G2-R frente a G1, mientras que la ventaja de G4 sobre G2 es clara y negativa para el bucle con pesos compartidos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los brazos de 63.9M parametros (unos 128 MB de pesos) y en torno a 190 MB para G4 (93.42M).
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con memoria compartida; tambien se puede ejecutar en CPU.
- No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con PyTorch y safetensors siguiendo el codigo de la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sisyloop (G1/G2) | 63.91-63.92M | no disponible | Estudio de looped transformer sobre MiniMind | Apache-2.0 | Hugging Face |
| Sisyloop (G4) | 93.42M | no disponible | Segunda pasada con copia independiente | Apache-2.0 | Hugging Face |
| MiniMind | aproximadamente 64M | no disponible | LLM diminuto entrenado desde cero | Apache-2.0 | GitHub y Hugging Face |
| SmolLM-135M | 135M | 2048 (tipico) | LLM pequeno de proposito general | Apache-2.0 | Hugging Face |

La comparacion con SmolLM u otros modelos pequenos de proposito general no es directa: Sisyloop solo esta ajustado a tareas sinteticas en chino y no aspira a uso conversacional.

## Limitaciones y advertencias

- No es un modelo de chat general; su uso fuera de las tareas sinteticas de ajuste producira resultados poco fiables.
- Entrenado y evaluado con una sola semilla y sobre conjunto de desarrollo: los resultados son exploratorios y no concluyentes.
- Idioma limitado al chino; no se documenta cobertura multilingue.
- Riesgo elevado de alucinacion fuera del dominio de las tareas sinteticas.
- Longitud de contexto no documentada, lo que impide planificar despliegues con secuencias largas.
- La licencia Apache-2.0 permite uso comercial, pero el autor solicita citar MiniMind al reutilizar los pesos.
- El codigo del modelo (`model/model_minimind.py`) vive en el repositorio GitHub, no en el repositorio de Hugging Face; es necesario clonarlo para cargar los checkpoints.
- No se ofrecen builds cuantizados ni integraciones con servidores de inferencia, por lo que el despliegue requiere trabajo adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sam666kwang/Sisyloop
- Repositorio GitHub del estudio: https://github.com/zzbcola/Sisyloop
- MiniMind (modelo base): https://github.com/jingyaogong/minimind
