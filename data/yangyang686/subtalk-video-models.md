# yangyang686/subtalk-video-models

## Resumen

Subtalk Video Models es una colección de pesos GGUF derivados de Qwen/Qwen3.5-4B (Apache-2.0), publicada por el usuario yangyang686 para el proyecto Subtalk, un conjunto de herramientas de traducción y subtitulado local. El modelo está afinado específicamente para traducción de subtítulos y reparación de nombres propios en transcripciones ASR, con especial atención al par vietnamita-inglés y a la terminología técnica profunda. No es un modelo de propósito general, sino un artefacto de inferencia optimizado para dos entornos concretos: la extensión de Chrome Subtalk Video mediante WebGPU y la aplicación de macOS Subtalk sobre llama.cpp.

La relevancia de esta ficha radica en su enfoque de ingeniería: la versión RebaseV5 se ha destilado a partir de un modelo mayor (Qwen4-35B-A3B), se ha sometido a LoRA SFT y DPO on-policy, y se distribuye en variantes con vocabulario podado (de 248.320 a 83.904 tokens) para reducir el tamaño del archivo a 2,21 GB y hacerlo viable en WebGPU. El repositorio incluye versiones con y sin poda de vocabulario, además de una variante legacy, lo que permite reproducir instalaciones antiguas.

El modelo base Qwen3.5-4B tiene 3.784.846.336 parámetros según los safetensors del repo, y la arquitectura declarada en los GGUF es un transformer con 32 bloques (`qwen35.block_count=32`). La información pública no detalla la longitud de contexto nativa del modelo base ni los idiomas soportados más allá de las referencias al vietnamita y al inglés en el pipeline de subtitulado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), 32 bloques según metadatos GGUF (`qwen35.block_count=32`); layout "unfused" de 426 tensores |
| Parametros totales | 3.784.846.336 (según safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la variante Compat426 se ha verificado con `--max-context 32768` en `vietscribe-mt` |
| Tipos de cuantizacion | Q4_K_S (RebaseV5 y RebaseV4), Q4_K_M (legacy); cuantización con `imatrix` de 100 chunks |
| Idiomas soportados | No disponible de forma exhaustiva; el pipeline es translation y la model card menciona vietnamita e inglés, además de vocabulario multilingüe y CJK |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el repo base, no en este) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 32 bloques. Sobre esa base, el autor aplica un pipeline de tres etapas para la versión RebaseV5: destilación desde un modelo mayor denominado Qwen4-35B-A3B, ajuste supervisado con LoRA (SFT) y DPO on-policy. El resultado se serializa en GGUF con un layout "unfused" de 426 tensores, compatible con el motor `mt-webgpu` de Subtalk Video y con `llama.cpp`.

La innovación técnica más destacable es la poda de vocabulario: la variante para WebGPU reduce el vocabulario de 248.320 a 83.904 tokens mediante `tools/prune-gguf-vocab.py` con el perfil `core`, limitando a 30.000 los tokens ASCII y a 20.000 los CJK. Esto rebaja el archivo a 2,21 GB y facilita su carga en el navegador. La cuantización Q4_K_S se acompaña de una matriz de importancia (`imatrix`) calculada sobre 100 chunks multilingües y de tecnología profunda. La variante Compat426 conserva el vocabulario completo y está pensada para macOS y `llama-server`.

## Capacidades

- Traducción de subtítulos entre vietnamita e inglés, con énfasis en terminología técnica y de sistemas.
- Reparación de nombres propios en transcripciones ASR (3/4 casos superados en la evaluación interna de RebaseV5).
- Razonamiento sobre texto técnico profundo, incluyendo sistemas y ingeniería inversa (8/8 en la categoría deep systems/RE de la evaluación del autor).
- Generación de texto conversacional (tag `conversational` en el repo).
- Inferencia en navegador mediante WebGPU con `shader-f16` y soporte de `sg32`.
- Ejecución local en macOS sobre llama.cpp con backend Metal.
- Soporte de caché KV y caché recurrente para reutilización entre líneas de subtítulo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Subtitulado automático de vídeo en vietnamita e inglés: el modelo traduce líneas de subtítulo en streaming dentro de la extensión de Chrome Subtalk Video, con una latencia de 935-1.034 ms por línea en un M4 Pro, adecuada para reproducción en tiempo casi real.
- Reparación de transcripciones ASR: corrige nombres propios y términos técnicos mal transcritos antes de generar el subtítulo final, reduciendo la necesidad de revisión manual en contenido técnico.
- Traducción de documentación técnica y tutoriales: el ajuste sobre terminología de sistemas e ingeniería inversa lo hace útil para vídeos de desarrollo, seguridad y administración de sistemas.
- Postprocesado de subtítulos en pipelines locales: al ejecutarse sobre llama.cpp en macOS, permite integrar la traducción en un flujo de trabajo sin enviar el audio o el texto a servicios en la nube.
- Traducción en el navegador sin servidor: la variante WebGPU con vocabulario podado permite ofrecer subtitulado traducido dentro de una extensión de Chrome sin infraestructura backend.
- Despliegue en `llama-server`: la variante Compat426 con vocabulario completo puede servirse como endpoint compatible con OpenAI para otras herramientas de subtitulado o transcripción.
- Evaluación y comparación de variantes: las versiones RebaseV4, RebaseV5 y legacy permiten reproducir resultados y comparar el efecto de la poda de vocabulario y del reentrenamiento en un mismo hardware.

