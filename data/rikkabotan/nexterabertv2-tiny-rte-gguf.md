# RikkaBotan/NexteraBERTv2-tiny-rte-gguf

## Resumen

NexteraBERTv2-tiny-rte-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-tiny-rte, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (tarea RTE, Recognizing Textual Entailment) y desarrollado por el investigador independiente RikkaBotan. El modelo original se ha convertido a contenedores GGUF con el runtime propio NexteraBERTv2.cpp, que anade el tokenizador, los hiperparametros y la cabeza de clasificacion dentro del propio archivo.

El modelo cuenta con 34.191.124 parametros y se distribuye en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), con tamanos que van de 133,9 MiB a 28,8 MiB. Esta orientado exclusivamente al ingles y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica reside en que permite ejecutar un encoder de clasificacion en CPU sin PyTorch ni dependencias de GPU, con latencias entre 2,3 y 5,0 veces inferiores a la version fp32 en PyTorch segun el autor, manteniendo una precision casi identica (79,42 de accuracy en Q4_K_M frente a 79,42 en fp32). Es un caso poco habitual de cuantizacion GGUF aplicada a un encoder de clasificacion y no a un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | 34.191.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor con pesos, hiperparametros, tokenizador y cabeza de clasificacion) |

## Arquitectura y entrenamiento

Se trata de un encoder de la arquitectura NexteraBERTv2, disenada para tareas de clasificacion de secuencias. Los archivos GGUF contienen los pesos, los hiperparametros, el tokenizador y la cabeza del modelo en un unico contenedor. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos, aplicandose la regla de llama.cpp de usar el tipo uniforme mas cercano en el resto de casos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base es RikkaBotan/NexteraBERTv2-tiny-rte, afinado para la tarea RTE, y esta version es unicamente una cuantizacion de esos pesos. El runtime C++ NexteraBERTv2.cpp cuantiza tambien las activaciones a 8 bits en los tipos cuantizados, compartiendo kernel int8 entre todas las variantes cuantizadas.

## Capacidades

- Clasificacion de secuencias de texto en ingles (tarea RTE: implicacion textual entre dos frases).
- Inferencia en CPU sin necesidad de PyTorch, mediante el runtime C++ nexterabertv2-cli o su binding de Python.
- Salida de logits para pares de frases mediante la API `model.logits(frase1, frase2)`.
- Ejecucion con kernel int8 para todos los tipos cuantizados, con la misma velocidad independientemente del tipo.
- Carga opcional en el modelo PyTorch original mediante el script `python/nexterabert_v2_gguf.py` del repositorio (descuantizacion: menor tamano en disco, no mas rapido).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de pares de frases en pipelines de NLP: el modelo devuelve logits para determinar si una frase implica a otra, util en tareas de validacion de respuestas y deteccion de contradicciones en ingles.
- Verificacion de respuestas en sistemas de QA: dado un contexto y una respuesta candidata, se puede usar para comprobar si la respuesta se deduce del contexto antes de mostrarla al usuario.
- Filtrado de contenido en servidores sin GPU: al ejecutarse en CPU con el runtime C++ y ocupar entre 29 y 134 MiB en disco, cabe en entornos con recursos muy limitados y sin aceleracion hardware.
- Deduplicacion semantica de textos: la salida de logits puede servir para marcar pares de frases equivalentes en procesos de limpieza de corpus en ingles.
- Clasificacion en dispositivos edge: el archivo Q4_K_M de 28,8 MiB permite desplegar el modelo en dispositivos con poca memoria y sin PyTorch instalado.
- Evaluacion comparativa de cuantizaciones: los seis formatos publicados permiten medir el impacto de la cuantizacion en precision, acuerdo con fp32 y coseno sobre un conjunto de validacion propio.

## Benchmarks y rendimiento

El autor publica una evaluacion de precision frente al modelo fp32 original, obtenida descuantizando cada archivo y ejecutandolo en el mismo modelo PyTorch. Las puntuaciones, salvo el coseno, estan multiplicadas por 100 y se calculan sobre 277 ejemplos de validacion.

| Tipo de archivo | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 79,42 | - | - |
| F32 | 79,42 | 100,00 | 1,0000 |
| F16 | 79,06 | 99,64 | 0,9961 |
| Q8_0 | 79,06 | 99,64 | 0,9934 |
| Q6_K | 79,06 | 99,64 | 0,9934 |
| Q5_K_M | 78,70 | 98,56 | 0,9719 |
| Q4_K_M | 79,42 | 99,28 | 0,9844 |

En cuanto a velocidad, el autor indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch para una secuencia (y entre 2,0 y 3,5 veces para un lote de 8), medido en un Core Ultra 7 265K con 18 hilos sobre los encoders extratiny, small y base. Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8.

## Requisitos de hardware

- VRAM estimada: no aplica, el runtime esta disenado para ejecucion en CPU.
- Memoria en disco: 133,9 MiB (F32), 69,0 MiB (F16), 38,6 MiB (Q8_0 y Q6_K), 30,5 MiB (Q5_K_M), 28,8 MiB (Q4_K_M).
- GPU recomendadas: no se requiere GPU; el runtime C++ es de CPU.
- Cabe en cualquier equipo consumer, incluidos mini-PC y dispositivos edge, por el tamano reducido de los archivos.
- Opciones de despliegue: runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python) y carga descuantizada en el modelo PyTorch original. No funciona en `llama-server` ni `llama-embedding`, porque llama.cpp no reconoce esta arquitectura a pesar de compartir el contenedor GGUF y los formatos de cuantizacion de ggml.
- Latencia y throughput: el autor reporta ratios de aceleracion frente a PyTorch fp32 (2,3x-5,0x en secuencia unica, 2,0x-3,5x en lote de 8) en Core Ultra 7 265K; no se publican valores absolutos de latencia en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-rte-gguf | 34,19 M | No disponible | GGUF (6 cuantizaciones) | MIT | Runtime C++ propio, solo CPU, solo ingles |
| NexteraBERTv2-tiny-rte (base) | 34,19 M | No disponible | Pesos PyTorch | MIT | Modelo original sin cuantizar |
| Otros encoders BERT tiny en GGUF | No disponible | No disponible | GGUF | Variable | No hay datos de comparacion en la informacion disponible |

No se dispone de datos de benchmarks frente a modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay capacidades multilingues declaradas.
- La longitud de contexto no esta documentada en la ficha; no debe asumirse un maximo concreto sin verificarlo en el modelo base.
- Los archivos GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) ni en herramientas compatibles con llama.cpp que dependan del reconocimiento de arquitectura; requieren el runtime NexteraBERTv2.cpp.
- La evaluacion de precision se ha realizado sobre solo 277 ejemplos de validacion, por lo que las diferencias entre cuantizaciones deben interpretarse con cautela.
- El runtime C++ cuantiza las activaciones a 8 bits en los tipos cuantizados, lo que introduce una fuente adicional de error frente a la inferencia fp32 en PyTorch.
- Al ser un modelo de clasificacion entrenado para RTE, su uso fuera de esa tarea o de tareas de clasificacion de secuencias en ingles no esta validado.
- No se han documentado sesgos especificos ni riesgos de alucinacion en la informacion disponible, aunque al ser un clasificador la salida son logits y no texto generado.
- La licencia MIT permite uso comercial sin restricciones, pero conviene revisar la model card del modelo base por si incluye condiciones adicionales no reflejadas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-rte
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
