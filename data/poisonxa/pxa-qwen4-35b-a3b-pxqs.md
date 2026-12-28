# poisonxa/PXA-Qwen4-35B-A3B-PXQS

## Resumen

PXA-Qwen4-35B-A3B-PXQS es una cuantizacion en formato PXQS (formato propietario de la familia PXA) del modelo Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts (MoE) y soporte de MTP (multi-token prediction, inferido por las etiquetas del repositorio). Lo publica el usuario `poisonxa` en Hugging Face el 23 de diciembre de 2026 y lo actualiza el 28 de diciembre del mismo ano. El objetivo es permitir la ejecucion del modelo base en GPU de consumo y de centro de datos con poca VRAM: tarjetas de 11-12 GB, 16 GB o configuraciones de dos tarjetas de 16 GB.

El repositorio distribuye cuatro variantes cuantizadas en GGUF (ficheros divididos en tres partes), con tamanos efectivos de pesos de 10,00 GB, 12,95 GB, 18,59 GB (4 bits) y 22,68 GB (5 bits). Todas requieren el runtime PXA 6.0.1 o superior, disponible en el repositorio GitHub del autor. La licencia declarada es Apache 2.0 y el repo completo ocupa 154,4 GB.

Su relevancia actual radica en que ofrece una via de despliegue local de un MoE de entorno a 35.000 millones de parametros totales (metadatos del Hub: 56.376.690.560 parametros) en hardware que no dispone de 48 GB o mas de VRAM, con datos medidos por el autor sobre velocidad de generacion, velocidad de lectura de prompt y fidelidad respecto al original en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con MTP (multi-token prediction) segun etiquetas del repo |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere 3B activos; no confirmado en la informacion) |
| Longitud de contexto | No disponible como dato oficial del modelo base; el autor reporta ventanas de 16.384 y 32.768 tokens segun configuracion (Windows, RTX 3080 Ti 12 GB) |
| Tipos de cuantizacion | Formato PXQS en cuatro variantes: 10,00 GB, 12,95 GB, 18,59 GB (4 bits) y 22,68 GB (5 bits); tambien un fichero PXQN `knap16` de 13,0 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio dividido en 3 partes por variante) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer Mixture-of-Experts con parametros activos reducidos respecto a los totales, lo que permite generar a velocidad de un modelo mucho menor mientras la capacidad efectiva es mayor. Las etiquetas del repositorio de la cuantizacion incluyen `moe` y `mtp`, de modo que el modelo cuenta con prediccion multi-token, aprovechada por el runtime PXA mediante una parte de drafting embebida en cada fichero cuantizado (no requiere fichero adicional).

