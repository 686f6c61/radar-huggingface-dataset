# TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.0bpw

## Resumen

Mistral-5-Flash-422B-A24B-VQ-2.0bpw es una cuantización vectorial (VQ) de Mistral 5 Flash Preview, un modelo multimodal de tipo imagen-texto-a-texto con 422.000 millones de parámetros totales y 24.000 millones activos, publicado por el desarrollador independiente TheDrainFlorist. El objetivo de esta build es reducir el peso del modelo oficial (258,3 GB con expertos en 4 bits) hasta unos 99,9 GiB para pesos de texto, más 3,13 GiB de torre de visión y 3,82 GiB de cabeza MTP de borrador, con una descarga completa de 106,9 GiB, de modo que quepa en un único Mac Apple Silicon con 128 GB de memoria.

La relevancia de la publicación radica en que permite ejecutar localmente en Apple Silicon un modelo MoE de 422B mediante cuantización vectorial con códigos trellis, cuantización mixta de 6 bits en los tensores no expertos y 2 bits por peso en los expertos, y decodificación especulativa con la propia cabeza de borrador de Mistral. Requiere Knurlogic 0.1.12 o superior y la librería MLX, y está orientada estrictamente a hardware Apple Silicon: no hay versión para GPU NVIDIA ni backend GGUF disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (imagen y texto) con cabeza de borrador MTP para decodificación especulativa; arquitectura exacta no detallada en la model card |
| Parametros totales | 422 000 000 000 (el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | 24 000 000 000 |
| Longitud de contexto | Hasta 100 000 tokens en un Mac de 128 GB con los ajustes recomendados por el autor (se probó un prompt de 108 263 tokens) |
| Tipos de cuantizacion | Cuantización vectorial con códigos trellis a 2,0 bits por peso en los expertos; tensores no expertos en 6 bits; cabeza MTP a 2,5 bits por peso |
| Idiomas soportados | en (inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", disponible en LICENSE.md) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE multimodal de 422B con 24B de parámetros activos que acepta texto e imágenes. Esta publicación no es un entrenamiento nuevo, sino una conversión cuantizada del modelo oficial a formato MLX: los expertos del modelo oficial (4 bits en punto flotante) se mantienen bit a bit idénticos en el "teacher" contra el que se mide la cuantización. El autor no publica una versión en precisión completa del modelo.

La innovación técnica principal es la cuantización vectorial con códigos trellis, aplicada por primera vez en esta build en un modelo de este tamaño, junto con una cabeza MTP (multi-token prediction) que actúa como borrador para decodificación especulativa. Según la model card, en MLX está disponible la librería `model.py` que se carga mediante la declaración `model_file` de `config.json`. No se detallan en la model card los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Decodificación especulativa: soporta la cabeza MTP propia de Mistral como borrador (hasta 3 borradores en las pruebas del autor).
- Procesamiento de contexto largo: gestiona hasta 100 000 tokens en un Mac de 128 GB; en una prueba de 108 263 tokens encontró una contraseña oculta en el texto.
- Multilingüe: solo inglés según la model card.
- Servido con API compatible: se puede exponer como servidor compatible con OpenAI, Anthropic y Ollama mediante Knurlogic (modelo `local`).
- Inferencia distribuida: puede ejecutarse repartido entre dos Macs (probado con M3 Ultra de 96 GB y M4 Max de 128 GB).
- No hay información sobre tool calling, function calling o capacidades de agentes en la model card.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta texto e imágenes y mantiene ventana de hasta 100 000 tokens en un Mac de 128 GB, lo que permite conversaciones largas con contexto histórico amplio sin depender de la nube.
- Análisis de documentos extensos con imágenes: los prompts de 33 000 tokens con imágenes se procesan en 316 s antes de empezar a generar, con salida sostenida de 106 tokens por segundo.
- Revisión de código en un flujo local: la model card muestra que el modelo funciona en sesiones de agente y evaluación de código, y en la evaluación del autor sobre código de este mes obtiene KL de 107,3 milinats por token.
- Inferencia privada en Apple Silicon: toda la pila corre en un único equipo con MLX y la licencia permite el uso del modelo siempre que se respete la licencia de ecosistema de Mistral; útil para prototipos de visión+texto sin salida a la red.
- Experimentos de cuantización e investigación: la model card publica tablas de KL frente al teacher con resultados por dominio (prosa 433,4, código 109,5, literario 489,0 milinats), lo que la convierte en referencia reproducible para investigar cuantización vectorial.
- Despliegue bastardo repartido entre dos máquinas: los usuarios con un M3 Ultra o M4 Max pueden repartir el modelo entre dos Macs para obtener entre 31,4 y 36,6 tokens por segundo con tres borradores e imágenes activadas.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), sino evaluaciones de la cuantización midiendo la distancia KL al modelo oficial (teacher) en milinats por token, 12 288 tokens por corpus:

| Build | GiB (texto) | Prosa | Código | Literario | Media |
|---|---|---|---|---|---|
| VQ-2.0bpw (este) | 99,9 | 433,4 | 109,5 | 489,0 | 343,9 |
| Códigos d4 anteriores (sin publicar) | 126,3 | 390,6 | 102,8 | 408,6 | 300,7 |
| Primer build 2.6bpw (sin publicar) | 126,4 | 170,3 | 46,4 | 177,9 | 131,5 |
| VQ-2.6bpw | 126,3 | 144,5 | 40,6 | 144,7 | 109,9 |

Métricas de velocidad y throughput medidas en un M4 Max de 128 GB, greedy, 300 tokens generados:

| Condición | Tokens por segundo |
|---|---|
| Prompts cortos, sin borrador | 20,6 |
| Prompts cortos, 2 borradores | 29,9 |
| Prompts cortos, 3 borradores | 31,2 |
| Tras prompt de 33 000 tokens, 3 borradores | 27,6 |
| Tras prompt de 108 000 tokens, 3 borradores | 21,2 |
| Prompt de 10 464 tokens (imágenes activas), 3 borradores | 92 s de lectura, 114 t/s de salida |
| Prompt de 33 472 tokens, 3 borradores | 316 s de lectura, 106 t/s de salida |
| Prompt de 108 263 tokens, 3 borradores | 1 130 s de lectura, 96 t/s de salida |

Nota del autor: el modelo ha memorizado parcialmente los textos de prosa y literarios, por lo que la perplejidad sobre esos corpus tiene poco valor; el KL sigue midiendo la distancia al original.

## Requisitos de hardware

- Un solo Mac Apple Silicon con 128 GB de memoria como mínimo; el autor advierte de que el modelo necesita 99,9 GiB solo en pesos de texto, más torre de visión y cabeza MTP.
- Con los ajustes recomendados (`--tune lean --prompt-cache-gib 1`, MTP activado, visión desactivada), el modelo alcanza hasta 100 000 tokens de contexto en un Mac de 128 GB; con imágenes activas, prever unos 10 000 tokens de contexto.
- Antes de ejecutar, el autor recomienda subir el límite de memoria cableada del GPU: `sudo sysctl iogpu.wired_limit_mb=122880` (se restablece en cada reinicio).
- Conviene cerrar aplicaciones grandes: con Chrome y dos apps más abiertas, el modelo dejó solo 7,6 GiB libres al cargar, frente a 12,1 GiB en el mismo Mac en reposo.
- No cabe en GPU de consumo ni en GPUs de datacenter con backend estándar: el formato es MLX y la biblioteca es MLX, por lo que no hay opciones vLLM, llama.cpp u Ollama-format disponibles.
- Despliegue con Knurlogic `>= 0.1.12` (y llama-vllm/mlx-vlm 0.8.6 con advertencias); expone servidor chat en `http://127.0.0.1:8080/` y API compatible con OpenAI, Anthropic y Ollama usando el nombre `local`.
- Latencia y throughput como en la tabla de benchmarks: 20,6–31,2 t/s en prompts cortos según el número de borradores, y hasta 114 t/s de generación tras un prompt de 10 464 tokens.
- En reparto entre dos Macs (M3 Ultra 96 GB + M4 Max 128 GB) se obtuvieron 31,4 y 36,6 t/s con 3 borradores e imágenes activadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-VQ-2.0bpw (este) | 422B, 24B activos | 100 000 tokens (128 GB Mac) | KL medio 343,9 nats; 31,2 t/s en M4 Max | mistral-5-ecosystem-open-weight-license | Apple Silicon, MLX |
| VQ-2.6bpw (del mismo autor) | 422B, 24B activos | no disponible | KL medio 109,9 nats; requiere 126,3 GiB en texto | mistral-5-ecosystem-open-weight-license | Apple Silicon, MLX, no cabe en 128 GB Mac |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base oficial) | 422B, 24B activos | no disponible | 258,3 GB con expertos a 4 bits | licencia de Mistral | texto e imagen, formato oficial |

