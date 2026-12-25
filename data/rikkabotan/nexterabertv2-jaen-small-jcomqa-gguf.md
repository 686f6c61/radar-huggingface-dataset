# RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-small-jcomqa-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa, un encoder afinado para clasificacion de texto y seleccion de opciones multiples (multiple-choice) en japones e ingles. Lo publica el investigador independiente RikkaBotan (Rikka-Botan), autor tambien del runtime C++ NexteraBERTv2.cpp, sobre el que se ejecutan estos ficheros.

El modelo resuelve tareas de clasificacion y eleccion entre alternativas en dominios de preguntas-respuestas en japones e ingles: dado un enunciado y varias opciones, devuelve probabilidades para cada una. Su relevancia practica reside en que los ficheros GGUF permiten inferencia en CPU sin PyTorch ni GPU, con cuantizaciones de 4 a 16 bits que conservan entre el 98,00 % y el 100,00 % de acuerdo con el modelo fp32 original.

El repositorio incluye seis cuantizaciones (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que ocupan entre 333,4 MiB y 59,5 MiB. Cada fichero es autocontenido: contiene pesos, hiperparametros, tokenizer y cabeza de clasificacion. La arquitectura declarada es "nexterabert_v2", de tipo encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo NexteraBERTv2 (tag `nexterabert_v2`) |
| Parametros totales | no disponible (el repo ocupa 0,8 GB con las seis cuantizaciones; el fichero F32 pesa 333,4 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

NexteraBERTv2 es una arquitectura de encoder propia del autor, etiquetada como `nexterabert_v2`. El modelo base es RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa, afinado para tareas de multiple-choice en japones e ingles con la cabeza de clasificacion incluida en los ficheros cuantizados. Se indica que la cuantizacion solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en coma flotante de 32 bits. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion principal en esta publicacion es el pipeline de cuantizacion y ejecucion: los ficheros usan el contenedor GGUF y los formatos ggml de llama.cpp, pero llama.cpp no conoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. Se ejecutan en CPU mediante el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), que no requiere PyTorch. En el runtime C++, las cuantizaciones K de tipo K usan kernel int8 para las activaciones, por lo que todos los tipos cuantizados corren a la misma velocidad.

## Capacidades

- Clasificacion de texto y seleccion entre opciones multiples (pipeline `text-classification`), con salida de probabilidades por opcion mediante el metodo `choose`.
- Procesamiento bilingue japones e ingles.
- Inferencia en CPU sin dependencias de PyTorch ni GPU, a traves del runtime C++ NexteraBERTv2.cpp.
- Ejecucion autocontenida: cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza del modelo.
- Cuantizacion selectiva: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings.
- Carga de ficheros GGUF tambien en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py` (descuantizado, menor en disco pero no mas rapido).
- No se declaran capacidades de generacion de texto libre, tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Evaluacion de preguntas tipo test en japones e ingles: el modelo recibe un enunciado y una lista de alternativas y devuelve probabilidades, lo que permite seleccionar la opcion mas probable en sistemas de examenes o evaluacion educativa.
- Filtrado de respuestas en asistentes conversacionales: clasificar candidatos generados por otro modelo y elegir el mas adecuado segun las probabilidades del encoder.
- Etiquetado de categorias en contenidos bilingues: usar la cabeza de clasificacion para asignar una categoria entre un conjunto cerrado, aprovechando el soporte de ja y en.
- Despliegue en entornos sin GPU: el fichero Q4_K_M (59,5 MiB) puede ejecutarse en CPU con el runtime C++ sin PyTorch, adecuado para entornos embebidos o servidores ligeros.
- Prototipado rapido en portatiles: la version Q8_0 (93,8 MiB) mantiene un 99,60 % de acuerdo con fp32 y funciona en un portatil sin aceleracion dedicada.
- Clasificacion en procesos de CI o scripts de automatizacion: la inferencia en CPU con `nexterabertv2-cli` encaja en pipelines de validacion de datos o moderacion preliminar donde no hay GPU disponible.
- Investigacion sobre cuantizacion en modelos encoder: el modelo incluye metricas de acuerdo y coseno por tipo de cuantizacion, util para reproducir y comparar tecnicas de cuantizacion.

## Benchmarks y rendimiento

El modelo card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). La unica evaluacion disponible es la fidelidad de las cuantizaciones frente al modelo fp32, medida en 500 ejemplos de validacion (posiciones enmascaradas para un encoder):

| Fichero | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,40 | 0,9995 |
| Q5_K_M | 99,60 | 0,9989 |
| Q4_K_M | 98,00 | 0,9971 |

Segun el autor, el runtime C++ tambien cuantiza las activaciones a 8 bits en los tipos cuantizados; Q8_0 se mantuvo dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 puntos. En velocidad, sobre un Core Ultra 7 265K con 18 hilos y encoders extratiny/small/base en ingles, Q4_K_M en el runtime C++ es 2,3x a 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x para un lote de 8).

## Requisitos de hardware

- VRAM: no se requiere GPU; la inferencia es en CPU con el runtime C++.
- Tamaño en disco ambiante: 333,4 MiB (F32), 170,3 MiB (F16), 93,8 MiB (Q8_0), 76,5 MiB (Q6_K), 67,8 MiB (Q5_K_M) y 59,5 MiB (Q4_K_M).
- Cabe en cualquier equipo de consumo, incluso en Raspberry Pi o mini-PC de gama baja, por el tamaño reducido y la ejecucion en CPU.
- GPU recomendadas: no aplica; no se documenta soporte de GPU para este runtime.
- Despliegue: runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python). No se puede cargar en llama.cpp (`llama-server`, `llama-embedding`), vLLM, TGI ni Ollama, porque no reconocen esta arquitectura.
- Latencia y throughput: para Q4_K_M, 2,3x a 5,0x mas rapido que PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos, un unico ejemplo); 2,0x a 3,5x para lote de 8. Todas las cuantizaciones cuantizadas comparten velocidad al usar kernel int8.
- Compilacion: `cmake -B build && cmake --build build --config Release -j`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas frente a modelos de la misma categoria en la informacion proporcionada. La principal diferencia practica frente a encoders equivalentes es el formato de ejecucion: los GGUF generados por este proyecto no son compatibles con llama.cpp y exigen el runtime de NexteraBERTv2.cpp.

| Modelo | Formato | Contexto | Licencia | Estado |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jcomqa-gguf | GGUF (ggml) | no disponible | cc-by-sa-4.0 | Disponible |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: aunque usa GGUF, llama.cpp no reconoce la arquitectura, por lo que estos ficheros no cargan en `llama-server` ni `llama-embedding`; es necesario compilar NexteraBERTv2.cpp.
- Solo japones e ingles: no hay soporte declarado para castellano ni otros idiomas.
- Licencia cc-by-sa-4.0: permite uso comercial pero exige atribucion, compartir obras derivadas bajo la misma licencia y no es compatible con licencias mas restrictivas. La cuantizacion no cambia las condiciones del modelo base.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de sesgo ni de robustez publicadas; al ser un encoder afinado, hereda los sesgos de su dataset de entrenamiento, no disponible.
- Tamaño de contexto no documentado: limita la evaluacion de tareas con entradas largas.
- Calidad Q4_K_M: aun mantiene 98,00 % de acuerdo con fp32, pero la degradacion crece con entradas complejas; para produccion sensible conviene validar con datos propios.
- Inferencia exclusivamente CPU: no hay soporte GPU documentado, lo que limita el throughput en despliegues de alta concurrencia.
- Licencia del runtime: no se especifica en la informacion disponible la licencia exacta de NexteraBERTv2.cpp, indispensable si se integra en un producto.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow
