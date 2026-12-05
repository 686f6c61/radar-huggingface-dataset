# YourHighnessLA/L0xRE-v2-Inkling-Mini-2-Low

## Resumen

L0xRE-v2-Inkling-Mini-2-Low es una cuantizacion GGUF del modelo base CaryPalmer/Kintsugi-Inkling-2-Mini, publicada por el usuario YourHighnessLA bajo el marco de trabajo L0xRE. El modelo conserva 5.498.577.408 parametros (aproximadamente 5,5 mil millones) y se distribuye como un unico archivo GGUF de 9,88 GB que combina un cuerpo de expertos en 2 y 3 bits con una tabla de embeddings en Q4_0 y una cabeza de salida Q8_0. El objetivo declarado es ejecutar un modelo conversacional de contexto muy largo en un perfil de 12 GB de VRAM.

La propuesta tecnica se apoya en una atencion dispersa (sparse attention) configurable mediante el runtime L0xRE BeeLLama Low v0.1.7 y un mapa de dispersión incluido en el repositorio (`inkling2_dlsa_v3_d256.bin`). Con esa combinacion, la model card declara una ventana de contexto de 1.048.576 tokens (1M), lo que situa al modelo en la categoria de long-context, y etiquetas orientadas a uso como agente.

Es relevante ahora porque demuestra una via practica para llevar contexto de un millon de tokens a hardware de consumo mediante cuantizacion agresiva (2-3 bits en el cuerpo) y atencion dispersa, a costa de depender de un runtime especifico y de un estado de validacion que el propio autor reconoce como incompleto para esta version V3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Inkling-2-Mini, con atencion dispersa (DLSA v3, dim 256) aplicada por el runtime L0xRE |
| Parametros totales | 5.498.577.408 (5,5 B) |
| Parametros activos | no disponible (no se declara como MoE en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M) segun configuracion de lanzamiento |
| Tipos de cuantizacion | Cuerpo Escha W2: 20 capas a 2 bits y 28 capas a 3 bits; embeddings Q4_0; cabeza de salida Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico de 9.876.062.624 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de CaryPalmer/Kintsugi-Inkling-2-Mini, un derivado de Inkling-2-Mini, y aplica un esquema de cuantizacion por capas denominado Escha W2: 20 capas del cuerpo a 2 bits y 28 capas a 3 bits. La tabla de embeddings de tokens se mantiene en Q4_0 y se descarga a CPU (`-ot token_embd.weight=CPU`), mientras que la cabeza de salida se reajusta a Q8_0 con un procedimiento que el autor describe como "H4-style softcap-aware KL screen" y un pulido del mapa disperso v3.

La innovacion principal no esta en los pesos sino en el runtime: L0xRE BeeLLama Low v0.1.7 implementa atencion dispersa con parametros configurables (top-k de 16384 en prefill y 8192 en generacion, tile de 256, 16 tokens sink, cache de 24576 y pooling en prefill). El mapa de dispersión `inkling2_dlsa_v3_d256.bin` se incluye en el repositorio y es imprescindible para reproducir el comportamiento declarado. No se proporcionan datos sobre el corpus de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking configurable: el runtime admite `--reasoning on --reasoning-effort medium --reasoning-budget 8192 --reasoning-preserve`, es decir, presupuesto de razonamiento y preservacion del mismo.
- Contexto largo de hasta 1.048.576 tokens mediante atencion dispersa, orientado a tareas de recuperacion y agentes sobre documentos extensos.
- Uso como agente: las etiquetas incluyen `agent` y el modelo se distribuye con un perfil de lanzamiento pensado para ese fin.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: solo ingles declarado.

## Casos de uso

- Agentes sobre repositorios de codigo extensos: con 1M de tokens de contexto, el modelo puede mantener en memoria varios modulos o un monorepo mediano y razonar sobre dependencias sin trocear el codigo, usando el modo thinking para planificar pasos.
- Analisis de documentacion legal o tecnica de gran volumen: ingesta de contratos o manuales completos en una sola ventana y generacion de resumenes o respuestas con referencias al texto original.
- Asistente conversacional de larga duracion: sesiones multi-turno que acumulan cientos de miles de tokens de historial sin perder el hilo, gracias a la ventana de 1M y a la cache de atencion configurada.
- Procesamiento por lotes en una unica GPU de 12 GB: el perfil de lanzamiento esta disenado para caber en ese presupuesto de VRAM, lo que permite desplegar el modelo en estaciones de trabajo con RTX 3060 de 12 GB, RTX 4070 Ti o similares.
- Investigacion sobre atencion dispersa: el repositorio incluye el mapa de dispersión y variables de entorno documentadas, lo que lo convierte en un banco de pruebas para estudiar el equilibrio entre top-k, calidad y velocidad en contexto largo.
- Prototipado de pipelines RAG con contexto masivo: en lugar de recuperar fragmentos pequenos, se puede inyectar el corpus completo y dejar que el modelo seleccione la informacion relevante, reduciendo la complejidad del sistema de retrieval.
- Evaluacion de cuantizacion extrema: comparar el cuerpo W2 (2-3 bits) frente al modelo base en tareas de razonamiento para medir la degradacion introducida por la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version V3. El autor declara explicitamente que no reclama cifras de VRAM maxima, recuperacion tipo needle ni velocidad de prefill/decode para este build. Como referencia historica, el predecesor `24of40-test` midio 24/40 en CLI-40, 118-150 en primer intento y 123/150 en hasta tres intentos sobre una RTX 4090 con thinking medio; el autor senala que el build V3 es un pulido posterior y distinto.

