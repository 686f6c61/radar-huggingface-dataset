# stigma604/inkling-2-mini-abliterated-iq4r-v4-radiance

## Resumen

Inkling 2 Mini abliterated IQ4R-V4 + DFlash2 es un contenedor de inferencia en formato `.rad` para el motor radiance, orientado a GPUs AMD RDNA4 con ROCm. Empaqueta en un unico fichero de 14,47 GiB los pesos del modelo abliterado `orcarouter/Inkling-2-Mini-abliterated` (derivado de Inkling 2 Mini de Thinking Machines, con el subespacio de rechazo eliminado) cuantizados a cuatro bits mediante la receta IQR-V4 de StillDeadcode, junto con la torre de vision en bf16 y el drafter especulativo DFlash2 de incoai. Lo publica el usuario stigma604 bajo licencia Apache 2.0.

El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas y 128 expertos enrutados por capa, capacidad de vision y soporte de razonamiento. La cuantizacion IQR-V4 aplica una rotacion de Hadamard sobre cada bloque de 128 elementos de la dimension K y codifica cada columna con un trellis de 2^16 estados, ajustado por GPTQ contra matrices de Hessian registradas sobre el propio modelo abliterado. El resultado mantiene una divergencia KL media de 0,00544 frente a los pesos bf16 de referencia, con una concordancia top-1 del 97,30 %.

Su relevancia es doble: por un lado demuestra que es posible servir un MoE multimodal abliterado en hardware AMD consumer y profesional de gama alta con perdida de calidad medible y pequena; por otro, integra decodificacion especulativa con un drafter de difusion por bloques que acelera la generacion entre 2 y 3,5 veces en funcion del tipo de prompt. El contenedor no es portable a otros motores: requiere radiance 2.3.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision (23 bloques) y drafter especulativo de difusion por bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 200.000 tokens en la configuracion de referencia |
| Tipos de cuantizacion | IQR-V4 (trellis de 4 bits sobre expertos enrutados), int8 rotado en atencion, int8 en cabeza y embeddings, bf16 en torre de vision y codebooks del selector |
| Idiomas soportados | no disponibles (corpus de calibracion con texto en ingles, aleman, codigo y llamadas a herramientas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance) |
| Tamano del fichero | 14,47 GiB |
| Modelo base | orcarouter/Inkling-2-Mini-abliterated; incoai/Inkling-2-Mini-DFlash2 (drafter) |
| Motor de inferencia | radiance 2.3.0 o superior |
| Hardware objetivo | AMD RDNA4 (gfx1201), ROCm |
| KV cache | int8 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 24 capas y 128 expertos enrutados por capa, acompanado de una torre de vision de 23 bloques que procesa imagenes dentro de peticiones de chat. La release abliterada elimina el subespacio de rechazo de los pesos originales de Inkling 2 Mini; el autor no documenta el metodo exacto de abliteracion, que corresponde al modelo base.

La cuantizacion es el elemento tecnico central. Cada experto enrutado se somete a una rotacion de Hadamard no normalizada sobre bloques de 128 elementos de la dimension K, seguida de una codificacion trellis de cola cerrada (tail-biting) por columna con 2^16 estados cuyos valores se calculan a partir del propio estado. Se asignan cuatro bits por peso bajo una escala f32 por fila y otra por bloque de 128. El ajuste se realiza con GPTQ en orden de activacion contra matrices de Hessian registradas sobre el modelo abliterado, con un corpus de calibracion de 546.000 tokens compuesto por codigo, llamadas a herramientas, razonamiento, texto web y documentos multilingues (aleman incluido). La atencion (q, k, v, r, puerta de salida y o) se cuantiza a int8 rotado con escala bf16 por fila y por bloque de 128; la cabeza y los embeddings quedan en int8 sin rotar, decodificando solo las filas recogidas.

