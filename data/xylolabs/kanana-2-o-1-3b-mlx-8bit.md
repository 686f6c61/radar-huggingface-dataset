# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

kanana-2-o-1.3b-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo kanana-2-o-1.3b de Kakao, publicado por Xylolabs bajo la licencia Kanana Open License. Se trata de una versión solo de texto (los codificadores de visión y audio del modelo original no se conservan en esta conversión) pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm (a partir de la versión 0.31.3). El repositorio ocupa 1,6 GB y declara un tamaño de pesos de 1,58 GB.

El modelo base, kanana-2-o-1.3b, es un modelo omnimodal compacto de unos 1,53B parámetros totales que combina un LLM de 1,29B con codificadores diminutos de visión (98,7M) y audio (122M), orientado al coreano y al inglés. Esta ficha cubre únicamente la variante cuantizada en MLX, por lo que las capacidades multimodales del original no aplican aquí.

La relevancia de esta conversión es su huella reducida: cabe en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada, manteniendo una divergencia KL de 0,001099 frente a BF16 en WikiText-2 y una concordancia top-1 del 97,51%, según las métricas publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only); tag `step3p5` en el repo. Base: kanana-2-o-1.3b (LLM 1,29B + encoders de visión y audio en el original, no incluidos en esta cuantización solo texto) |
| Parametros totales | No disponible para esta cuantización; el modelo base declara ~1,53B (1,29B LLM + 98,7M visión + 122M audio). La cantidad de parámetros de la cuantización no está verificada |
| Parametros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | 32K+ (según la model card: "Fits any 8 GB+ Apple Silicon Mac with 32K+ context") |
| Tipos de cuantizacion | 8-bit (proyecciones del decodificador 8-bit `g64`, `embed_tokens` y `lm_head` 8-bit `g64`; normas en BF16). Existen variantes 6-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Kanana Open License (otros términos; requiere revisión del LICENSE) |
| Formato de pesos | MLX, safetensors |

## Arquitectura y entrenamiento

Esta variante es una cuantización post-entrenamiento del modelo kanana-2-o-1.3b de Kakao, que en su versión original es un modelo omnimodal que comprende texto, imagen y audio y responde en texto. La arquitectura del base es un transformer decoder-only sobre el LLM kanana-2-1.3b-instruct (1,29B) al que se añaden un codificador de visión tiny (98,7M, proyector 2x2 patch merger MLP de 6,8M) y un codificador de audio tiny (122M, proyector C-Abstractor 1-D de 11M). La conversión de Xylolabs es solo de texto y no incluye los codificadores multimodales.

La cuantización aplica 8 bits a las proyecciones del decodificador, a `embed_tokens` y a `lm_head` con grupos de 64 (`g64`), mientras que las capas de normalización permanecen en BF16. No se dispone de información sobre el proceso de cuantización más allá de lo indicado en la model card (método RTN y ablaciones publicadas en BENCHMARKS.md). Tampoco se detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; el card del original menciona que fue construido sobre kanana-2-1.3b-instruct, pero no se proporcionan cifras de tokens de entrenamiento. El tag `step3p5` del repositorio sugiere que el LLM base está relacionado con la familia STEP 3.5, aunque no se aportan detalles.

## Capacidades

- Generación de texto conversacional en coreano e inglés (pipeline: text-generation, conversacional).
- Esta cuantización es solo de texto: no incluye visión ni audio, por lo que las capacidades de comprensión de imagen, documento y audio del modelo original no están disponibles aquí.
- En el modelo original (no en esta variante): comprensión de imagen y documento, reconocimiento de voz, transcripción multi-hablante de hasta 7 personas y 20 minutos con etiquetas y marcas de tiempo, STT en streaming con traducción coreano-inglés, y tool calling a partir de peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Tool calling: no se confirma su disponibilidad en esta cuantización solo texto; la model card de la cuantización no lo detalla.
- Multi-turno en chat: sí, según el pipeline declarado y los datos de evaluación de chat publicados por Xylolabs.

## Casos de uso

