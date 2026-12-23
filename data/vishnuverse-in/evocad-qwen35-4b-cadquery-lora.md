# vishnuverse-in/evocad-qwen35-4b-cadquery-lora

## Resumen

Evo CAD es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario vishnuverse-in y publicado bajo licencia Apache 2.0. Su proposito concreto es la generacion de codigo CadQuery 2.7 (Python para diseno CAD parametrico) a partir de descripciones textuales de piezas mecanicas simples, con la particularidad de que el programa generado declara una dimension nombrada que el usuario puede editar y reconstruir.

El adaptador se entreno con la plataforma Adaption AutoScientist sobre 1.265 filas (1.080 propias generadas a partir de plantillas de 9 disenos de pieza y 185 adaptadas del dataset CadQuery-Bauteilbeschreibungen-DE), con 10 pasadas sobre los datos y 220 pasos de optimizacion. El repositorio ocupa 0,3 GB e incluye pesos en formato safetensors tanto para MLX (Apple Silicon) como para PEFT.

Su relevancia es acotada pero clara: demuestra que un modelo de 4.000 millones de parametros con un LoRA ligero puede superar al modelo base en una tarea de dominio muy estrecha (10/10 frente a 0/10 en el conjunto de benchmark), aunque con un alcance muy limitado a los disenos de pieza vistos en entrenamiento. Es una pieza de investigacion sobre text-to-CAD con modelos pequenos, no una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64, dropout 0) sobre Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA anade un numero no especificado de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX y PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 sobre todos los modulos de proyeccion del transformer base Qwen3.5-4B: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo en la plataforma Adaption AutoScientist (receta Instruction Tuning, variante "Tiny") con tasa de aprendizaje 0,00005, schedule coseno, warmup 0,05 y weight decay 0,01, durante 10 pasadas sobre los datos (220 pasos). El repositorio incluye dos artefactos: `mlx/adapters.safetensors` (probado y usado para todos los resultados publicados) y `adapter_model.safetensors` (PEFT, no probado por el autor en PyTorch).

Los datos de entrenamiento constan de 1.265 filas: 1.080 propias generadas a partir de plantillas para 9 disenos de pieza (todas verificadas geometricamente) y 185 adaptadas del dataset CadQuery-Bauteilbeschreibungen-DE (CC BY 4.0), traducidas y comprobadas. El autor indica que ninguna persona reviso las filas adaptadas y que un modelo de IA examino 30 de ellas. Un analisis de cadenas de codigo en las 1.265 filas muestra 851 usos de `.box(`, 360 de `.union(`, 303 de `.slot2D(`, 154 de `.hole(` y 51 de `.cutBlind(`, pero cero apariciones de `.cboreHole(`, `.cskHole(` y `.chamfer(`: el modelo no ha visto nunca operaciones de avellanado, avellanado conica ni chaflan. El autor no pudo confirmar cuantas filas uso efectivamente la plataforma durante el entrenamiento, aunque deduce que se usaron filas posteriores a la 1.000.

## Capacidades

