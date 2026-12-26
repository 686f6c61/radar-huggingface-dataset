# nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all

## Resumen

Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS NInfer-all es una conversión al formato NInfer v4 (runtime propietario de inferencia) de una cuantización mixta de Muse Glimmer 1.5 30B, un modelo denso de 30 mil millones de parámetros desarrollado por Meta que procesa texto, imágenes y vídeo. La cuantización de origen es GSQ-RCO IQ3_XXS, publicada por ISTA-DASLab, con una media de 3,00 bits por peso repartidos en 13 formatos ggml elegidos matriz a matriz, y sobre ella WaveCut y nokkela-ai generan el artefacto NInfer, que empaqueta en un único fichero los pesos de texto, la torre de visión de Meta y el borrador especulativo DFlash2.

El modelo resuelve el problema de ejecutar un modelo multimodal de 30B en hardware de consumo: el fichero NInfer v4 ocupa 15,13 GiB y requiere 12,4 GiB de VRAM para los pesos (más 2,5 GiB de memoria host para la tabla de tokens), lo que permite ventanas de 131.072 tokens con imágenes en tarjetas de 16 GB. En una RTX 4090 con prompt de 4.096 tokens alcanza 91,2 tok/s en decodificación y 193,1 tok/s con borradores especulativos; en una RTX 5090 llega a 134,3 y 273,6 tok/s respectivamente.

Su relevancia radica en que combina despliegue multimodal de largo contexto en GPU consumer con decodificación especulativa activada por defecto y compatibilidad con GPUs no Blackwell (RTX 3090, 4090, Tesla V100), donde el artefacto NVFP4 equivalente es entre un 34% y un 37% más lento en prefill. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión/vídeo), con borrador especulativo DFlash2 |
| Parametros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (con imágenes, en 16 GB de VRAM) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS: 3,00 bits por peso de media, 13 formatos ggml elegidos matriz a matriz |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (`.ninfer`), 15,13 GiB en un único fichero; origen en formato GGUF; artefacto alternativo en NVFP4 |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B, un transformer denso de 30.000 millones de parámetros de Meta con torre de visión integrada, capaz de recibir texto, imágenes y vídeo y generar texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está en los materiales consultados.

Sobre el modelo original, ISTA-DASLab produjo una cuantización GSQ-RCO IQ3_XXS en GGUF que asigna formato a cada matriz de forma individual (13 formatos ggml distintos) para reducir a 3,00 bits por peso con pérdida acotada. WaveCut convirtió después ese artefacto a NInfer v4, integrando en el mismo fichero la torre de visión de la release NVFP4 de Meta y el borrador DFlash2, que habilita decodificación especulativa. La conversión está pensada para el runtime NInfer-all 2026-12-22.1 o posterior, con builds para Linux y Windows y una imagen Docker en `ghcr.io/iamwavecut/ninfer-all`.

## Capacidades

- Generación de texto y razonamiento conversacional en un modelo denso de 30B.
- Comprensión de imágenes y vídeo (`pipeline_tag: image-text-to-text`), con torre de visión de Meta incluida en el fichero NInfer.
- Contexto largo de hasta 131.072 tokens con entradas de imagen, lo que permite procesar documentos extensos o secuencias de múltiples fotogramas.
- Decodificación especulativa mediante el borrador DFlash2, activada por defecto para una única petición.
- Peticiones paralelas con ventana de contexto compartida en tarjetas de 24 GB (según la comparativa frente a NVFP4).
- Capacidades de agentes, tool calling o function calling: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo con GPU de 16 GB: el fichero NInfer de 15,13 GiB con torre de visión incluida permite ejecutar un modelo 30B que lee imagen y texto localmente, sin subir datos a la nube, en tarjetas como RTX 4090 o RTX 5080.
- Análisis de documentos extensos con imágenes: la ventana de 131.072 tokens en 16 GB de VRAM permite cargar informes, contratos con tablas escaneadas o papers con figuras en un único prompt sin troceado.
- Revisión de vídeo en pipelines de inspección: el modelo acepta secuencias de vídeo junto con texto y admite prompts de decenas de miles de tokens, útil para resumir o clasificar grabaciones de cámaras o material de archivo.
- Atención al cliente con contexto largo en GPU de consumo: 85,7 tok/s de decodificación con prompt de 64.000 tokens en RTX 4090 y decodificación especulativa a 172,3 tok/s aplicable a diálogos multi-turno con historial extenso.
- Servidores con 24 GB y varias peticiones simultáneas: según la comparativa, este artefacto es preferible al NVFP4 para más contexto y más solicitudes paralelas en 24 GB, apto para despliegues pequeños con varias sesiones interleavadas.
- Despliegue sobre hardware no Blackwell en entornos de investigación: en RTX 3090 y 4090 el prefill es un 34–37% más rápido que NVFP4, y el artefacto también funciona en Tesla V100, lo que permite reutilizar GPUs de centro de datos antiguas.
- Prototipado de agents sobre texto con decodificación especulativa: 193,1 tok/s con borradores en RTX 4090 reducen la latencia percibida en bucles de razonamiento multi-paso largos sobre el mismo contexto.

