# P-240771/pi05-libero-8bit

## Resumen

pi05-libero-8bit es una version cuantizada a 8 bits del modelo vision-language-action pi0.5 (`lerobot/pi05_libero_finetuned_v044`), un policy de robotica entrenado originalmente por Physical Intelligence y adaptado por el equipo de LeRobot. La cuantizacion la ha realizado el usuario P-240771 con el script `shrink.py` del repositorio ERA-IITK/robot-learning, y su objetivo concreto es reducir el peso de los pesos de 7,5 GB a 4,2 GB para que el modelo quepa y sea ejecutable en dispositivos con 8 GB de memoria, como una Jetson Orin Nano Super o un portatil con RTX 4060.

El modelo resuelve la tarea de control de robot manipulador a partir de imagenes y estado de las articulaciones: recibe observaciones de camaras y genera secuencias de acciones (movimientos) condicionadas linguisticamente. Su relevancia practica esta en que permite ejecutar un policy VLA de varios miles de millones de parametros en hardware de borde, con latencias de 179 ms en la Jetson y 62 ms en la RTX 4060 Laptop para una respuesta completa de 50 movimientos con dos camaras y 10 pasos de denoising.

El formato es exclusivo para los kernels CUDA del proyecto ERA-IITK/robot-learning (`pi05_jetson`, `pi05_laptop`): no carga en LeRobot, Transformers ni openpi. La licencia heredada es la de Gemma, por lo que el uso comercial queda sujeto a los Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5: encoder de vision (PaliGemma), backbone de lenguaje y action expert con difusion o flow matching; solo se cuantizan las matrices del encoder, backbone y action expert |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base pi0.5 se distribuye en torno a los 3-4 mil millones de parametros; no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (enteros de 8 bits con una escala por salida); factores fijos en el backbone (`even.*`) para igualar entradas de las productos feed-forward |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (`pi05_8bit.safetensors`, 4,2 GB) mas dos ficheros de normalizacion/desnormalizacion de estado y acciones en safetensors; requiere `tokenizer.json` de `google/paligemma-3b-pt-224` |

## Arquitectura y entrenamiento

La arquitectura subyacente es pi0.5, un modelo vision-language-action de Physical Intelligence pensado para control de robots, en su version PyTorch del equipo de LeRobot. Combina un encoder de vision (derivado de PaliGemma), un backbone de lenguaje y un modulo de accion (action expert) que genera trayectorias de movimiento mediante denoising iterativo. La ficha no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base; el modelo original ha sido ajustado sobre el benchmark LIBERO, un conjunto de tareas de manipulacion de robot en simulador.

La cuantizacion realizada aplica redondeo a enteros de 8 bits con una escala por salida a las matrices del encoder de vision, del backbone y del action expert, almacenandolas en el orden exacto en que las leen los kernels CUDA del proyecto ERA-IITK/robot-learning. En el backbone se aplican factores fijos (`even.*`) para compensar los posibles desbordamientos de las multiplicaciones feed-forward. Las normas, las capas primera y ultima y la tabla de embeddings se copian sin cambios. Las partes del modelo que ese codigo nunca utiliza se eliminan, lo que explica la reduccion de 7,5 GB a 4,2 GB. El proceso se ejecuta con `shrink.py` y produce respuestas identicas bit a bit a las que daria el fichero original con ese mismo codigo.

## Capacidades

- Generacion de secuencias de acciones para robots manipuladores a partir de imagenes y estado de las articulaciones.
- Procesamiento de multiples camaras como entrada (el benchmark de referencia usa dos camaras).
- Denoising iterativo con un numero configurable de pasos (el benchmark usa 10 pasos).
- Prediccion de trayectorias de 50 movimientos por respuesta.
- Integracion con el stack de robot-learning de ERA-IITK (variantes `pi05_jetson` y `pi05_laptop`).
- Capacidad de ejecucion en hardware de borde con 8 GB de memoria.
- No se documentan capacidades de chat general, tool calling, agentes ni multilingüismo; el modelo es un policy de robotica especifico.

## Casos de uso

