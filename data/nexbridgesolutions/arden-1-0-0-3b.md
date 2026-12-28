# nexbridgesolutions/Arden-1.0-0.3B

## Resumen

Arden 1.0 [0.3B] es un modelo de lenguaje base multilingue (ingles, espanol, portugues y frances) desarrollado por Nex Bridge Solutions LLC (Arizona, Estados Unidos), bajo la direccion de David Arriaga. Se trata de un modelo entrenado desde cero en PyTorch, sin pesos preentrenados ni derivaciones de otros modelos, lo que lo convierte en un caso poco habitual dentro del ecosistema open source.

El modelo emplea una arquitectura Transformer decoder-only clasica (pre-LayerNorm, GELU, embeddings posicionales aprendidos) con 299,2 millones de parametros y una ventana de contexto de 512 tokens. Su corpus de entrenamiento procede de texto de Wikipedia en los cuatro idiomas soportados, con aproximadamente 11,3 GB de datos y 2.596B tokens unicos.

Es relevante porque demuestra que es posible entrenar un modelo multilingue funcional con recursos modestos (2x NVIDIA T4) y porque se distribuye en formato GGUF, directamente compatible con Ollama y llama.cpp. No obstante, es un modelo base sin alineacion: no sigue instrucciones de forma fiable y su uso previsto es la investigacion y la experimentacion, no la produccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-LayerNorm, GELU, embeddings posicionales aprendidos |
| Parametros totales | 299.204.864 (299,2M segun la model card; los metadatos del Hub indican 327.876.864) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp16 (F16) y Q8_0 (GGUF) |
| Idiomas soportados | en, es, pt, fr |
| Licencia | arden-community-license-v1.0 (uso personal, investigacion, educacion y evaluacion interna gratuitos; servicio alojado o integracion comercial requieren acuerdo) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo sigue un diseno Transformer decoder-only convencional: 28 capas, 14 cabezas de atencion con dimension de cabeza 64, dimension de embedding 896 y capa feed-forward de 3.584. Los embeddings de entrada y salida estan atados (tied embeddings). El tokenizador es ByteLevel BPE con un vocabulario de 32.000 tokens, muestreado de forma equilibrada entre los cuatro idiomas, e incluye tokens especiales como PAD, UNK, BOS, EOS, MASK, USER, ASSISTANT y SYSTEM (etiquetas de chat definidas, aunque el modelo se describe como completador de texto sin formato de chat operativo).

El entrenamiento se realizo desde cero sobre un corpus propio construido a partir de texto de Wikipedia en ingles, espanol, portugues y frances (aproximadamente 11,3 GB). Se procesaron 2.596 millones de tokens unicos, equivalentes a unos 6.000 millones de tokens tras 2,31 epocas, distribuidos en 22.875 pasos con lotes de 262.144 tokens. Se uso AdamW (betas 0,9 / 0,95, weight decay 0,1), gradient clipping de 1,0, learning rate pico de 4e-4 con decaimiento coseno hasta 4e-5 y 1.000 pasos de warmup, todo en precision mixta fp16 sobre 2x NVIDIA T4. La perdida de validacion final fue de 2,4638 (perplejidad 11,7). No consta RLHF, DPO ni ninguna fase de alineacion post-entrenamiento.

## Capacidades

- Generacion de texto por continuacion (completion) en ingles, espanol, portugues y frances.
- Generacion de texto de dominio enciclopedico, coherente con el estilo de Wikipedia con el que fue entrenado.
- Capacidad multilingue en los cuatro idiomas del corpus, con probabilidad muestreada de forma equilibrada en el tokenizador.
- No dispone de modo chat operativo: es un modelo base de completacion, aunque el tokenizador reserva etiquetas de rol.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- No es un modelo instructivo: no sigue instrucciones ni responde preguntas de forma fiable.

## Casos de uso