## Benchmarks y rendimiento

| Metrica | Este artefacto (IQ3_XXS) | NVFP4 |
|---|---|---|
| NLL media sobre 2.309 tokens de WikiText (menor es mejor) | 1,9545 | 1,7407 |
| RTX 4090, prompt de 4.096 tokens: primer token / decode / decode con borradores | 1,3 s / 91,2 tok/s / 193,1 tok/s | 1,7 s / 68,1 tok/s / 173,4 tok/s |
| RTX 4090, prompt de 64.000 tokens: prefill / decode / decode con borradores | 20,8 s / 85,7 tok/s / 172,3 tok/s | 28,6 s / 64,9 tok/s / 185,3 tok/s |
| RTX 5090, prompt de 4.096 tokens: primer token / decode / decode con borradores | 0,95 s / 134,3 tok/s / 273,6 tok/s | 0,42 s / 117,2 tok/s / 280,7 tok/s |
| RTX 5090, prompt de 64.000 tokens: prefill / decode / decode con borradores | 16,0 s / 123,2 tok/s / 241,9 tok/s | 8,1 s / 108,8 tok/s / 265,7 tok/s |
| VRAM de pesos con torre y borrador | 12,4 GiB | 17,8 GiB |
| Fichero | 15,13 GiB | 17,98 GiB |
| Tarjeta mínima para 131.072 tokens con imágenes | 16 GB | 24 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 12,4 GiB (texto + torre de visión + borrador DFlash2), más 2,5 GiB de memoria host para la tabla de tokens.
- Tarjeta mínima: 16 GB para 131.072 tokens con imágenes; 24 GB recomendable para más contexto y peticiones paralelas.
- Cabe en GPU consumer: sí, al menos en RTX 4090 (24 GB) y en tarjetas de 16 GB según el autor.
- GPU recomendadas: RTX 4090, RTX 5090, RTX 3090 y Tesla V100 (el NVFP4 de referencia está orientado a Blackwell).
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-22.1 o posterior (binarios Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all`); no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: RTX 4090, 1,3 s hasta el primer token con prompt de 4.096 tokens, 91,2 tok/s de decode y 193,1 tok/s con borradores; RTX 5090, 0,95 s, 134,3 tok/s y 273,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantización | VRAM de pesos | Licencia |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS NInfer-all (este) | 30B denso | 131.072 | IQ3_XXS, 3,00 bits/peso | 12,4 GiB | Apache 2.0 |
| Muse Glimmer 1.5 30B NVFP4 NInfer-all | 30B denso | no disponible | NVFP4, 4 bits | 17,8 GiB | Apache 2.0 |
| Muse Glimmer 1.5 30B GSQ-RCO GGUF (ISTA-DASLab) | 30B denso | 131.072 | IQ3_XXS GGUF | no disponible | Apache 2.0 |
| Muse Glimmer 1.5 30B original (Meta) | 30B denso | no disponible | sin cuantizar | no disponible | no disponible |

Frente al artefacto NVFP4, este consume 5,4 GiB menos de VRAM de pesos, cabe en 16 GB para contexto completo con imágenes y es más rápido en prefill en tarjetas no Blackwell, a cambio de una perplejidad peor (NLL 1,9545 frente a 1,7407 en WikiText).

## Limitaciones y advertencias

- Solo se ejecuta en el runtime NInfer-all 2026-12-22.1 o posterior; no es un fichero GGUF estándar y no funciona en llama.cpp, Ollama, vLLM ni TGI.
- La cuantización de 3,00 bits por peso degrada la calidad predictiva de texto plano respecto a NVFP4: NLL de 1,9545 frente a 1,7407 sobre 2.309 tokens de WikiText.
- En Blackwell (RTX 5090) el prefill es notablemente más lento que NVFP4: 0,95 s frente a 0,42 s en prompts de 4.096 tokens y 16,0 s frente a 8,1 s en prompts de 64.000 tokens.
- Idiomas soportados no documentados; no consta evaluación multilingüe del autor ni de la cuantización.
- No consta información sobre sesgos, alucinación, ni sobre capacidades de tool calling o agentes; deben validarse en pruebas propias antes de producción.
- El artefacto proviene de una cadena de conversiones (Meta → ISTA-DASLab → WaveCut → nokkela-ai) sin benchmarks públicos de calidad más allá de la NLL de WikiText; existe riesgo de divergencia respecto al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el software de inferencia (NInfer-all) es de terceros y el autor solicita patrocinio para mantener su infraestructura; el soporte y la continuidad del proyecto no están garantizados.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Hugging Face (artefacto original de WaveCut): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Hugging Face (cuantización GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Hugging Face (modelo base de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hugging Face (release NVFP4 de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Hugging Face (asistente NVFP4 de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Hugging Face (alternativa NVFP4 en NInfer): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Versión 2026-12-22.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-22.1
- Guía de configuración para Muse Glimmer: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq3_xxs
- Contacto del autor de NInfer-all (patrocinio): https://selit.ski/#contact
- Papers referenciados en los tags (no verificados): arXiv 2604.18556 y arXiv 2605.00649
