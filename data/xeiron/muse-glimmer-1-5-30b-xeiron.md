# Xeiron/muse-glimmer-1.5-30b-xeiron

## Resumen

Muse-Glimmer-1.5-30B · XEIRON es una cuantizacion experimental del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Xeiron bajo el algoritmo XEIRON (cuantizacion polar sobre el toro de Clifford) y almacenada en un formato binario propio con extension `.xeiron`. El modelo base es un image-text-to-text de 30.000 millones de parametros que procesa texto e imagenes; la version cuantizada reduce el peso del modelo de texto a entre 2,73 y 4,80 bits por peso, con el codificador visual fijado en 4 bits (aproximadamente 1,03 GB) y un modelo borrador de decodificacion especulativa (DFlash-2) en 3 bits con algunas capas a 6 bits (aproximadamente 1,21 GB).

La relevancia practica de esta publicacion radica en que permite ejecutar un modelo multimodal de 30B en GPUs de consumo con 16 GB de VRAM, algo inviable con los pesos en BF16. Cada archivo empaqueta en un unico contenedor el modelo de texto, el codificador visual y el borrador especulativo, y el autor proporciona metricas de fidelidad frente a BF16 (divergencia KL y coincidencia del token top-1) y de velocidad en una RTX 5070 Ti.

Conviene tener presente que se trata de una primera version experimental y que los archivos `.xeiron` no funcionan con `transformers` de forma autonoma: requieren el codigo XEIRON (un servidor local en Windows) y una GPU NVIDIA. El repositorio ocupa 78,8 GB y contiene cinco variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de texto + codificador de vision); detalles internos del modelo base no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base); desglose por componente no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 100K (mencionado como un caso aun no medido); pruebas realizadas con 8192 tokens y 4096 en A4-S/A4-L |
| Tipos de cuantizacion | XEIRON polar sobre toro de Clifford: 2,73; 3,45; 3,89; 4,50 y 4,80 bits por peso en el modelo de texto; vision a 4 bits; borrador a 3 bits (algunas capas a 6) |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (binario propio, no compatible con `transformers` sin el codigo XEIRON) |

Variantes publicadas:

| Archivo | Tamano (GB) | Bits/peso (texto) |
|---|---|---|
| `Muse-Glimmer-1.5-30B-A2-L.xeiron` | 11,77 | 2,73 |
| `Muse-Glimmer-1.5-30B-A3-S.xeiron` | 14,27 | 3,45 |
| `Muse-Glimmer-1.5-30B-A3-L.xeiron` | 15,82 | 3,89 |
| `Muse-Glimmer-1.5-30B-A4-S.xeiron` | 17,93 | 4,50 |
| `Muse-Glimmer-1.5-30B-A4-L.xeiron` | 18,98 | 4,80 |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. El modelo base es Muse-Glimmer-1.5-30B de Meta, segun la model card un modelo image-text-to-text; los detalles de arquitectura interna del base (numero de capas, dimensiones, mecanismo de atencion, datos de entrenamiento, tokens consumidos o fases de RLHF/DPO) no se especifican en la informacion disponible.

La innovacion tecnica introducida por XEIRON es el metodo de cuantizacion: cuantizacion polar en el espacio transformado, con angulos sobre el toro de Clifford, segun el preprint *XEIRON: AI Tensor Quantization in Transformed Space* (version 2.0.0). El senalizador del modelo indica que el paquete integra tambien un modelo borrador DFlash-2 para decodificacion especulativa, que el servidor activa con `--variant dflash` (o desactiva con `--variant normal`). La cuantizacion no altera la longitud de contexto formal del modelo base, pero las pruebas publicadas se limitan a ventanas de 8192 tokens (y de 4096 en las variantes A4) por restricciones de VRAM.

## Capacidades

