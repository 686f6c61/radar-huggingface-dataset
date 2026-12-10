# ppabis/Nanbeige4.3-3B-LiteRT-LM

## Resumen

Nanbeige4.3-3B-LiteRT-LM es una exportación cuantizada del modelo de texto Nanbeige4.3-3B, empaquetada en formato LiteRT-LM para su ejecución en dispositivos móviles. La publicación corre a cargo del usuario ppabis, que actúa como conversor y no como autor del modelo original, desarrollado por Nanbeige. El objetivo es llevar un transformer de 3.000 millones de parámetros a un teléfono mediante el runtime LiteRT-LM de Google AI Edge, manteniendo una licencia permisiva Apache 2.0.

La particularidad técnica del paquete es su diseño «consciente de bucles»: almacena 22 capas de pesos una sola vez y las ejecuta dos veces con cachés de atención independientes, de modo que el grafo efectivo simula 44 capas sin duplicar el almacenamiento. La cuantización es mixta (8 bits en embeddings de entrada, primeras tres capas del decodificador y proyección final del MLP; 4 bits en el resto del decodificador y la proyección de vocabulario), con activaciones en FP32 en GPU.

Es relevante porque demuestra la viabilidad de ejecutar modelos de 3B en hardware de consumo móvil (iPhone 16e) con velocidades de decodificación de 3,9 a 5,4 tokens por segundo, aunque con una ventana de contexto muy reducida de 1.024 tokens que incluye prompt, historial y texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (export LiteRT-LM con reutilización de capas: 22 capas almacenadas, ejecutadas dos veces) |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt + historial + generación) |
| Tipos de cuantizacion | Mixta: 8 bits (embeddings de entrada, 3 primeras capas del decodificador, down-projection final del MLP); 4 bits (resto del decodificador y proyección de vocabulario); activaciones FP32 en GPU |
| Idiomas soportados | No disponible (la model card menciona verificación en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (bundle LiteRT-LM con tokenizer, decoder y embedder en un único fichero) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 3.000 millones de parámetros. La exportación a LiteRT-LM aplica una técnica de reutilización de capas: se almacenan 22 capas de pesos una única vez y se ejecutan dos pasadas con cachés de atención separadas, lo que reduce el tamaño del bundle a 2,6 GB en disco. El tokenizer y la plantilla de chat ChatML del modelo base van embebidos en el mismo fichero, y el modo de razonamiento (etiquetas think) está desactivado por defecto para reservar contexto a la respuesta.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO en el modelo original. La verificación del export se realizó con LiteRT-LM 0.18.0 sobre Linux ARM64 (CPU) y con las versiones 0.18.0, 0.19.2 y 0.20.0 sobre GPU NVIDIA GB10, cubriendo chat en inglés y chino, un turno de seguimiento, traducción y recuperación desde un prompt largo. El autor reporta que la versión cuantizada falló una pregunta de multiplicación que el checkpoint BF16 original respondía correctamente.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino (verificado en la model card).
- Traducción entre idiomas (verificada en la validación del export).
- Recuperación de información desde prompts largos dentro del límite de 1.024 tokens.
- Razonamiento aritmético básico, con degradación observada tras la cuantización mixta.
- Plantilla de chat ChatML embebida, compatible con el formato del modelo base.
- Modo de razonamiento (etiquetas think) disponible pero desactivado por defecto.
- Ejecución en GPU móvil mediante el runtime LiteRT-LM de Google AI Edge.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta exportación.

## Casos de uso

- Chat local en iPhone sin conexión: el bundle se importa en Google AI Edge Gallery 1.0.18 y se ejecuta en GPU, permitiendo conversaciones privadas sin enviar datos a la nube, con un contexto de 1.024 tokens suficiente para intercambios breves.
- Asistente de traducción puntual en movilidad: la validación del export confirma funcionamiento en tareas de traducción, adecuado para consultas rápidas sin red.
- Respuestas de recuperación sobre notas cortas: el modelo puede responder preguntas sobre fragmentos de texto introducidos en el prompt, siempre que quepan en la ventana de contexto.
- Prototipado de aplicaciones móviles con LiteRT-LM: sirve como referencia para desarrolladores que quieran integrar un LLM de 3B en apps iOS mediante el runtime de Google AI Edge.
- Demostración educativa de cuantización mixta: útil para estudiar el impacto de 4 y 8 bits en la calidad de un transformer de 3B en hardware móvil.
- Pruebas de concepto de asistentes conversacionales sin backend: para escenarios donde la latencia de red o la privacidad impiden usar APIs en la nube, aceptando el throughput limitado de 3,9 a 5,4 tokens por segundo.

## Benchmarks y rendimiento

Resultados reportados por el autor en Google AI Edge Gallery para iOS sobre iPhone 16e:

| Modo | Tokens de prompt | Tokens de decodificación | Ejecuciones | Prefill (tok/s) | Decode (tok/s) | Tiempo hasta primer token |
|---|---:|---:|---:|---:|---:|---:|
| Chat interactivo | — | — | — | 23,0 | 3,9 | — |
| Modo benchmark | 512 | 256 | 3 | 41,38 | 5,38 | 14,27 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 2,6 GB para el fichero .litertlm.
- Dispositivo de referencia: iPhone 16e con ejecución en GPU mediante Google AI Edge Gallery 1.0.18.
- VRAM estimada: no disponible; el modelo está pensado para memoria unificada de dispositivos móviles.
- GPU de escritorio verificadas: NVIDIA GB10 con LiteRT-LM 0.18.0, 0.19.2 y 0.20.0.
- CPU verificada: Linux ARM64 con LiteRT-LM 0.18.0.
- Despliegue: exclusivamente mediante el runtime LiteRT-LM; no se distribuyen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 14,27 s hasta el primer token en modo benchmark con 512 tokens de prompt; throughput de decodificación de 3,9 a 5,4 tok/s en iPhone 16e.
- No cabe en GPUs de consumo convencionales en este formato, ya que el bundle .litertlm no es compatible con los runtimes de escritorio habituales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppabis/Nanbeige4.3-3B-LiteRT-LM | 3B | 1.024 tokens | .litertlm | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | No disponible | No disponible | Hugging Face |
| litert-community/Nanbeige4.2-3B | 3B | No disponible | LiteRT-LM | No disponible | Hugging Face |

La comparación con alternativas de otros formatos (GGUF, safetensors) no es directa porque este bundle solo se ejecuta con LiteRT-LM. No se dispone de datos de rendimiento comparables entre las tres variantes.

## Limitaciones y advertencias

- Contexto muy reducido: 1.024 tokens compartidos entre prompt, historial de chat y respuesta generada, lo que limita conversaciones largas y documentos extensos.
- Degradación por cuantización: el autor confirma que la versión cuantizada falló una multiplicación que el checkpoint BF16 resolvía correctamente, señal de pérdida de precisión en razonamiento aritmético.
- Sin datos sobre sesgos: la model card no documenta evaluaciones de sesgo, toxicidad ni alineación.
- Riesgo de alucinación: inherente a modelos de 3B y agravado por la cuantización a 4 bits en la mayor parte del decodificador.
- Idiomas no declarados formalmente: solo se verificaron inglés y chino; el rendimiento en castellano no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Nanbeige4.3-3B, que no se detalla en la información disponible.
- Compatibilidad limitada: el fichero .litertlm solo funciona con el runtime LiteRT-LM; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Modo de razonamiento desactivado por defecto: si se activa, consume parte de la ya escasa ventana de contexto.
- Madurez: el repositorio tiene una única descarga y ningún «like» en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ppabis/Nanbeige4.3-3B-LiteRT-LM
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Export previo Nanbeige4.2 LiteRT: https://huggingface.co/litert-community/Nanbeige4.2-3B
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/convert_nanbeige42.py
- Guía de importación local de Google AI Edge Gallery: https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
- App Store de Google AI Edge Gallery: https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