## Benchmarks y rendimiento

| Evaluación | RebaseV5 | RebaseV4 |
|---|---|---|
| Evaluación interna de 34 casos (deep eval) | 28/34 (82,35 %) | 22/34 (64,71 %) |
| Casos deep systems/RE | 8/8 | No disponible |
| Reparación de nombres propios ASR | 3/4 | No disponible |
| Prueba en vivo Chrome 158 WebGPU (`MtWebGpuEngine`) | 10/10 | No disponible |
| Throughput en M4 Pro (WebGPU) | 37,0-40,5 tok/s | No disponible |
| Latencia por línea en M4 Pro | 935-1.034 ms/línea | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. Las cifras anteriores proceden de la evaluación interna del autor y no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada: los GGUF Q4_K_S de 2,21-2,56 GB requieren aproximadamente 3-4 GB de memoria libre para inferencia con contexto moderado; la variante legacy Q4_K_M ronda los 2,39 GB de archivo.
- GPU recomendadas: Apple Silicon (M4 Pro verificado en la model card) para la variante macOS; cualquier GPU con soporte WebGPU y `shader-f16` para la variante de navegador.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM mediante llama.cpp, y en navegadores de escritorio con WebGPU habilitado.
- Opciones de despliegue: `llama.cpp` (backend Metal en macOS), `llama-server` (compatible con endpoints), `mt-webgpu` para Chrome y la aplicación `vietscribe-mt`.
- Latencia y throughput: 37,0-40,5 tok/s y 935-1.034 ms por línea en un M4 Pro con reutilización de caché KV y recurrente; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Subtalk Video Models (RebaseV5) | 3,78 B | No disponible (verificado a 32.768 en Compat426) | Apache-2.0 | Traducción de subtítulos vi/en, GGUF para WebGPU y macOS | Hugging Face, 1.489 descargas |
| Qwen/Qwen3.5-4B (base) | 3,78 B | No disponible | Apache-2.0 | Modelo generalista multilingüe | Hugging Face |
| Modelos de traducción dedicados (p. ej. NLLB, M2M-100) | Variable | Variable | Varía (a menudo CC-BY-NC) | Traducción multilingüe | Hugging Face |

La comparación con modelos de traducción dedicados no puede cuantificarse porque no hay métricas BLEU/COMET publicadas en la información disponible. Frente al modelo base, la diferencia principal es el ajuste específico para subtitulado, la poda de vocabulario y el formato GGUF optimizado para WebGPU.

## Limitaciones y advertencias

- El modelo está especializado en traducción de subtítulos vietnamita-inglés; su rendimiento en otros pares de idiomas no está documentado.
- La poda de vocabulario de la variante WebGPU (83.904 tokens) puede degradar la cobertura en idiomas o dominios poco representados en el perfil `core`.
- Las evaluaciones internas (28/34) son de tamaño reducido y no sustituyen a benchmarks estándar; no hay datos de BLEU, COMET ni MMLU.
- Riesgo de alucinación en nombres propios y terminología técnica fuera del dominio de entrenamiento, aunque el ajuste busca mitigarlo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir también su propia licencia Apache-2.0; conviene revisar las condiciones del proyecto Subtalk si se redistribuye.
- No se documentan sesgos específicos; al ser un modelo destilado y ajustado sobre un corpus limitado, puede heredar sesgos del modelo base y del dataset de subtítulos.
- La longitud de contexto nativa no está confirmada; la verificación a 32.768 tokens corresponde a la variante Compat426 en `vietscribe-mt`, no a la variante WebGPU.
- El soporte de tool calling y agentes no está documentado, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yangyang686/subtalk-video-models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Subtalk Video: https://github.com/yangyang1508/subtalk-video
- GGUF base de referencia (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