| Metrica | Valor | Notas |
|---|---|---|
| CLI-40 (predecesor) | 24/40 | Build `24of40-test`, no el V3 |
| Exito primer intento (predecesor) | 118-150 | Rango registrado en GBrain |
| Exito en hasta 3 intentos (predecesor) | 123/150 | RTX 4090, thinking medio |
| VRAM maxima V3 | no disponible | No medida en release |
| Velocidad prefill/decode V3 | no disponible | No medida en release |

## Requisitos de hardware

- VRAM estimada: perfil objetivo de 12 GB, segun la etiqueta `12gb-vram` y el comando de lanzamiento con `-ngl 99`. El archivo pesa 9,88 GB, por lo que el margen para cache KV y buffers es estrecho.
- GPU recomendadas: RTX 4090 (usada en las pruebas del predecesor), RTX 3090, RTX 4080, y en general cualquier GPU con 12 GB o mas. Para contexto completo de 1M se recomienda 24 GB o mas.
- Cabe en GPU de consumo: si, en modelos con 12 GB de VRAM como RTX 3060 12 GB, RTX 4070 Ti o RTX 4070 Super, siempre que se acepte el perfil de contexto reducido y la descarga de embeddings a CPU.
- Opciones de despliegue: exclusivamente el runtime L0xRE BeeLLama Low v0.1.7 (fork de llama.cpp con atencion dispersa). No se garantiza funcionamiento en llama.cpp estandar, Ollama, vLLM ni TGI, ya que dependen del mapa de dispersion y de las variables `L0XRE_SPARSE_*`.
- Latencia y throughput: no disponibles. El autor no registro medidas de velocidad para este build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-v2-Inkling-Mini-2-Low | 5,5 B | 1M (via runtime) | GGUF W2/Q4_0/Q8_0 | Apache-2.0 | Hugging Face, runtime L0xRE |
| CaryPalmer/Kintsugi-Inkling-2-Mini (base) | 5,5 B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,2 B | 128K | GGUF, safetensors | Llama 3.2 Community | Hugging Face, Ollama, vLLM |
| Qwen2.5 7B Instruct | 7,6 B | 128K | GGUF, safetensors, AWQ | Apache-2.0 | Hugging Face, vLLM, Ollama |

La comparativa es orientativa: no hay datos de rendimiento publicados para el modelo L0xRE que permitan una comparacion cuantitativa con Llama 3.2 o Qwen2.5. La ventaja diferencial del modelo es la ventana de 1M en 12 GB, a cambio de un ecosistema de despliegue mucho mas restringido.

## Limitaciones y advertencias

- Dependencia de runtime propietario: requiere L0xRE BeeLLama Low v0.1.7 y el mapa de dispersion incluido; no es portable a llama.cpp estandar ni a otros servidores de inferencia sin trabajo adicional.
- Validacion incompleta: el autor no reclama cifras de VRAM, recuperacion needle ni velocidad para el build V3, y no se realizo cualificacion en GPU bare-metal al publicar.
- Solo ingles: la model card declara unicamente `en`; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Cuantizacion agresiva: el cuerpo a 2-3 bits implica perdida de calidad frente al modelo base; el predecesor obtuvo 24/40 en CLI-40, lo que sugiere margen de mejora en tareas de agente.
- Riesgo de alucinacion: inherente a modelos de este tamano y agravado por la cuantizacion; en contexto de 1M la recuperacion de informacion precisa puede degradarse.
- Contexto de 1M condicionado: la ventana completa exige configuracion especifica (`-c 1048576`, cache de atencion de 24576, top-k reducido en generacion) y probablemente no quepa en 12 GB con calidad plena.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base y el runtime deben verificarse por separado; el runtime se distribuye en GitHub bajo su propia licencia.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide el comportamiento declarado.
- Fecha de creacion inusual (2026-12-05) y nomenclatura con etiquetas internas (`l0xre`, `escha`, `exl3`) que no corresponden a estandares ampliamente documentados; conviene tratar las cifras de la model card con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-v2-Inkling-Mini-2-Low
- Modelo base: https://huggingface.co/CaryPalmer/Kintsugi-Inkling-2-Mini
- Runtime L0xRE BeeLLama Low v0.1.7: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low/releases/tag/l0xre-v0.1.7
- Repositorio del runtime: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low