- Generacion de texto y conversacion multimodal de imagen a texto (`pipeline_tag: image-text-to-text`).
- Procesamiento de imagenes mediante un codificador visual cuantizado a 4 bits incluido en el mismo archivo.
- Decodificacion especulativa con borrador incorporado (DFlash-2) para acelerar la generacion.
- Soporte bilingue: ingles y espanol.
- Razonamiento y tareas de autorevision: el autor evalua el modelo con 39 tareas de autocomprobacion, con 36-39 resueltas segun la variante.
- Longitud de contexto mencionada como candidata hasta 100K, aunque el autor indica que las tiradas largas no se han medido.
- Capacidades de tool calling, agentes, codigo o matematicas del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal local en un unico equipo: conversaciones sobre imagenes (capturas, diagramas, fotos) ejecutadas en una GPU de 16 GB con las variantes A2-L o A3, sin depender de servicios en la nube. La codificacion visual a 4 bits reduce el coste de VRAM del codificador a aproximadamente 1,03 GB.
- Generacion de texto bilingue en espanol e ingles: el modelo declara soporte para ambos idiomas, y el autor (hispanohablante) orienta la model card a usuarios de espanol.
- Laboratorio de cuantizacion e investigacion: el repo y el preprint permiten reproducir la comparativa de fidelidad (divergencia KL frente a BF16, 0,011 en A4-L frente a 0,3241 en A2-L sobre Wikipedia) y validar el impacto de bits por peso en la calidad.
- Evaluacion de decodificacion especulativa: el borrador DFlash-2 integrado eleva el rendimiento de 67,6 a 117,5 tokens/s en A2-L y de 53,1 a 88,3 tokens/s en A3-L en una RTX 5070 Ti, por lo que es un buen caso de estudio de latencia en GPUs domesticas.
- Entornos aislados o sin red: al ser un formato de archivo unico con modelo de texto, vision y borrador, simplifica el despliegue en puestos de trabajo locales con servidor propio (`launch_server_auto.bat`).
- Pruebas de escalado de calidad-velocidad: el disponible de cinco niveles de 2,73 a 4,80 bits permite elegir el punto de equilibrio segun la VRAM disponible (por ejemplo, A3-S en 16 GB frente a A4-L, que exige mas de 16 GB).

## Benchmarks y rendimiento

Fidelidad frente a BF16 (divergencia KL mas baja es mejor; porcentaje de posiciones con el mismo token top-1; 40 ventanas de 1024 tokens; `c1` corpus habitual del autor, `c2` corpus independiente de Wikipedia):

| Version | KLD c1 | Mismo token c1 | KLD c2 | Mismo token c2 |
|---|---|---|---|---|
| A2-L | 0,2105 | 79,4 % | 0,3241 | 78,1 % |
| A3-S | 0,0591 | 88,6 % | 0,1357 | 86,9 % |
| A3-L | 0,0373 | 90,9 % | 0,0847 | 89,5 % |
| A4-S | 0,0149 | 94,0 % | 0,0406 | 93,1 % |
| A4-L | 0,0110 | 95,0 % | 0,0228 | 94,4 % |

Tareas superadas (39 en total) y velocidad media de 3 pasadas en una RTX 5070 Ti (16 GB), contexto 8192 (4096 en A4-S y A4-L):

| Version | Tareas sin borrador | Tareas con borrador | tokens/s sin borrador | tokens/s con borrador |
|---|---|---|---|---|
| A2-L | 36/39 | 34/39 | 67,6 | 117,5 |
| A3-S | 38/39 | 39/39 | 56,8 | 94,2 |
| A3-L | 39/39 | 39/39 | 53,1 | 88,3 |
| A4-S | 38/39 | no cabe | 44,8* | no cabe |
| A4-L | no cabe | no cabe | 41,4** | no cabe |

(*) Medido durante las tareas, contexto 4096, sin vision, pico de 15.612 MiB; la prueba de velocidad no termino por falta de memoria. (**) Medido con la tarjeta llena (16.303 MiB); el servidor rechaza cargarlo en 16 GB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que las tareas se ejecutaron una sola vez y que las diferencias pequenas no son concluyentes.

## Requisitos de hardware

