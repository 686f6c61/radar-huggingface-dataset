# UnimeType/Transliteration-2.0-0.8B-Safetensors

## Resumen

UnimeType Transliteration 2.0 0.8B (v2.6) es un modelo de generacion de texto especializado en transliteracion, desarrollado por UnimeType y obtenido mediante ajuste fino de Qwen/Qwen3.5-0.8B en BF16. Su proposito es funcionar como motor de método de entrada (IME) determinista y offline: convierte texto romanizado o escrito en ASCII a la escritura nativa correspondiente sin cambiar de teclado, preservando en linea terminos en ingles, menciones con arroba, URL, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.

Con 752.393.024 parametros y un repositorio de 4,5 GB en safetensors BF16, cubre 12 idiomas y 13 modos de salida: chino (pinyin), japones (romaji en modo natural y kana), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano. El protocolo utilizado, denominado unimetype-convert-short-v3, emplea un mensaje de usuario en JSON compacto de una linea y un prompt de sistema vacio, con cero tokens de prefijo.

Su relevancia actual es de tipo practico: permite inferencia local en movil, navegador (WebAssembly) y escritorio con un consumo estimado por el autor de 0,5 a 0,7 GB, evitando la dependencia de la nube. Segun la propia model card, se trata de una version superada por la familia Transliteration 3.0 y 3.4, que se mantiene publica por compatibilidad hacia atras. Es una eleccion de nicho, muy acotada a tareas de transliteracion y no a generacion de texto generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 752.393.024 (0,8B nominales) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 safetensors en este repo; GGUF Q4_K_M y Q8_0 en repo hermano; MLX 6-bit en repo MLX |
| Idiomas soportados | 12 idiomas / 13 modos: en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (metadatos del Hub: en, zh, ja, hi, ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), mas variantes GGUF y MLX |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Protocolo | unimetype-convert-short-v3 (JSON de una linea, sistema vacio) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B sin cuantizar en BF16 y se ajusta especificamente para una tarea de conversion determinista de escritura romanizada a escritura nativa. El protocolo de conversacion esta disenado para minimizar sobrecarga: mensaje de usuario como JSON compacto en una linea y prompt de sistema vacio, lo que segun el autor supone cero tokens de prefijo y compatibilidad directa con clientes de Transliteration 2.0 existentes.

La model card cita el conjunto de datos dataset_v5.1 y una version v2.6 con 12 idiomas y 13 modos, incluyendo recuperacion de erratas en escritura a ciegas (blind-typing typo recovery). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF, DPO o postentrenamiento por preferencias. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Transliteracion de pinyin chino, romaji japones (modos natural y kana), hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de terminos en ingles insertados en linea, menciones con arroba, URL, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.
- Recuperacion de erratas en escritura a ciegas (blind-typing typo recovery) segun la model card.
- Salida determinista orientada a IME, sin prompt de sistema y con compatibilidad directa con clientes de Transliteration 2.0.
- Capacidad multilingue limitada a los 12 idiomas enumerados; no es un modelo generativo generalista.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Teclado de escritorio multiplataforma: el modelo convierte el texto romanizado en el punto de insercion, de modo que el usuario mantiene una distribucion ASCII limpia para atajos de una tecla en aplicaciones como Figma, Blender o LaTeX. Su tamano de 0,8B permite ejecucion local sin cambiar de teclado entre aplicaciones.
- IME en movil y navegador: con 0,5-0,7 GB de huella segun el autor, el modelo puede ejecutarse en WebAssembly dentro de un espacio de Hugging Face o en dispositivos iOS y Android, sin red y sin coste de inferencia en la nube.
- Redaccion de mensajes en mensajeria: al transcribir conversaciones en WhatsApp, WeChat o LINE, el modelo inserta el termino nativo solo cuando el usuario lo solicita y conserva enlaces, menciona con arroba y numeros, evitando una nueva escritura de esos elementos.
- Correccion de texto transcrito con erratas: la recuperacion de erratas en escritura a ciegas permite limpiar entradas romanizadas con pulsaciones erroneas antes de la insercion final, un caso tipico en usuarios que escriben sin mirar el teclado.
- Entornos de desarrollo y terminales: al redactar documentacion o mensajes de commit con terminos tecnicos en ingles, se preservan fragmentos de codigo y rutas de archivo, lo que reduce la necesidad de alternar con un gestor de portapapeles.
- Integracion en pipelines de transcripcion: el formato de salida en JSON compacto de una linea facilita insertar el modelo en un servicio de backend que reciba texto romanizado y devuelva la escritura nativa en 12 idiomas con una sola peticion.

