# xangel82/Qwen4-35B-A3B-NVFP4-Athena-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-Athena-GGUF es una cuantizacion de cuatro bits, realizada por el usuario xangel82, de los pesos oficiales del modelo Qwen4-35B-A3B de Qwen. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales, de los cuales unos 3.000 millones se activan por token, y una ventana de contexto completa de 262.144 tokens. La cuantizacion emplea formatos NVFP4 y MXFP8 disenados especificamente para los tensor cores de la GPU NVIDIA GB10 (DGX Spark y ASUS Ascent GX10).

El modelo esta pensado para ejecutarse en local sobre un unico equipo GB10 mediante el motor de inferencia Athena's Engine, desarrollado por el mismo autor. Incluye un cabezal MTP (multi-token prediction) para decodificacion especulativa y un codificador de vision (mmproj) que permite leer imagenes. Su relevancia radica en que demuestra que un modelo de 35.000 millones de parametros con contexto de 256k puede servirse a velocidades de 63-70 tokens/s en un equipo de escritorio, sin salir de la maquina.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la cuantizacion concreta solo es cargable por Athena's Engine 1.3.0 o superior: los tipos de tensor NVFP4 y MXFP8 no son compatibles con llama.cpp ni con otros lectores GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabezal MTP |
| Parametros totales | 35.000 millones (55.518.096.513 segun metadatos del Hub) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y tabla n-gram por capa), MXFP8 (proyecciones densas), BF16 y F32 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipos de tensor propietarios de Athena's Engine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion de xangel82 mantiene los expertos enrutados y la tabla n-gram por capa en NVFP4 (bloques de 16 valores con escala E4M3, con cada escala elegida buscando el error minimo y ponderada por una matriz de importancia), mientras que las proyecciones densas se almacenan en MXFP8 (bloques de 32). El resto de componentes permanecen en BF16 y F32.

