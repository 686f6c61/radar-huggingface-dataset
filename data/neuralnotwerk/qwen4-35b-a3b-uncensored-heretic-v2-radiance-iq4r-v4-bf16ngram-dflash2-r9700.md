# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700 es una cuantizacion empaquetada del checkpoint OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, publicada por NeuralNotwerk. El modelo base es una variante del Qwen4-35B-A3B con ajuste "Heretic-v2" (eliminacion de rechazos y del condicionamiento de seguridad), de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token (la nomenclatura A3B lo indica). Esta publicacion no es un modelo nuevo: es un artefacto de inferencia en formato propietario `.rad` para el motor Radiance 2.5.0 o superior, con pesos cuantizados IQ4R-V4, tabla n-gram en BF16 y el drafter de decodificacion especulativa DFlash2 de RadixArk embebido.

El interes practico esta en el empaquetado para hardware AMD: el autor declara construccion y pruebas sobre una o dos Radeon AI PRO R9700 (gfx1201, RDNA4), con soporte de tensor parallelism (TP1/TP2) y contexto declarado de hasta 524.288 tokens en la configuracion de dos tarjetas. La cuantizacion IQ4R-V4 se calibro con GPTQ sobre las activaciones del propio checkpoint Heretic-v2, y el autor publica una evaluacion de divergencia KL frente al contenedor BF16 de referencia.

La relevancia es doble: por un lado demuestra un flujo de cuantizacion y despliegue completo sobre ROCm y RDNA4 con decodificacion especulativa; por otro, el caracter "uncensored" del checkpoint base implica que el modelo no aplica las capas de rechazo habituales, lo que condiciona seriamente su uso en produccion. El repo ocupa 63,3 GB y el archivo principal `.rad` pesa 58,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, arquitectura Qwen4 (`qwen4exp` en el conversor); drafter DFlash2 de difusion por bloques |
| Parametros totales | 35.000 millones (35B, segun nomenclatura) |
| Parametros activos | aproximadamente 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | 524.288 tokens declarados en TP2; 200K en la configuracion TP1 |
| Tipos de cuantizacion | IQ4R-V4 (calibracion GPTQ por experto); tabla n-gram en BF16; KV cache int8 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles, chino, aleman, codigo, SQL y matematicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); no hay safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con enrutamiento por token: 35B parametros totales de los que se activan unos 3B por token, lo que reduce el coste de decodificacion frente a un denso del mismo tamano. Sobre ese checkpoint, OS-Software aplico el ajuste "Heretic-v2", orientado a eliminar el comportamiento de rechazo; NeuralNotwerk no documenta el proceso de entrenamiento de esa fase, solo el de cuantizacion.

La cuantizacion se hizo con el script `scripts/qwen4_35b_calibrate.py` (transformers 5.26.0) sobre una R9700, usando `HuggingFaceH4/no_robots` `train_sft` con 128 secuencias de 512 tokens (65.536 tokens en total), durante unos 40 minutos. Se calcularon gramaticas de calibracion individuales para 3.225 proyecciones down de expertos; el resto usa la gramatica agrupada de su capa. La conversion con `rad-convert --gpus 0` tardo unas 2 horas en una sola tarjeta y produjo el archivo `.rad` de 58,9 GiB. La innovacion destacable es el empaquetado del drafter DFlash2 de difusion por bloques, que opera a profundidad 7 con ventana adaptativa (`draft-window: adaptive`), y el mantenimiento de la tabla n-gram (engram) en BF16 alojada en RAM de host fijada (unos 38 GiB) en lugar de VRAM.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable.
- Generacion de codigo, SQL, JSON y matematicas (la evaluacion KL incluye prompts de estas categorias).
- Vision: el autor verifica que describe correctamente formas y colores en pruebas puntuales.
- Salida estructurada: `response_format: json_schema` aplicado en el sampler mediante gramaticas GBNF, con thinking on u off; 28 de 28 respuestas validas en la prueba del autor.
- Gramaticas GBNF crudas en `/v1/completions`; en chat completions se rechazan con HTTP 400.
- Decodificacion especulativa DFlash2 activa, incluso bajo restriccion de gramatica.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Comportamiento "uncensored": sin capas de rechazo del checkpoint base.
- Capacidades multilingues: no documentadas de forma explicita; la evaluacion cubre varios idiomas.

## Casos de uso

- Despliegue de inferencia sobre AMD RDNA4: el paquete esta construido y probado en Radeon AI PRO R9700 (gfx1201) con ROCm, lo que permite servir un MoE de 35B en hardware AMD sin pasar por CUDA.
- Generacion de codigo y SQL en pipelines internos: el modelo maneja prompts de codigo y SQL y admite salida JSON validada por esquema, util para respuestas de herramientas automatizadas.
- Extraccion de datos estructurados: con `json_schema` aplicado en el sampler, se pueden obtener respuestas conformes a un contrato sin post-procesado, dejando margen en `max_tokens` cuando el thinking esta activo.
- Procesamiento de documentos largos: la configuracion TP2 declara 524.288 tokens de contexto, adecuada para analisis de corpus extensos o conversaciones de muchas vueltas en una sola sesion.
- Servicio de chat de alta concurrencia: con TP2 y 16 secuencias, el autor reporta 1.519-1.527 tok/s agregados a concurrencia 16 en decodificacion de 200 tokens.
- Experimentacion en investigacion sobre alineacion y rechazo: al ser una variante "uncensored", sirve para estudiar el comportamiento del modelo sin capas de seguridad, siempre en entornos controlados y con las advertencias legales correspondientes.
- Prototipado de agentes con decodificacion especulativa: el drafter DFlash2 acelera la generacion (198-329 tok/s en chat segun configuracion) manteniendo la salida estructurada.

