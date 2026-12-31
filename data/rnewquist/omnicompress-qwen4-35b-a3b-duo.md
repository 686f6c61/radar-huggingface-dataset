# rnewquist/OmniCompress-Qwen4-35B-A3B-Duo

## Resumen

OmniCompress-Qwen4-35B-A3B-Duo es una cuantización extrema del modelo MoE Qwen4-35B-A3B en su variante sin censura (OpenUncensored/Qwen4-35B-A3B-Uncensored), publicada por el usuario rnewquist bajo licencia Apache 2.0. El objetivo es comprimir un modelo de 35.000 millones de parámetros (3.000 millones activos por token) hasta un tamaño que quepa en la memoria unificada de un Mac con Apple Silicon o en un iPhone de 12 GB, sin streaming desde disco durante la generación.

La técnica combina precisión mixta (atención en 4 bits y los 128 expertos en torno a 1,5-2 bits por peso), una tabla hash en RAM de 76 MB que sustituye la tabla de embeddings original de 38 GB y adaptadores de bajo rango en las 40 capas para corregir el error de cuantización. El resultado declarado es un footprint de 4,53 GB con divergencia KL de 0,798 frente al BF16 original, lo que permite ejecución completamente offline y privada en dispositivos de consumo.

Es relevante porque demuestra que un MoE de 35B puede ejecutarse en un móvil con calidad equivalente a una cuantización 2-bit estándar a la mitad de memoria, usando el stack MLX de Apple. La ficha se centra en la variante "Duo" del repositorio, que aloja dos tracks de descarga (v5 y legacy) para compatibilidad con distintas builds de la app Omni Chat Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, 128 expertos |
| Parametros totales | 35B (3.405.360.512 en metadatos del Hub para el track publicado) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit / littlebit / QTIP (atención 4-bit, expertos ~1,5-2 bits), OmniCompress |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 128 redes de expertos, del que se activan aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones. La cuantización OmniCompress aplica precisión diferenciada: mantiene las capas de atención en 4 bits mientras comprime los expertos a ~1,5-2 bits por peso, sustituye la tabla de embeddings de 38 GB por una tabla hash en RAM de 76 MB y añade adaptadores de bajo rango en las 40 capas para recuperar precisión perdida.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documenta en la información disponible ninguna innovación de decodificación especulativa o atención lineal más allá del esquema de compresión descrito.

## Capacidades

- Generación de texto en modo offline y privado en dispositivos Apple Silicon e iPhone.
- Razonamiento y conversación multi-turno con historial extenso (el autor indica que quedan más de 7 GB libres en un iPhone de 12 GB para el historial).
- Ejecución de un MoE de 35B con 3B activos por token en menos de 5 GB de RAM.
- Compatibilidad con el runtime MLX de Apple (librería mlx, integración con la app Omni Chat Mini).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional privado en iPhone: el modelo cabe en 4,53 GB de RAM y deja ~7 GB libres para el historial, permitiendo conversaciones offline sin enviar datos a la nube.
- Chat local en Mac con Apple Silicon: ejecución en memoria unificada con ~26 tok/s de decodificación y ~106 tok/s de prefill en un M4, adecuado para uso interactivo.
- Prototipado de aplicaciones iOS on-device: la app Omni Chat Mini expone manifiestos (`v5/mobile_manifest.json` y `mobile_manifest.json` legacy) que simplifican la integración en builds concretas.
- Evaluación de técnicas de cuantización extrema: el repositorio publica métricas de KL divergence (0,798), top-1 match (69,9%) y top-5 recall (88,6%) útiles para comparar esquemas de compresión.
- Escenarios con requisitos de privacidad estrictos: al no requerir streaming desde disco ni conexión, resulta apto para entornos donde los datos no pueden salir del dispositivo.
- Inferencia en dispositivos con menos de 8 GB de RAM disponibles: al ocupar 4,53 GB residentes (4,77 GB pico), es una de las pocas opciones para ejecutar un 35B en hardware de consumo limitado.
- Aplicaciones de chat sin filtros: el modelo base es la variante Uncensored, por lo que puede emplearse en casos donde se necesite baja restricción de contenido, siempre dentro de la licencia Apache 2.0.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL divergence vs. BF16 original | 0,798 |
| Top-1 token match | 69,9% |
| Top-5 recall | 88,6% |
| Benchmark MC-60 (60 preguntas) | 75,0% (original: 91,7%; retención 81,8%) |
| Throughput decodificación (M4 Mac) | ~26 tok/s |
| Throughput prefill (M4 Mac) | ~106 tok/s |

