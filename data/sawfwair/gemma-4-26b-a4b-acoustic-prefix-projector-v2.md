# Sawfwair/Gemma-4-26B-A4B-Acoustic-Prefix-Projector-v2

## Resumen

Gemma-4-26B-A4B-Acoustic-Prefix-Projector-v2 es un proyector acústico de tipo Perceiver, publicado por el usuario Sawfwair, que actúa como puente entre un codificador de voz congelado (Parakeet TDT 0.6B v2) y el modelo de lenguaje Gemma 4 26B-A4B-it en su variante NVFP4. No es un modelo de lenguaje completo, sino un adaptador multimodal de unos 6,5 millones de parametros (26,1 MB en safetensors) que transforma caracteristicas acusticas en 32 tokens blandos de audio de 2816 dimensiones, que el LLM objetivo consume como prefijo.

El problema que resuelve es dotar de comprension acustica a un LLM de texto ya entrenado sin reentrenarlo: el proyector se calibra contra el modelo objetivo congelado y produce una representacion compacta (32 tokens) de hasta 60 segundos de audio. Esta orientado a un ecosistema concreto, `mere.run`, y su relevancia es limitada fuera de ese entorno, ya que depende de la integracion especifica de tokens de audio y de la variante NVFP4 de Gemma 4.