No se dispone de informacion detallada sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la documentacion proporcionada. Lo que si detalla el autor es el proceso de cuantizacion: las variantes PXQS se generan buscando minimizar la divergencia KL respecto al original en 8 bits, evaluada sobre 20 textos escritos por personas ajenas al proceso de cuantizacion. Los valores de divergencia KL reportados son 0,179 (10,00 GB), 0,099 (12,95 GB), 0,043 (4 bits / 18,59 GB) y 0,030 (5 bits / 22,68 GB), frente a 0,264 del formato PXQN `knap16`. La parte de drafting (decodificacion especulativa) viene incluida en cada fichero y acelera la generacion.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, multilingue (idiomas no confirmados en la informacion).
- Razonamiento y respuesta a preguntas de respuesta unica: el autor evalua 80 chat cortos con una respuesta conocida, con resultados de 78/79 correctas sobre 80 segun variante.
- Aritmetica basica y manejo de numeros ocultos: 20 de 20 aciertos en la prueba de "20 hidden numbers" reportada por el autor.
- Generacion de codigo: los prompts de medicion de velocidad incluyen codigo, prosa, chat y preguntas.
- Soporte de MTP (multi-token prediction) con drafting embebido en el fichero cuantizado, lo que acelera la generacion sin fichero draft aparte.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas) y uso conversacional.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU de 12 GB: cargando la variante de 10,00 GB (10,2 GB en tarjeta con drafting incluido) en una GTX 1080 Ti o RTX 3080 Ti se obtienen unos 77-170 tokens/s de escritura segun tarjeta y sistema operativo, con ventanas de 16.384 a 32.768 tokens.
- Despliegue en servidor con Tesla P100 de 16 GB: la variante de 12,95 GB (13,2 GB en tarjeta) ofrece la mayor fidelidad posible en una sola tarjeta antigua, con 103-105 tokens/s de generacion y lectura de prompts largos a 1.139-1.541 tokens/s.
- Servicio de chat de baja latencia en Tesla V100: la variante de 10,00 GB alcanza 151 tokens/s de escritura y hasta 6.187 tokens/s de lectura de prompt, adecuada para atencion a usuarios con prompts largos.
- Razonamiento y QA sobre documentos extensos: la lectura de prompts de 8.192 tokens a mas de 5.000 tokens/s en V100 permite procesar contexto largo y responder con calidad cercana al original (93,3 % de coincidencia de siguiente palabra en la variante de 5 bits).
- Evaluacion de fidelidad de cuantizaciones en investigacion: el autor publica metricas reproducibles de KL, coincidencia de siguiente palabra y tasa de rechazo sobre 80 chat, utiles para comparar formatos de cuantizacion.
- Ejecucion en configuraciones multimodelo con dos tarjetas de 16 GB (2 x P100 o 2 x V100): las variantes de 4 y 5 bits (18,59 GB y 22,68 GB) reparten los expertos entre las dos tarjetas y ofrecen la mayor calidad del conjunto.
- Uso offline en entornos conmemoria de sistema limitada: el autor documenta que, con 16 GB de RAM y el fichero en NVMe, el modelo arranca en 19 segundos con velocidad de escritura similar a un PC grande al leer la tabla de palabras desde SSD.

## Benchmarks y rendimiento

El autor no publica MMLU, HumanEval ni GSM8K, pero si tres metricas propias de fidelidad frente al modelo original en 8 bits:

| Variante | Distancia KL | Siguiente palabra igual al original | 80 chat (bien / mal / rechazo) | 20 numeros ocultos |
|---|---|---|---|---|
| 10,00 GB (11-12 GB) | 0,179 | 83,7 % | 78 / 0 / 2 | 20 / 20 |
| 12,95 GB (16 GB) | 0,099 | 87,7 % | 79 / 0 / 1 | 20 / 20 |
| 18,59 GB, 4 bits (2x16 GB) | 0,043 | 91,5 % | 79 / 0 / 1 | 20 / 20 |
| 22,68 GB, 5 bits (2x16 GB o 24 GB) | 0,030 | 93,3 % | 79 / 0 / 1 | 20 / 20 |
| PXQN knap16 (13,0 GB) | 0,264 | 80,4 % | 79 / 1 / 0 | 20 / 20 |

Velocidad medida con PXA 6.0.1, drafting activado, media de 48 prompts mixtos (codigo, prosa, chat y preguntas):

| Tarjeta | Fichero | Escritura (tok/s) | Lectura 512 / 2.048 / 8.192 (tok/s) |
|---|---|---|---|
| GTX 1080 Ti 11 GB | 10,00 GB | 77 | 1.005 / 1.045 / 900 |
| Tesla P100 16 GB | 10,00 GB | 105 | 1.139 / 1.539 / 1.541 |
| Tesla P100 16 GB | 12,95 GB | 103 | 1.160 / 1.526 / 1.452 |
| Tesla V100 16 GB | 10,00 GB | 151 | 3.465 / 6.089 / 6.187 |
| Tesla V100 16 GB | 12,95 GB | 148 | 3.719 / 6.319 / 5.792 |
| 2 x P100 16 GB | 18,59 GB, 4 bits | 168 | 1.078 / 1.467 / 1.561 |
| 2 x P100 16 GB | 22,68 GB, 5 bits | 158 | 1.112 / 1.557 / 1.693 |