El componente especulativo es DFlash2 de incoai: un drafter de cinco capas que genera un bloque de siete tokens en una sola pasada a partir de cuatro estados ocultos del modelo objetivo, con un selector de candidatos que elige una ruta entre los 16 mejores de cada posicion. Sus lineales usan el mismo trellis de cuatro bits, las proyecciones down van en int8 rotado y los codebooks del selector en bf16; reutiliza la cabeza int8 del objetivo. Cada borrador se verifica contra el modelo principal. El drafter se entreno contra el Inkling 2 Mini original, no contra la version abliterada, lo que constituye una discrepancia de dominio a tener en cuenta.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento desactivable en la configuracion de servicio.
- Generacion de codigo y llamadas a herramientas (tool calling) expuestas a traves de la API compatible con OpenAI.
- Procesamiento de imagenes en mensajes de chat mediante la torre de vision de 23 bloques (pipeline image-text-to-text).
- Comprension multilingue, con calibracion y evaluacion que cubren ingles y aleman; el resto de idiomas no esta documentado.
- Decodificacion especulativa integrada con verificacion por token, activable con profundidad de borrador configurable.
- Comportamiento abliterado: reduce sustancialmente el rechazo respecto al modelo original y responde a peticiones que este denegaria.
- Servicio multi-stream con cache KV en int8 y contexto de hasta 200.000 tokens.

## Casos de uso

- Asistencia de codigo en produccion: el modelo acepta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores. El rendimiento medido en prompts de codigo (347 tok/s en un stream, 873 tok/s con ocho) lo hace viable para flujos interactivos.
- Analisis de documentos largos: con 200.000 tokens de contexto y un tiempo hasta el primer token de 19,63 s para 118.985 tokens de entrada, permite resumir o extraer informacion de contratos, informes tecnicos o bases de codigo completas en una sola peticion.
- Atencion al cliente automatizada: la API compatible con OpenAI y la cache KV en int8 permiten mantener conversaciones multi-turno con historial extenso sobre hardware AMD, sin depender de CUDA.
- Procesamiento de imagenes en flujos de chat: la torre de vision en bf16 admite entradas `image_url`, util para soporte tecnico con capturas de pantalla, extraccion de datos de formularios escaneados o descripcion de diagramas.
- Investigacion sobre alineacion y seguridad: al estar abliterado, sirve para estudiar el comportamiento de un modelo sin su subespacio de rechazo, medir sesgos residuales o construir clasificadores de contenido sobre sus respuestas.
- Despliegue en infraestructura AMD: el contenedor esta pensado para Radeon AI PRO R9700 con ROCm y permite servir un MoE multimodal de 14,47 GiB con paralelismo tensorial de grado 2 en dos tarjetas.
- Generacion acelerada por lotes: con ocho streams alcanza 1.277 tok/s en aritmetica paso a paso, adecuado para tareas de sintesis masiva o anotacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a la model card del modelo base para las mediciones de rechazo y capacidad. Si se documentan metricas de fidelidad de cuantizacion y de velocidad.

Fidelidad de cuantizacion frente a los pesos bf16 del modelo abliterado (modo KL de radiance, 117 documentos retenidos, 118.721 posiciones):

| Metrica | Valor |
|---|---|
| KL media | 0,00544 |
| KL mediana | 0,00165 |
| KL p99 | 0,0562 |
| KL p99.9 | 0,221 |
| Concordancia top-1 | 97,30 % |
| Perplejidad (referencia 5,403) | 5,415 |

Desglose por fuente:

| Fuente | Posiciones | KL media | KL mediana | KL p99 | Top-1 |
|---|---|---|---|---|---|
| Codigo | 44.975 | 0,00392 | 0,00013 | 0,0582 | 98,71 % |
| Web en ingles | 30.616 | 0,00580 | 0,00272 | 0,0492 | 96,79 % |
| Wikipedia en ingles | 10.353 | 0,00574 | 0,00264 | 0,0512 | 96,60 % |
| Web en aleman | 22.490 | 0,00728 | 0,00342 | 0,0606 | 95,87 % |
| Wikipedia en aleman | 10.287 | 0,00665 | 0,00258 | 0,0605 | 96,44 % |