- Control de un brazo robotico en simulador LIBERO: el modelo esta ajustado a las tareas del benchmark LIBERO y, segun el autor, resolvio 48 de 50 tareas largas en la Jetson Orin Nano Super. Es adecuado para entornos de investigacion que reproducen o evalúan el benchmark.
- Robotica de borde en Jetson Orin Nano Super: con 4,2 GB de pesos y 179 ms por respuesta (50 movimientos, dos camaras, 10 pasos de denoising), el modelo cabe en 8 GB y permite desplegar un policy VLA sin GPU de datacenter.
- Desarrollo en portatil con RTX 4060: la variante `pi05_laptop` del proyecto ERA-IITK y la latencia de 62 ms facilitan iterar sobre policies y depurar tareas en una maquina consumer antes de pasar al robot.
- Evaluacion reproductora de tecnicas de cuantizacion: el modelo sirve para validar el script `shrink.py` y comprobar que las respuestas coinciden bit a bit con el modelo original ejecutado con el mismo codigo.
- Prototipado de manipulacion guiada por lenguaje en laboratorio: al ser un policy VLA condicionado por texto, permite experimentar con tareas de manipulacion descritas en lenguaje sobre el entorno LIBERO.
- Investigacion comparativa sobre precio/precision de la cuantizacion a 8 bits en modelos de accion: el autor compara dos dispositivos (Jetson y RTX 4060) con el mismo modelo y numero de pasos, lo que ofrece una referencia reproducible para estudiar el impacto de la cuantizacion en tareas roboticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con puntuaciones estandar (MMLU, HumanEval, GSM8K, etc.). La unica metrica reportada por el autor es la tasa de exito en LIBERO:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tareas largas resueltas en LIBERO | 48 de 50 | Version 8-bit, Jetson Orin Nano Super 8 GB |
| Latencia por respuesta (50 movimientos, 2 camaras, 10 pasos de denoising) | 179 ms | Jetson Orin Nano Super, 8 GB |
| Latencia por respuesta (50 movimientos, 2 camaras, 10 pasos de denoising) | 62 ms | RTX 4060 Laptop, 8 GB, con cargador conectado |

No hay comparacion publicada con el modelo original pi05_libero_finetuned_v044 en la informacion disponible. El autor indica que las respuestas "se acercan" a las del original, no que sean identicas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,2 GB solo para los pesos; sumando activaciones de vision, backbone y action expert el autor confirma ejecucion en dispositivos de 8 GB, por lo que 8 GB parece ser el requisito practico minimo.
- GPU verificadas por el autor: Jetson Orin Nano Super (8 GB) y RTX 4060 Laptop (8 GB).
- Cabe en GPU consumer: si, en el rango de 8 GB (RTX 4060 y similares).
- Opciones de despliegue: exclusivamente los kernels CUDA del repositorio ERA-IITK/robot-learning (`pi05_jetson`, `pi05_laptop`). NO carga en LeRobot, Transformers ni openpi.
- Latencia: 179 ms en Jetson Orin Nano Super y 62 ms en RTX 4060 Laptop para 50 movimientos, dos camaras y 10 pasos de denoising.
- Throughput: no disponible.
- Dependencia adicional: tokenizador de `google/paligemma-3b-pt-224` (`tokenizer.json`), previa aceptacion de su licencia y autenticacion con `hf auth login`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P-240771/pi05-libero-8bit (este modelo) | no disponible (pesos de 4,2 GB en 8 bits) | no disponible | 48/50 en LIBERO en Jetson; 179 ms / 62 ms | Gemma Terms of Use | Hugging Face, solo con kernels ERA-IITK |
| lerobot/pi05_libero_finetuned_v044 (modelo base) | no disponible (pesos de 7,5 GB) | no disponible | Referencia del autor; no se reporta tasa en LIBERO | Gemma Terms of Use | Hugging Face, carga en LeRobot |
| openpi (Pi0 / pi0.5 de Physical Intelligence) | no disponible | no disponible | No disponible | No disponible en esta ficha | Repositorio openpi y codigo de Physical Intelligence |
| Modelos VLA equivalentes (p. ej. RT-2, Octo, SmolVLA) | no disponibles | no disponibles | No disponibles en esta ficha | No disponibles | No disponibles en esta ficha |

## Limitaciones y advertencias

- El fichero solo funciona con los kernels CUDA del proyecto ERA-IITK/robot-learning; no es compatible con LeRobot, Transformers ni openpi. Intentar cargarlo en esos frameworks fallara.
- Las respuestas con cuantizacion a 8 bits son cercanas, pero no identicas, a las del modelo original. El autor afirma que la ejecucion con `shrink.py` da los mismos resultados bit a bit que el original, pero la precision del modelo cuantizado frente al original en LIBERO no se reporta de forma comparativa.
- No ha sido probado en un robot real: las pruebas son exclusivamente en el simulador LIBERO. Cualquier despliegue fisico requiere validacion adicional.
- Requiere el tokenizador de `google/paligemma-3b-pt-224`, sujeto a su propia licencia; hay que aceptar su licencia y autenticarse con `hf auth login`.
- Licencia Gemma Terms of Use: el uso comercial y la redistribucion estan condicionados por esos terminos, no por una licencia permisiva.
- El modelo escala hereda los sesgos y las limitaciones del modelo base pi0.5 de Physical Intelligence y del ajuste a LIBERO; no hay evaluacion de seguridad ni de sesgos en la informacion disponible.
- Descargas y likes: 0 en el momento de la consulta; el repo tiene pocas validaciones externas.
- La ventana de contexto en lenguaje, la lista exacta de idiomas soportados y el numero de parametros no estan disponibles en la informacion proporcionada; no deben asumirse.
- Verificar el hash sha256 `8aed7719465cab733d7006cf13131b20dee438d58b203a14d4b1d01b432bede0` del fichero `pi05_8bit.safetensors` tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P-240771/pi05-libero-8bit
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Repositorio ERA-IITK/robot-learning: https://github.com/ERA-IITK/robot-learning
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
