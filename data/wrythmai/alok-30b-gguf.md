# WrythmAI/Alok-30B-GGUF

## Resumen

Alok-30B-GGUF es la publicación oficial de cuantizaciones GGUF con matriz de importancia (imatrix) del modelo WrythmAI/Alok-30B, desarrollado por Wrythm AI (fundada por Shivraj Gurjar). Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar imágenes y texto de forma conjunta, con un total de 27.854.794.240 parámetros según los metadatos del Hub y una ventana de contexto anunciada de hasta 1 millón de tokens.

El paquete está calibrado específicamente para varios dominios: ingeniería de software en Python y C++, matemáticas de olimpiada, computación científica, auditoría financiera e hindi en escritura devanagari. Incluye además la plantilla de razonamiento híbrido de Wrythm AI, con niveles de esfuerzo de razonamiento configurables (off, low, medium, high) embebidos directamente en la cabecera de cada archivo GGUF.

Su relevancia inmediata radica en que permite ejecutar un modelo multimodal de ~28B parámetros en hardware de consumo y estaciones de trabajo, con variantes que van desde un 4 bits dinámico de 18,24 GB hasta un 8 bits de 29,61 GB, junto con proyectores de visión separados (mmproj) y soporte listo para usar en llama.cpp, Ollama, LM Studio, Jan y Docker Model Runner. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision ViT-G/14 de 1.8B; detalles internos de la arquitectura del LLM no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub; ~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens (anunciado); en los ejemplos se recomienda 32.768 o 65.536 con KV cache cuantizado Q8_0 |
| Tipos de cuantizacion | Q8_0 (imatrix), Q6_K + Q8_0 head, UD-Q4_K_XL (4 bits dinamico con mezcla Q8_0/Q6_K/Q5_K); proyectores mmproj en Q8_0 y BF16; matriz de calibracion alok_imatrix.gguf |
| Idiomas soportados | Ingles (en), hindi (hi) y multilingue (multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 disponible en el repo base WrythmAI/Alok-30B) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de aproximadamente 27,85B parámetros que combina un LLM con una torre de visión ViT-G/14 de 1.8B, conectada mediante un proyector multimodal separado (mmproj), lo que permite cargar o descargar la capacidad de visión de forma independiente al peso principal en formato GGUF. La ventana de contexto anunciada alcanza 1M tokens, aunque los ejemplos de despliegue recomiendan configuraciones prácticas de 32K a 64K con KV cache cuantizado a Q8_0 y Flash Attention activado para reducir el consumo de memoria.

En cuanto al entrenamiento, la model card indica una calibración y ajuste orientados a dominios concretos: ingeniería de software en Python y C++, matemáticas de olimpiada, computación científica, auditoría financiera e hindi en escritura devanagari. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Una innovación operativa destacable es la plantilla de razonamiento híbrido con cuatro niveles de esfuerzo (off, low, medium, high) integrada en el propio GGUF vía jinja chat template, lo que permite alternar entre respuestas instantáneas sin tokens de razonamiento y modos de razonamiento profundo. La cuantización UD-Q4_K_XL se guió mediante perfiles de sensibilidad KL por tensor, preservando output.weight en Q8_0, token_embd, attn_v, attn_output y bloques ffn_down sensibles en Q6_K, y el resto de ffn_down en Q5_K.

## Capacidades

- Generación de texto multimodal: procesamiento conjunto de imágenes y texto (pipeline image-text-to-text).
- Razonamiento con esfuerzo configurable (off, low, medium, high) mediante plantilla jinja; en el nivel off no genera tokens de pensamiento.
- Capacidades de programación: calibrado para Python y C++, con ejemplos de algoritmos complejos en la documentación.
- Matemáticas de nivel de olimpiada y demostraciones formales.
- Computación científica y auditoría financiera como dominios de calibración declarados.
- Soporte multilingüe, con énfasis declarado en inglés y hindi en escritura devanagari.
- Competencia de visión aplicable a imágenes, PDF y análisis de interfaces GUI (según la model card).
- Conversacional, compatible con endpoints tipo OpenAI a través de llama.cpp server.
- No se menciona soporte explícito de tool calling ni de ejecución de agentes en la información disponible.

## Casos de uso

- Asistencia en programación local: un desarrollador puede lanzar llama-server con UD-Q4_K_XL en una RTX 4090 y obtener generación de código en Python o C++ con el nivel de razonamiento deseado, sin depender de APIs externas.
- Resolución de problemas matemáticos de competición: en modo medium o high, el modelo genera razonamiento extendido adecuado para demostraciones como la irracionalidad de la raíz de 2.
- Análisis de imágenes y documentos: combinando el modelo principal con mmproj-Alok-30B-Q8_0 (2,06 GB), se puede hacer image-text-to-text sobre capturas, diagramas y PDF en un flujo local.
- Automatización de tareas de interfaz gráfica: la model card cita específicamente el análisis de GUI, aprovechable para agentes de escritorio que interpretan pantallas y proponen acciones.
- Procesamiento de documentos en hindi: el ajuste en devanagari permite tareas de traducción o resumen de contenido en hindi junto con inglés en un único modelo.
- Auditoría financiera asistida: el modelo está calibrado para este dominio, así que puede usarse para revisar informes o extraer información estructurada de documentación contable, siempre con revisión humana.
- Despliegue en estaciones de trabajo sin GPU de datacenter: variantes como Q6_K (23,19 GB) o Q8_0 (29,61 GB) corren en Apple Silicon de 32-64 GB o en RTX 5090, permitiendo uso local de 1M de contexto para análisis de repositorios extensos.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad y velocidad en GPU AMD MI300X, no benchmarks académicos (tipo MMLU o HumanEval):