## Benchmarks y rendimiento

Calidad frente al contenedor BF16 del mismo checkpoint (4.933 posiciones evaluadas sobre 44 documentos):

| Metrica | Valor |
|---|---:|
| KL media | 0,0262 |
| KL mediana | 0,0115 |
| KL p99 | 0,241 |
| Acuerdo top-1 con BF16 | 92,5% |
| Perplejidad frente a BF16 | 8,103 vs 8,086 (x1,002) |

GSM8K (lm-eval 0.4.11, `local-completions`, 5-shot, primeros 250 problemas):

| Modelo | flexible-extract | strict-match |
|---|---:|---:|
| Este build (Radiance, TP2) | 85,6% ± 2,2 | 87,6% ± 2,1 |
| Heretic-v2 block-FP8 (vLLM, TP2) | 86,4% ± 2,2 | 87,2% ± 2,1 |

Velocidad en chat realista (1.000 tokens generados, temperatura 0,7, un solo stream, tok/s):

| Modo | TP1 (una R9700) | TP2 (dos R9700) |
|---|---:|---:|
| thinking on | 198 | 285 |
| thinking off | 234 | 329 |
| `response_format: json_schema` | 215 | 297 |

Decodificacion agregada (200 tokens, tok/s):

| Concurrencia | TP1 | TP2 |
|---:|---:|---:|
| 1 | 205-211 | 491-500 |
| 2 | 369-371 | 397-510 |
| 4 | 520-528 | 714-732 |
| 8 | 543-559 | 1.137-1.175 |
| 16 | no disponible (4 secuencias) | 1.519-1.527 |

Arranque: 20-40 s con cache de paginas caliente.

## Requisitos de hardware

- GPU: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm; probado en una y dos tarjetas.
- VRAM: el archivo `.rad` pesa 58,9 GiB; en TP1 debe caber en una tarjeta mas KV cache int8 y buffers, en TP2 se reparte entre dos.
- RAM de host: aproximadamente 40 GiB libres por instancia (tabla n-gram BF16 de unos 38 GiB, embeddings de tokens y checkpoints de prefijo).
- Requisito de sistema: `memlock` ilimitado (`--ulimit memlock=-1:-1`), acceso a `/dev/kfd` y `/dev/dri`, grupos `video` y `render`, `seccomp=unconfined`.
- Despliegue: motor Radiance 2.5.0 o superior mediante imagen Docker `stilldeadcode/radiance:2.5.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Configuraciones incluidas: `heretic-v2-iq4r-df2-tp1.radiance.yaml` (una tarjeta, contexto 200K, 4 secuencias) y `heretic-v2-iq4r-df2-tp2.radiance.yaml` (dos tarjetas, contexto 524.288, 16 secuencias).
- Throughput y latencia: ver tabla de benchmarks (198-329 tok/s en chat de un stream; hasta 1.527 tok/s agregados en TP2 a concurrencia 16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este build (NeuralNotwerk) | 35B totales / 3B activos | hasta 524.288 | Apache 2.0 | `.rad` (Radiance) | Hugging Face, 0 descargas |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni del drafter en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a los resultados GSM8K y KL ya recogidos.

## Limitaciones y advertencias

- Modelo "uncensored": el checkpoint base elimina las capas de rechazo, por lo que puede producir contenido que otros modelos bloquearian. Requiere moderacion externa y revision legal antes de cualquier uso publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el autor solo reporta KL frente a BF16 y GSM8K.
- La licencia Apache 2.0 del repo no exime de las obligaciones derivadas del uso del modelo base ni de la normativa aplicable sobre contenido generado.
- Formato propietario `.rad`: solo se ejecuta con el motor Radiance; no hay pesos en safetensors, GGUF ni compatibilidad con vLLM, llama.cpp u Ollama.
- Salida estructurada limitada: los campos `regex`, `choice`, `guided_regex`, `guided_choice` y `structured_outputs` se ignoran silenciosamente, lo que produce salida sin restricciones si se usan; `response_format.type` solo acepta `text`, `json_object` y `json_schema`.
- `json_schema` en `/v1/completions` puede rellenar con espacios hasta `max_tokens`; las gramaticas GBNF crudas se rechazan en chat completions con HTTP 400.
- Con thinking activo, el razonamiento no esta restringido por el esquema y consume tokens de `max_tokens`.
- Requiere unos 40 GiB de RAM de host por instancia, lo que limita el numero de instancias por maquina.
- Idiomas soportados no declarados; la cobertura multilingue solo esta evidenciada de forma parcial en la evaluacion KL.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.
- TP1 limita el contexto a 200K y 4 secuencias; el contexto completo de 524.288 exige dos tarjetas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