- El autor indica explicitamente que las pruebas se han realizado en una unica maquina con una RTX 5070 Ti de 16 GB; no hay datos para GPUs de gama alta.
- En 16 GB con contexto 8192 y sin vision caben A2-L, A3-S y A3-L con el borrador activado (A3-L "muy justo").
- A4-S (17,93 GB de archivo) solo cabe como texto y contexto corto; necesita forzar la carga y responde muy lento.
- A4-L (18,98 GB de archivo) no cabe en 16 GB y el servidor rechaza cargarlo.
- Como referencia de tamano: A2-L ocupa 11,77 GB de archivo, A3-S 14,27 GB y A3-L 15,82 GB, incluyendo vision (aproximadamente 1,03 GB) y borrador (aproximadamente 1,21 GB).
- Requiere GPU NVIDIA; no se menciona soporte de CPU ni de otras marcas.
- Opciones de despliegue: unicamente el servidor local del repositorio XEIRON, lanzado con `setup.bat` y `scripts-transformer\server\launch_server_auto.bat <nombre>`, con parametros `--ctx`, `--vision off|demanda|residente` y `--variant normal|dflash`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `requirements.txt` fija `transformers==5.25.0`. La interfaz documentada es Windows (`setup.bat`); el script de verificacion tiene variante Windows y Linux.
- Rendimiento medido en RTX 5070 Ti: entre 41,4 y 67,6 tokens/s sin borrador y entre 88,3 y 117,5 tokens/s con borrador, segun variante.

## Comparativa con modelos similares

No se dispone de datos comparativos independientes en la informacion proporcionada; el autor indica que no hay comparacion con otros formatos y que agradeceria comparativas independientes. La siguiente tabla recoge solo lo que la model card documenta, sin cifras de terceros:

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de calidad publicados |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XEIRON A3-S | 30B | 8192 probados (100K no medidos) | Apache 2.0 | `.xeiron` | KLD c1 0,0591; 88,6 % mismo token |
| Muse-Glimmer-1.5-30B-XEIRON A4-L | 30B | 4096 probados | Apache 2.0 | `.xeiron` | KLD c1 0,0110; 95,0 % mismo token |
| Muse-Glimmer-1.5-30B (BF16 base, referencia) | 30B | no disponible | Apache 2.0 | safetensors (presumible) | linea base de las metricas anteriores |
| Otras cuantizaciones GGUF / AWQ / GPTQ del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Primera version experimental: los archivos `.xeiron` no funcionan con `transformers` de forma autonoma; exigen el codigo XEIRON y una GPU NVIDIA.
- No es un producto oficial de Meta ni cuenta con su aval; es un trabajo derivado modificado.
- Licencia Apache 2.0 en ambos niveles (modelo base y cuantizacion), segun lo indicado en la model card, que se corta a mitad de frase al tratar la licencia de la obra derivada.
- Las metricas son del propio autor, obtenidas en una sola maquina, con 3 pasadas por variante y tareas ejecutadas una unica vez; las diferencias pequenas no son concluyentes.
- No se ha medido: vision con varias imagenes, uso de memoria cuando Windows comparte la GPU, turnos largos (hasta 100K) ni uso con agentes.
- A4-S y A4-L no caben en 16 GB; A4-S solo carga de forma forzada y responde muy lentamente. No hay pruebas en tarjetas mayores.
- En A2-L el borrador empeora ligeramente la tasa de tareas superadas (34/39 frente a 36/39), aunque duplica la velocidad.
- Las cuantizaciones de baja precision (A2-L, 2,73 bits/peso) muestran una divergencia KL alta frente a BF16 (0,3241 en Wikipedia) y un 78,1 % de coincidencia del token top-1, lo que puede degradar tareas sensibles.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la informacion disponible; el modelo base y los cuantizados no documentan taxonomias de sesgo.
- Solo se declaran ingles y espanol; no hay evaluacion de otros idiomas.
- El codigo de verificacion debe obtenerse del repositorio oficial y no de la descarga del modelo; la clave publica Ed25519 indicada es eea050f4701fc3b210aecaa292414d1ae1cb8208c4a21ac0086208cdc120b948.

## Enlaces

- Hugging Face: https://huggingface.co/Xeiron/muse-glimmer-1.5-30b-xeiron
- Repositorio GitHub de XEIRON: https://github.com/Aishor/xeiron
- Documentacion del servidor local: https://github.com/Aishor/xeiron/blob/main/docs/local-llm-server.md
- Organizacion en Hugging Face: https://huggingface.co/Xeiron
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Preprint (Zenodo, v2.0.0): https://doi.org/10.5281/zenodo.24864289
- Material de evaluacion y el informe citados en la model card: carpetas `evaluation/` y `report/` del repositorio de Hugging Face.