La matriz de importancia se recopilo durante el servicio de aproximadamente 780.000 tokens de prompts de calibracion que cubren prosa en varios idiomas, codigo, documentos largos, razonamiento y sesiones de agente con llamadas a herramientas. La cuantizacion se construyo a partir de la revision `849378c8db0d4537b7c6731738147378729d8920` (2026-12-04) del modelo base y del cabezal MTP de la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` (2026-12-08). El cabezal MTP se convirtio con `convert_hf_to_gguf.py` de llama.cpp en Q8_0 y en un bloque propio separado de las 40 capas del modelo.

La innovacion destacable es la decodificacion especulativa mediante el cabezal MTP actualizado: el motor conserva 1,32 tokens redactados por paso frente a 0,95 con el cabezal de la primera revision, lo que acelera la escritura entre un 4 y un 22 por ciento con el mismo texto token a token. Ademas, durante la lectura de un prompt el motor multiplica los expertos con activaciones en dos terminos FP4 en lugar de uno, lo que mantiene la puntuacion de tool calling a la altura de UD-IQ4_XS de Unsloth.

## Capacidades

- Generacion de texto conversacional en multiples idiomas (prosa en varios idiomas segun los prompts de calibracion).
- Razonamiento y sesiones de agente con llamadas a herramientas (tool calling).
- Generacion y comprension de codigo.
- Vision: el codificador `mmproj-Qwen4-35B-A3B-F16.gguf` permite leer imagenes.
- Decodificacion especulativa con cabezal MTP para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos.
- Compatibilidad con APIs estilo OpenAI y Anthropic (streaming y tool calls) a traves de Athena's Engine.
- Capacidades multimodales adicionales del ecosistema Athena (busqueda multimodal, voz, transcripcion) segun la model card, aunque no se detallan por modelo.

## Casos de uso

- Asistente local de documentos: con 262.144 tokens de contexto, el modelo puede ingerir documentos extensos (contratos, informes, bases de codigo) y responder citando la pagina de origen, sin que los datos salgan del equipo GB10.
- Generacion de codigo en produccion: el soporte de tool calling y las APIs compatibles con OpenAI/Anthropic permiten integrarlo en pipelines de CI/CD o en editores para autocompletado y refactorizacion asistida.
- Agentes autonomos multi-paso: las sesiones de agente con llamadas a herramientas estan contempladas en la calibracion, y el motor ofrece tool calls con streaming, lo que facilita orquestar tareas encadenadas.
- Atencion al cliente automatizada: la ventana de 256k y la velocidad de 63-70 tokens/s permiten conversaciones multi-turno con historial largo en un equipo de escritorio.
- Analisis de imagenes en local: el codificador de vision mmproj permite clasificar o describir imagenes en flujos de trabajo privados (por ejemplo, revision de documentos escaneados).
- Investigacion y prototipado con modelos frontier en escritorio: investigadores que necesitan probar modelos de 35B sin depender de la nube pueden desplegarlo en un DGX Spark o ASUS Ascent GX10.
- Razonamiento sobre codigo y matematicas: el modelo base Qwen4-35B-A3B esta orientado a tareas de razonamiento, y la cuantizacion preserva la calidad mediante la matriz de importancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye mediciones de velocidad en un DGX Spark con Athena's Engine, contexto completo de 262.144 tokens, MTP activado y una peticion a la vez:

| Prompt | Prefill | Generacion posterior |
|---|---|---|
| 8k | 4.261 tokens/s | 63,8 tokens/s |
| 32k | 4.194 tokens/s | 63,9 tokens/s |
| 64k | 4.048 tokens/s | 64,1 tokens/s |
| 128k | 3.901 tokens/s | 69,7 tokens/s |
| 196k | 3.685 tokens/s | 68,6 tokens/s |
| 256k | 3.419 tokens/s | 65,9 tokens/s |

Como referencia, el mismo modelo en formato UD-IQ4_XS de Unsloth, sobre el mismo motor, leyo un prompt de 28k tokens a 2.237 tokens/s (el dato de generacion queda truncado en la informacion disponible).

## Requisitos de hardware

- VRAM estimada: el archivo del modelo ocupa 34,0 GB; el cabezal MTP en Q8_0 y el codificador de vision F16 anaden algunos GB, por lo que se necesita un equipo con al menos 36-40 GB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA GB10 (DGX Spark o ASUS Ascent GX10) es el objetivo disenado; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (24 GB o menos); si en un equipo GB10 de escritorio con memoria unificada.
- Opciones de despliegue: exclusivamente Athena's Engine 1.3.0 o superior (`docker pull ghcr.io/xangel82/athena-engine:1.3.0`). llama.cpp y otros lectores GGUF no pueden cargar los tipos NVFP4/MXFP8.
- Latencia y throughput: prefill de 3.419 a 4.261 tokens/s y generacion de 63,8 a 69,7 tokens/s segun la longitud del prompt, con MTP activado y una peticion concurrente.
- Tamano del repositorio en el Hub: 36,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Athena-GGUF | 35B totales / 3B activos | 262.144 | GGUF NVFP4/MXFP8 (solo Athena's Engine) | Apache 2.0 | Hub, 2.171 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | pesos originales | Apache 2.0 | Hub oficial |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth) | 35B totales / 3B activos | 262.144 | GGUF IQ4_XS | Apache 2.0 | Hub |

La comparativa con otros modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada. Frente a la variante UD-IQ4_XS de Unsloth, la cuantizacion Athena ofrece prefill mas rapido en el GB10 (4.261 frente a 2.237 tokens/s en prompts de 8k frente a 28k) a cambio de quedar restringida a Athena's Engine.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor NVFP4 y MXFP8 son propietarios de Athena's Engine; llama.cpp, Ollama, vLLM y otros motores GGUF no pueden cargar estos archivos.
- Hardware especifico: disenado para la GPU GB10; no hay datos de funcionamiento en A100, H100 ni RTX 4090.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion.
- Idiomas soportados: no disponibles en los metadatos; la calibracion menciona prosa en varios idiomas, pero no se especifica la lista.
- Sesgos conocidos: no disponibles.
- Licencia: Apache 2.0 para los pesos, pero la model card menciona condiciones de uso gratuito para uso personal, investigacion, educacion, ONG y pequenas empresas; conviene revisar el archivo LICENSE enlazado antes de un despliegue comercial.
- Dependencia del ecosistema Athena: el uso optimo (MTP, vision, APIs) requiere el motor y el instalador del autor.
- El dato de rendimiento de UD-IQ4_XS esta truncado en la informacion disponible, por lo que la comparacion de generacion no puede completarse.

## Enlaces

- Hugging Face: https://huggingface.co/xangel82/Qwen4-35B-A3B-NVFP4-Athena-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Athena's Engine: https://github.com/xangel82/Athena-Engine
- Repositorio Athena Logos: https://github.com/xangel82/Athena-Logos
- Releases de Athena Logos: https://github.com/xangel82/Athena-Logos/releases/latest
- Sitio del proyecto Athena: https://palaferri.com/athena
- Licencia: https://huggingface.co/xangel82/Qwen4-35B-A3B-NVFP4-Athena-GGUF/blob/main/LICENSE
