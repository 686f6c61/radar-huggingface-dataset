# PebbleResearch/Pebble-LFM3-1.7B-671MB

## Resumen

Pebble-LFM3-1.7B-671MB es una compresion cuantizada del modelo LFM3-1.7B de Liquid AI, publicada por PebbleResearch. El modelo original, con 1.728.801.536 parametros en checkpoint BF16 de 3,46 GB, se reduce a un paquete nativo de 670,96 MB, lo que supone una reduccion del 80,6% en disco y una tasa efectiva de 3,10 bits por parametro.

La propuesta tecnicа no es una cuantizacion convencional: Pebble preserva la contribucion conjunta de grupos de neuronas mediante una correccion aprendida de 5,33 MB y codigos de 4 y 3 bits segun la energia de activacion medida. El paquete incluye tokenizer, runner de CPU en C++17 y los pesos comprimidos.

Es relevante ahora porque demuestra que un modelo de 1,7B puede ejecutarse en CPU con un paquete por debajo de 700 MB manteniendo, en evaluaciones internas del autor, un rendimiento cercano o superior al checkpoint BF16 original en tareas de opcion multiple y respuesta corta. No obstante, el formato es propietario y no es compatible con Transformers, Ollama, LM Studio ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, modelo base de Liquid AI); no disponible el detalle exacto de capas |
| Parametros totales | 1.728.801.536 (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato nativo Pebble: codigos de 4 bits (cuarto de neuronas con mayor energia de activacion) y 3 bits (resto), mas correccion aprendida por grupos de 128 neuronas; 3,10 bits efectivos por parametro |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el campo license) |
| Formato de pesos | Formato nativo Pebble (no safetensors, no GGUF); requiere el runner de CPU incluido |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1.728.801.536 parametros publicado en BF16 (3,46 GB). Pebble aplica una compresion en tres pasos sobre las capas feed-forward: primero predice los pesos salientes escalando una copia de los pesos entrantes decodificados de cada neurona y almacena la diferencia con 4 bits para el cuarto de neuronas con mayor energia de activacion y 3 bits para el resto; despues anade una correccion de salida por grupos de 128 neuronas, con 2.176 valores por grupo sobre 2.048 dimensiones de salida, ponderada por la actividad del grupo en cada token; finalmente empaqueta los codigos enteros sin redondeo adicional.

La correccion se entreno sobre una build cuantizada relacionada usando ejemplos supervisados y predicciones del modelo original, y posteriormente se transfirio a esta release. Por tanto, los resultados publicados reflejan tanto la compresion como un entrenamiento adicional, un caveat que el propio autor explicita. El paquete nativo ocupa 670,96 MB e incluye un fichero de correccion de 5,33 MB.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Respuesta a preguntas de opcion multiple mediante seleccion del logit de mayor valor entre las letras permitidas.
- Respuesta corta extractiva (evaluada sobre SQuAD v1 con instruccion de devolver el span mas breve).
- Modo de completado de texto plano mediante el flag `--raw` del runner.
- Registro de token IDs, respuesta, tiempos y memoria pico con `--report`.
- Inferencia offline una vez instaladas las dependencias.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion y opcion multiple en local: el modelo puede responder preguntas tipo ARC-Challenge, BoolQ, COPA o WinoGrande eligiendo entre opciones, util para evaluaciones y filtrado de datos en entornos sin GPU.
- Extraccion de respuestas sobre documentos: con instrucciones de span minimo, sirve para sistemas de QA extractivo sobre pasajes cortos, como muestra la evaluacion sobre 64 pasajes de SQuAD v1.
- Prototipado en portatiles Apple silicon: el paquete de 671 MB y el runner en C++17 permiten ejecutar inferencia en CPU con `_Float16` sin depender de CUDA ni de descargas de varios gigabytes.
- Investigacion en compresion de modelos: el repositorio incluye METHOD.md, MODIFICATIONS.md y el directorio evidence/public-tasks con las reglas de evaluacion, lo que lo hace util como referencia reproducible para estudiar cuantizacion con correccion de grupo.
- Despliegue en entornos con restricciones de almacenamiento o ancho de banda: 39% menos disco que Liquid AI Q4_K_M (1.100 MB) facilita distribuir el modelo en imagenes de contenedor o dispositivos con cuotas estrictas.
- Completado de texto sin instrucciones: con `--raw` se puede emplear como modelo de continuacion para tareas auxiliares de generacion en pipelines de procesamiento por lotes en CPU.
- Evaluacion comparativa de cuantizaciones: la tabla de resultados del autor (Pebble vs BF16, Q4_K_M, IQ3_M, Q2_K, IQ2_M y Pebble sin correccion) sirve como caso de estudio para decidir formatos de despliegue.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre 464 prompts: 400 preguntas de opcion multiple (100 de ARC-Challenge, 100 de BoolQ, 100 de COPA, 100 de WinoGrande) y 64 pasajes de SQuAD v1.

