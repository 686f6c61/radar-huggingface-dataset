# rSalone/Sage-A1.5-27B-NVFP4-FP8ATTN-Basalt

## Resumen

Sage-A1.5-27B-NVFP4-FP8ATTN-Basalt es una cuantizacion no oficial del modelo multimodal Sage-A1.5-27B, desarrollado por Shanghai AI Laboratory (InternScience), empaquetada por el usuario rSalone para el motor de inferencia Basalt. El modelo original es un transformer de 27.000 millones de parametros con capacidad image-text-to-text, y esta build reduce el peso a 24,3 GB mediante una combinacion de cuantizacion NVFP4 (GPTQ) en las matrices MLP, FP8 en atencion, proyecciones GDN y capa de salida, y BF16 en los embeddings y parametros alpha/beta del GDN.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B con ventana de contexto de 262.144 tokens e entrada de imagen en una unica RTX 5090 de 32 GB, algo inviable con los pesos BF16 originales. El pack incluye ademas el modelo borrador DFlash 2 para decodificacion especulativa, lo que eleva el throughput de generacion hasta 334 tokens/s en codigo Python segun las mediciones del autor. Es una build experimental, orientada a un unico motor (Basalt 0.10.0) y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones GDN (base: Qwen3.8-27B segun el autor) |
| Parametros totales | 27B (modelo base Sage-A1.5-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (GPTQ) en MLP, FP8 en atencion/GDN/salida, BF16 en embeddings y GDN alpha/beta, Q8_0 en borradores |
| Idiomas soportados | no disponible (la model card menciona japones e ingles en las pruebas) |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (formato propietario del motor Basalt); tamano del repo 24,3 GB |

## Arquitectura y entrenamiento

El modelo base es Sage-A1.5-27B de Shanghai AI Laboratory, descrito por el autor de la cuantizacion como derivado de Qwen3.8-27B. La arquitectura combina bloques transformer con proyecciones GDN (una variante de atencion lineal/gated) junto con atencion estandar y una torre de vision para entrada de imagen. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

El proceso de cuantizacion de esta build consta de tres pasos: (1) las 192 matrices MLP se cuantizaron a NVFP4 mediante GPTQ usando 128 secuencias de 2.048 tokens (conversaciones de tool-use, conversaciones y documentos en japones, y codigo); (2) las 208 matrices de atencion, GDN y la capa de salida se redondearon a FP8, con una escala por fila en la salida; (3) el script `convert.py` de Basalt 0.10.0 empaqueto todo junto con el modelo borrador DFlash 2, entrenado para Qwen3.8-27B y no especificamente para Sage. La decodificacion especulativa se apoya en dos borradores: DFlash 2 y el MTP propio de Sage.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes junto con texto.
- Contexto largo de hasta 262.144 tokens, con pruebas de recuperacion (5 de 5 preguntas de lookup sobre un texto de 260.000 tokens).
- Razonamiento con modo de pensamiento (thinking): la model card reporta velocidades especificas para generacion "with thinking".
- Generacion de codigo (Python) y explicaciones tecnicas en japones e ingles.
- Tool calling / function calling: el autor reporta una prueba de tool-call superada.
- Modo de verificacion (Verification Mode) del modelo base, que requiere un parche a Basalt 0.10.0 para pasar el flag `verification` a la plantilla de chat.
- Capacidades multilingues: no disponibles como lista oficial; las pruebas cubren japones e ingles.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto y 28,6 GB de VRAM tras procesar un prompt de 260.253 tokens, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas de lookup, como demuestran las 5 de 5 respuestas correctas reportadas.
- Asistente de codigo en estacion local: la velocidad de 334 tokens/s en Python sobre una RTX 5090 permite usar el modelo como copiloto interactivo sin depender de la nube.
- Procesamiento de imagenes con texto: la torre de vision incluida en el pack permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes, aunque el autor solo reporta una prueba de imagen superada.
- Agentes con tool calling: el soporte de function calling y el modo de verificacion lo hacen apto para flujos de agente con llamadas a herramientas, siempre que se aplique el parche de verificacion si se necesita ese modo.
- Atencion al cliente multilingue en japones e ingles: las pruebas de velocidad y calidad cubren conversaciones en japones con y sin modo thinking, lo que lo hace candidato para despliegues en esos idiomas.
- Investigacion con contexto masivo: el modelo puede mantener conversaciones multi-turno sobre corpus de cientos de miles de tokens en una unica GPU de consumo, util para prototipado de pipelines RAG o analisis de trazas largas.
- Inferencia en hardware de gama alta de consumo: al caber en 32 GB con `--kv nvfp4`, es adecuado para laboratorios o desarrolladores individuales que quieran evaluar un 27B multimodal sin cluster.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son metricas de divergencia respecto a BF16 y velocidades de generacion.

Calidad (KLD frente a BF16 en prediccion del siguiente token, 25 textos de ~2.048 tokens):

| Texto | Posiciones | KLD medio | KLD mediano | Top-1 igual |
|---|---:|---:|---:|---:|
| Escrito por el modelo en conversaciones | 15.096 | 0,0103 | 0,0043 | 95,6% |
| Documentos y codigo | 18.423 | 0,0086 | 0,0035 | 95,8% |
| Recibido por el modelo (resultados de herramientas, cabeceras de rol) | 7.707 | 0,611 | 0,0107 | 84,1% |
| Texto de conversacion sin identificar hablante | 9.949 | 0,0803 | 0,0019 | 95,7% |
| Total | 51.175 | 0,114 | 0,0039 | 94,0% |

Velocidad de generacion en una RTX 5090 (tokens/s, una peticion a la vez):

| Salida | DFlash 2 (este pack) | MTP (comparacion) |
|---|---:|---:|
| Explicacion en japones | 103 | 94 |
| Relato en japones | 122 | 109 |
| Japones con thinking | 236 | 163 |
| Codigo Python | 334 | 204 |
| Explicacion en ingles | 203 | 175 |

Lectura de un prompt de 260.253 tokens: 53,4 s (4.875 tokens/s, una ejecucion); memoria GPU ocupada despues: 28,6 GB (28.618 MiB). El autor advierte que no se han probado puntuaciones de benchmarks ni la capacidad de investigacion y busqueda frente a BF16.

## Requisitos de hardware

- VRAM: el pack ocupa 24,3 GB en disco; con `--kv nvfp4` y contexto de 262.144 tokens cabe en una RTX 5090 de 32 GB (28,6 GB en uso tras un prompt de 260.253 tokens).
- Con entrada de imagen activada, `--kv int8` no cabe a 262.144 tokens en 32 GB; si cabe a 248.000 tokens.
- GPU recomendada: RTX 5090 (32 GB) es el hardware de referencia probado. No hay datos para A100, H100 ni otras GPUs.
- GPU de consumo: si cabe en RTX 5090; no hay informacion sobre RTX 4090 u otras.
- Despliegue: exclusivamente en Basalt 0.10.0 (probado en esa version). No funciona en vLLM, SGLang ni llama.cpp.
- Latencia y throughput: 103-334 tokens/s segun tarea (ver tabla de rendimiento); 4.875 tokens/s de prefill en un prompt de 260.253 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B-NVFP4-FP8ATTN-Basalt (esta build) | 27B | 262.144 | .basalt / Basalt 0.10.0 | Apache-2.0 | Hugging Face, 0 descargas |
| Sage-A1.5-27B (BF16, modelo base) | 27B | no disponible en esta ficha | BF16 / motores estandar | Apache-2.0 | Hugging Face (InternScience) |
| Qwen3.8-27B (base segun el autor) | 27B | no disponible en esta ficha | BF16 / GGUF / FP8 | no disponible en esta ficha | Hugging Face |
| Qwen3.8-27B-DFlash2 (borrador) | no disponible | no disponible | borrador especulativo | Apache-2.0 | Hugging Face (z-lab) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Build no oficial: no ha sido validada por Shanghai AI Laboratory ni por InternScience.
- Compatibilidad restringida: solo funciona en Basalt 0.10.0; no es compatible con vLLM, SGLang ni llama.cpp.
- Sin benchmarks publicados: el autor indica explicitamente que no ha probado puntuaciones de benchmarks ni la capacidad de investigacion y busqueda frente a BF16.
- Divergencia de calidad en texto recibido: el KLD medio de 0,611 en resultados de herramientas y cabeceras de rol frente a 0,0035-0,0043 en texto generado indica diferencias locales grandes en una pequena proporcion de posiciones, de causa desconocida.
- Borrador no especifico: DFlash 2 fue entrenado para Qwen3.8-27B, no para Sage, por lo que la decodificacion especulativa puede no ser optima.
- Modo de verificacion incompleto: requiere aplicar un parche a Basalt 0.10.0 porque el servidor no pasa el flag `verification` a la plantilla de chat.
- Contexto con imagen: con `--kv int8` y entrada de imagen no cabe a 262.144 tokens en 32 GB (si a 248.000).
- Idiomas no documentados oficialmente: solo hay pruebas en japones e ingles; no se garantiza el comportamiento en castellano.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre la cuantizacion y el empaquetado recae en el autor de la build.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/rSalone/Sage-A1.5-27B-NVFP4-FP8ATTN-Basalt
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Seccion Verification Mode del modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B#verification-mode
- Modelo borrador DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- README en japones: README_ja.md (referenciado en la model card, sin URL directa proporcionada)
