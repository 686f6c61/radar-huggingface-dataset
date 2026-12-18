# Withermen/moondream3.1-9B-A2B-brasa

## Resumen

`moondream3.1-9B-A2B-brasa` es una version comprimida del modelo `moondream/moondream3.1-9B-A2B` publicada por el usuario Withermen, empaquetada en el formato `.bcp` (Brasa Compressed Package) mediante la libreria `brasa-cpp`. El modelo base es un transformer de mezcla de expertos (MoE) con 9.000 millones de parametros totales y aproximadamente 2.000 millones activos por token, segun indica el sufijo `9B-A2B` del identificador.

La ficha tecnica de este repositorio se centra en la cuantizacion: aplica `BRASA-VQ` a 2,31 bits a los expertos MoE y `Q4_G32` a las capas principales, reduciendo el peso en disco de 10,505 GB a 3,337 GB (3,15 veces menos) con una retencion ponderada de pesos estimada del 96,1 % respecto al original. Es relevante porque demuestra que un MoE de 9B puede ejecutarse en GPU de consumo y en entornos gratuitos como Google Colab T4 o Kaggle con una perdida de calidad medida, y porque el autor publica una implementacion propia (`brasa-cpp`) con kernels CUDA `__dp4a` y un servidor compatible con la API de OpenAI.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion muy reciente y poco adoptada. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun el sufijo `9B-A2B` del modelo base; detalles de capas no disponibles |
| Parametros totales | 9B (9.000 millones, segun el identificador del modelo base) |
| Parametros activos | ~2B (2.000 millones, segun el identificador `A2B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `BRASA-VQ` 2,31 bits (expertos MoE) + `Q4_G32` (capas principales); formato `.bcp` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bcp` (Brasa Compressed Package), cargable con `brasa-cpp`; el modelo base usa `safetensors` (FP8 + BF16) |
| Tamano en disco | 3,337 GB (frente a 10,505 GB del original) |
| Libreria | `brasa-cpp` |
| Pipeline | `text-generation` |
| Modelo base | `moondream/moondream3.1-9B-A2B` |

## Arquitectura y entrenamiento

El modelo base `moondream/moondream3.1-9B-A2B` es un transformer con arquitectura de mezcla de expertos (MoE) de 9B parametros totales y ~2B activos, segun la nomenclatura del identificador. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de expertos por capa ni sobre el dataset de entrenamiento, el numero de tokens procesados o si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio no esta en la arquitectura sino en el esquema de compresion propietario del autor: `BRASA-VQ` (cuantizacion vectorial a 2,31 bits) aplicada a los expertos MoE y `Q4_G32` (cuantizacion de grupo de 32 a 4 bits) a las capas principales, empaquetado todo en `.bcp`. El autor reporta una similitud coseno de 0,99528 en las capas principales y de 0,95250 y 0,95226 en los expertos MoE, con una retencion ponderada global de ~96,1/100. La libreria `brasa-cpp` incluye un kernel CUDA `__dp4a` para matvec que el autor mide en 0,219 ms por llamada (58,71 veces mas rapido que sin cache) con similitud coseno de 0,999987.

## Capacidades

- Generacion de texto en modo conversacional y streaming (`model.chat_stream`).
- Razonamiento aritmetico y de conocimiento general: el autor reporta aciertos exactos en `15+27` (respuesta `42`) y en "capital de Japon" (respuesta `The capital of Japan is Tokyo.`).
- Generacion de codigo: el autor reporta una respuesta con un error sintactico menor (`s[::-reverse=True]` en lugar de `s[::-1]`) en la tarea de invertir una cadena.
- Servidor compatible con la API de OpenAI mediante `brasa serve`, lo que habilita integracion con clientes y frameworks que hablan el protocolo OpenAI.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: no disponibles para este repositorio (el pipeline declarado es `text-generation`).

## Casos de uso

- Despliegue en GPU de consumo: con 3,337 GB de pesos en `.bcp`, el modelo cabe en tarjetas de 8 GB y en GPUs de 16 GB con margen para KV cache, lo que permite ejecutar un MoE de 9B en equipos de escritorio con CUDA.
- Pruebas gratuitas en la nube: el autor proporciona notebooks listos para Google Colab (T4) y Kaggle, utiles para evaluar el modelo sin infraestructura propia antes de decidir un despliegue.
- Servidor local compatible con OpenAI: `brasa serve` expone el modelo en el puerto 8000 con el protocolo de OpenAI, de modo que aplicaciones ya escritas contra `openai` pueden apuntar a `http://localhost:8000` sin cambios de codigo.
- Prototipado de asistentes conversacionales: el streaming por chunks (`chat_stream`) permite construir interfaces de chat con respuesta incremental sin esperar a la generacion completa.
- Investigacion sobre cuantizacion extrema de MoE: el repositorio publica metricas de similitud coseno por tipo de capa (0,995 en capas principales, 0,952 en expertos), lo que sirve como referencia para estudiar el impacto de 2,31 bits en expertos frente a 4 bits en el resto.
- Evaluacion comparativa de formatos: al convivir con el modelo base en `safetensors` (10,505 GB), permite medir en un mismo entorno la relacion tamano-calidad entre FP8/BF16 y `.bcp` en tareas de QA y generacion de codigo.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: la reduccion de 7,168 GB facilita distribuir el modelo en contenedores o nodos edge donde el peso en disco es el cuello de botella.

## Benchmarks y rendimiento

El autor publica una comparativa entre el modelo original en `safetensors` (FP8 + BF16) y la version `.bcp` (`BRASA-VQ + Q4_G32`):

| Metrica | Original (FP8 + BF16) | Brasa `.bcp` (BRASA-VQ + Q4_G32) | Diferencia / perdida |
|---|---|---|---|
| Tamano en disco | 10,505 GB | 3,337 GB | 3,15x menor (-7,168 GB) |
| Similitud coseno de capas principales (`Q4_G32`) | 1,00000 | 0,99528 | -0,47 % |
| Similitud coseno de expertos MoE (`BRASA-VQ`) | 1,00000 | 0,95250 / 0,95226 | -4,76 % |
| Retencion ponderada global | 100 / 100 | ~96,1 / 100 | ~3,9 % de perdida por cuantizacion |
| QA local (`Math: 15+27`, `Geo: Japan`) | Aprobado | `42`, `The capital of Japan is Tokyo.` | 2/2 exactos |
| Codigo local (`Reverse string s`) | Aprobado | `s[::-reverse=True]` | Error sintactico menor |
| Kernel CUDA `__dp4a` matvec | — | 0,219 ms/llamada (58,71x frente a sin cache) | Similitud coseno 0,999987 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores son medidas internas del autor sobre tareas puntuales y similitud de pesos, no evaluaciones de conjunto de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 3,337 GB; con KV cache y overhead de ejecucion, el modelo cabe en GPUs de 8 GB y con holgura en 16 GB. No se dispone de una cifra oficial de VRAM pico.
- GPU recomendadas: el autor valida en Google Colab T4 y Kaggle (ambos con GPU NVIDIA con CUDA), y la libreria `brasa-cpp` usa kernels CUDA `__dp4a`, por lo que requiere GPU NVIDIA con soporte CUDA. No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, segun el tamano de 3,337 GB y las pruebas en T4; no se especifican modelos concretos de consumo (RTX 3060, 4090, etc.).
- Opciones de despliegue: `brasa-cpp` (libreria Python y servidor `brasa serve` compatible con la API de OpenAI), con instalacion via `pip install -q --upgrade brasa-cpp`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 0,219 ms por llamada en el kernel CUDA `__dp4a` matvec (58,71 veces mas rapido que sin cache), pero no se publica throughput de generacion en tokens por segundo ni latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Withermen/moondream3.1-9B-A2B-brasa` | 9B totales, ~2B activos (MoE) | no disponible | `.bcp` (BRASA-VQ 2,31 bits + Q4_G32), 3,337 GB | Apache 2.0 | Hugging Face, `brasa-cpp` |
| `moondream/moondream3.1-9B-A2B` (modelo base) | 9B totales, ~2B activos (MoE) | no disponible | `safetensors` (FP8 + BF16), 10,505 GB | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos MoE de tamano similar (por ejemplo, variantes de 8B-9B con 2B activos) en parametros, contexto, rendimiento o licencia. La unica comparativa documentada es la del propio autor entre el modelo base y su version cuantizada.

## Limitaciones y advertencias

- La cuantizacion a 2,31 bits en los expertos MoE reduce la similitud coseno de pesos al 95,2 %, con una perdida ponderada global estimada del ~3,9 %; en tareas sensibles a precision (codigo, matematicas complejas) puede degradar la calidad mas que en el modelo original.
- El propio autor documenta un error sintactico en la prueba de generacion de codigo (`s[::-reverse=True]` en lugar de `s[::-1]`), lo que sugiere que la cuantizacion afecta a la exactitud en tareas de codigo.
- El repositorio tiene 0 descargas y 1 like, y fue creado el 2026-12-06 con actualizacion el 2026-12-08: es una publicacion muy reciente y sin validacion independiente de la comunidad.
- La libreria `brasa-cpp` y el formato `.bcp` son propietarios del autor; no hay soporte documentado en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad y aumenta el riesgo de dependencia de un proyecto pequeno.
- Requiere GPU NVIDIA con CUDA por el uso de kernels `__dp4a`; no se menciona soporte para CPU, Apple Silicon ni ROCm.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinacion especificos del modelo base; estas advertencias deben consultarse en la ficha del modelo original `moondream/moondream3.1-9B-A2B`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la libreria de carga deben verificarse por separado antes de un despliegue en produccion.
- No hay benchmarks estandar publicados; las metricas del autor son medidas internas sobre tareas puntuales y similitud de pesos, no una evaluacion de conjunto de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Withermen/moondream3.1-9B-A2B-brasa
- Modelo base: https://huggingface.co/moondream/moondream3.1-9B-A2B
- Repositorio GitHub de `brasa-cpp`: https://github.com/withermen/brasa-cpp
- Notebook de Google Colab: https://colab.research.google.com/github/withermen/brasa-cpp/blob/main/brasa_colab_test.ipynb
- Notebook de Kaggle: https://kaggle.com/kernels/welcome?src=https://github.com/withermen/brasa-cpp/blob/main/brasa_colab_test.ipynb