- Investigacion academica sobre entrenamiento desde cero: util para estudiar curvas de aprendizaje, tokenizacion multilingue y comportamiento de modelos de menos de 1B en corpus enciclopedicos, replicando el pipeline con los hiperparametros publicados.
- Experimentacion en entornos con hardware limitado: al caber en una GPU consumer y distribuirse en GGUF (436 MB en Q8_0), permite probar tecnicas de cuantizacion, decodificacion y evaluacion de perplejidad en portatiles o estaciones de trabajo modestas.
- Generacion de texto enciclopedico de relleno: continuar articulos o descripciones breves en los cuatro idiomas con estilo neutral, como base para prototipos de resumen o reescritura que se validaran manualmente.
- Prototipado de interfaces de inferencia: sirve para validar pipelines de llama.cpp u Ollama, scripts de carga de GGUF y flujos de despliegue local antes de migrar a modelos mayores.
- Docencia de PLN y arquitecturas Transformer: su tamano (299,2M) y sus hiperparametros publicados permiten desmontar capas, contextos y evaluaciones en asignaturas universitarias.
- Estudio comparativo de multilinguesismo con recursos reducidos: sirve como linea base para medir el impacto de un corpus de 6.000 millones de tokens frente a modelos entrenados con billones de tokens.
- Generacion de completions en aplicaciones de autocompletado local sin alineacion, siempre que se cuente con revision humana y con la licencia comunitaria vigente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion final de 2,4638 (perplejidad 11,7) sobre el corpus propio de Wikipedia.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,7 GB en fp16 y unos 0,45 GB en Q8_0 para los pesos; con contexto maximo de 512 tokens el consumo total es inferior a 1 GB, sin contar overhead del runtime.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; el propio autor entrenó con 2x NVIDIA T4.
- Cabe en tarjetas consumer: si, en practicamente cualquier GPU media o alta (GTX 1050 Ti, GTX 1660, RTX 3050, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp (binario `llama-completion`), Ollama mediante los `Modelfile.f16` y `Modelfile.q8_0` incluidos en el repo; se desconoce soporte en vLLM o TGI, no disponible en la documentacion.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo y el contexto de 512 tokens, cabe esperar generacion en tiempo real en GPU consumer y velocidad moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Arden 1.0 0.3B | 299,2M | 512 | en, es, pt, fr | Arden Community License v1.0 (comercial con acuerdo) | GGUF |
| GPT-2 (124M) | 124M | 1.024 | en | MIT | safetensors, GGUF |
| GPT-2 Medium | 355M | 1.024 | en | MIT | safetensors, GGUF |
| Bloom-560M | 559M | 2.048 | 46 idiomas | BigScience RAIL | safetensors, GGUF |

Comparado con GPT-2, el cual comparte arquitectura decoder-only y tamano de entorno, Arden destaca por su soporte multilingue de cuatro idiomas y su entrenamiento desde cero, mientras que GPT-2 esta limitado al ingles y a 1.024 tokens de contexto. Frente a GPT-2 Medium (355M), Arden es ligeramente menor en parametros pero reduce el contexto a la mitad. Bloom-560M supera a Arden en cobertura de idiomas y contexto, pero es casi el doble de grande y su licencia RAIL es mas permisiva para uso comercial. No hay datos de benchmarks publicados para Arden que permitan comparar su calidad con estas alternativas.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni responde preguntas de forma fiable. No existe formato de chat operativo.
- Riesgo alto de alucinacion: puede afirmar hechos incorrectos, repetirse y derivar en generaciones largas, especialmente al superar el contexto de 512 tokens.
- Entrenado exclusivamente con texto enciclopedico de Wikipedia, por lo que el estilo es enciclopedico y el dominio queda restringido a ese tipo de contenido.
- Sin alineacion ni ajuste de seguridad: no hay filtros de contenido ni reduccion de sesgos de origen.
- Restricciones de licencia: el uso personal, investigacion, educacion y evaluacion interna es gratuito, pero alojar el modelo como servicio o integrarlo en productos comerciales exige un acuerdo comercial con Nex Bridge Solutions (legal@nexbridgesolutions.com).
- Compatibilidad con Ollama y llama.cpp verificada en la documentacion; no consta soporte oficial en otros runtimes como vLLM o TGI.
- Existe un modelo previo de 280M (antiguamente `Arden-1.0-280M`) con arquitectura y tokenizador distintos: no mezclar archivos entre ambos.
- Discrepancia de parametros entre la model card (299,2M) y los metadatos del Hub (327,8M), probablemente por el conteo de tokens especiales o embeddings; a efectos de planificacion de hardware, usar la cifra mayor.
- Volumen de descargas muy bajo (27 a la fecha de actualizacion) y un unico like, sin evidencia comunitaria de calidad ni de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/nexbridgesolutions/Arden-1.0-0.3B
- GitHub del proyecto: https://github.com/nexbridgesolutions/Arden
- Licencia: https://github.com/nexbridgesolutions/Arden/blob/main/LICENSE
- Sitio del desarrollador: https://nexbridgesolutions.com
- Contacto comercial: legal@nexbridgesolutions.com