| Metodo | Tamano tipico (clase 35B) | KL divergence | Cabe en iPhone 12 GB |
|---|---|---|---|
| BF16 original | ~70-106 GB | 0,000 | No |
| Q4_K_M | ~18-22 GB | ~0,05-0,15 | No |
| Q3_K_M | ~14-16 GB | ~0,20-0,35 | No |
| Q2_K / IQ2_XXS | ~8-12 GB | ~0,40-0,90+ | No |
| IQ1_S / IQ1_M | ~4,3-6,5 GB | ~1,00-2,50+ | Ajustado |
| 2-bit uniforme ingenuo | ~5,5-8 GB | >3,0-8,0+ | Colapsa |
| OmniCompress Mini (esta release) | 4,53 GB | 0,798 | Si (~7 GB libres) |

## Requisitos de hardware

- VRAM/RAM: 4,53 GB residentes, 4,77 GB pico durante la generación.
- GPU/dispositivos recomendados: Mac con Apple Silicon M1 o superior; iPhone de 12 GB con la app Omni Chat Mini (Build 5+ para el track v5).
- Cabe en hardware de consumo: sí, en iPhone de 12 GB y en cualquier Mac Apple Silicon; no está pensado para GPU NVIDIA (el formato es MLX, no GGUF).
- Opciones de despliegue: runtime MLX (librería `mlx`), app Omni Chat Mini. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~26 tok/s de decodificación y ~106 tok/s de prefill en un Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniCompress-Qwen4-35B-A3B-Mini (esta release) | 35B / 3B | no disponible | KL 0,798; MC-60 75,0% | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored BF16 (base) | 35B / 3B | no disponible | Referencia (MC-60 91,7%) | Apache 2.0 (modelo base) | Hugging Face, BF16 |
| Cuantización Q2_K / IQ2_XXS 35B | 35B / 3B | no disponible | KL ~0,40-0,90+; ~8-12 GB | Apache 2.0 (heredada) | Hugging Face, GGUF |
| Cuantización 2-bit uniforme 35B | 35B / 3B | no disponible | KL >3,0-8,0+; colapsa | Apache 2.0 (heredada) | Hugging Face |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Limitaciones y advertencias

- La compresión no es sin pérdida: el propio autor reconoce debilidad en hechos raros, detalles oscuros y sesiones largas de programación frente al BF16 o a un 4-bit de escritorio de 20 GB.
- Divergencia KL de 0,798 implica degradación notable frente al original (retención de 81,8% en MC-60).
- El modelo base es uncensored, lo que aumenta el riesgo de generar contenido inapropiado o sesgado en producción; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación acrecentado por la cuantización extrema: se recomienda validar hechos críticos externamente.
- Restricciones de idioma y contexto: no disponibles; no se indica la longitud de contexto soportada ni el conjunto de idiomas.
- Formato ligado a MLX: no es directamente usable en GPUs NVIDIA ni en runners GGUF estándar (vLLM, llama.cpp, Ollama).
- Dos tracks de manifiesto (v5 y legacy) con tamaños distintos (4,53 GB vs 4,33 GB): usar una build incompatible de la app puede fallar al cargar.
- La licencia Apache 2.0 del repositorio no necesariamente cubre las restricciones del modelo base sin censura; conviene revisar los términos del repositorio `OpenUncensored/Qwen4-35B-A3B-Uncensored` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo
- Manifiesto v5: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Mini/resolve/main/v5/mobile_manifest.json
- Manifiesto legacy: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Mini/resolve/main/mobile_manifest.json
- Modelo base: OpenUncensored/Qwen4-35B-A3B-Uncensored (no se ha proporcionado URL directa)