- Asistentes conversacionales en local en macOS: con 1,58 GB de pesos y soporte de 32K+ de contexto, el modelo puede ejecutarse en un Mac con Apple Silicon y 8 GB o más para chatbots de texto en coreano e inglés sin conexión a la nube.
- Evaluación y prototipado de modelos coreanos: investigadores que necesitan un modelo pequeño de 1,3B en coreano/inglés pueden desplegarlo rápidamente con `mlx_lm.generate` para experimentos de prompting o cuantización sin GPU dedicada.
- Traducción y generación bilingüe ko-en: la evaluación de Xylolabs incluye texto bilingüe retenido con KL de 0,000917 y concordancia top-1 del 97,64%, lo que respalda su uso en tareas de traducción y redacción en ambos idiomas.
- Educación y demostración de cuantización: la serie de variantes 3/4/6/8 bits del mismo autor, con tablas de KL y top-1, sirve para ilustrar el compromiso entre tamaño y fidelidad en infiere local.
- Pipelines de transcripción textual posterior: si el audio o la imagen ya han sido transcritos o descritos por otro componente, esta variante puede encargarse de la parte conversacional en un flujo local completo en Apple Silicon.
- Generación de texto offline en entornos con restricciones de privacidad: al ejecutarse íntegramente en el dispositivo con MLX, los datos no salen de la máquina, útil para procesamiento de texto confidencial en coreano o inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor de la cuantización publica métricas de fidelidad respecto a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Retenido KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| Xylolabs MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| Xylolabs MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

Medido en `mlx-lm 0.31.3` frente a BF16. La comprobación de respuestas ("answer check") es de 6/7 respuestas correctas en todas las variantes.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 1,58 GB (el repo completo, 1,6 GB). La model card indica que cabe en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada con contexto de 32K+.
- GPU recomendadas: Apple Silicon (obligatorio para MLX); no es ejecutable en GPUs NVIDIA o AMD sin reconversión a otro formato.
- Cabe en GPU de consumo: sí, en Apple M1/M2/M3/M4 con 8 GB+ de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`). No se mencionan compatibilidades con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-8bit (este) | ~1,53B base; 1,58 GB en 8-bit | 32K+ | Kanana Open License | MLX safetensors | Solo texto; Apple Silicon |
| Xylolabs MLX 6-bit (mismo modelo) | 1,27 GB | 32K+ | Kanana Open License | MLX safetensors | Mayor compresión, KL 0,003622 |
| Xylolabs MLX 4-bit (mismo modelo) | 0,98 GB | 32K+ | Kanana Open License | MLX safetensors | Más pequeño, top-1 90,06% |
| kakaocorp/kanana-2-o-1.3b (base) | ~1,53B | no disponible | Kanana Open License | safetensors (BF16) | Omnimodal: texto, imagen y audio |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Esta variante es solo de texto: ha eliminado los codificadores de visión y audio del modelo original, por lo que no puede procesar imágenes ni audio.
- Idiomas limitados a coreano e inglés; no se declara soporte para español ni otros idiomas.
- La cuantización a 8 bits introduce una divergencia mínima pero real frente a BF16 (KL ~0,001 en WikiText-2, 6/7 en la comprobación de respuestas), y la model card no especifica el impacto en tareas de razonamiento complejo o generación larga.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad ni de benchmarks de seguridad.
- La licencia Kanana Open License es de tipo "other" y no equivale a una licencia permisiva estándar; es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial o redistribución, ya que la model card no detalla las restricciones.
- Solo funciona en Apple Silicon con mlx-lm >= 0.31.3; no hay soporte documentado para GPUs NVIDIA, CPU x86 u otros frameworks.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de los parámetros declarados.
- Licencia de la cuantización heredada del modelo base; cualquier uso debe cumplir también los términos del modelo original de Kakao.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base (Kakao): https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revisión del modelo base usada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Variante 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Repositorio del autor de la cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Artículos referenciados en los tags: arxiv:2605.27984, arxiv:2604.19782
- LLM base del modelo original: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión del original: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio del original: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