- Generacion de codigo CadQuery 2.7 (Python) a partir de descripciones textuales de piezas mecanicas simples.
- Declaracion de una dimension nombrada en el programa generado, editable por el usuario para reconstruir la pieza con otro valor.
- Generacion en un unico intento con decodificacion greedy y modo de pensamiento desactivado (el script `generate.py` fija el texto de peticion y esos ajustes).
- Soporte de inferencia en Apple Silicon mediante MLX (`mlx==0.32.5`, `mlx-lm==0.32.2`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni multilingueismo; el modelo esta restringido a ingles y milimetros.

## Casos de uso

- Borrador inicial de codigo CadQuery para piezas mecanicas simples: el modelo escribe un programa con una dimension nombrada que el ingeniero puede ajustar y reconstruir, lo que acelera el arranque de un diseno parametrico en lugar de escribir la geometria desde cero.
- Investigacion sobre text-to-CAD con modelos pequenos: el adaptador y sus scripts de evaluacion permiten reproducir experimentos de LoRA sobre un modelo de 4B en una tarea de dominio estrecho, util para estudiar el comportamiento de modelos pequenos en generacion de codigo geometrico.
- Generacion de variantes de una pieza ya conocida: al cambiar el valor de la dimension nombrada y volver a ejecutar el programa, se obtienen familias de piezas con la misma topologia y distintas medidas, adecuado para prototipado rapido de piezas de catalogo.
- Pruebas de concepto en Apple Silicon: con MLX y un adaptador de 0,3 GB, el modelo cabe en un Mac con GPU integrada (9,22 GB de pico de memoria en un M3 Pro), lo que permite validar ideas de diseno sin infraestructura de servidor.
- Evaluacion de tecnicas de adaptacion eficiente (PEFT/LoRA) en tareas de codigo especializado: el repositorio documenta hiperparametros, datos y verificaciones geometricas, y sirve como referencia metodologica para otros adaptadores de dominio.
- Generacion de codigo de ejemplo para documentacion o tutoriales de CadQuery: el modelo produce programas ejecutables para las 9 topologias de pieza que ha visto, utiles como snippets ilustrativos en guias internas.
- Filtro o asistente de primera pasada en un flujo de diseno: el codigo generado se pasa por un comprobador geometrico automatizado (como el que usa el autor en sus pruebas) antes de que lo revise una persona, de modo que solo los programas que construyen una geometria valida llegan al ingeniero.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden si la primera pieza **y** dos ediciones de la dimension nombrada pasan las comprobaciones geometricas, con una sola respuesta, sin reintentos ni reparaciones.

| Conjunto de prueba | Casos | Modelo base | Evo CAD |
|---|---:|---:|---:|
| Benchmark: nuevos tamanos de disenos vistos en entrenamiento | 10 | 0 | 10 |
| Variant: disenos de pieza no presentes en entrenamiento | 10 | 0 | 1 |
| Development (usado para seleccionar el modelo) | 30 | 0 | 20 |

El autor advierte de que los conjuntos son pequenos, que las plantillas de entrenamiento y los conjuntos de prueba fueron escritos por la misma persona, y que el modelo base uso el mismo texto de peticion, software, precision y ajustes. Muchas respuestas del modelo base se cortaron por el limite de longitud y el resto produjo codigo que no se ejecutaba. En una prueba anterior con otro ajuste, el modelo base relleno un formato JSON fijo y paso 8 de 10 casos del benchmark y 4 de 10 del conjunto variant; el autor senala que no es una comparacion directa y que, en disenos nuevos, ese metodo funciono mejor. No se han publicado resultados frente a modelos CAD especializados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta un pico de memoria MLX de 9,22 GB con el modelo base Qwen3.5-4B mas el adaptador en un Apple M3 Pro.
- GPU recomendadas: no disponibles; el unico entorno documentado es Apple Silicon con MLX (M3 Pro).
- Cabe en GPU de consumo: no se documenta para GPUs NVIDIA; el adaptador es de 0,3 GB y el modelo base es de 4B, por lo que en teoria cabria en GPUs de consumo con cuantizacion, pero el autor no lo ha probado.
- Opciones de despliegue: MLX (`mlx-lm`) es la unica ruta probada; existe un `adapter_model.safetensors` PEFT que el autor no ha probado en PyTorch. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 9 a 11 segundos por respuesta en un Apple M3 Pro, con decodificacion greedy y modo de pensamiento desactivado.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos CAD especializados. El autor indica explicitamente que no comparo el adaptador con modelos especializados en CAD. Como referencia interna, la unica comparacion disponible es frente a su propio modelo base:

| Modelo | Parametros | Contexto | Benchmark (10 casos) | Variant (10 casos) | Licencia |
|---|---|---|---|---|---|
| Evo CAD (LoRA sobre Qwen3.5-4B) | 4B base + LoRA | No disponible | 10/10 | 1/10 | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 0/10 | 0/10 | No disponible en la informacion |

## Limitaciones y advertencias

- El modelo funciona para los disenos de pieza de sus datos de entrenamiento; no es fiable con disenos nuevos (1/10 en el conjunto variant).
- Fallo total en los 4 disenos del conjunto de desarrollo que el autor enumera: bloque con escalon terminal, soporte con agujeros gemelos, brida con cubo elevado y eje con collar central.
- No ha visto nunca operaciones de avellanado (`.cboreHole(`), avellanado conico (`.cskHole(`) ni chaflan (`.chamfer(`); estos programas no apareceran en sus salidas.
- Solo ingles y milimetros.
- No usar en produccion, ni para piezas de seguridad, ni para piezas estructurales.
- La salida es codigo Python: debe ejecutarse en un entorno aislado y sin acceso a red.
- Riesgo de alucinacion geometrica: el autor exige que una persona o un programa verifique la geometria generada.
- Las filas adaptadas del dataset no fueron revisadas por personas.
- Los conjuntos de prueba son pequenos y los escribio el mismo autor que las plantillas de entrenamiento, por lo que los resultados pueden estar sesgados.
- El autor no ha probado la ruta PyTorch/PEFT (`adapter_model.safetensors`); todos los resultados usan el adaptador MLX.
- El numero exacto de filas usadas en el entrenamiento no esta confirmado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishnuverse-in/evocad-qwen35-4b-cadquery-lora
- Codigo y comprobaciones: https://github.com/vishnuverse/evocad
- Dataset de entrenamiento: https://huggingface.co/datasets/vishnuverse-in/evocad-text-to-cadquery
- Dataset adaptado (CadQuery-Bauteilbeschreibungen-DE): https://huggingface.co/datasets/mc9901708/CadQuery-Bauteilbeschreibungen-DE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramienta de analisis de datos (Adaption Visualize): https://adaptionlabs.ai/app/chat/visualize/bb330a68-5e84-4b28-87f6-4f1b1ecb924f
