# ratrektlabs/robot-rsi-qwen3.5-4b-lora

## Resumen

`robot-rsi-qwen3.5-4b-lora` es un adaptador LoRA (rank 16) para el modelo Qwen3.5-4B en su versión cuantizada a 4 bits para MLX (`mlx-community/Qwen3.5-4B-4bit`), desarrollado por ratrektlabs. El adaptador está especializado en una tarea muy concreta: proponer el siguiente cambio de parámetros en robots simulados que aprenden a caminar, a partir del estado del robot y su historial de pruebas. La salida típica es un objeto JSON corto con parámetros como `{"ph_rl": 120, "ph_rr": 120}`.

El entrenamiento sigue un esquema de auto-mejora iterativa (RSI, recursive self-improvement): el modelo genera propuestas, el simulador las evalúa y solo se conservan las que mejoran la puntuación, que se usan para entrenar el LoRA. El resultado declarado es una mejora de 8,65x frente al modelo sin entrenar en tareas nuevas, aunque el propio autor advierte que no supera de forma clara a una línea base de "suerte con la misma memoria" (1,04x, intervalo 0,8x-1,4x).

Es relevante como experimento reproducible de auto-mejora con pocos datos (808 victorias seleccionadas de 5.278 propuestas) y entrenamiento en hardware de consumo (unas 2 horas en un M1 Max). No es un modelo de robótica general: está hecho para un único formato de prompt y un único simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B base) con adaptador LoRA; inferencia via MLX |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene ~4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); el adaptador se distribuye sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos MLX (libreria `mlx`, repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mlx-community/Qwen3.5-4B-4bit`, un transformer denso de Qwen cuantizado a 4 bits para ejecutar en Apple Silicon mediante MLX. El LoRA tiene rango 16, escala 10, dropout 0,05 y se aplica a las últimas 16 capas del modelo base. La optimización usó AdamW con tasa 5e-5, batch de 4 y 2 épocas (368 pasos, unas 2 horas en un M1 Max). El 10% de las ejecuciones se reservó como validación y su pérdida bajó de 1,11 a 0,54.

El entrenamiento se hizo en dos rondas. Primero se recogieron 5.278 cambios propuestos por el modelo en experimentos previos y se filtraron los 527 que aumentaron `log2(score + 10)` en al menos 0,1; con ellos se entrenó un primer LoRA. Ese modelo practicó sobre 12 tareas antiguas generando 1.698 ensayos nuevos, y el LoRA final se entrenó con las 808 victorias acumuladas. El autor indica que no se usó salida de ningún otro modelo de IA para entrenar y que no hubo RLHF/DPO en el sentido habitual, sino selección de trayectorias por puntuación del simulador.

## Capacidades

- Generación de texto breve y estructurado (propuestas de cambio de parámetros en JSON) condicionada al estado del robot y su historial de pruebas.
- Razonamiento de búsqueda sobre un espacio de parámetros pequeño: aprende a proponer cambios pequeños y válidos en lugar de modificar muchas variables a la vez.
- Uso restringido a un formato de prompt concreto, definido en `example_prompt.txt`.
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidad de agente multistep general.
- Capacidad multilingüe limitada al inglés.
- Capacidad especial: el autor detecta que el modelo aprendió a concentrarse en cambios de sincronización de patas (80% de sus ganancias tras el entrenamiento, frente al 18% antes), un sesgo aprendido no planificado.

## Casos de uso

- Búsqueda de parámetros en simulación robótica: dado el estado del robot y el historial de ensayos, el adaptador propone el siguiente cambio y el simulador lo evalúa; es el escenario para el que fue entrenado.
- Reproducción del experimento RSI: usar el modelo para generar propuestas, filtrar las que mejoran `log2(score + 10)` y entrenar nuevas rondas de LoRA, replicando el bucle de auto-mejora descrito por el autor.
- Investigación sobre sobreajuste de formato: comparar un modelo afinado con su base y con una línea base de "suerte con la misma memoria" para estudiar cuánto de la mejora proviene del modelo y cuánto de la selección de datos.
- Enseñanza de fine-tuning con MLX: ejemplo pequeño y reproducible (repositorio de 0,1 GB, entrenamiento de 2 horas en Apple Silicon) para demostrar el flujo completo con LoRA en hardware de consumo.
- Exploración de optimización de controladores en entornos simulados: sustituir o complementar un bucle de búsqueda aleatoria por un proponente entrenado, con el control de coste que permite la cuantización a 4 bits.
- Auditoría de procesos de auto-mejora: el conjunto de datos `ratrektlabs/robot-rsi-trials` y las métricas publicadas permiten verificar sesgos como la preferencia por cambios de temporización de patas.
- Prototipado de pipelines de evaluación con múltiples semillas: usar el marco de 4 tareas nuevas y 10 semillas por arm como plantilla para medir propuestas generadas por un LLM.

## Benchmarks y rendimiento

El autor publica resultados propios en 4 tareas nuevas, 10 semillas por arm y como máximo 37 robots por ejecución. La "puntuación típica" se expresa respecto a la búsqueda aleatoria (1,00x = media de búsqueda aleatoria, aunque la búsqueda aleatoria figura con 0,78x porque la métrica típica es media geométrica y la referencia media aritmética).

| Arm | Puntuacion tipica | Robots que superan el mejor acumulado |
|---|---|---|
| Modelo sin entrenar | 0,30x | 9,7% |
| Busqueda aleatoria | 0,78x | 16,2% |
| Control (entrenado con ensayos sin mirar la puntuacion) | 1,00x | 21,6% |
| Entrenado, ronda 1 | 1,83x | 31,2% |
| Suerte con la misma memoria (cambios ganadores aleatorios del entrenamiento) | 2,46x | 23,8% |
| Entrenado, ronda 2 (este modelo) | 2,56x | 32,9% |

| Este modelo frente a | Ratio | Intervalo al 90% | ¿Claro? |
|---|---|---|---|
| Modelo sin entrenar | 8,65x | 5,8x a 12,1x | si |
| Suerte con la misma memoria | 1,04x | 0,8x a 1,4x | no |
| Busqueda aleatoria | 3,29x | 2,6x a 4,1x | si |
| Control | 2,56x | 1,8x a 3,5x | si |
| Ronda 1 | 1,40x | 0,98x a 2,0x | no del todo |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia sobre Apple Silicon con MLX: el modelo base es 4B en 4 bits, por lo que cabe con holgura en un Mac con mando unificado; el autor usó un M1 Max para entrenar el adaptador en unas 2 horas.
- VRAM o memoria unificada estimada: no disponible como cifra exacta en la informacion; por el tamano (4B en 4 bits mas margen de contexto) se espera un consumo de unos pocos gigabytes.
- GPU recomendadas: no aplica a MLX (excluido NVIDIA); el flujo es Apple Silicon. Para exportar a otros runtimes se requeriria convertir los pesos, no documentado.
- Cabe en GPU de consumo: si en Apple Silicon; en NVIDIA no se indica soporte en la informacion.
- Opciones de despliegue: `mlx-lm` con `huggingface_hub`, segun el ejemplo del autor (`pip install mlx-lm huggingface_hub; python example.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; la unica comparacion publicada es frente a lineas base del propio experimento (modelo sin entrenar, búsqueda aleatoria, control y "suerte con la misma memoria"), resumidas en la seccion de benchmarks.

## Limitaciones y advertencias

- No es un modelo de robótica general: esta hecho para un unico formato de prompt y un unico simulador, y no se construyo ningun robot fisico.
- La mejora principal frente al modelo sin entrenar (8,65x) es grande en parte porque la base sin ajustar es debil en este formato: casi siempre cambia 4 numeros a la vez, el 18% de sus respuestas son inutilizables y rinde peor que la busqueda aleatoria.
- No supera de forma clara a la linea base de "suerte con la misma memoria" (ratio 1,04x, intervalo 0,8x-1,4x), por lo que parte del beneficio puede atribuirse a la seleccion de datos mas que al modelo.
- Sesgo aprendido: el 80% de las ganancias del modelo entrenado provienen de cambios en la temporizacion de las patas, detectado despues del experimento y no planificado.
- Se entreno una vez por arm, de modo que los intervalos cubren las semillas de test y no la variabilidad del entrenamiento.
- Riesgo de alucinacion en sentido amplio: el modelo puede proponer JSON invalido o cambios no utiles si se saca del formato o del dominio; solo es valido el ingles y el contexto es corto (longitud no disponible).
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso practico queda limitado por el dominio especifico; conviene verificar la licencia del modelo base cuantizado y las limitaciones de la version 4 bits de MLX.
- El autor indica que el diseno experimental, la regla de exito y la receta de entrenamiento los fijaron personas, mientras que el modelo genero los datos de entrenamiento: no es una mejora autonoma sin supervisión humana.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ratrektlabs/robot-rsi-qwen3.5-4b-lora
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos de ensayos: https://huggingface.co/datasets/ratrektlabs/robot-rsi-trials
- Historia interactiva con los robots del modelo: https://research.ratrektlabs.com/robot/
- Codigo y cuaderno de laboratorio: https://github.com/ratrektlabs/research/tree/main/robot-rsi
- Ejemplo de uso (`example.py`): https://huggingface.co/ratrektlabs/robot-rsi-qwen3.5-4b-lora/blob/main/example.py
