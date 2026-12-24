# sirish27/earlyink

## Resumen

EarlyInk es un modelo de generacion de dibujos por trazos (stroke-by-stroke) de 54 millones de parametros, desarrollado por Sirish Sekhar a partir de los pesos de PenGPT (Sam Greydanus). El modelo recibe una frase en ingles, como "a bicycle", y produce un dibujo secuencia a secuencia de trazos. Su particularidad es que ha sido ajustado con aprendizaje por refuerzo (GRPO) para que un clasificador de imagen reconozca el objeto lo antes posible, es decir, con la menor cantidad de tinta posible, de forma analoga a una partida de Pictionary.

El ajuste emplea una recompensa que pondera 0,7 veces la probabilidad del juez en el tramo inicial del dibujo y 0,3 veces la probabilidad sobre el dibujo terminado. El entrenamiento se realizo en 542 pasos, en 3 horas sobre una unica GPU Kaggle T4, con 300 objetos de entrenamiento y 45 reservados para evaluacion. El resultado reportado es una mejora en el reconocimiento temprano de 0,611 a 0,676 y una reduccion de la tinta mediana necesaria para ser reconocido de 500 a 350 unidades.

Es relevante porque demuestra que tecnicas de RL (GRPO) aplicadas a un modelo generativo pequeno de dominio especifico producen mejoras medibles en una metrica de interaccion (velocidad de reconocimiento), al tiempo que documenta de forma explicita los efectos secundarios del ajuste, como la perdida de variedad o el deterioro en objetos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autoregresivo de generacion de trazos heredado de PenGPT (arquitectura transformer, segun el paper de referencia; no se detalla en la informacion disponible) |
| Parametros totales | 54 millones (modelo base PenGPT); los pesos ajustados se distribuyen como `earlyink.pt` |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) para los prompts de texto |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`earlyink.pt`), en el formato de checkpoint de PenGPT; no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

EarlyInk parte de PenGPT, un modelo de dibujo de 54 millones de parametros que genera trazos de forma secuencial condicionado por una codificacion de texto. Sobre esos pesos originales se aplica un ajuste fino con GRPO (Group Relative Policy Optimization): en cada paso se muestrean 8 objetos con 8 dibujos por objeto, con un peso KL de 0,02 hacia el modelo PenGPT original, tasa de aprendizaje de 5e-5, guidance de 2 y temperatura de 0,6.

La recompensa combina `0,7 x early + 0,3 x final`, donde *early* es la probabilidad media que asigna el juez R al objeto correcto a lo largo de una escalera de tinta y *final* es esa misma probabilidad sobre el dibujo terminado. No interviene ningun modelo de lenguaje en la recompensa. El juez R (recompensa) y el juez E (evaluacion) son clasificadores de imagen entrenados sobre el dataset Quick, Draw! de Google; el juez E es una red distinta y de mayor tamano, entrenada con un conjunto separado de garabatos humanos. Como tercera opinion se emplea CLIP, no entrenado con esos datos.

En cuanto a los datos, los jueces se entrenan con Google Quick, Draw! (CC BY 4.0), y PenGPT original ya incluia Quick, Draw! en su entrenamiento, por lo que los objetos reservados en RL pueden haber sido vistos por el modelo base. El reparto de prompts es de 300 objetos para entrenamiento y 45 para evaluacion (lista en `dataset/heldout.txt`).

## Capacidades

- Generacion de dibujos vectoriales por trazos a partir de un prompt de texto en ingles, con salida exportable a SVG.
- Optimizacion para reconocimiento temprano: el dibujo se vuelve identificable con menos tinta que en el modelo base.
- Generacion de multiples variantes por prompt (por ejemplo, `--n 4` produce cuatro dibujos distintos).
- Evaluacion reproducible integrada: scripts para ejecutar el juez mientras se dibuja y para recalcular la tabla de resultados a partir de los dibujos guardados.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes y audio: no disponibles (el modelo es exclusivamente generador de trazos).
- Capacidades multilingues: limitadas al ingles como idioma de prompt; no se documenta soporte de otros idiomas.

## Casos de uso

- Generacion de iconos e ilustraciones rapidas: el modelo produce un SVG a partir de una frase en ingles, util para prototipado de interfaces o marcadores de mapa con un flujo simple de un comando.
- Evaluacion de tecnicas de RL en modelos generativos pequenos: el repositorio incluye entorno, bucle de entrenamiento GRPO, jueces y benchmark completo, lo que permite reproducir y comparar experimentos sobre una unica GPU T4 en pocas horas.
- Demostraciones de reconocimiento progresivo: el script `rollout.py` muestra al juez adivinando el objeto a medida que cae la tinta, lo que sirve para ilustrar conceptos de RL con recompensa intermedia en docencia o presentaciones.
- Investigacion sobre anotacion asistida de esbozos: un modelo que dibuja de forma reconocible con pocos trazos puede servir de base para generar plantillas de croquis que un usuario complete.
- Benchmark de fidelidad perceptual: el pipeline incluye evaluacion con CLIP y con un juez entrenado en garabatos humanos, util para medir fidelidad semantica de dibujos generados.
- Generacion de datos sinteticos de trazos en ingles: los dibujos en formato SVG y los `submissions/` con 1.725 dibujos por columna de la tabla pueden reutilizarse como conjunto de datos para entrenar clasificadores o modelos de dibujo.
- Experimentos de comparacion de recompensas (early vs final): el codigo permite sustituir o rebalancear la recompensa para estudiar el efecto sobre varianza, detalle y reconocimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor con 345 objetos, 5 dibujos por objeto, cortados en 25 puntos de tinta entre 0 y 1.200 unidades, evaluados por el juez E (distinto del juez de recompensa):

