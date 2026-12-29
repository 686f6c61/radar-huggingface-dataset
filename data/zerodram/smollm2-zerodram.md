# zerodram/SmolLM2-ZeroDRAM

## Resumen

SmolLM2-ZeroDRAM es un paquete de dos modelos de chat extremadamente pequenos (135 y 360 millones de parametros) derivados de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct de Hugging Face, recompilados y cuantizados mediante el compresor propio de ZeroDRAM. El objetivo es ejecutar generacion de texto conversacional con un consumo de memoria de entre 6,6 y 10 MB, lo que permite desplegar el modelo en dispositivos con recursos minimos o probar la herramienta ZeroDRAM en menos de un minuto.

Los archivos no son los pesos originales: han sido redondeados y reajustados, por lo que las respuestas difieren de las de los modelos base. Ademas, solo funcionan con ZeroDRAM version 1.0 o superior, no con llama.cpp, Transformers ni otros runners. Por su tamano y velocidad (hasta 770 tokens por segundo en un MacBook Air M4), son utiles como banco de pruebas y para prototipos en hardware muy limitado, pero no para tareas de produccion con requisitos de precision.

El modelo es relevante ahora por su propuesta radical de eficiencia: demuestra que es posible ejecutar modelos de lenguaje con menos de 10 MB de RAM mediante un formato y un motor de inferencia especializados, una linea de investigacion distinta a la cuantizacion convencional (GGUF, bitsandbytes) que suele operar en rangos de 1-4 bits y consumos de cientos de MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM2), empacado en formato .zdram |
| Parametros totales | 135M y 360M (dos variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propia de ZeroDRAM (archivos "compact" y "fast" con los mismos pesos) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | .zdram (solo compatible con ZeroDRAM 1.0+) |
| Tamano del repositorio | 0,6 GB |
| Variantes de archivo | compact-360m-fast.zdram (235 MB), compact-360m.zdram (191 MB), compact-135m-fast.zdram (83 MB), compact-135m.zdram (67 MB) |
| Memoria en ejecucion | 6,6 MB a 10 MB segun variante y flag --memory |
| Tokens por segundo | 22 (360m, 10 MB), 351 (360m-fast), 54 (135m, 10 MB), 770 (135m-fast) |
| Pipeline | text-generation |
| Libreria | zerodram |

## Arquitectura y entrenamiento

Los modelos base son SmolLM2-135M-Instruct y SmolLM2-360M-Instruct, transformers pequenos entrenados por Hugging Face para generacion de texto e instrucciones. ZeroDRAM no reentrena los modelos: toma los pesos publicados, los redondea y los ajusta de nuevo con su propio algoritmo de compresion para producir los archivos .zdram.

La innovacion tecnica principal es el formato y el motor de inferencia, no el modelo en si. Cada variante dispone de dos archivos ("compact" y "fast") que contienen los mismos pesos en formas distintas: la version normal minimiza memoria en ejecucion (6,6-7,9 MB) a costa de velocidad (22-54 tokens/s), mientras que la version "fast" usa unos 10 MB y cache de sistema para alcanzar 351-770 tokens/s. Segun el autor, el flag --memory cambia la velocidad pero nunca la respuesta. No se detallan en la informacion disponible los datos exactos de entrenamiento (numero de tokens, composicion del corpus, RLHF/DPO) de los modelos originales.

## Capacidades

- Generacion de texto y chat conversacional en ingles sencillo.
- Instrucciones basicas (derivadas de las versiones Instruct).
- Compatible con la interfaz tipo OpenAI del subcomando `serve`, lo que permite integrarlo en programas cliente.
- Ejecucion en memoria muy reducida (6,6-10 MB), adecuada para dispositivos embebidos o sistemas con RAM minima.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible.
- Multiples preguntas de evaluacion registradas por el autor (ocho preguntas con respuesta completa), pero sin metricas publicadas.

## Casos de uso

- Pruebas de la herramienta ZeroDRAM: los archivos permiten en menos de un minuto tener una demo de chat funcional con `python/zerodram/zerodram get smollm2-360m` y `zerodram chat smollm2-360m --memory 10`.
- Dispositivos muy pequenos: placas con 10-50 MB de RAM libre pueden ejecutar el modelo para respuestas cortas en ingles.
- Prototipado de interfaces de chat: el subcomando `serve --open` expone una pagina web con API compatible con OpenAI, util para conectar clientes y validar flujos antes de usar un modelo mayor.
- Generacion de respuestas triviales en entornos sin GPU ni acelerador: la variante `compact-135m-fast.zdram` alcanza 770 tokens/s en un MacBook Air M4.
- Investigacion sobre compresion de modelos: comparar las respuestas de los archivos .zdram con las de llama.cpp sobre los mismos modelos base permite estudiar la degradacion introducida por la recompresion.
- Integracion en scripts de automatizacion donde el texto generado es una salida auxiliar (etiquetas, respuestas cortas) y el coste de memoria es el factor limitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son los del autor sobre un MacBook Air M4, midiendo respuestas completas a ocho preguntas:

| Archivo | Tamano | Memoria | Tokens/s | Proposito |
|---|---|---|---|---|
| compact-360m-fast.zdram | 235 MB | 10 MB + archivo en cache | 351 | Velocidad |
| compact-360m.zdram | 191 MB | 7,9 MB | 22 | Minima memoria |
| compact-135m-fast.zdram | 83 MB | 7 MB + archivo en cache | 770 | Velocidad |
| compact-135m.zdram | 67 MB | 6,6 MB | 54 | Minima memoria |

El autor remite a `docs/results.md` del repositorio ZeroDRAM para ver la cercania a los originales frente a archivos de llama.cpp.

## Requisitos de hardware

- Inferencia con 6,6-10 MB de RAM en ejecucion, independientemente de la GPU; el modelo no requiere GPU.
- GPU recomendadas: no aplica; se ejecuta en CPU (probado en Apple Silicon M4).
- Cabe en cualquier equipo, incluidos sistemas con poca memoria; la version "fast" requiere ademas el archivo (67-235 MB) en la cache del sistema.
- Opciones de despliegue: unicamente el runtime ZeroDRAM 1.0+ (CLI `zerodram chat` o `zerodram serve`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 351 tokens/s (360m-fast), 770 tokens/s (135m-fast), 22 tokens/s (360m), 54 tokens/s (135m), medidos en MacBook Air M4 con respuestas completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-ZeroDRAM | 135M y 360M | no disponible | .zdram / solo ZeroDRAM | Apache-2.0 | Repo HF (`zerodram/SmolLM2-ZeroDRAM`) y app Mac |
| SmolLM2-135M-Instruct | 135M | no disponible en la informacion | safetensors / Transformers y llama.cpp | Apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en la informacion | safetensors / Transformers y llama.cpp | Apache-2.0 | Hugging Face |

La diferencia principal frente a los originales es el runtime: ZeroDRAM es un formato propietario de ejecucion que reduce la memoria a decenas de MB, pero no funciona con el resto del ecosistema. Los modelos base son mas flexibles y se ejecutan en herramientas estandar, aunque en formatos GGUF suelen ocupar cientos de MB. No se dispone de otros modelos comparables con direccionamiento por memoria de 10 MB.

## Limitaciones y advertencias

- No son los pesos originales: el redondeo y reajuste del compresor provoca respuestas distintas a las de SmolLM2; el autor advierte que "son a menudo incorrectas".
- Solo funcionan con ZeroDRAM 1.0+; no son compatibles con llama.cpp, Transformers ni otros runners, lo que limita su portabilidad.
- Idioma unico practico: ingles sencillo; no hay soporte multilingue declarado.
- En las variantes de minima memoria la velocidad cae a 22-54 tokens/s; la variante "fast" necesita cache de sistema.
- Sin datos de contexto, benchmarks ni detalles de entrenamiento en la informacion disponible; no deben usarse donde se requiera precision factual.
- Licencia Apache-2.0: permite uso comercial, pero el formato y el runtime son especificos de ZeroDRAM, por lo que el coste de mantenimiento en produccion recae en el proyecto propietario.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta y creado el 2026-12-24: proyecto muy reciente, sin avales externos; el autor declara que no ha sido creado ni revisado por Hugging Face.
- Riesgo elevado de alucinacion y de respuestas incorrectas por el tamano del modelo base y la recompresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/SmolLM2-ZeroDRAM
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Documentacion de resultados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- Documentacion del compresor: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/compression.md
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
