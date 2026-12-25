# RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jcomqa-gguf es la distribucion cuantizada en formato GGUF del modelo NexteraBERTv2-JaEn-tiny-jcomqa, un encoder de arquitectura NexteraBERTv2 afinado para tareas de clasificacion de opcion multiple en japones e ingles (el sufijo jcomqa hace referencia a un conjunto de preguntas de opcion multiple en japones). Lo publica el investigador independiente japones RikkaBotan y esta orientado a evaluar y puntuar alternativas de respuesta, no a generar texto libre.

La relevancia de esta publicacion concreta es que traslada un modelo encoder fino a contenedores GGUF auto-contenidos (pesos, hiperparametros, tokenizador y cabeza del modelo en un solo archivo) que se ejecutan en CPU mediante el runtime en C++ NexteraBERTv2.cpp, sin depender de PyTorch. Los ficheros emplean los formatos de cuantizacion de ggml (los mismos tipos que usa llama.cpp), pero llama.cpp no reconoce esta arquitectura, de modo que no cargan en `llama-server` ni en `llama-embedding`.

El repositorio ocupa 0,5 GB e incluye seis variantes de cuantizacion que van de 204,6 MiB (F32) a 43,1 MiB (Q4_K_M), lo que permite desplegar el modelo en equipos sin GPU con una huella de memoria muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, tag `nexterabert_v2`) |
| Parametros totales | no disponible (tamano "tiny", sin cifra publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; runtime propio, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo encoder de la familia NexteraBERTv2, afinado para clasificacion de opcion multiple (pipeline `text-classification`, con una cabeza de seleccion entre alternativas). Segun la model card, cada fichero GGUF contiene los pesos, los hiperparametros, el tokenizador y la cabeza del modelo. La cuantizacion se aplica unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos se mantienen en coma flotante de 32 bits. Los tipos K exigen filas de un multiplo de 256 pesos y, en el resto de filas, se aplica el tipo uniforme mas cercano (la regla de llama.cpp).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card tampoco describe innovaciones de atencion o decodificacion especulativa; el elemento tecnico diferencial es el runtime en C++ que cuantiza tambien las activaciones de los tipos cuantizados a 8 bits y ejecuta con un kernel int8.

## Capacidades

- Clasificacion de opcion multiple: la API expuesta (`choose`) devuelve probabilidades para una lista de alternativas dado un enunciado.
- Puntuacion de respuestas candidatas en tareas de comprension lectora y QA.
- Procesamiento bilingue japones-ingles.
- Ejecucion en CPU sin PyTorch mediante `nexterabertv2-cli` o su binding de Python.
- Lectura de archivos GGUF auto-contenidos (pesos, tokenizador, hiperparametros y cabeza en un unico fichero).
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de vision o audio.

## Casos de uso

- Evaluacion automatica de examenes tipo test en japones: dado un enunciado y varias opciones, el modelo devuelve la distribucion de probabilidad sobre cada alternativa, lo que permite corregir respuestas y obtener una puntuacion de confianza.
- Reranking de respuestas en un pipeline de QA: se generan varios candidatos con un modelo generativo y NexteraBERTv2 puntua cada uno para seleccionar el mas probable.
- Filtrado de FAQs bilingues: clasificar consultas de usuario contra un conjunto cerrado de respuestas predefinidas en japones o ingles.
- Clasificacion de intenciones en chatbots de atencion al cliente: asignar cada mensaje a una de N intenciones conocidas aprovechando la cabeza de opcion multiple.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con un archivo Q4_K_M de 43,1 MiB, es viable en servidores modestos, contenedores ligeros o dispositivos edge.
- Experimentacion e investigacion reproducible: los ficheros F32/F16 permiten comparar la degradacion por cuantizacion frente al modelo original en PyTorch, con acuerdos medidos entre el 99,20 % y el 100,00 %.
- Integracion en aplicaciones de escritorio o CLI en C++: el runtime `nexterabertv2-cli` no requiere dependencias de Python ni de PyTorch, lo que simplifica la distribucion binaria.

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad de cada cuantizacion frente al modelo fp32 original (evaluada con 500 ejemplos de validacion, posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 1,0000 |
| Q6_K | 99,80 | 1,0000 |
| Q5_K_M | 99,40 | 0,9966 |
| Q4_K_M | 99,20 | 0,9985 |

En cuanto a velocidad, la model card informa de que, con el runtime en C++, Q4_K_M es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 (entre 2,0 y 3,5 veces para un lote de 8), medido en una Core Ultra 7 265K con 18 hilos sobre los encoders extratiny, small y base en ingles. Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8; el tipo solo afecta al tamano y a la precision. Ademas, segun la card, Q8_0 se mantiene a menos de 0,4 puntos del fp32 y Q4_K_M a menos de 1,3 puntos en los modelos comprobados.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra de VRAM; el runtime es de CPU. El peso en disco/memoria varia entre los 204,6 MiB del F32 y los 43,1 MiB del Q4_K_M.
- GPU recomendadas: no aplica; la model card describe ejecucion en CPU. No se menciona soporte GPU.
- GPU de consumo: no aplica en el diseno actual (ejecucion CPU via NexteraBERTv2.cpp).
- Opciones de despliegue: `nexterabertv2-cli` (C++), binding de Python `nexterabertv2_cpp` del repositorio NexteraBERTv2.cpp, y `python/nexterabert_v2_gguf.py` para cargar el archivo en el modelo PyTorch (descuantizado, no mas rapido). No es compatible con llama.cpp, `llama-server`, `llama-embedding`, vLLM, Ollama ni TGI.
- Latencia y throughput: la model card indica que Q4_K_M en el runtime C++ es de 2,3 a 5,0 veces mas rapido que el fp32 de PyTorch en una Core Ultra 7 265K con 18 hilos; no se publican numeros absolutos de milisegundos ni de tokens por segundo.

## Comparativa con modelos similares

La informacion disponible no permite construir una comparativa fiable con alternativas concretas (mismo tamano o misma tarea). No se dispone de parametros totales, contexto ni resultados de benchmarks de este modelo, por lo que cualquier comparacion numerica seria especulativa.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcomqa-gguf | no disponible | no disponible | no disponible | cc-by-sa-4.0 | GGUF (runtime propio) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: aunque los archivos son GGUF, llama.cpp no reconoce la arquitectura NexteraBERTv2, por lo que no cargan en `llama-server` ni en `llama-embedding`; es necesario usar el runtime propio.
- Modelo solo encoder de opcion multiple: no genera texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- Alcance linguistico limitado: solo japones e ingles.
- Sin GPU: el diseno actual es de ejecucion en CPU mediante NexteraBERTv2.cpp; no se documenta ruta GPU.
- Cuantizacion con perdida mesurable: Q5_K_M y Q4_K_M presentan acuerdo con fp32 del 99,40 % y 99,20 % respectivamente, y la card advierte de que el runtime C++ cuantiza tambien las activaciones a 8 bits en los tipos cuantizados.
- Licencia cc-by-sa-4.0: permite uso comercial pero impone atribucion y comparticion bajo la misma licencia (ShareAlike); conviene revisar las implicaciones si se integra en productos propietarios.
- Riesgo de alucinacion: al tratarse de un clasificador de opcion multiple, el riesgo se manifiesta como asignacion erronea de probabilidad a opciones plausibles; no se han publicado datos de calibracion ni de sesgos en la informacion disponible.
- No se publican parametros totales, longitud de contexto ni evaluaciones de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa
- Runtime C++ (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Imagen de latencias del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Autor en X (Twitter): https://twitter.com/peony__snow
