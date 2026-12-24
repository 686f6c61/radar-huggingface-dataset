# YauhenBichel/tiny-python-llm-14m

## Resumen

tiny-python-llm-14m es un modelo de lenguaje de tipo GPT, entrenado desde cero por YauhenBichel (identificador `YauhenBichel/tiny-python-llm-14m`), orientado exclusivamente a codigo Python. Cuenta con 13,98 millones de parametros totales, una arquitectura de decoder de 6 capas, 6 cabezas de atencion y una anchura de 384, con una longitud de contexto de 512 tokens. Emplea su propio tokenizador BPE a nivel de bytes con un vocabulario de 8.192 tokens, entrenado unicamente sobre el texto de entrenamiento.

El modelo no resuelve tareas de programacion: obtiene un 0,6 % de acierto en HumanEval y un 0 % en MBPP. Su utilidad real se concentra en la completacion sub-linea (indentacion, cierre de cadenas y parentesis, finalizacion de una linea) a bajo coste en CPU, con un throughput medido de 520 tokens por segundo y un pico de memoria de 449 MB en un Apple M3 Pro. Es relevante como referencia educativa y como linea base aprendida y barata para investigacion sobre modelos pequenos entrenados desde cero.

El entrenamiento se realizo en un servidor domestico con una GPU AMD bajo ROCm, con un limite de memoria de 16 GiB, durante 8.000 pasos (unos 131 millones de tokens). El repositorio de Hugging Face ocupa 0,2 GB e incluye el checkpoint de PyTorch con estado del optimizador, el tokenizador y los ficheros de configuracion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-style decoder con capa de salida compartida (tied output layer) |
| Parametros totales | 13.980.672 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch en precision estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | code (Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`ckpt.pt`, 168 MB, con configuracion, pesos y estado del optimizador) |
| Capas / cabezas / anchura | 6 / 6 / 384 |
| Tokenizador | byte-level BPE, vocabulario de 8.192 tokens |
| Entrenamiento | 8.000 pasos x batch 32 x 512 tokens = 131M tokens (~4 pasadas), lr 6e-4, 500 pasos de warmup |
| Datos de entrenamiento | 6.473 ficheros Python, 31,5M tokens (343 ficheros de validacion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de decoder GPT con atencion causal, seis capas, seis cabezas y una dimension de modelo de 384, con la capa de salida compartida con la matriz de embeddings. El tokenizador es un BPE a nivel de bytes con vocabulario de 8.192 tokens, entrenado exclusivamente sobre el corpus de entrenamiento, sin usar tokenizadores de terceros.

El corpus de entrenamiento consta de 6.473 ficheros Python que suman 31,5 millones de tokens, descartando los ficheros que no parsean. La fuente principal es la biblioteca estandar de CPython 3.12 (licencia PSF), complementada con los paquetes del entorno virtual del proyecto (torch, sympy, networkx, numpy, pygments, setuptools, huggingface_hub, fsspec, pytest, click, anyio, jinja2 y tokenizers), todos con licencias permisivas (BSD, MIT, Apache-2.0, MPL-2.0 y PSF). La division de entrenamiento y validacion se hace por fichero. El entrenamiento se ejecuto durante 8.000 pasos con batch de 32 y longitud de 512 (aproximadamente cuatro pasadas sobre los datos), con una tasa de aprendizaje de 6e-4 y 500 pasos de warmup, en un servidor domestico con una amplia GPU AMD bajo ROCm compartida mediante un contrato de alquiler con limite de memoria de 16 GiB. No hay informacion sobre RLHF, DPO o entrenamiento instruccional.

## Capacidades

- Generacion de texto de codigo Python a nivel de linea y sub-linea: indentacion, cierre de cadenas y parentesis, finalizacion de nombres.
- Completacion de codigo con contextos de hasta 512 tokens.
- Modelado de la estructura superficial de Python: patrones como `def`, `return` e indentacion consistente (99,0 % de indentacion correcta en la linea siguiente a `def`).
- Capacidad limitada de completar cuerpos de funcion que parseen (38,0 % a 96 tokens en modo greedy).
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- No dispone de soporte multilingue: el dominio es exclusivamente Python (`code`).
- No dispone de capacidades de vision, audio ni modo de razonamiento.
- Ejecucion en CPU con tokenizer cacheado y bajo consumo de memoria.

## Casos de uso

- Autocompletado sub-linea en editores ligeros: insertar el modelo en un plugin de IDE o editor para cerrar parentesis, comillas y bloques indentados en tiempo real; es adecuado porque ocupa 449 MB en CPU y genera a 520 tokens/s, sin necesidad de GPU.
- Linea base linguistica para investigacion: usar el modelo y su fichero `eval.json` como referencia reproducible (perplexity 6,04, bits por caracter 0,496) en estudios sobre modelos pequenos y entrenamiento desde cero.
- Ensenanza de entrenamiento de LLMs: acompanar el codigo en `github.com/YauhenBichel/tiny-python-llm` (`src/tinypy`) para explicar tokenizacion byte-level BPE, training loops y evaluacion completa en un entorno reproducible.
- Pruebas de tokenizacion y preprocesado: aprovechar el tokenizador BPE de 8.192 tokens para validar pipelines de datos sobre codigo Python sin recurrir a infraestructura pesada.
- Generacion de borradores sintacticos para filtrado: producir fragmentos que parseen (45 % de funciones generadas) como material semilla en experimentos de calidad de codigo o data augmentation con verificacion posterior.
- Generacion en entornos restringidos de memoria: desplegar en dispositivos edge o CPU conocidos sin GPU para tareas de autocompletado acotado, gracias a su huella de memoria y al checkpoint de 168 MB.

## Benchmarks y rendimiento

Los resultados publicados se midieron el 15 de diciembre de 2026 en un Apple M3 Pro, con programas ejecutados en un sandbox sin red (las soluciones canonicas pasan 164/164 y 257/257). Se comparan con codeparrot-small (111M de parametros, Python de GitHub) y un modelo estadistico 4-gram entrenado sobre los mismos 31,5M de tokens.

| Metrica | tiny-python-llm-14m | codeparrot-small | 4-gram |
|---|---|---|---|
| HumanEval pass@1 (greedy) | 0,6 % (1/164) | 4,3 % | 0 % |
| HumanEval pass@10 (n=20, T=0,8) | 0,6 % | 5,6 % | — |
| MBPP sanitized pass@1 (greedy) | 0 % | 0 % | 0 % |
| Bits per character (302.065 caracteres held-out) | 0,496 | 0,302 | 1,197 |
| Next token top-1 (espacios en blanco) | 93,8 % | 93,7 % | 79,5 % |
| Next token top-1 (identificadores) | 60,1 % | 73,1 % | 23,3 % |
| Indentacion correcta tras `def` | 99,0 % | 98,8 % | 91,0 % |
| Cierre con parentesis erróneo | 0 % | 0,6 % | 9,2 % |
| Siguiente linea exactamente correcta | 11,0 % | 16,4 % | 1,6 % |
| Cuerpo de funcion greedy que parsea (96 tokens) | 38,0 % | 74,5 % | 0 % |
| CPU: tokens/s con cache / memoria pico | 520 / 449 MB | 81 / 3.052 MB | 4.639 / 1.874 MB |

Resultados internos de entrenamiento publicados por el autor: validation loss 1,7977 y perplexity 6,04 en el conjunto de validacion completo (la mejor perdida del log, 1,7579, proviene de 20 batches de evaluacion y mide un muestreo distinto). El 45 % de las funciones generadas parsean.

## Requisitos de hardware

- VRAM estimada: no hay datos de VRAM especificos; el checkpoint PyTorch ocupa 168 MB y el pico de memoria en CPU medido es de 449 MB con cache de tokenizador.
- GPU recomendadas: no se documenta soporte optimizado para A100, H100 o RTX 4090; el entrenamiento original se realizo en una GPU AMD bajo ROCm con un limite de 16 GiB.
- Cabe en GPU consumer y en CPU: si, ejecuta en CPU con 449 MB de pico (medido en Apple M3 Pro); no se excluye ejecucion en GPU pero no hay informacion al respecto.
- Opciones de despliegue: el proyecto incluye el CLI `tinypy` (samples y eval) junto con el codigo fuente Apache-2.0 en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 520 tokens/s en CPU con cache frente a 81 tokens/s de codeparrot-small y 4.639 tokens/s del 4-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-python-llm-14m | 13,98M | 512 tokens | 0,6 % | Apache-2.0 | Hugging Face + GitHub |
| codeparrot-small | 111M | no disponible | 4,3 % | no disponible en la informacion | Hugging Face (referencia del benchmark) |
| Modelo 12M de la Codex paper | ~12M | no disponible | 2 % | no disponible en la informacion | paper de Codex (entrenado con 159 GB de Python) |
| 4-gram estadistico (baseline) | no aplica (cuenta) | no aplica | 0 % | no aplica | no disponible |

En terminos comparativos, tiny-python-llm-14m es mas pequeno y ligero que codeparrot-small (168 MB de checkpoint frente a un modelo de 111M), pero rinde mejor que un 4-gram en bits por caracter (0,496 frente a 1,197) y en completacion local de indentacion y cierre de delimitadores, con una tasa de tokens/s mucho mayor en CPU que codeparrot-small.

## Limitaciones y advertencias

- El modelo no resuelve tareas de programacion: 0,6 % en HumanEval y 0 % en MBPP; generar codigo a partir de una descripcion de funcion falla consistentemente.
- Sesgos de dominio: entrenado exclusivamente sobre biblioteca estandar y site-packages, reproduce fragmentos de esos ficheros; reutilizar texto generado literalmente implica la licencia del fichero original (PSF, BSD, MIT, Apache-2.0, MPL-2.0).
- Alucinacion estructural: el 54 % de las completaciones de HumanEval repiten una linea tres o mas veces, y tras el docstring de MBPP escribe imports porque asi empiezan sus ficheros de entrenamiento.
- Contexto muy limitado (512 tokens), lo que impide tareas multi-archivo o razonamiento a gran escala.
- No entrenado con instrucciones ni con pares docstring->codigo, lo que explica su comportamiento tras demos y docstrings.
- Sin soporte multilingue fuera de Python.
- Licencia Apache-2.0 permite uso comercial del modelo, pero no cubre los ficheros Python originales usados en el entrenamiento; las obligaciones derivadas de la generacion literal quedan fuera del ambito de la licencia del modelo.
- Los numeros de evaluacion dependen de la version de Python y de paquetes: el autor advierte que un split distinto produce ligeras variaciones.
- La division de validacion no esta subida al repositorio; reconstruirla requiere ejecutar `tinypy data` con las mismas raices de origen, lo que dificulta la reproduccion exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YauhenBichel/tiny-python-llm-14m
- Codigo fuente (`src/tinypy`, Apache-2.0): https://github.com/YauhenBichel/tiny-python-llm
- Benchmark completo (15-12-2026): https://github.com/YauhenBichel/tiny-python-llm/blob/main/docs/BENCHMARK-2026-12-15-14m.md