La arquitectura combina toma de caracteristicas multicapa del encoder Conformer de Parakeet con un mecanismo Perceiver de 32 consultas latentes aprendidas y 8 cabezas de atencion. El modelo se distribuye bajo licencia Apache 2.0 y en formato MLX/safetensors, pensado para ejecucion en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector acustico Perceiver sobre encoder Parakeet TDT 0.6B v2 congelado; salida hacia Gemma 4 26B-A4B-it NVFP4 |
| Parametros totales | 6.515.841 (proyector); el LLM objetivo no esta incluido en el repo |
| Parametros activos | no disponible (el proyector no es MoE; el LLM destino es A4B, pero sus parametros activos no se detallan en la informacion) |
| Longitud de contexto | audio de hasta 60 s por entrada; contexto de texto del LLM objetivo no disponible |
| Tipos de cuantizacion | el proyector se distribuye en safetensors sin cuantizar; el LLM objetivo es NVFP4 (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El proyector recibe tres flujos de caracteristicas del encoder Parakeet TDT 0.6B v2 congelado: `mel_stats` (384 dimensiones, estadisticas de tramas log-mel de 128 bins Slaney) y dos tomas de capas Conformer (capas 4 y 12, 2 x 1024 dimensiones). Cada flujo pasa por RMSNorm y proyeccion lineal a un espacio oculto de 512 dimensiones, seguido de un bloque residual con Conv1d temporal depthwise (kernel 5) y GELU. Sobre esa secuencia actuan 32 consultas latentes aprendidas de tipo Perceiver con 8 cabezas de atencion que cubren hasta 60 segundos de audio. La salida pasa por un MLP GELU de 2 capas, RMSNorm y una escala de salida aprendida (`init_out_scale = 1.862149`) hasta producir un tensor `[1, 32, 2816]`.

La integracion con el LLM se realiza prefijando la secuencia como `[boa_token_id] + [audio_token_id]*32 + [eoa_token_id]` con `mm_token_type_ids == 3`. El entrenamiento consistio en calibracion directa contra el Gemma 4 26B-A4B NVFP4 congelado sobre 10.660 ejemplos multitarea repartidos en 19 tareas acusticas, de prosodia, de deteccion de locutores secundarios, de control de silencio y de no-dano. No se detalla el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Comprension acustica: clasificacion de eventos de sonido (VocalSound, ESC-10) y deteccion de sonidos ambientales.
- Analisis de prosodia: estilo de habla (Expresso), tono y ritmo de habla.
- Deteccion de locutores secundarios (bystander detection).
- Control de silencio: distingue clips con silencio de clips con contenido.
- Tool calling orientado a seguridad (do-no-harm tool calling) y respuesta a preguntas de opcion multiple (MCQ) sensibles al audio.
- Generacion de notas acusticas por turno de conversacion como canal lateral.
- No soporta por si mismo generacion de texto, codigo, matematicas ni vision: esas capacidades corresponden al LLM Gemma 4 al que se acopla.
- Idiomas y capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de llamadas de atencion al cliente: el proyector aporta al LLM notas acusticas por turno (tono, ritmo, ruido de fondo) que enriquecen la transcripcion y permiten detectar clientes alterados o entornos ruidosos.
- Moderacion de audio en plataformas: deteccion de locutores secundarios y de eventos sonoros (VocalSound) para marcar contenido con presencia de terceros o sonidos de riesgo.
- Asistentes de voz con contexto acustico: servir Gemma 4 con el proyector habilitado y enrutar conversaciones grabadas con `--attach-audio` para que el modelo razone sobre el audio ademas del texto.
- Evaluacion de calidad de locucion: medir estilo de habla y ritmo (Expresso) en audios de formacion o doblaje para auditar entregables.
- Investigacion en adaptadores multimodales: usar el proyector como referencia de diseno Perceiver de 32 tokens para conectar encoders congelados con LLMs congelados.
- Filtrado de silencio en pipelines de transcripcion: el 100% de acierto en control de silencio permite descartar clips vacios antes de invocar al LLM y ahorrar computo.
- Prototipado en Apple Silicon: al estar en MLX y pesar 26 MB, permite experimentar con audio-LLM en un Mac sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los resultados son de evaluacion retenida del proyector contra el Gemma 4 26B-A4B NVFP4 congelado, no comparables con benchmarks de LLM.

| Tarea retenida | Precision |
|---|---:|
| Control de silencio (clips cortos) | 100% (50/50) |
| Control de silencio (clips largos 35-45 s) | 100% (50/50) |
| Deteccion de locutor secundario | 100% (50/50) |
| Tool calling do-no-harm | 94% (47/50) |
| Estilo de habla Expresso | 92% (46/50) |
| Tono y ritmo de habla | 90% (27/30) |
| MCQ do-no-harm | 88% (44/50) |
| VocalSound | 84% (42/50) |
| ESC-10 zero-shot (WAV, mere.run en vivo) | 75-81% con mediana de 111 ms |
| Puntuacion compuesta (15 benchmarks) | 0,6968 |

## Requisitos de hardware

- VRAM del proyector: despreciable (26,1 MB en safetensors); el coste real lo determina el LLM Gemma 4 26B-A4B en NVFP4.
- GPU: el LLM objetivo en NVFP4 esta pensado para GPUs con soporte de FP4; el proyector se ejecuta en MLX, orientado a Apple Silicon (memoria unificada).
- Cabe en GPU consumer: el proyector si; el LLM de 26B en 4 bits requiere aproximadamente 13-15 GB de pesos, por lo que encaja en GPUs con 16-24 GB de VRAM, aunque la informacion no confirma compatibilidad fuera de MLX/NVFP4.
- Despliegue: `mere.run` es la via documentada (`mere.run model pull`, `mere.run api serve`, `mere.run speech route`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: mediana de 111 ms en la evaluacion ESC-10 en vivo; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Acoustic-Prefix-Projector-v2 | 6,5 M (proyector) | 60 s de audio | Perceiver sobre Parakeet hacia Gemma 4 | Apache 2.0 | Hugging Face, ecosistema mere.run |
| Qwen2-Audio | no disponible | no disponible | Audio-LLM integrado | no disponible | Hugging Face |
| Whisper + LLM (pipeline) | no disponible | 30 s por ventana | Transcripcion y posterior LLM de texto | MIT (Whisper) | Amplia |

La comparacion directa con adaptadores equivalentes no esta disponible en la informacion proporcionada; las alternativas citadas son referencias de categoria, no mediciones equiparables.

## Limitaciones y advertencias

- Dependencia fuerte de `mere.run` y de la variante NVFP4 de Gemma 4 26B-A4B; fuera de ese stack la integracion de tokens (`boa`, `audio`, `eoa`, `mm_token_type_ids == 3`) no esta documentada.
- No es un modelo autonomo: sin el LLM objetivo no genera texto ni responde.
- Ventana acustica limitada a 60 segundos por entrada; audios mas largos requieren segmentacion.
- Rendimiento en ESC-10 zero-shot del 75-81%: margen de error relevante en clasificacion abierta de sonidos.
- Riesgo de alucinacion heredado del LLM de destino; el proyector puede introducir senal acustica erronea que el LLM no detecte.
- Sesgos: no se documentan analisis de sesgo por idioma, acento, genero o edad; los idiomas soportados no estan disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del LLM base (Gemma) debe verificarse por separado.
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene confirmar la procedencia y la integridad de los ficheros (SHA-256 publicados en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/Gemma-4-26B-A4B-Acoustic-Prefix-Projector-v2
- mere.run: https://mere.run
- Modelo base (Gemma 4 26B-A4B-it 4bit, MLX): https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Parakeet TDT 0.6B v2 (encoder de referencia citado): no disponible enlace en la informacion proporcionada
- Paper o blog del autor: no disponible