| Modelo | En disco | Aciertos opcion multiple / 400 | SQuAD exactas / 64 | SQuAD token F1 |
|---|---:|---:|---:|---:|
| Pebble native | 671 MB | 250 | 29 | 64,0% |
| Liquid AI BF16 | 3.458 MB | 242 | 19 | 47,8% |
| Liquid AI Q4_K_M | 1.100 MB | 229 | 7 | 19,9% |
| bartowski IQ3_M | 926 MB | 225 | 9 | 30,4% |
| bartowski Q2_K | 701 MB | 213 | 5 | 23,9% |
| bartowski IQ2_M | 652 MB | 183 | 7 | 23,7% |
| Pebble con correccion desactivada | 671 MB | 230 | 3 | 15,2% |

Detalles metodologicos del autor: la opcion multiple se puntua tomando el logit mas alto entre las letras permitidas (62,5% para Pebble frente a 60,5% del original; intervalo emparejado de la diferencia entre -1,75 y +5,75 puntos porcentuales). Para respuesta corta se pide el span mas breve y las respuestas sin token de parada dentro de 32 tokens puntuan cero; Pebble completo 59 de 64 respuestas y el original 49. Se uso PyTorch en CPU para Pebble y el original, y llama.cpp con Metal para los GGUF. El orden de las opciones puede afectar los resultados.

## Requisitos de hardware

- Inferencia en CPU: el runner nativo esta probado en Apple silicon con macOS, CPython 3.12 y Apple Clang; requiere CPU little-endian, soporte de `_Float16` y un directorio temporal escribible con carga de librerias nativas.
- La ruta de compilacion para Linux x86-64 esta sin verificar segun el autor.
- VRAM estimada: no disponible; el paquete esta orientado a CPU, no a GPU.
- GPU recomendadas: no disponibles; no se documenta soporte de aceleracion GPU para el formato nativo.
- Consumer GPU: no aplica al runner incluido; el modelo original LFM3-1.7B en BF16 ocupa 3,46 GB y podria caber en GPUs con 8 GB o mas, pero esta release no se carga con loaders estandar.
- Opciones de despliegue: unicamente el runner nativo incluido (`python -B pebble.py`) y el script `runtime/build.sh`; tienen documentados LM Studio, Ollama y los loaders estandar de Transformers como no compatibles.
- Latencia y throughput: no disponibles; el flag `--report` permite registrar tiempos por ejecucion.

## Comparativa con modelos similares

| Modelo | En disco | Opcion multiple / 400 | SQuAD exactas / 64 | Formato | Disponibilidad |
|---|---:|---:|---:|---|---|
| Pebble native | 671 MB | 250 | 29 | Nativo Pebble | Repo con runner de CPU |
| Liquid AI BF16 | 3.458 MB | 242 | 19 | BF16 (Transformers) | Hugging Face, loaders estandar |
| Liquid AI Q4_K_M | 1.100 MB | 229 | 7 | GGUF | llama.cpp y derivados |
| bartowski IQ3_M | 926 MB | 225 | 9 | GGUF | llama.cpp y derivados |
| bartowski Q2_K | 701 MB | 213 | 5 | GGUF | llama.cpp y derivados |
| bartowski IQ2_M | 652 MB | 183 | 7 | GGUF | llama.cpp y derivados |

Comparados con el resto, los formatos GGUF de tamano similar (Q2_K, IQ2_M) ofrecen portabilidad y compatibilidad con llama.cpp, pero rinden peor en la evaluacion interna del autor; Pebble es mas grande que IQ2_M en solo 19 MB y supera a Q4_K_M en aciertos con 429 MB menos en disco.

## Limitaciones y advertencias

- Formato propietario: no es compatible con Transformers, Ollama, LM Studio ni llama.cpp; la unica via documentada es el runner incluido.
- Requiere compilar codigo C++17 en local; el autor recomienda revisar el codigo y verificar el origen del manifiesto de checksums antes de ejecutarlo.
- La ruta de compilacion en Linux x86-64 no esta verificada; la unica configuracion probada es macOS sobre Apple silicon.
- La correccion aprendida se entreno sobre una build cuantizada relacionada y se transfirio a esta release, por lo que los resultados mezclan efecto de la compresion y entrenamiento adicional.
- Las evaluaciones son internas del autor, sobre 464 prompts y con criterios propios; no hay resultados de benchmarks estandar publicados.
- El propio autor califica la diferencia en opcion multiple como no concluyente (intervalo de -1,75 a +5,75 puntos porcentuales) y senala que el orden de las opciones puede influir.
- La puntuacion de respuesta corta depende de que el modelo respete el formato y se detenga dentro de 32 tokens, no solo de la capacidad de razonamiento.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia externa sobre su funcionamiento.
- Idiomas soportados: no disponibles.
- Licencia lfm1.0: existen restricciones que deben revisarse antes de cualquier uso comercial, pero los terminos concretos no estan incluidos en la informacion disponible.
- Los informes generados con `--report` pueden contener prompts sensibles; el autor recomienda mantenerlos privados.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica en la informacion disponible, aunque son inherentes al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PebbleResearch/Pebble-LFM3-1.7B-671MB
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Documentacion del CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Ficheros referenciados dentro del repositorio (sin URL publica en la informacion disponible): METHOD.md, model/MODIFICATIONS.md, evidence/public-tasks/README.md, LICENSE, verify.py, requirements.txt, runtime/build.sh y assets/Pebble-card-chart.png.