## Benchmarks y rendimiento

La model card cita resultados sobre el modelo insignia de la misma familia (9B), no sobre esta variante de 0,8B: 92,09 % de exactitud estricta en la suite alineada v4 de 708 casos, 1,27 puntos por delante de DeepSeek V4.1 Flash con un prompt de sistema de produccion de aproximadamente 2.800 tokens, y 90,94 % en Core-5. Tambien menciona una mejora de hasta 16 puntos porcentuales en exactitud ciega para la familia 3.0. No se han publicado resultados de benchmarks especificos del modelo 0,8B en la informacion disponible, por lo que no se recomienda inferir sus cifras a partir de las del 9B.

## Requisitos de hardware

- VRAM estimada: 0,5-0,7 GB segun el autor para la variante de 0,8B; el repo BF16 ocupa 4,5 GB en disco, mientras que las variantes GGUF Q4_K_M y Q8_0 reducen la huella en memoria.
- GPUs recomendadas: no disponible, pero por tamano el modelo cabe en GPU de consumo convencional y en Apple Silicon mediante MLX 6-bit.
- Cabe en GPU de consumo: si; no se especifican modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (modelfiles publicados en el repositorio de GitHub), mlx-lm en Apple Silicon y WebAssembly para inferencia en navegador.
- Latencia y throughput: no disponibles para el modelo 0,8B. La model card cita 197 ms para un modelo distinto, el 3.5-zh-4B, no para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-2.0-0.8B (este) | 752 M | No disponible | No disponible | Apache 2.0 | Safetensors BF16, GGUF, MLX |
| Transliteration-3.0-0.8B | 0,8B | No disponible | No disponible | No disponible | Repo HF |
| Transliteration-3.4-4B | 4B | No disponible | 74,0 % en tarea de transliteracion (segun la model card) | No disponible | Repo HF |
| Transliteration-3.5-zh-4B | 4B | No disponible | 197 ms citados | No disponible | Repo HF |
| Transliteration-3.0-9B | 9B | No disponible | No disponible | No disponible | Repo HF |

La propia model card indica que la familia 3.4-4B supera al 3.0-9B con la mitad de RAM y cero casos danados, y que la 3.5-zh-9B se presenta como insignia para chino e ingles. Como alternativas fuera de la familia UnimeType no se dispone de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version superada: la model card indica explicitamente que se mantiene publica por compatibilidad hacia atras y recomienda migrar a Transliteration 3.4-4B (12 idiomas) o a 3.5-zh-4B y 3.5-zh-9B (chino e ingles).
- Alcance acotado: es un motor de transliteracion, no un asistente general; no se documentan capacidades de razonamiento, agentes, tool calling ni vision.
- Idiomas: la cobertura se limita a los 12 idiomas enumerados; los metadatos del Hub solo listan en, zh, ja, hi y ar, lo que puede afectar a filtros automaticos de algunos entornos de despliegue.
- Contexto: no se documenta la longitud de contexto soportada, por lo que no se recomienda usarlo con entradas largas sin validacion previa.
- Sesgos: no hay informacion disponible sobre sesgos linguisticos o culturales en la documentacion publicada.
- Alucinacion: el autor lo describe como determinista, pero no se aportan metricas de fallo ni de estabilidad por idioma para esta variante de 0,8B.
- Licencia: Apache 2.0 permite uso comercial, con las obligaciones de atribucion y aviso de licencia habituales en la redistribucion.
- Evaluacion: no se han publicado benchmarks especificos de este modelo; adoptarlo en produccion exige ejecutar la evaluacion local Smoke-60 u otra suite propia.
- Adopcion baja: 128 descargas y 0 me gusta en el Hub, lo que reduce la evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub y toolkit de inferencia local: https://github.com/UnimeType/transliteration
- Space de demostracion: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion de teclado: https://unimetype.com/download
- Metodologia de evaluacion y guia de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Transliteration-3.4-4B-Safetensors: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Transliteration-3.5-zh-4B-Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Transliteration-3.5-zh-9B-Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Transliteration-3.0-0.8B-Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