Tambien se publican mediciones con los primeros ficheros (PXA 6.0), ligeramente mas rapidos en generacion en GTX 1080 Ti (82 vs 77 tok/s) y V100 (175 vs 151 tok/s en 12,95 GB), pero menos fieles. En Windows, con una tarjeta de 12 GB y el fichero de 10,00 GB, el autor mide unos 170 tokens/s con PXA 6.0.1 y ventana de 32.768 tokens.

## Requisitos de hardware

- VRAM efectiva por variante: 10,2 GB (11-12 GB), 13,2 GB (16 GB), 18,8 GB en dos tarjetas (4 bits) y 22,9 GB en dos tarjetas o una de 24 GB (5 bits), con drafting incluido.
- GPU recomendadas segun el autor: GTX 1080 Ti 11 GB, RTX 3080 Ti 12 GB, Tesla P100 16 GB, Tesla V100 16 GB y configuraciones de 2 x P100 o 2 x V100. La variante de 5 bits no se ha probado en una sola tarjeta de 24 GB, aunque deberia caber.
- Memoria de sistema: la tabla de palabras ocupa unos 21 GB de RAM; con menos, PXA la lee del SSD. En un PC con 16 GB de RAM y NVMe el arranque midio 19 segundos.
- Despliegue: exclusivamente con el runtime PXA (>= 6.0.1 para los ficheros `needs-6.0.1`; 6.0 para los ficheros antiguos `needs-6.0`), obtenido en github.com/poisonxa16/pxa. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver tabla de la seccion anterior. En Windows las tarjetas de 11 GB solo usan en torno al 90 % de su memoria, por lo que parte del fichero queda en RAM del sistema y se reduce la ventana disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PXA-Qwen4-35B-A3B-PXQS 5 bits | 56.376.690.560 totales (metadatos) | No disponible | 93,3 % siguiente palabra, KL 0,030 | Apache 2.0 | Hugging Face (GGUF, runtime PXA) |
| PXQN `knap16` (13,0 GB, mismo autor) | Mismo modelo base | No disponible | 80,4 % siguiente palabra, KL 0,264 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B original 8 bits | 35B-A3B nominal | No disponible | Referencia de las metricas | Apache 2.0 | Hugging Face (Qwen) |
| Otros MoE de ~35B activos ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros (por ejemplo, otras familias MoE de tamano similar) no esta documentada en la informacion disponible. El unico punto de comparacion directo es el propio modelo base en 8 bits y la variante PXQN del mismo autor.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: los ficheros solo funcionan con PXA (>= 6.0.1 para las versiones nuevas) y no se confirma compatibilidad con motores estandar como llama.cpp u Ollama. PXA 6.0.1 puede advertir de que no reconoce los ficheros nuevos por nombre al arranque.
- Cuantizacion agresiva en las variantes pequenas: la variante de 10,00 GB pierde 16,3 puntos de coincidencia de siguiente palabra respecto al original (83,7 % frente a 100 %) y dos de los 80 chat de prueba no obtuvieron respuesta.
- Los ficheros estan divididos en tres partes; hay que descargar las tres y cargar la que termina en `00001-of-00003.gguf`. La parte 2 (tabla de palabras, 21,8 GB) es identica entre variantes.
- Consumo de memoria del sistema: unos 21 GB de RAM recomendados; con menos, depende de la velocidad del SSD.
- Comportamiento distinto en Windows: se limita la memoria utilizable de la GPU, reduce la ventana de contexto a 16.384 tokens o desactiva el drafting segun tarjeta.
- La variante de 5 bits no se ha probado en una tarjeta unica de 24 GB; solo en 2 x P100.
- Las metricas de calidad son del propio autor, con 20 textos y 80 chat: muestras pequenas, sin evaluacion independiente.
- No se dispone de datos de idiomas, sesgos ni tasas de alucinacion del modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, el runtime PXA debe verificarse por separado (licencia del software no documentada en la informacion disponible).
- Riesgo de alucinacion propio de un modelo de lenguaje generalista: no hay informacion especifica sobre mitigaciones en la documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PXA (GitHub del autor): https://github.com/poisonxa16/pxa
