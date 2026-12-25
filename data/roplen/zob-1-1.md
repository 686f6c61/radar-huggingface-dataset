# roplen/zob-1.1

## Resumen
Zob 1.1 es un modelo de lenguaje generativo de texto extremadamente pequeno (98.920 parametros) desarrollado por roplen como proyecto personal de aprendizaje. Deriva de Zob 1.0 PyCoder y se entreno desde cero en una unica GPU RTX 4060, con un objetivo muy acotado: generar codigo Python a partir de instrucciones escritas como comentarios de Python y resolver operaciones aritmeticas basicas.

La arquitectura es un transformer diminuto de 4 capas, dimension de modelo 40, 4 cabezas de atencion y capa SwiGLU de 144, con una ventana de contexto de solo 128 caracteres. Su vocabulario cubre los 95 caracteres ASCII imprimibles mas el salto de linea, y se distribuye como GGUF en precision completa (F32) para llama.cpp, LM Studio y Ollama.

Su relevancia es educativa y experimental: demuestra el flujo completo de entrenamiento, conversion a GGUF y despliegue local de un modelo, pero no es apto para uso real. Los propios resultados reportados (46 % de Python valido, 97 % en sumas de 1-2 digitos, 15 % en multiplicacion) confirman que se trata de una curiosidad tecnica, no de una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas, d_model 40, 4 cabezas, SwiGLU 144 |
| Parametros totales | 98.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | F32 (precision completa; el autor indica que cuantizar un modelo tan pequeno apenas ahorra espacio) |
| Idiomas soportados | Ingles (y Python) |
| Licencia | Apache 2.0 (pesos); los datasets mantienen sus propias licencias (MIT) |
| Formato de pesos | GGUF (arquitectura `llama` estandar en llama.cpp) |

## Arquitectura y entrenamiento
Zob 1.1 es un transformer autoregresivo de 4 capas con d_model 40, 4 cabezas de atencion y una capa SwiGLU de dimension 144, para un total de 98.920 parametros. La ventana de contexto es de 128 caracteres y el vocabulario comprende los 95 caracteres ASCII imprimibles mas el salto de linea; los caracteres fuera de ese conjunto (por ejemplo, tildes o emojis) se descartan. No existe token de fin de texto: se utiliza el caracter `~` como token de parada, de modo que la generacion tambien termina al emitirlo.

El entrenamiento parte de Zob 1.0 PyCoder y anade 10.000 pasos adicionales con una mezcla al 50 % de Python y aritmetica: el dataset flytech/python-codes-25k y ProCreations/SimpleMath, ambos MIT, junto con aproximadamente un millon de sumas generadas por script con resultado siempre correcto. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La conversion a GGUF se verifico contra el modelo original de PyTorch usando el motor de llama.cpp (LM Studio): mismos tokens y misma salida greedy en todas las prompts de prueba, con log-probabilidades dentro de 0,01.

## Capacidades
- Generacion de codigo Python a partir de una instruccion escrita como comentario de Python seguida de un salto de linea.
- Resolucion de operaciones aritmeticas basicas con el mismo formato (`# 58 + 37 =` y salto de linea) y temperatura 0.
- Generacion de texto en ingles dentro de la ventana de 128 caracteres.
- Formato de prompt especifico: comentario de Python y salto de linea.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles y Python.
- Capacidades especiales: ninguna; no hay modo thinking, vision ni audio.

## Casos de uso
- Aprendizaje del ciclo completo de entrenamiento de un LLM: sirve para replicar desde cero el entrenamiento, la conversion a GGUF y la verificacion de equivalencia numerica en llama.cpp, dado que el proyecto documenta plantar y comprobar el flujo en una sola RTX 4060.
- Demostracion de despliegue local minimo: con `llama-cli -m zob-1.1.gguf` o `ollama run hf.co/roplen/zob-1.1` se puede ensenar a estudiantes como cargar un modelo GGUF en un portatil sin requisitos de hardware apreciables.
- Pruebas de integracion de pipelines GGUF: su tamano de 98.920 parametros permite validar conversores, cargadores y scripts de evaluacion con latencias despreciables, antes de pasar a modelos mayores en el mismo flujo.
- Practica de evaluacion de modelos: el autor reporta metricas concretas (46 % de Python valido, 97 % en sumas de 1-2 digitos, 92 % en restas, 88 % en sumas de 3 digitos, 38 % en division, 15 % en multiplicacion, 2 % en problemas verbales) que se pueden reproducir como ejercicio de benchmarking.
- Ejercicios de tokenizacion: al usar solo los 95 ASCII imprimibles mas el salto de linea y `~` como fin de texto, es util para ilustrar en clase como afectan el vocabulario y el token de parada a la generacion.
- Exploracion de conversacion de Python a explicacion: se puede pedir al modelo una funcion mediante un comentario y comparar la salida con la generacion greedy, aunque la fiabilidad es baja (46 % de codigo valido).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Codigo Python valido | 46 % |
| Aritmetica retenida: suma (1-2 digitos) | 97 % |
| Aritmetica retenida: resta (1-2 digitos) | 92 % |
| Aritmetica retenida: suma de 3 digitos | 88 % |
| Aritmetica retenida: division | 38 % |
| Aritmetica retenida: multiplicacion | 15 % |
| Aritmetica retenida: problemas verbales | 2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; los 98.920 parametros en F32 ocupan del orden de centenares de kilobytes, por lo que cabe en el heap de cualquier CPU o GPU.
- GPU recomendadas: ninguna en especial; el autor lo entreno en una RTX 4060, pero la inferencia es viable en cualquier hardware.
- Cabe en GPU consumer: si, en cualquier GPU consumer (y tambien en CPU) sin restricciones apreciables.
- Opciones de despliegue: llama.cpp (`llama-cli -m zob-1.1.gguf`), LM Studio (buscando `roplen/zob-1.1`) y Ollama (`ollama run hf.co/roplen/zob-1.1` o `ollama create zob-1.1 -f Modelfile`).
- Latencia y throughput estimados: no disponibles; dado el tamano de parametros, se espera una latencia por token muy inferior a la de cualquier modelo de miles de millones, pero no se ofrecen cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Zob 1.1 | 98.920 | 128 caracteres | ingles, Python | Apache 2.0 | GGUF, llama.cpp, LM Studio, Ollama |
| Zob 1.0 PyCoder | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | ingles, Python | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Tamano minimo: el propio autor advierte que estos modelos diminutos fallan en hechos, inventan cosas y pierden el hilo; son para diversion y aprendizaje, no para uso real.
- Contexto de 128 caracteres: cualquier texto mas largo queda fuera de la distribucion de entrenamiento y la generacion se degrada.
- Vocabulario limitado: se descartan todos los caracteres fuera de los 95 ASCII imprimibles y el salto de linea; no soporta tildes, emojis ni otros alfabetos.
- Sin token de fin de texto: `~` actua como terminador, por lo que una aparicion accidental de ese caracter puede cortar la generacion.
- Aritmetica debil: multiplicacion (15 %), division (38 %) y problemas verbales (2 %) presentan una fiabilidad muy baja.
- Codigo Python valido solo en el 46 % de los casos, sin garantias de correccion semantica.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia: pesos bajo Apache 2.0, pero los datasets de entrenamiento conservan sus licencias MIT; verificar su cumplimiento en caso de redistribucion.

## Enlaces
- Hugging Face: https://huggingface.co/roplen/zob-1.1
- Dataset flytech/python-codes-25k: https://huggingface.co/datasets/flytech/python-codes-25k
- Dataset ProCreations/SimpleMath: https://huggingface.co/datasets/ProCreations/SimpleMath