Velocidad con 2x Radeon AI PRO R9700 (gfx1201), `tp: 2`, cache KV int8, contexto de 200K, greedy, 400 tokens por peticion, razonamiento desactivado, drafter a profundidad 7 con ventana adaptativa (tok/s incluyendo prefill):

| Prompts | 1 stream | 4 streams | 8 streams |
|---|---|---|---|
| Ensayos | 190 | 479 | 755 |
| Codigo | 347 | 685 | 873 |
| Aritmetica paso a paso | 364 | 844 | 1.277 |

Procesamiento de prompt (una peticion, chunks de prefill de 2.048, sin acierto de cache de prefijo):

| Tokens de prompt | Tiempo hasta el primer token | tok/s |
|---|---|---|
| 1.033 | 0,12 s | 8.448 |
| 4.104 | 0,45 s | 9.056 |
| 16.392 | 1,86 s | 8.805 |
| 65.545 | 8,95 s | 7.324 |
| 118.985 | 19,63 s | 6.061 |

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 14,47 GiB; con cache KV int8 y contexto de 200.000 tokens se necesita margen adicional, por lo que la configuracion de referencia emplea dos GPUs con paralelismo tensorial de grado 2.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201) en configuracion de 2 unidades; cualquier GPU RDNA4 con ROCm compatible con radiance 2.3.0 o superior.
- GPU consumer: no hay datos publicados sobre ejecucion en una unica GPU consumer RDNA4; el tamano de pesos y el contexto maximo hacen improbable que quepa con 200K de contexto en una tarjeta de 16-24 GB.
- Opciones de despliegue: exclusivamente el motor radiance (version 2.3.0 o superior) mediante fichero de configuracion YAML; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- API: servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`) con tool calls, razonamiento y partes `image_url`.
- Latencia y throughput: prefill de 6.000 a 9.000 tok/s segun longitud; generacion de 190 a 1.277 tok/s segun tipo de prompt y numero de streams (ver tabla de rendimiento).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad que permitan una comparacion cuantitativa con modelos de la misma categoria. La comparacion se limita a aspectos de formato y despliegue.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Este contenedor (Inkling 2 Mini abliterated IQ4R-V4) | no disponible (MoE, 24 capas, 128 expertos) | 200.000 | IQR-V4 4 bits + int8 | Apache 2.0 | radiance (AMD RDNA4) |
| StillDeadcode/inkling-2-mini-iq4r-v4 | mismo modelo base sin abliterar | no disponible | IQR-V4 4 bits | Apache 2.0 | radiance |
| orcarouter/Inkling-2-Mini-abliterated | mismo modelo base | no disponible | bf16 | Apache 2.0 | Transformers y otros |
| incoai/Inkling-2-Mini-DFlash2 | mismo modelo base con drafter | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterado: su alineacion de seguridad esta sustancialmente reducida y cumplira muchas peticiones que el modelo original rechaza. La responsabilidad del despliegue recae en el operador.
- El drafter especulativo se entreno contra el Inkling 2 Mini original, no contra la version abliterada, por lo que la tasa de aceptacion de borradores puede diferir de la optima en dominios donde la abliteracion altera la distribucion de salida.
- Formato propietario: los pesos solo son utilizables con radiance 2.3.0 o superior y hardware AMD RDNA4 con ROCm; no hay conversion documentada a GGUF, safetensors ni otros formatos.
- Idiomas: la evaluacion de fidelidad solo cubre ingles y aleman; el rendimiento en castellano u otras lenguas no esta medido.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de tasa de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo para este contenedor ni para el modelo abliterado de origen.
- Las metricas de fidelidad no son directamente comparables con las de StillDeadcode/inkling-2-mini-iq4r-v4 (KL media 0,0066 sobre un corpus distinto de 97 documentos y con perplejidad de referencia 2,88).
- El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterado puede incumplir las politicas de uso de plataformas de despliegue intermediarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stigma604/inkling-2-mini-abliterated-iq4r-v4-radiance
- Modelo base abliterado: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Receta de cuantizacion original: https://huggingface.co/StillDeadcode/inkling-2-mini-iq4r-v4
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
