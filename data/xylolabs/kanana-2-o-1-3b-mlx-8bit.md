# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

kanana-2-o-1.3b-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo kakaocorp/kanana-2-o-1.3b, un modelo omnimodal (texto, imagen y audio con salida en texto) desarrollado por Kakao. El artefacto publicado por Xylolabs pesa 1,58 GB en formato safetensors y esta pensado para ejecutarse en Apple Silicon mediante mlx-lm (>= 0.31.3). La model card de esta ficha lo describe como un quantizacion solo de texto ("Text-only MLX 8-bit quantization"), aunque el modelo base completo integra codificadores de vision y audio.

El modelo base parte de kanana-2-1.3b-instruct (1,29B parametros de lenguaje) al que anade un codificador de vision tiny (98,7M), un proyector de vision MLP 2x2 (6,8M), un codificador de audio tiny (122M) y un proyector de audio C-Abstractor 1-D (11M), hasta unos 1,53B parametros totales. Esta orientado a coreano e ingles y cubre chat, comprension de imagenes y documentos, reconocimiento de voz con multiples hablantes, traduccion en streaming entre coreano e ingles y tool calling desde peticiones escritas o habladas.

Su relevancia actual radica en que permite ejecutar un modelo conversacional coreano-ingles en equipos Apple Silicon de 8 GB o mas con contexto de 32K o superior, manteniendo una fidelidad alta frente a BF16 en la cuantizacion de 8 bits del reparto de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificadores de vision y audio); el repo hereda el tag step3p5 |
| Parametros totales | ~1,53B en el modelo base (~1,29B LLM, 98,7M vision, 122M audio, ~18M proyectores). El recuento de parametros del artefacto cuantizado no esta verificado |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 32K o superior segun el autor de la cuantizacion ("32K+ context") |
| Tipos de cuantizacion | 8-bit MLX (g64); disponibles tambien variantes de 6, 4 y 3 bits del mismo autor |
| Idiomas soportados | Coreano (ko) y ingles (en) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | safetensors para MLX (tamano de repo 1,6 GB; pesos de 1,58 GB) |

## Arquitectura y entrenamiento

El modelo base combina un LLM de 1,29B (kanana-2-1.3b-instruct) con dos encoders ligeros: kanana-2-vision-encoder-tiny (98,7M) seguido de un patch merger 2x2 basado en MLP (6,8M), y kanana-2-audio-encoder-tiny (122M) seguido de un proyector 1-D C-Abstractor (11M). El conjunto suman aproximadamente 1,53B parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion publicada por Xylolabs aplica 8 bits con agrupacion g64 a las proyecciones del decodificador de texto, a `embed_tokens` y a `lm_head`, y mantiene las capas de normalizacion en BF16. El autor reporta la fidelidad frente a BF16 en tres conjuntos (WikiText-2, chat y texto bilingue retenido), con divergencia KL y acuerdo top-1 medidos en mlx-lm 0.31.3. La model card de esta ficha indica que es una cuantizacion solo de texto del modelo base, por lo que las capacidades de vision y audio del modelo original no estarian cubiertas por este artefacto.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes y documentos (en el modelo base; no confirmado en este artefacto solo-texto).
- Reconocimiento de voz con hasta 7 hablantes y audios de hasta 20 minutos, con etiquetas de hablante y marcas de tiempo (modelo base).
- Traduccion en streaming entre coreano e ingles con emision por bloques de baja latencia (modelo base).
- Preguntas habladas sobre imagenes o documentos, con respuesta en texto (modelo base).
- Tool calling y function calling desde peticiones escritas o habladas mediante la interfaz estandar `tools` de OpenAI (modelo base).
- Conversacion multiturno con contexto de 32K o mas.

## Casos de uso

- Chat de soporte en coreano e ingles en equipos de desarrollo con Mac: la cuantizacion de 1,58 GB cabe en 8 GB de memoria unificada y permite iterar en local sin GPU dedicada.
- Prototipado de asistentes bilingues ko-en: el modelo cubre ambos idiomas de forma nativa, util para demos y validaciones rapidas en portatiles Apple Silicon.
- Evaluacion de cuantizacion y despliegue en MLX: con diferencias KL de 0,001 frente a BF16 en WikiText-2, sirve como punto de partida para medir el impacto de la cuantizacion en tareas propias.
- Transcripcion de reuniones con multiples hablantes (modelo base): hasta 7 hablantes y 20 minutos con etiquetas y timestamps, aplicable a actas automaticas.
- Subtitulado y traduccion en directo ko-en (modelo base): la emision en bloques cortos permite generar subtitulos de baja latencia.
- Integracion con herramientas y agentes: el soporte de tool calling bajo la interfaz `tools` de OpenAI facilita conectar el modelo a APIs externas en flujos de varios pasos.
- Procesamiento de documentos con preguntas habladas o escritas (modelo base): combinacion de encoder de vision y LLM para consultas sobre fotos o documentos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos numericos son las metricas de fidelidad de la cuantizacion frente a BF16 en mlx-lm 0.31.3:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Texto retenido KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (este) | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% |

## Requisitos de hardware

- Memoria: la model card indica que cabe en cualquier Mac Apple Silicon de 8 GB o mas con contexto de 32K o superior; los pesos ocupan 1,58 GB.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 o posteriores). No aplica a GPU NVIDIA o AMD, al ser un formato MLX.
- Despliegue: exclusivamente mlx-lm (>= 0.31.3); no hay versiones GGUF, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-8bit (este) | ~1,53B en base; peso 1,58 GB | 32K+ | MLX safetensors | Kanana Open License | Cuantizacion solo texto, solo Apple Silicon |
| kanana-2-o-1.3b (base) | ~1,53B | No disponible | safetensors (BF16) | Kanana Open License | Incluye vision y audio; mayor huella de memoria |
| kanana-2-1.3b-instruct | 1,29B | No disponible | safetensors | Kanana Open License | Solo LLM, sin encoders multimodales |
| Versiones MLX 6/4/3-bit de Xylolabs | ~1,53B en base | 32K+ | MLX safetensors | Kanana Open License | Menor tamano (1,27 / 0,98 / 0,84 GB) con mayor perdida KL |

## Limitaciones y advertencias

- La cuantizacion es solo de texto segun la model card del artefacto: las capacidades de vision y audio del modelo base no estarian disponibles en esta version.
- Licencia Kanana Open License (license: other): existen restricciones y obligaciones de cumplimiento con las directrices de IA responsable de Kakao, y se aplican tambien a terceros que reciban los archivos. Debe revisarse LICENSE y NOTICE antes de uso comercial.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano u otros idiomas no esta reportado.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento en codigo, matematicas o razonamiento no puede compararse con otros modelos.
- Riesgo de alucinacion no cuantificado; no hay datos de tasas de error en generacion abierta.
- Requiere hardware Apple Silicon y mlx-lm >= 0.31.3; no es portable a CUDA sin conversiones adicionales.
- El recuento de parametros del artefacto no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Kakao: https://tech.kakao.com/posts/853
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Papers: arxiv:2605.27984, arxiv:2604.19782
- Benchmarks y ablaciones de cuantizacion: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio de Hugging Face)
