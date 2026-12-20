# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen

kanana-2-o-1.3b-MLX-6bit es una cuantización en 6 bits para MLX del modelo multimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs el 11 de diciembre de 2026. El modelo original es un sistema omnimodal de unos 1,53B parámetros totales que combina un LLM de 1,29B con un codificador de visión de 98,7M y un codificador de audio de 122M, y que entiende texto, imagen y audio respondiendo siempre en texto.

La cuantización reduce el peso del repositorio a 1,27 GB (el repo completo ocupa 1,3 GB), lo que permite ejecutarlo en cualquier Mac con Apple Silicon y 8 GB de memoria unificada o más, con contextos de 32K tokens o superiores. Está pensada para `mlx-lm >= 0.31.3` y conserva el decodificador de texto en 6 bits `g64`, mientras que `embed_tokens` y `lm_head` se mantienen en 8 bits `g64` y las capas de normalización en BF16.

Su relevancia radica en que ofrece capacidades de transcripción de voz con múltiples hablantes, traducción en streaming entre coreano e inglés y tool calling por voz en un formato que cabe en un portátil Apple Silicon, algo poco habitual en modelos omnimodales de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + codificador de visión tiny + codificador de audio tiny) |
| Parametros totales | ~1,53B en el modelo base; ~1,29B corresponden al LLM |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens o superior en Mac con 8 GB+ según la model card de la cuantización |
| Tipos de cuantizacion | 6 bits (esta versión); el autor publica también 8, 4 y 3 bits |
| Idiomas soportados | coreano (ko) y inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | MLX safetensors (librería `mlx`, requiere `mlx-lm >= 0.31.3`) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un sistema omnimodal construido sobre el LLM kanana-2-1.3b-instruct de Kakao (1,29B parámetros), al que se añaden dos codificadores pequeños: kanana-2-vision-encoder-tiny (98,7M parámetros) con un proyector MLP de fusión de parches 2×2 (6,8M) y kanana-2-audio-encoder-tiny (122M) con un proyector 1-D C-Abstractor (11M). El total asciende a 1,53B parámetros. La salida es siempre texto, aunque la entrada pueda ser texto, imagen o audio en una misma petición.

La cuantización de Xylolabs aplica 6 bits con grupo de 64 (`g64`) a las proyecciones del decodificador de texto, 8 bits `g64` a `embed_tokens` y `lm_head`, y mantiene las capas de normalización en BF16. Según la model card, se midió frente al modelo en BF16 en `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingüe retenido. El modelo base incluye además un checkpoint borrador `dflash2` de ~259M parámetros para decodificación especulativa, publicado como rama del repositorio original. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imágenes y documentos (OCR y preguntas sobre imágenes).
- Reconocimiento de voz (ASR) con transcripción en streaming.
- Traducción en streaming entre coreano e inglés con emisión en bloques cortos.
- Transcripción de conversaciones con hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- Respuesta a preguntas habladas (spoken QA) sobre imágenes o documentos.
- Tool calling y function calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Comprensión conjunta de texto, imagen y audio en una sola petición.

## Casos de uso

- Subtitulado y transcripción en directo: el modelo emite texto en bloques cortos mientras llega el audio, lo que permite generar subtítulos de baja latencia en coreano o inglés.
- Interpretación simultánea coreano-inglés: la traducción en streaming entre ambos idiomas encaja en escenarios de reuniones o atención presencial bilingüe.
- Actas de reuniones multipersona: la transcripción con etiquetas de hablante y marcas de tiempo para hasta 7 personas y 20 minutos permite generar resúmenes estructurados de reuniones sin preprocesado adicional.
- Asistente por voz con acciones: el tool calling desde peticiones habladas permite integrar el modelo en asistentes que ejecutan funciones (calendario, búsqueda, control doméstico) mediante la interfaz `tools` de OpenAI.
- Preguntas sobre documentos o fotos por voz: al aceptar audio e imagen en la misma petición, un usuario puede preguntar hablando sobre una factura o una foto y recibir respuesta en texto.
- Despliegue local en portátiles Apple Silicon: con 1,27 GB de pesos y 8 GB de memoria unificada, es viable ejecutar el modelo en un MacBook para prototipos de asistentes multimodales sin GPU dedicada.
- Clasificación y extracción de información en coreano: al soportar coreano nativo, sirve para tareas de extracción estructurada o resumen de textos coreanos en pipelines internos.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente al modelo en BF16 en `mlx-lm 0.31.3` (divergencia KL y acuerdo top-1), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| Xylolabs MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| Xylolabs MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 1,27 GB de pesos en 6 bits; la model card indica que cabe en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada con contexto de 32K o superior.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac Apple Silicon con 8 GB o más; no aplica a GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de kanana-2-o-1.3b frente a alternativas en la información proporcionada. A continuación se comparan únicamente aspectos estructurales y de licencia con modelos de tamaño y propósito cercanos, marcando como no disponible cualquier dato no confirmado.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b (MLX 6-bit) | ~1,53B | 32K+ (según model card de la cuantización) | Texto, imagen, audio (salida texto) | kanana-open-license | Hugging Face (Xylolabs y kakaocorp) |
| kanana-2-1.3b-instruct | 1,29B | no disponible | Texto | kanana-open-license | Hugging Face (kakaocorp) |
| Alternativas omnimodales de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre coreano e inglés; no hay soporte declarado para castellano ni otros idiomas.
- La salida es únicamente texto: no genera imagen ni audio.
- La licencia kanana-open-license es "other" y no equivale a una licencia permisiva estándar; es necesario revisar el Kanana Open License Agreement antes de cualquier uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente ejecutable en GPU NVIDIA sin reconversión.
- La cuantización a 6 bits introduce divergencia respecto al BF16 (KL de 0,0036 en WikiText-2 y acuerdo top-1 del 96,49%), por lo que puede degradar tareas sensibles a precisión numérica.
- El modelo base tiene 1,53B parámetros, por lo que su capacidad de razonamiento complejo y conocimiento factual es limitada en comparación con modelos de mayor tamaño; riesgo de alucinación en preguntas abiertas.
- No se han publicado detalles sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Rama w4a16 del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama dflash2 (modelo borrador): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
