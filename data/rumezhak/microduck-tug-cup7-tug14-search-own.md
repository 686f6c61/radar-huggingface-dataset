# rumezhak/microduck-tug-cup7-tug14-search-own

## Resumen

`rumezhak/microduck-tug-cup7-tug14-search-own` es una entrada para la competición Tug of War de la Microduck Arena, un simulador de robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo no es una red neuronal entrenada desde cero: es un fine-tuning de la capa de salida del modelo `DenRakEiw/microduck-songkran-duck-tug14`, que a su vez es la entrada de DenRakEiw para la copa semanal número 7 de la Arena (cierre el 18 de diciembre).

La contribución de `rumezhak` consiste en una búsqueda por estrategia evolutiva ejecutada directamente en el simulador de la Arena (runner 0.7.0), que modificó únicamente la última capa del MLP (14 x 128 pesos y 14 sesgos) y la media del normalizador de observaciones. Las tres capas ocultas y la escala de observación permanecen intactas respecto al modelo base. El resultado es un agente especializado en combates uno contra uno contra el resto de entradas de la copa 7, no en la puntuación de referencia contra el pato de referencia.

Es relevante como ejemplo de un flujo de trabajo de optimización de políticas en simulador para robótica de bajo coste (MicroDuck), y por su carácter efímero y competitivo: el modelo está diseñado exclusivamente para la simulación y el autor advierte explícitamente de que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con 3 capas ocultas y capa de salida de 14 unidades; red de política para control robótico |
| Parametros totales | no disponible (la capa de salida modificada tiene 14 x 128 pesos + 14 sesgos = 1.806 parámetros; el total de la red no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de política, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | no disponible (el modelo base no declara licencia; el autor no relicencia el trabajo de DenRakEiw) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La red es un MLP de política para el entorno MicroDuck Arena. La arquitectura concreta (dimensiones de las tres capas ocultas, función de activación, espacio de observación y de acción) corresponde al modelo base `DenRakEiw/microduck-songkran-duck-tug14`, que no se detalla en la información disponible. Lo que sí se documenta es que la capa de salida tiene 14 unidades y que la capa modificada contiene 14 x 128 pesos más 14 sesgos, lo que implica una penúltima capa de 128 dimensiones.

El entrenamiento de este fine-tuning no usó gradientes ni datasets etiquetados: se aplicó una búsqueda por estrategia evolutiva directamente en el simulador de la Arena (código del runner 0.7.0 del Space). Los candidatos disputaron combates con reglas de copa contra todas las entradas cargables de la copa 7, con mayor peso en `DenRakEiw/tug14`, `azukiq/titan-v3`, `lphatnguyen/tug-of-war-v2`, `nootxlm/tug-entry-3` y `HlibPlakhtii/quicksilver`, usando semillas nuevas en cada generación durante aproximadamente una hora. Los únicos tensores modificados respecto al `policy.onnx` original son `mlp.6.weight`, `mlp.6.bias` y `obs_normalizer._mean`; el resto conserva los valores de DenRakEiw.

## Capacidades

- Control de política para el juego Tug of War (tirar de la cuerda) en el simulador MicroDuck Arena.
- Combate uno contra uno contra otras políticas de la copa 7, con reglas de copa y cambio de lado.
- Inferencia en formato ONNX mediante la librería `microduck`.
- No soporta generación de texto, código, matemáticas, visión, audio ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de políticas en simulador: cargar el ONNX en el runner de la Microduck Arena para reproducir los combates de la copa 7 y comparar el rendimiento frente a las demás entradas con semillas nuevas.
- Investigación en optimización evolutiva de políticas: usar este modelo como caso de estudio de una búsqueda de una hora que solo reajusta la capa de salida y el normalizador, y medir el impacto de esa intervención mínima.
- Benchmarking de entradas de la Arena: emplear el modelo como oponente de referencia para medir la robustez de otras políticas de Tug of War en combates con reglas de copa.
- Análisis de sobreajuste a un campo concreto: comparar el rendimiento contra las entradas de la copa 7 (por ejemplo, 89-52-59 frente a `tug14`) con el rendimiento contra el pato de referencia (puntuación de 132,31 cm frente a 137,51 cm del base), para estudiar el coste de especializarse en rivales concretos.
- Docencia y divulgación sobre robótica simulada: ilustrar cómo se estructura un agente de política en ONNX y cómo se integra en un simulador de competición sin necesidad de hardware.
- Reproducibilidad de competiciones: conservar el archivo como instantánea de las entradas de la copa 7 a 18 de diciembre, útil para recalcular el cuadro y el bracket simulado (73,2 % de victorias estimadas).
- No es adecuado para despliegue en robot físico MicroDuck ni para tareas fuera del simulador de la Arena.

## Benchmarks y rendimiento

Resultados medidos por el autor con el runner de la Arena, reglas de copa, 200 combates por oponente con semillas nuevas y cambio de lado (victorias-derrotas-sin resultado):

| Oponente (entrada copa 7) | Este modelo |
|---|---|
| DenRakEiw (`tug14`) | 89-52-59 |
| GinDuck | 187-1-12 |
| azukiq | 154-34-12 |
| nootxlm | 165-13-22 |
| lphatnguyen | 157-18-25 |
| HlibPlakhtii | 153-24-23 |
| suraj-phanindra | 155-0-45 |
| SSH111111 | 163-1-36 |
| greecree | 186-10-4 |
| ctcheung | 134-0-66 |
| jrubiosainz | 152-0-48 |
| AndoShy | 198-2-0 |

Agregado contra los otros 27 participantes: 5080-7-313. Puntuación de referencia (rating) de 132,31 cm, con valores por semilla de 131,392; 135,606; 120,017; 132,491 y 142,034 cm en las semillas 1 a 5. El `tug14` sin modificar obtiene 137,51 cm. En una simulación del sorteo y el cuadro de la copa a partir de estos combates, el modelo gana la copa aproximadamente el 73,2 % de las veces, cifra estimada sobre una muestra finita y válida solo para los archivos tal como estaban el 18 de diciembre por la tarde.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son un ONNX de un MLP pequeño (la capa modificada tiene 1.806 parámetros), por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para el runner de la Arena.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: librería `microduck` con el runner de la Microduck Arena (versión 0.7.0 del Space); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rumezhak/microduck-tug-cup7-tug14-search-own` | MLP ONNX (fine-tuning de capa de salida) | no disponible (capa modificada: 1.806) | no aplica | Rating 132,31 cm; 5080-7-313 agregado | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | MLP ONNX (base) | no disponible | no aplica | Rating 137,51 cm; 89-52-59 frente a este modelo | no disponible | Hugging Face |
| `azukiq/titan-v3` | Política de la Arena | no disponible | no aplica | 154-34-12 frente a este modelo | no disponible | Hugging Face |
| `lphatnguyen/tug-of-war-v2` | Política de la Arena | no disponible | no aplica | 157-18-25 frente a este modelo | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: la búsqueda evolutiva ajustó la capa de salida contra archivos públicos concretos de la copa 7; frente a un oponente que no haya visto puede no ser mejor que `tug14`.
- La puntuación de referencia contra el pato de referencia empeora en 5 cm respecto al modelo base (132,31 cm frente a 137,51 cm), porque el ajuste se orientó a combates uno contra uno y no a la prueba de referencia.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero el rendimiento medido depende de las semillas y de los archivos concretos; las cifras de victoria del 73,2 % son una estimación de muestra finita y quedarán obsoletas si las entradas cambian antes del cierre de la copa.
- Limitación de uso: solo simulación; el autor indica explícitamente que no debe cargarse en un MicroDuck físico.
- Restricciones de licencia: el modelo base `DenRakEiw/microduck-songkran-duck-tug14` no declara licencia ni incluye archivo de licencia en el Hub a 18 de diciembre de 2026; el autor no relicencia el trabajo de DenRakEiw y no pidió permiso antes de publicar la entrada, ofreciéndose a retirarla si el autor original objeta. El uso comercial queda, por tanto, sin marco claro.
- Caveat de producción: el modelo está pensado para una competición semanal concreta y no para despliegue en producción; su valor fuera de la Arena es limitado.
- El autor declara que la entrada fue construida y medida por un asistente de IA.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Archivo `NOTICE` del repositorio (detalle de tensores modificados): disponible en el propio repositorio de Hugging Face.
