# zosmaai/decision-score

## Resumen

Decision Score es, ante todo, un arnes de evaluacion para medir la calidad de las decisiones de un modelo de lenguaje, y en segundo lugar un adaptador LoRA entrenado sobre el modelo base Blackfrost-AI/Cyber-Frost-35B (una variante de Qwen4-35B-A3B, arquitectura MoE con 35.000 millones de parametros totales y unos 3.000 millones activos). Lo desarrolla el usuario zosmaai y se publica bajo licencia Apache-2.0. El problema que aborda es la falta de metricas verificables cuando se afirma que un modelo "toma buenas decisiones": el repositorio propone medir la probabilidad asignada a la opcion correcta en una tarea de eleccion multiple, junto con precision, calibracion (Brier, ECE) y simetria frente a permutaciones de opciones.

La relevancia del trabajo no esta en el adaptador, sino en el resultado negativo que documenta. El LoRA mejora notablemente las metricas dentro de su propio corpus sintetico (Decision Score de 75,32 a 90,78; precision del 66,00 % al 89,67 %) pero no mejora, e incluso empeora ligeramente, en benchmarks externos como ARC-Challenge, WinoGrande y OpenBookQA. El autor concluye que el adaptador aprendio las convenciones de etiquetado y el estilo de prompt de su propio conjunto de datos, no una habilidad general de decision.

El modelo nunca genera texto: se lee el logit en la posicion de la etiqueta de respuesta y se calcula la probabilidad de cada opcion de un solo token (A, B, etc., mas "?" para abstenerse). El adaptador ocupa 13,7 MB, con LoRA de rango 16 sobre las proyecciones q/k/v/o de todas las capas y 3,44 millones de parametros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA sobre proyecciones q/k/v/o de todas las capas |
| Parametros totales | 35.000 millones (modelo base); adaptador de 3,44 millones entrenables |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona que los checkpoints NVFP4 no se pueden entrenar en transformers en este entorno) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las proyecciones de query, key, value y output de todas las capas del modelo base Blackfrost-AI/Cyber-Frost-35B, un MoE de 35.000 millones de parametros totales con 3.000 millones activos. El entrenamiento se realizo sobre un corpus sintetico propio de 5.800 elementos distribuidos en 6 familias (logica, routing, seguridad, tool calling, aritmetica y facturacion), con etiquetas generadas mecanicamente y comprometidas en el repositorio para que los resultados sean reproducibles. El adaptador final pesa 13,7 MB y contiene 3,44 millones de parametros entrenables.

La innovacion metodologica esta en el arnes de evaluacion, no en el entrenamiento. Cada elemento se puntua con un unico forward pass leyendo los logits en la posicion de la etiqueta de respuesta, y se calculan cuatro metricas complementarias: Decision Score (100 x probabilidad media asignada a la opcion correcta), precision, Brier score y ECE de 10 bins, y simetria (el argmax debe coincidir bajo N permutaciones aleatorias de las opciones). La simetria se mide explicitamente con una linea base posicional que puntua 0,11, lo que calibra la escala antes de evaluar nada real. El autor documenta una correccion importante: la mejora inicial de +27,85 frente a la linea base bag-of-words era enganosa, porque el modelo base sin entrenar ya puntuaba 75,32; la ganancia real del adaptador es de +15,46 en Decision Score y +23,7 puntos porcentuales de precision, concentrada sobre todo en calibracion (ECE de 0,120 a 0,028).

## Capacidades

- Evaluacion de calidad de decisiones en tareas de eleccion multiple con opcion de abtencion.
- Puntuacion calibrada: probabilidad por opcion, Brier score y ECE, no solo la respuesta elegida.
- Medida de simetria frente a permutaciones de opciones para detectar sesgos posicionales.
- Razonamiento logico y de enrutamiento (familias con Decision Score de 99,91 y 96,45 respectivamente en el corpus propio).
- Evaluacion de seguridad (93,06) y de tool calling (86,49) en el corpus sintetico.
- Capacidades aritmeticas limitadas (74,11 en la familia aritmetica); el autor senala que las familias numericas multi-paso necesitan una llamada a herramienta, no mas entrenamiento.
- Procesamiento de facturas o documentos estructurados con puntuacion baja (67,92), la familia mas debil.
- Idiomas: unicamente ingles.
- No soporta generacion de texto libre: el adaptador esta disenado para leer logits, no para decodificar.

## Casos de uso

- Evaluacion de modelos de decision en produccion: el arnes permite comparar variantes de un modelo (con y sin adaptador) sobre el mismo corpus y con las mismas metricas, detectando si una mejora aparente se debe a calibracion real o a artefactos del conjunto de pruebas.
- Auditoria de calibracion: medir Brier y ECE de un modelo antes de desplegarlo en un sistema donde las probabilidades se usan para umbrales o politicas de escalado, como triaje o enrutamiento de consultas.
- Deteccion de sesgo posicional: la metrica de simetria con permutaciones aleatorias revela si un modelo aprende la posicion de la etiqueta correcta en lugar de la tarea, algo critico en sistemas de evaluacion automatica.
- Clasificacion de intenciones y enrutamiento: la familia routing del corpus (Decision Score 96,45) sugiere uso en la seleccion de la accion o el agente adecuado en un pipeline multi-agente.
- Verificacion de seguridad en respuestas: evaluar si el modelo elige de forma fiable la opcion segura ante dilemas planteados como eleccion multiple, con la opcion de abtencion como salvaguarda.
- Seleccion de herramientas en agentes: la familia toolcall (86,49) permite medir la fiabilidad con la que el modelo elige la herramienta correcta entre varias, antes de integrarlo en un agente autonomo.
- Investigacion sobre generalizacion de LoRA: el repositorio sirve como caso de estudio reproducible de como un adaptador puede sobreajustar a las convenciones de un corpus sintetico y no transferir a benchmarks externos.