No se dispone de resultados de benchmarks estándar publicados para ninguno de estos modelos en la información disponible.

## Limitaciones y advertencias

- Requiere Apple Silicon y MLX; no es ejecutable en GPUs NVIDIA ni en inferencias estándar de producción con vLLM o llama.cpp.
- La cuantización a 2,0 bits por peso en los expertos aumenta la divergencia frente al modelo oficial: el KL medio passa de 109,9 (en VQ-2.6bpw) a 343,9 nats por token en esta build.
- El modelo base ha memorizado parcialmente los textos de prosa y literarios, lo que invalida la perplejidad como métrica de calidad sobre esos corpus.
- La ventana de contexto práctica se reduce drásticamente con imágenes activas (unos 10 000 tokens frente a 100 000 sin imágenes).
- Solo soporta inglés.
- Los ajustes por defecto de Knurlogic dejan menos de 8 GiB libres en un Mac de 128 GB incluso con prompts cortos, por lo que no se recomiendan; hay que usar `--tune lean`, MTP activado y visión desactivada.
- El recuento de parámetros no está verificado, según la propia model card.
- El modelo tiene dos likes y 233 descargas: es una build experimental de un autor independiente con dos releases fechados el 2026-12-28 y el 2026-12-29, sin soporte garantizado.
- Licencia "other": es responsabilidad del usuario revisar el archivo LICENSE.md y las condiciones de uso comercial de la licencia del ecosistema Mistral 5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de Knurlogic: https://github.com/noahzelezny/Knurlogic
- Licencia del modelo (LICENSE.md): https://huggingface.co/TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.0bpw/blob/main/LICENSE.md
