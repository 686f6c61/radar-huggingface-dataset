# sirish27/earlyink

## Resumen

EarlyInk es un modelo de dibujo de bocetos a linea que genera trazos vectoriales a partir de una frase en ingles, desarrollado por Sirish Sekhar. Se trata de una adaptacion del modelo PenGPT de Sam Greydanus (54 millones de parametros), afinada mediante aprendizaje por refuerzo con GRPO para optimizar dos objetivos: que el dibujo sea reconocible y que las partes distintivas del objeto aparezcan primero, de modo que un observador pueda adivinar que se esta dibujando antes de completarlo.

La motivacion es el orden de los trazos: los modelos de dibujo convencionales optimizan el resultado final, pero no la legibilidad progresiva. EarlyInk recompensa explicitamente el reconocimiento temprano (70 % del peso) y la calidad del dibujo (30 %), con un juez de reconocimiento temprano y un juez de calidad basado en caracteristicas de DINOv2-small. El entrenamiento completo se ejecuto en 1.916 pasos, en 11 horas sobre una unica GPU Kaggle T4.

El modelo se publica bajo licencia Apache-2.0, con pesos en el formato de checkpoint de PenGPT (`earlyink.pt`), un repositorio de 0,5 GB que incluye pesos, jueces, codigo de entorno y de entrenamiento, y los 1.725 dibujos del banco de pruebas. Esta es la version 2; la version 1 sigue disponible bajo la etiqueta `v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autoregresivo de generacion de trazos de PenGPT (transformer, detalle completo no disponible) |
| Parametros totales | 54 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en punto flotante, formato nativo de PenGPT) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint de PenGPT (`earlyink.pt`) |
| Tamano del repositorio | 0,5 GB |
| Pipeline | reinforcement-learning |
| Datos de entrenamiento | Subconjunto de Google Quick, Draw! (300 objetos de entrenamiento, 45 reservados) |

## Arquitectura y entrenamiento

EarlyInk parte de los pesos publicados de PenGPT, un modelo de 54 millones de parametros que genera dibujos de estilo Quick, Draw! trazo a trazo a partir de una instruccion textual. Sobre esa base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) con un peso KL de 0,02 hacia el modelo original, tasa de aprendizaje de 5e-5, guidance 2 y temperatura 0,6. Cada paso de entrenamiento muestrea 8 objetos y 8 dibujos por objeto, durante un total de 1.916 pasos.

La funcion de recompensa combina dos componentes. El 70 % corresponde al reconocimiento temprano, calculado como `0,7 x early + 0,3 x final` a partir de la probabilidad que asigna el juez R al objeto correcto sobre el dibujo incompleto y el terminado. El 30 % restante mide la calidad del dibujo: la probabilidad de que el juez Q (una capa lineal sobre caracteristicas de DINOv2-small, entrenada con unas 2.400 parejas de dibujos de PenGPT evaluadas por Claude) prefiera ese dibujo frente a otros del mismo objeto. El juez E, una red distinta y de mayor tamano entrenada con un conjunto separado de garabatos humanos, se usa solo para la evaluacion del banco de pruebas. Los datos de entrenamiento son 300 objetos del conjunto Quick, Draw! de Google, con 45 objetos reservados fuera del RL.

## Capacidades

- Generacion de bocetos a linea de estilo Quick, Draw! a partir de una frase en ingles ("a horse", "a bicycle"), produciendo secuencias de trazos vectoriales.
- Ordenacion de trazos orientada a la legibilidad progresiva: el modelo prioriza los elementos distintivos del objeto para facilitar el reconocimiento temprano.
- Salida en formato SVG mediante el script `draw.py` del repositorio.
- Generacion de multiples variantes por prompt (parametro `--n`) y soporte de un modo de evaluacion progresiva (`rollout.py`) que muestra la prediccion del juez a medida que se completa el dibujo.
- Funciona con 345 prompts de referencia sin descargar componentes adicionales; para otros prompts descarga el codificador de texto de PenGPT (374 MB).
- No dispone de soporte documentado de tool calling, agentes, vision de entrada, audio, razonamiento multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de iconos e ilustraciones rapidas a partir de una frase: el modelo produce SVG vectoriales directamente, utiles como borradores o placeholders en interfaces y documentacion.
- Demostraciones interactivas de dibujo progresivo: el modo `rollout.py` permite mostrar el proceso de dibujo acompanado de la prediccion del juez, adecuado para demos de investigacion o visualizaciones didacticas sobre RL.
- Investigacion en aprendizaje por refuerzo aplicado a generacion: el repositorio incluye el entorno RL completo (`env/`), el bucle GRPO (`train/grpo.py`) y los tres jueces con su codigo de entrenamiento, lo que facilita reproducir o extender el experimento.
- Estudio de recompensas basadas en modelos juez: la model card documenta de forma explicita el diseno de la recompensa, sus pesos y sus limitaciones, lo que lo convierte en un caso de estudio para disenar funciones de recompensa en tareas generativas.
- Generacion de conjuntos de bocetos sinteticos etiquetados: las salidas trazo a trazo y el banco de pruebas de 1.725 dibujos pueden servir como datos para tareas de reconocimiento de bocetos o para analizar orden de trazos.
- Prototipado en recursos muy limitados: el entrenamiento completo cupo en una GPU Kaggle T4 en 11 horas, por lo que el flujo de ajuste fino es viable en entornos educativos o de bajo presupuesto.

## Benchmarks y rendimiento

Resultados publicados por el autor. Se evaluaron 345 objetos, cada uno dibujado 5 veces. El reconocimiento temprano se mide cortando los dibujos cada 25 puntos entre 0 y 1.200 unidades de tinta y pidiendo al juez que adivine en cada corte.

| Metrica | PenGPT (estilo Quick Draw) | Version 1 | Version 2 |
|---|---:|---:|---:|
| Claude lo prefiere frente al dibujo de PenGPT | – | – | 82 % (86 % en objetos reservados) |
| Dibujo terminado nombrado correctamente | 91,1 % | 94,0 % | 96,1 % |
| Dibujo terminado nombrado correctamente por CLIP | 52,3 % | 55,1 % | 59,4 % |
| Reconocimiento temprano (media sobre los 25 puntos) | 0,611 | 0,676 | 0,691 |
| Reconocimiento temprano en 45 objetos reservados | 0,614 | 0,647 | 0,646 |
| Tinta necesaria antes de que el juez acierte y se mantenga (mediana) | 500 | 350 | 300 |
| Tinta mediana por dibujo | 923 | 868 | 967 |
| Similitud entre dibujos del mismo objeto (menor es mejor) | 0,835 | 0,873 | 0,890 |

El reconocimiento temprano aumento 0,080 respecto a PenGPT (IC 95 % de 0,068 a 0,093; 265 objetos mejores, 69 peores) y 0,032 en objetos reservados (IC 95 % de 0,001 a 0,063). Los intervalos se obtuvieron por bootstrap sobre objetos y proceden de una unica ejecucion de entrenamiento. La comparacion de preferencia se midio con 680 parejas, cada una vista dos veces con los lados intercambiados; se contabilizaron las 550 en las que el juez mantuvo su respuesta.

## Requisitos de hardware

- Inferencia: el modelo tiene 54 millones de parametros, por lo que el peso en memoria es del orden de cientos de MB; no hay cifras oficiales de VRAM publicadas.
- GPU recomendadas: cualquiera con suficiente memoria para 54 millones de parametros; el autor entreno con una unica Kaggle T4, lo que indica que el flujo completo cabe en una GPU consumer o de gama de entrada.
- Escritorio: los comandos de puntuacion (`eval/bench.py`) se ejecutan sin GPU sobre los dibujos guardados; la generacion de nuevos dibujos con el codificador de texto requiere descargar 374 MB adicionales.
- Despliegue: el repositorio proporciona scripts propios (`draw.py`, `rollout.py`, `eval/bench.py`) y depende de PenGPT como biblioteca. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (los pesos no estan en formatos GGUF ni safetensors estandar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EarlyInk v2 | 54 M | No disponible | Reconocimiento temprano 0,691; terminado 96,1 % | Apache-2.0 | Hugging Face (`sirish27/earlyink`) |
| EarlyInk v1 | 54 M | No disponible | Reconocimiento temprano 0,676; terminado 94,0 % | Apache-2.0 | Misma ficha, etiqueta `v1` |
| PenGPT (estilo Quick Draw) | 54 M | No disponible | Reconocimiento temprano 0,611; terminado 91,1 % | Apache-2.0 | GitHub de greydanus/pengpt |

El resto de modelos de generacion de bocetos comparables: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Diversidad limitada: los dibujos de un mismo objeto se parecen demasiado entre si, y la similitud empeoro tras el entrenamiento RL (0,835 en PenGPT frente a 0,890 en la version 2).
- Generalizacion: la mejora en objetos reservados fuera del RL es mucho menor que en los objetos de entrenamiento (0,032 frente a 0,080).
- Regresiones: algunos objetos empeoraron. La cocina ("stove") bajo de 0,50 a 0,25 en reconocimiento temprano y "animal migration" de 0,89 a 0,64.
- Recompensa de calidad debil: en objetos reservados, el juez Q coincidio con la eleccion de Claude el 66 % de las veces, sin mejor resultado que escoger simplemente el dibujo con mas tinta.
- Posible sesgo de "dialecto del juez": los jueces R y E aprendieron de garabatos de Quick, Draw!, por lo que dibujar como esos jugadores favorece la puntuacion; parte de la mejora puede reflejar ese sesgo.
- La particion "reservada" solo lo esta respecto al RL: los datos originales de PenGPT incluyen Quick, Draw!, por lo que el modelo base pudo haber visto esos objetos.
- La evaluacion de preferencia con Claude no es completamente independiente: sus elecciones anteriores entrenaron la recompensa de calidad, y ninguna persona ha valorado los dibujos todavia.
- Solo ingles: las instrucciones en otros idiomas no estan soportadas y no se ha evaluado su comportamiento.
- Riesgo de alucinacion y de objetos fuera de dominio: existe un banco de 345 prompts de referencia; para el resto se depende del codificador de texto de PenGPT, y el comportamiento con objetos atipicos no esta documentado.
- Licencia: Apache-2.0 permite uso comercial, pero los jueces derivan de Quick, Draw! (CC BY 4.0) y DINOv2-small (Apache-2.0); conviene revisar el cumplimiento de atribucion de datos si se redistribuyen los jueces.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/sirish27/earlyink
- PenGPT (codigo y pesos base): https://github.com/greydanus/pengpt
- Paper de PenGPT: https://arxiv.org/abs/2611.38036
- Conjunto de datos Quick, Draw! de Google: https://github.com/googlecreativelab/quickdraw-dataset
- Etiqueta de la version 1: https://huggingface.co/sirish27/earlyink (etiqueta `v1`)