| Metrica | PenGPT (estilo Quick Draw) | EarlyInk |
|---|---:|---:|
| Reconocimiento temprano (media sobre 25 puntos) | 0,611 | **0,676** |
| Reconocimiento temprano en 45 objetos nunca usados en RL | 0,614 | **0,647** |
| Tinta mediana necesaria para acierto persistente | 500 | **350** |
| Dibujo terminado nombrado correctamente | 91,1 % | **94,0 %** |
| Dibujo terminado nombrado correctamente por CLIP | 52,3 % | **55,1 %** |
| Semejanza entre dibujos de un mismo objeto (menor es mejor) | **0,835** | 0,873 |

Ganancia global de +0,065 (IC del 95 %: +0,053 a +0,077; 252 objetos mejor, 76 peor) y +0,033 en objetos no usados en RL (IC del 95 %: +0,005 a +0,060; 27 mejor, 15 peor). Los intervalos son bootstrap sobre objetos y proceden de una unica ejecucion de entrenamiento. No se publican resultados en benchmarks estandar tipo MMLU, HumanEval o GSM8K, dado que el modelo no esta orientado a tareas de texto.

## Requisitos de hardware

- Inferencia: el autor afirma que los comandos de puntuacion usan los dibujos guardados y no necesitan GPU; la generacion con `draw.py` es susceptible de ejecutarse en CPU o en una GPU consumer, aunque no se publican cifras de VRAM.
- VRAM estimada: inferior a 1 GB en precision completa para un modelo de 54 millones de parametros, sin contar el codificador de texto de PenGPT (374 MB) que se descarga al usar prompts fuera de los 345 del benchmark.
- GPU recomendadas: entrenamiento verificado en una Kaggle T4 (16 GB) en 3 horas y 542 pasos; para inferencia basta una GPU consumer o CPU.
- Cabe en GPU consumer: si; el entrenamiento documentado cabe en una T4 gratuita.
- Despliegue: el repositorio usa PyTorch y scripts propios (`draw.py`, `rollout.py`, `eval/bench.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles explicitamente; como referencia, el entrenamiento completo de 542 pasos con 8 objetos por 8 dibujos por paso se ejecuto en 3 horas en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EarlyInk | 54 M | No disponible | Reconocimiento temprano 0,676; tinta mediana 350 | Apache-2.0 | Hugging Face (pesos `earlyink.pt`) y repo de terceros |
| PenGPT (Quick Draw) | 54 M | No disponible | Reconocimiento temprano 0,611; tinta mediana 500 | Apache-2.0 | Repositorio GitHub de PenGPT |
| PenGPT (base original) | 54 M | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Repositorio GitHub de PenGPT |

No se han identificado en la informacion disponible otros modelos comparables de generacion de trazos ajustados por RL; la comparativa se limita a PenGPT, que es el propio modelo base.

## Limitaciones y advertencias

- Los dibujos son mas simples: el juez ve una imagen de 64 pixeles, por lo que el modelo aprendio que el detalle no compensa. La tinta mediana cayo de 923 a 868.
- Menor variedad entre dibujos de un mismo objeto (semejanza 0,873 frente a 0,835), pese al penalty KL introducido para evitarlo.
- Deterioro en objetos concretos: la estufa ("stove") bajo de aproximadamente 0,50 a 0,10 porque el modelo ahora dibuja primero el contorno.
- Parte de la mejora puede deberse a "dialecto del juez": los jueces R y E se entrenaron con garabatos de Quick, Draw!, de modo que imitar ese estilo infla la puntuacion. CLIP mejora menos (52,3 % a 55,1 %), lo que respalda esa cautela.
- Los objetos "reservados" solo lo estan respecto al RL; los datos originales de entrenamiento de PenGPT incluyen Quick, Draw!, por lo que el modelo base pudo haber visto esos objetos.
- Los resultados proceden de una unica ejecucion de entrenamiento; la puntuacion seguia subiendo cuando se agoto el tiempo de computo.
- Riesgo de sobreajuste al juez de recompensa: optimizar contra un clasificador concreto puede degradar el rendimiento ante evaluadores distintos.
- Idioma: prompts solo en ingles; no se documenta comportamiento con otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero el dataset Quick, Draw! de los jueces tiene licencia CC BY 4.0 y exige atribucion; el modelo reutiliza pesos de PenGPT (Apache-2.0) y debe conservarse la atribucion a Sam Greydanus.
- No apto para tareas de texto, codigo, razonamiento o vision; es exclusivamente un generador de trazos.

## Enlaces

- Hugging Face: https://huggingface.co/sirish27/earlyink
- Repositorio PenGPT: https://github.com/greydanus/pengpt
- Paper de PenGPT: https://arxiv.org/abs/2611.38036
- Dataset Quick, Draw!: https://github.com/googlecreativelab/quickdraw-dataset
- Lista de objetos reservados (en el repo del modelo): `dataset/heldout.txt`
- Comandos de reproduccion (en la model card): `hf download sirish27/earlyink --local-dir earlyink`, `python draw.py "a bicycle" --n 4 --out bicycle.svg`, `python rollout.py trumpet`, `python eval/bench.py file submissions/earlyink.npz earlyink`
