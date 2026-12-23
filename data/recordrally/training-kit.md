# recordrally/training-kit

## Resumen

`recordrally/training-kit` no es un modelo de lenguaje, sino un kit de entrenamiento publicado como notebook de Jupyter que permite ajustar el modelo Qwen3-4B (4.000 millones de parametros) mediante SFT y GRPO sobre tres juegos de decision: `castles` (reparto de 100 soldados entre diez castillos), `word-vault` (seleccion de tres palabras de 25) y `robot-vacuum` (generacion de un programa de hasta 24 letras para un robot aspirador). El objetivo es demostrar un ciclo completo de aprendizaje por refuerzo en una GPU T4 gratuita de Colab en unos 15 minutos, mostrando la puntuacion antes y despues del entrenamiento.

El kit incluye el notebook `train_and_enter.ipynb`, el modulo `record_rally_eval.py` (reglas, prompts y puntuacion de los tres juegos, solo requiere Python 3.9) y `practice_boards.json` con 800 tableros para `word-vault`, de los cuales 64 bajo la clave `exam` contienen temas ausentes en el conjunto de practica. La licencia es MIT, mientras que el modelo base Qwen3-4B se distribuye bajo Apache 2.0.

Es relevante ahora porque ofrece un ejemplo reproducible y de bajo coste de GRPO (Group Relative Policy Optimization) aplicado a tareas verificables, un patron cada vez mas usado para entrenar modelos pequenos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el kit no define arquitectura propia; entrena Qwen3-4B) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (kit); Apache 2.0 (modelo base Qwen3-4B) |
| Formato de pesos | No disponible (el kit no publica pesos; el notebook genera el modelo ajustado) |

## Arquitectura y entrenamiento

El kit no entrena un modelo desde cero, sino que ajusta Qwen3-4B en tres fases descritas en la model card: primero una busqueda sin modelo encuentra buenas respuestas a 480 problemas de practica; despues el modelo aprende a copiar esas respuestas mediante SFT; finalmente el modelo responde a los problemas de practica por si mismo ocho veces cada uno y aprende de sus propias puntuaciones mediante GRPO. El pipeline se ejecuta en una GPU T4 de Colab en aproximadamente 15 minutos.

La innovacion practica del kit es el modulo de evaluacion `record_rally_eval.py`, que define reglas, prompts y funcion de puntuacion para los tres juegos, permitiendo calcular recompensas verificables sin dependencias externas (solo Python 3.9). El ejemplo de la model card muestra como generar un problema de `castles`, construir 40 rivales con `rr.house(...)`, validar la respuesta con `rr.check(...)` y obtener una puntuacion en porcentaje de batallas ganadas con `rr.score(...)`.

## Capacidades

- Entrenamiento supervisado (SFT) y por refuerzo con GRPO sobre Qwen3-4B.
- Evaluacion reproducible de tres juegos de decision con funciones de puntuacion deterministas.
- Generacion de problemas sinteticos y rivales para `castles` y `word-vault`.
- Conjunto de practica de 800 tableros para `word-vault`, con 64 tableros de examen con temas no vistos en practica.
- Ejecucion en GPU gratuita de Colab (T4) en torno a 15 minutos.
- Envio opcional de la respuesta al problema semanal solo si el usuario marca una casilla.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Aprendizaje de GRPO en entornos gratuitos: usar el notebook como plantilla para experimentar con refuerzo por grupo en una T4 de Colab sin infraestructura propia, comparando la puntuacion del modelo antes y despues del ajuste.
- Docencia e introduccion al RLHF/GRPO: el kit muestra de forma completa las fases de busqueda, SFT y GRPO con recompensas verificables, adecuado para talleres y cursos practicos.
- Evaluacion de modelos en juegos de estrategia: `castles` permite medir la capacidad de un modelo de repartir recursos frente a 40 rivales generados, con una metrica clara en porcentaje de batallas ganadas.
- Generacion de programas para agentes simples: `robot-vacuum` evalua la produccion de un programa de hasta 24 letras, util como banco de pruebas para tareas de planificacion simbolica.
- Investigacion de generalizacion: los 64 tableros de examen de `word-vault` con temas ausentes en practica permiten medir si el ajuste con GRPO generaliza o memoriza.
- Comparacion rapida de metodos de ajuste: al fijar el modelo base (Qwen3-4B) y las funciones de puntuacion, el kit sirve para comparar variantes de SFT y GRPO de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el notebook muestra la puntuacion antes y despues del entrenamiento en los tres juegos, sin cifras concretas.

## Requisitos de hardware

- GPU T4 de Colab gratuita: requisito documentado por el autor para ejecutar el notebook completo en unos 15 minutos.
- VRAM estimada para inferencia de Qwen3-4B: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor solo menciona T4 de Colab.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `recordrally/training-kit` | 4.000 millones (base Qwen3-4B) | No disponible | No disponible | MIT (kit) / Apache 2.0 (base) | Hugging Face, 0 descargas, 0 likes |
| Qwen3-4B | 4.000 millones | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros kits de GRPO | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con Qwen3-4B, el modelo base que el kit ajusta. No se dispone de datos sobre kits de entrenamiento alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no publica pesos de un modelo entrenado: es un kit de entrenamiento, no un modelo listo para inferencia.
- No se especifican idiomas soportados ni longitud de contexto; cualquier uso en produccion requiere consultar la ficha de Qwen3-4B.
- Los tres juegos son entornos sinteticos y acotados; el rendimiento en ellos no garantiza generalizacion a tareas reales.
- La puntuacion de `word-vault` puede verse afectada por memorizacion de los 800 tableros de practica; los 64 tableros de examen con temas no vistos son la unica salvaguarda documentada.
- El envio del problema semanal es opcional y solo se realiza si el usuario marca la casilla correspondiente; conviene revisar el notebook antes de ejecutarlo.
- La licencia MIT del kit no cubre el modelo base, que tiene su propia licencia Apache 2.0.
- No hay informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/recordrally/training-kit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Notebook en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/recordrally/training-kit/blob/main/train_and_enter.ipynb
- Archivo `train_and_enter.ipynb`: https://huggingface.co/recordrally/training-kit/blob/main/train_and_enter.ipynb
- Archivo `record_rally_eval.py`: https://huggingface.co/recordrally/training-kit/blob/main/record_rally_eval.py
- Archivo `practice_boards.json`: https://huggingface.co/recordrally/training-kit/blob/main/practice_boards.json