| Variante | Tamaño | KLD medio vs BF16 | Same Top-1 | MI300X tg128 | MI300X pp512 | Hardware recomendado |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 29,61 GB | 0,00087 | 98,92% | 73,6 tok/s | 3.131 tok/s | 48-64 GB Apple Silicon; GPU de 40-80 GB |
| Q6_K | 23,19 GB | 0,00210 | 98,63% | 76,2 tok/s | 2.116 tok/s | RTX 5090 32 GB; 32-48 GB Mac; 2x T4 |
| UD-Q4_K_XL | 18,24 GB | 0,00921 | 96,42% | 86,8 tok/s | 2.911 tok/s | RTX 4090/3090 24 GB; RTX 5090; Mac 32 GB |
| mmproj Q8_0 | 2,06 GB | — | Casi sin pérdida | — | — | Complementario para visión |
| mmproj BF16 | 3,85 GB | 0,00000 | 100,00% | — | — | Equipos de 48 GB o más |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18,24 GB (UD-Q4_K_XL) y 29,61 GB (Q8_0) para el modelo de texto; añadir 2,06 GB del proyector de visión Q8_0 si se requiere multimodalidad, más el KV cache (recomendado cuantizar a Q8_0 para contextos largos).
- GPU recomendadas: RTX 4090 o 3090 de 24 GB (UD-Q4_K_XL), RTX 5090 de 32 GB (Q6_K), AMD MI300X para mediciones de referencia, GPU de 40-80 GB para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con la variante UD-Q4_K_XL; en RTX 5090 (32 GB) también con Q6_K; en Apple Silicon de 32 GB con UD-Q4_K_XL o Q6_K y de 48-64 GB con Q8_0.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), Ollama (ollama run hf.co/WrythmAI/Alok-30B-GGUF:UD-Q4_K_XL), LM Studio, Jan y Docker Model Runner.
- Latencia y throughput medidos: en MI300X, tg128 de 73,6 a 86,8 tok/s y pp512 de 2.116 a 3.131 tok/s según la variante (ver tabla). No se publican cifras para hardware de consumo.

## Comparativa con modelos similares

| Aspecto | Alok-30B-GGUF | Qwen2.5-VL-32B-Instruct | Gemma 3 27B |
|---|---|---|---|
| Parámetros | ~27,85B | 32B | 27B |
| Contexto | Hasta 1M (anunciado) | No disponible en esta ficha | No disponible en esta ficha |
| Multimodal | Sí (ViT-G/14 de 1.8B) | Sí | Sí (versión multimodal) |
| Licencia | Apache 2.0 | No disponible en esta ficha | No disponible en esta ficha |
| Formato GGUF oficial | Sí, con imatrix y proyectores | No disponible en esta ficha | No disponible en esta ficha |

Las cifras de los modelos alternativos no se han verificado en la información proporcionada; se incluyen como referencia de categoría (modelos multimodales de ~27-32B) y deben confirmarse en sus respectivas model cards antes de tomar decisiones.

## Limitaciones y advertencias

- No se han publicado benchmarks académicos estándar; las métricas disponibles solo miden fidelidad frente a BF16 y velocidad en MI300X.
- El repositorio tiene 0 descargas y 1 like, y se creó el 26 de diciembre de 2026: es una publicación muy reciente y sin validación de la comunidad.
- La ventana de 1M tokens es anunciada, pero los propios ejemplos de despliegue usan 32K-64K; el uso real de 1M dependerá de la memoria disponible para KV cache y de la degradación de calidad a contextos muy largos.
- Los idiomas declarados son inglés, hindi y multilingüe; no hay evidencia publicada del rendimiento en castellano.
- Riesgo de alucinación propio de cualquier LLM no cuantificado en la model card; conviene validar salidas en tareas críticas (finanzas, código en producción).
- Sesgos no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- No se menciona soporte de tool calling ni de agentes, lo que limita su uso directo en pipelines agénticos sin trabajo adicional.
- Las variantes Q8_0 (29,61 GB) y con mmproj BF16 requieren GPU de gama alta o Apple Silicon con 48-64 GB; en 24 GB solo entra UD-Q4_K_XL y con contexto recortado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Modelo base BF16: https://huggingface.co/WrythmAI/Alok-30B
- Modelo drafter (DFlash-2, 10B): https://huggingface.co/WrythmAI/Alok-30B-assistant
- Colección Alok-30B: https://huggingface.co/collections/WrythmAI/alok-30b-6b2f8e1718d2a81a94884c5a
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
