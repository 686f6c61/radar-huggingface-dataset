# TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.0bpw

## Resumen
Mistral-5-Flash-422B-A24B-VQ-2.0bpw es una cuantización con cuantización vectorial (VQ) realizada por el usuario TheDrainFlorist sobre el modelo Mistral 5 Flash Preview de Mistral AI (identificador base `mistralai/NemoChonk-Flash-422B-A24B-Preview`). Se trata de un modelo MoE de 422B parámetros totales con 24B activos, capacitado para entrada de texto e imagen, y adaptado para ejecutarse en Apple Silicon mediante MLX.

La relevancia de esta compilación radica en el tamaño: el artefacto pesa 106,9 GiB en total (99,9 GiB de pesos de texto, 3,13 GiB de torre de visión y 3,82 GiB de cabeza de borrador MTP), frente a los 258,3 GB de la versión oficial con expertos en coma flotante de 4 bits. Con estas cifras, el modelo cabe en un único Mac de 128 GB de memoria unificada.

Es una cuantización de terceros, no oficial, publicada el 28 de diciembre de 2026. Requiere Knurlogic 0.1.12 o superior para funcionar en la práctica; mlx-vlm 0.8.6 puede cargarlo, pero en un Mac de 128 GB provoca swap de macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal (texto e imagen) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 100.000 tokens operativos con los ajustes recomendados (se probó un prompt de 108.263 tokens) |
| Tipos de cuantizacion | Cuantizacion vectorial (vector quantization) con códigos trellis, 2.0 bits por peso (índice de 6 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de peso abierto del ecosistema Mistral 5) |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento
El modelo base es una arquitectura MoE de 422B parámetros totales con 24B activos que acepta texto e imágenes. La versión oficial de Mistral publica sus expertos en coma flotante de 4 bits, lo que da un repositorio de 258,3 GB. Esta cuantización reemplaza los módulos de expertos por cuantización vectorial con códigos trellis (72 módulos en `vq_modules`), logrando pesos de texto de 99,9 GiB a 2.0 bits por peso.

No existe versión de wip completa en precisión total del modelo: el "teacher" con el que se miden las distancias es la versión oficial convertida a formato MLX, manteniendo los expertos en 4 bits bit a bit idénticos. La cuantización se evaluó con métricas de divergencia KL en milinats por token sobre corpus de prosa, código y texto literario (12.288 tokens por corpus). Este artefacto emplea una cabeza borrador MTP (multi-token prediction) para decodificación especulativa. No hay información disponible sobre el dataset de entrenamiento del modelo base.

## Capacidades
- Generación de texto en inglés y razonamiento sobre prompts largos (hasta 100.000 tokens operativos).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), aunque con imágenes el contexto práctico se reduce a unos 10.000 tokens en 128 GB.
- Decodificación especulativa mediante cabeza de borrador MTP, con 3 borradores recomendados.
- Coincidencia exacta de salida con borradores activados y desactivados (resultado medido).
- Servidor compatible con API de OpenAI, Anthropic y Ollama a través de Knurlogic.
- No hay información disponible sobre tool calling, function calling, agentes o capacidades multilingües.

## Casos de uso
- Análisis de documentos largos en local: procesa prompts de hasta 100.000 tokens con los ajustes `--tune lean` y 3 borradores, como la prueba realizada con un prompt de 108.263 tokens (19 minutos de lectura, pico de 111,1 GiB y al menos 9 GiB libres).
- Investigación de privacidad en Mac: todo el procesamiento ocurre en un único Mac de 128 GB sin dependencias de servicios en la nube.
- Evaluación de cuantizaciones: el repositorio publica métricas de divergencia KL frente a la versión oficial y estadísticos de diferencia emparejada (|t| > 2) que permiten comparar rungs de cuantización.
- Inferencia distribuida en dos Mac: se han medido 31,4 y 36,6 tokens por segundo repartido entre un M3 Ultra de 96 GB y un M4 Max de 128 GB con imágenes activas.
- Prototipado con cliente compatible con OpenAI/Ollama: `knurlogic serve` expone un servidor en `http://127.0.0.1:8080/` que acepta clientes estándar con el modelo `local`.
- Procesamiento multimodal puntual: con la torre de visión activa (3,13 GiB), admite prompts de imagen en torno a 10.000 tokens con borradores.

## Benchmarks y rendimiento
Métricas de divergencia KL en milinats por token (menor es mejor), 12.288 tokens por corpus, mismas caché y posiciones:

| Build | GiB (texto) | Prosa | Código | Literario | Media |
|---|---|---|---|---|---|
| VQ-2.0bpw | 99,9 | 433,4 | 109,5 | 489,0 | 343,9 |
| Códebooks d4 anteriores (no publicados) | 126,3 | 390,6 | 102,8 | 408,6 | 300,7 |
| Primer build 2.6bpw (no publicado) | 126,4 | 170,3 | 46,4 | 177,9 | 131,5 |
| VQ-2.6bpw | 126,3 | 144,5 | 40,6 | 144,7 | 109,9 |

En texto nuevo (escrito en diciembre de 2026, no presente en los datos de evaluación), los KL son menores:

| Build | Sesión de agente | Código |
|---|---|---|
| VQ-2.0bpw | 112,9 | 107,3 |
| Códebooks d4 anteriores (no publicados) | 80,2 | 81,2 |
| VQ-2.6bpw | 41,6 | 38,6 |

Velocidad medida en un M4 Max de 128 GB, decodificación greedy, 300 tokens generados:

| Escenario | Tokens por segundo |
|---|---|
| Prompts cortos, sin borradores | 20,6 |
| Prompts cortos, 2 borradores | 29,9 |
| Prompts cortos, 3 borradores | 31,2 |
| Tras prompt de 33.000 tokens, 3 borradores | 27,6 |
| Tras prompt de 108.000 tokens, 3 borradores | 21,2 |

Tiempos de lectura de prompt con 3 borradores: 10.464 tokens (imágenes activas) en 92 s a 114 tokens/s; 33.472 tokens en 316 s a 106 tokens/s; 108.263 tokens en 1.130 s a 96 tokens/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: 99,9 GiB de pesos de texto, más 3,13 GiB de torre de visión y 3,82 GiB de cabeza de borrador MTP; descarga completa de 106,9 GiB.
- Equipo recomendado: un único Mac con Apple Silicon y 128 GB de memoria unificada, elevando el límite de GPU con `sudo sysctl iogpu.wired_limit_mb=122880`.
- No es ejecutable en GPU convencionales (A100, H100, RTX 4090) sin conversión: la librería y los pesos son de MLX, exclusivo de Apple Silicon.
- Con imágenes activas, planificar alrededor de 10.000 tokens de contexto; un prompt de 33.000 tokens con imágenes y borradores dejó 8 GiB libres y se detuvo.
- Con los ajustes recomendados (`--tune lean --prompt-cache-gib 1 --set KNURLOGIC_MTP=on --set KNURLOGIC_VISION=off`) y la máquina en reposo, se manejan 100.000 tokens de contexto.
- Opciones de despliegue: Knurlogic >= 0.1.12 (servidor con API compatible con OpenAI, Anthropic y Ollama) o mlx-vlm 0.8.6 (no recomendado en 128 GB por swap; con ese rodeo, 22,0 tokens/s en prompt de texto corto). Ejecución repartida en dos Mac también soportada.
- Cerrar aplicaciones grandes antes de cargar: con Chrome y otras dos apps abiertas, el margen libre tras la carga bajó de 12,1 GiB a 7,6 GiB con imágenes activas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-VQ-2.0bpw | 422B totales / 24B activos | 100.000 tokens operativos | KL medio 343,9 mnat/token vs teacher | mistral-5-ecosystem-open-weight-license | Hugging Face, librería mlx |
| Mistral-5-Flash-422B-A24B-VQ-2.6bpw | 422B totales / 24B activos | No disponible | KL medio 109,9 mnat/token (126,3 GiB texto) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Release oficial Mistral 5 Flash Preview | 422B totales / 24B activos | No disponible | Teacher de referencia | mistral-5-ecosystem-open-weight-license | Hugging Face (258,3 GB) |

Frente a la versión oficial, esta cuantización reduce el tamaño de 258,3 GB a 106,9 GiB a costa de un aumento medido de la divergencia KL (343,9 mnat/token de media frente a 0 en el teacher). Frente a VQ-2.6bpw, ocupa 26,4 GiB menos a cambio de un KL medio más de tres veces superior.

## Limitaciones y advertencias
- Es una cuantización de terceros, no oficial: no la publica Mistral AI ni está validada por ella.
- Divergencia KL notable frente al teacher oficial, especialmente en prosa y texto literario (433,4 y 489,0 mnat/token); en texto nuevo medido, 112,9 y 107,3 mnat/token.
- El modelo tiene memorizados parcialmente los textos de prosa y literarios empleados, por lo que la perplejidad sobre esos corpus tiene poco valor.
- Solo admite inglés según la model card; no hay información sobre otros idiomas.
- Con imágenes activas el contexto práctico se reduce en torno a 10.000 tokens y el margen de memoria en 128 GB es escaso.
- Requiere cerrar otras aplicaciones grandes; los ajustes por defecto de Knurlogic dejan menos de 8 GiB libres incluso con prompts cortos y no se recomiendan en un Mac de 128 GB.
- Exclusivo de Apple Silicon (MLX); requiere Knurlogic 0.1.12 o superior para un uso práctico.
- La lectura de prompts muy largos es lenta (19 minutos para 108.263 tokens antes del primer token).
- La licencia no está detallada en la información disponible: es `other` con nombre `mistral-5-ecosystem-open-weight-license` y archivo `LICENSE.md` en el repositorio; verificar sus términos antes de uso comercial.
- El modelo está recién publicado (0 descargas, 0 likes); no hay información sobre sesgos, riesgo de alucinación ni soporte de agentes o tool calling.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante de mayor tamaño VQ-2.6bpw: https://huggingface.co/TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.6bpw
- Proyecto Knurlogic: https://github.com/noahzelezny/Knurlogic