## Benchmarks y rendimiento

Resultados en el corpus propio (300 elementos retenidos, 50 por familia, 2 permutaciones):

| Modelo | Decision Score | Precision | Brier | ECE | Simetria | Abtencion |
|---|---:|---:|---:|---:|---:|---:|
| Linea base bag-of-words | 62,93 | no disponible | no disponible | no disponible | 0,11 | no disponible |
| Qwen4-35B-A3B sin entrenar | 75,32 | 66,00 % | 0,4299 | 0,1200 | 0,9026 | 9,3 % |
| Con adaptador LoRA | 90,78 | 89,67 % | 0,1775 | 0,0277 | 0,89 | 3,0 % |

Resultados por familia con el adaptador: logica 99,91; routing 96,45; seguridad 93,06; toolcall 86,49; aritmetica 74,11; facturacion 67,92.

Resultados externos (200 elementos por benchmark, 2 permutaciones):

| Benchmark | Base sin entrenar | Con LoRA | Suelo aleatorio | Delta DS | Delta precision |
|---|---:|---:|---:|---:|---:|
| ARC-Challenge | 93,9 DS / 93,0 % | 91,8 DS / 90,5 % | 53,2 / 26,0 % | -2,14 | -2,50 pp |
| WinoGrande | 77,8 DS / 73,0 % | 75,8 DS / 73,5 % | 60,3 / 47,5 % | -2,07 | +0,50 pp |
| OpenBookQA | 93,3 DS / 93,0 % | 91,8 DS / 90,5 % | 54,1 / 30,5 % | -1,58 | -2,50 pp |

La calibracion externa se mueve en ambas direcciones: mejora en ARC (0,037 a 0,024) y OpenBookQA (0,063 a 0,035), pero empeora notablemente en WinoGrande (0,078 a 0,182). La simetria sube en WinoGrande (0,89 a 0,96) y baja en ARC (0,955 a 0,905).

## Requisitos de hardware

- El adaptador en si ocupa 13,7 MB, pero requiere cargar el modelo base Qwen4-35B-A3B, de 35.000 millones de parametros totales y 3.000 millones activos.
- VRAM estimada para el modelo base en precision completa: no disponible en la informacion proporcionada; en cuantizacion de 4 bits cabria en GPUs de 24 GB, aunque este dato no se confirma en la model card.
- GPU recomendadas: no disponible. El arnes menciona que las fases p4, p6, p7 y p8 requieren GPUs, sin especificar modelos.
- La fase p8 puede ejecutarse en CPU con `--skip-model` para calcular las lineas base, lo que permite reproducir los suelos sin GPU.
- Opciones de despliegue: el arnes se ejecuta mediante `./dm.sh` (install, start, status, pause, stop) con un entorno virtual y dependencias de Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion usa un unico forward pass por elemento con lectura de logits, lo que es eficiente en terminos de decodificacion (no hay generacion autoregresiva).
- Advertencia del autor: los checkpoints NVFP4 no se pueden entrenar en transformers en este entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Score (ARC-C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B sin entrenar | 35B totales / 3B activos | no disponible | 93,9 DS / 93,0 % | no disponible | via Blackfrost-AI/Cyber-Frost-35B |
| Este adaptador (LoRA) | 3,44 M entrenables | no disponible | 91,8 DS / 90,5 % | apache-2.0 | Hugging Face |
| Modelos de decision publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor declara explicitamente que no ha comparado con ningun modelo de decision publicado y que afirmar que es "mejor que X" careceria de soporte: el conjunto externo es de 600 elementos, con una sola semilla y puntuado con su propio formato de prompt, no con el protocolo oficial de cada benchmark.

## Limitaciones y advertencias

- El adaptador no mejora el rendimiento externo: en ARC-Challenge y OpenBookQA la precision baja 2,5 puntos porcentuales y en WinoGrande sube solo 0,5. Aprendio convenciones de etiquetado y estilo de prompt del corpus propio, no habilidad de decision.
- La calibracion externa empeora de forma marcada en WinoGrande (ECE de 0,078 a 0,182), lo que indica que las probabilidades del adaptador no son fiables fuera de su distribucion de entrenamiento.
- El corpus de evaluacion es sintetico y con etiquetas generadas mecanicamente; los resultados dentro de distribucion no son evidencia de capacidad general.
- El conjunto externo es pequeno (600 elementos), de una sola semilla y puntuado con un formato de prompt propio, no con el protocolo oficial de cada benchmark.
- WinoGrande es debil para todos los modelos evaluados (73 %) porque con 2 opciones mas abtencion el azar es del 33 % y la distribucion de etiquetas solo es aproximadamente 50/50.
- La opcion de abtencion se ofrece siempre, pero los benchmarks externos siempre tienen respuesta, por lo que abstenerse cuenta como error. Se aplica igual a todos los modelos, pero no es la metrica oficial de los benchmarks.
- Las familias aritmetica y de facturacion son las mas debiles (74,11 y 67,92): el adaptador no hace aritmetica y necesita llamadas a herramientas para tareas numericas multi-paso.
- Solo soporta ingles.
- El modelo nunca genera texto: cualquier caso de uso que requiera decodificacion libre queda fuera del alcance del adaptador.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Blackfrost-AI/Cyber-Frost-35B tiene su propia licencia, no detallada en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zosmaai/decision-score
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset WinoGrande: https://huggingface.co/datasets/allenai/winogrande
- Dataset OpenBookQA: https://huggingface.co/datasets/allenai/openbookqa
