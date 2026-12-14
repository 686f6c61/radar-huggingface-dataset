# shbeebAI/shbeeb-network-model

## Resumen

Shbeeb Network model (byte-v2, ronda 97) es un modelo de lenguaje experimental de tipo byte-level entrenado de forma descentralizada por la red de minado Shbeeb Coin (SHBC), un fork de Bitcoin Core que sustituye la prueba de trabajo tradicional por una "proof of training". Cada 60 bloques se abre una ronda de entrenamiento en la que multiples entrenadores entrenan el modelo compartido, publican sus resultados en cadena y un conjunto aleatorio de verificadores reproduce porciones del trabajo; los checkpoints aceptados se promedian para producir el modelo de la ronda siguiente.

El checkpoint publicado corresponde al inicio de la ronda 97 (bloques 5.820-5.879) y es exactamente la media de los checkpoints de 14 entrenadores aceptados en la ronda 96. No se trata de un transformer, sino de un MLP byte-level de unos 2,4 millones de pesos con contexto de 16 bytes, entrenado sobre el codigo fuente C++ de Bitcoin Core 32.1.

Su relevancia no es de rendimiento: el modelo genera texto con apariencia de codigo C++ de Bitcoin Core pero no codigo funcional, y no es un modelo conversacional. Su interes es metodologico: demuestra un pipeline de entrenamiento verificable bit a bit en cualquier GPU o CPU gracias al uso exclusivo de aritmetica entera (int32 en maestros, int8 en uso) y a la agregacion on-chain de checkpoints. Es la fase 2 de una escalera de modelos declarada que preve transformers tokenizados de hasta unos 319 millones de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP byte-level con enteros: contexto de 16 bytes, embeddings E[256,64], capas 1024 y 1024, 256 logits de siguiente byte, activacion ReLU |
| Parametros totales | Aproximadamente 2,4 millones de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 bytes |
| Tipos de cuantizacion | int32 en pesos maestros, int8 en uso; entrenamiento y verificacion en aritmetica entera |
| Idiomas soportados | Codigo (C++ de Bitcoin Core); sin soporte de lenguaje natural declarado |
| Licencia | MIT |
| Formato de pesos | Formato propio de la red (`ptrain.to_bytes`), fichero `shbeeb-net-byte-v2-round97.bin` |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa puramente byte-level: una ventana de 16 bytes de entrada se proyecta mediante embeddings de dimension E[256,64] y pasa por dos capas ocultas de 1024 unidades con ReLU hasta producir 256 logits correspondientes al siguiente byte. No hay mecanismo de atencion, tokenizador ni capas recurrentes. El modelo suma aproximadamente 2,4 millones de pesos, almacenados como enteros de 32 bits en los maestros y operados en int8.

El entrenamiento se realiza de forma distribuida por la red Shbeeb Coin: cada ronda de 60 bloques, los entrenadores entrenan el modelo compartido y comprometen sus resultados on-chain; verificadores seleccionados aleatoriamente reproducen porciones del trabajo y los checkpoints aceptados se promedian (`ptrain.merge`) para generar el modelo de la ronda siguiente. El corpus es `corpus-v2`, fijado por la red, compuesto por el codigo fuente C++ de Bitcoin Core 32.1 bajo licencia MIT. La innovacion clave es que todos los numeros del entrenamiento son enteros, de modo que una reproduccion debe coincidir bit a bit en cualquier GPU o CPU, lo que permite verificar el trabajo sin confiar en el autor. Este checkpoint concreto es la media de los 14 checkpoints aceptados en la ronda 96.

## Capacidades

- Generacion de texto byte a byte con apariencia de codigo fuente C++ de Bitcoin Core (cabeceras de licencia, includes, firmas de funciones).
- Modelado de siguiente byte sobre un contexto fijo de 16 bytes.
- Reproducibilidad bit a bit del entrenamiento e inferencia en GPU o CPU gracias a la aritmetica entera.
- Verificacion on-chain del trabajo de entrenamiento mediante replay de porciones del checkpoint.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No es un modelo conversacional ni tiene modo de razonamiento (thinking).
- No dispone de capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al dominio de codigo C++ sobre el que fue entrenado.

## Casos de uso

- Demostracion de proof of training: servir como ejemplo reproducible de un modelo entrenado y verificado por una red de minado, util para investigacion sobre entrenamiento descentralizado verificable.
- Auditoria de reproducibilidad: comprobar que la inferencia y el replay del checkpoint coinciden bit a bit en distintas plataformas (GPU y CPU), validando el diseno de aritmetica entera.
- Estudio de modelos byte-level minimos: analizar el comportamiento de un MLP de 2,4 millones de pesos con contexto de 16 bytes como linea base frente a transformers tokenizados.
- Generacion de plantillas de cabecera C++: producir fragmentos con la estructura de las cabeceras de licencia de Bitcoin Core para pruebas de herramientas de formateo o resaltado sintactico, sin esperar codigo compilable.
- Benchmarking de pipelines de agregacion de checkpoints: evaluar el proceso `ptrain.merge` que promedia 14 checkpoints como caso de estudio de federated averaging on-chain.
- Docencia sobre verificabilidad en IA: ilustrar con un caso concreto como se puede verificar el entrenamiento de un modelo sin confiar en el autor, mediante replay de slices y compromisos en cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ocupa unos pocos megabytes en int8 (aproximadamente 2,4 millones de parametros).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo esta pensado para ejecutarse en CPU con NumPy.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: script `generate.py` del repositorio `shbeeb-chain` con NumPy; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shbeeb Network model byte-v2 r97 | ~2,4 M | 16 bytes | MLP byte-level entero | MIT | Hugging Face y red Shbeeb |
| Modelos byte-level minimos tipo nanoGPT (referencia generica) | ~1-10 M | variable | Transformer | variable | Publicos |
| Shbeeb tok-t1 a tok-t3 (fases futuras declaradas) | hasta ~319 M | no disponible | Transformer tokenizado | no disponible | Anunciados, no publicados |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo genera texto con apariencia de codigo C++ pero no produce codigo funcional ni compilable.
- No es un modelo conversacional: no mantiene dialogos multi-turno ni responde a instrucciones.
- Contexto extremadamente corto (16 bytes), lo que limita cualquier tarea de generacion coherente mas alla de unas pocas palabras.
- Entrenado unicamente sobre el codigo fuente de Bitcoin Core 32.1, por lo que su dominio es muy estrecho y puede reproducir sesgos o patrones especificos de ese repositorio.
- Riesgo elevado de alucinacion en cualquier uso fuera de su distribucion de entrenamiento; no debe usarse en produccion para generacion de codigo real.
- Licencia MIT permite uso comercial, pero el modelo no ofrece garantias de calidad ni de idoneidad para tareas practicas.
- La verificacion bit a bit depende de reproducir exactamente el pipeline entero de la red; cambios en hardware o en la implementacion pueden romper la reproducibilidad si no se sigue el diseno oficial.
- Modelo en fase temprana de una escalera declarada; los checkpoints publicados pueden quedar obsoletos rapidamente a medida que la red avance de fase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shbeebAI/shbeeb-network-model
- Sitio web: https://shbeebcoin.com
- Progreso de entrenamiento en vivo: https://shbeebcoin.com/training
- Codigo: https://github.com/shbeebsloan-cyber/shbeeb-chain
- Diseno de entrenamiento: https://github.com/shbeebsloan-cyber/shbeeb-chain/blob/main/contrib/shbeeb/training/DESIGN.md
