# prithivMLmods/Clotho-4B-GGUF

## Resumen

Clotho-4B-GGUF es la distribucion en formato GGUF del modelo multimodal Clotho-4B, desarrollado por ModaLeap y empaquetado por prithivMLmods. Se trata de un modelo unificado de 4.326.350.848 parametros construido sobre Qwen/Qwen3.5-4B, orientado a la comprension de narrativa de formato largo: novelas en siete idiomas, manga (ingles, japones y chino), streams de video de anime y streams audiovisuales nativos a 12,5 Hz. El pipeline declarado en el Hub es image-text-to-text.

Su relevancia radica en que integra en un unico modelo tareas que normalmente requieren varios sistemas encadenados: deteccion de globos de texto en manga, comprension de eventos y dialogos narrativos, decodificacion especulativa mediante Multi-Token Prediction (MTP) y un modulo de audio que evita el paso intermedio de ASR. El repositorio GGUF incluye variantes desde BF16 (8,67 GB) hasta cuantizaciones de 2 bits (1,77 GB), lo que permite desplegarlo en hardware de consumo.

La licencia es Apache 2.0 y el modelo soporta siete idiomas: chino, ingles, japones, frances, aleman, espanol y ruso. El repo GGUF ocupa 86,2 GB en total y fue creado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre Qwen/Qwen3.5-4B, con cabezal MTP de decodificacion especulativa y extension omni-audio |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ2_M, IQ2_S, IQ2_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q2_K, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0 (y variantes adicionales en el repo) |
| Idiomas soportados | zh, en, ja, fr, de, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base tambien se distribuye en BF16 PyTorch y MLX 4-bit) |

## Arquitectura y entrenamiento

Clotho-4B parte de Qwen/Qwen3.5-4B y anade varios componentes especializados. El primero es un detector de globos de manga `PixelFPN` de 6,16M de parametros en Pure-MLX (`clotho_heads.safetensors`), orientado a zoom de alta densidad de puntos. El segundo es un cabezal de Multi-Token Prediction (MTP) afinado para decodificacion especulativa, que segun la model card alcanza entre 49 y 63 tokens por segundo sin necesidad de un modelo borrador separado. El tercero es una extension modular `omni-audio/` de 109 MB que combina un encoder `openai/whisper-large-v3-turbo` de causalidad por bloques (con un LoRA top-8 fusionado de 1,9 MB) y un proyector de audio causal 4x, permitiendo procesar vision y audio sin un sistema ASR intermedio.

El entrenamiento emplea GRPO con recompensas verificables estratificadas. En lugar de filtros heuristicos, el modelo usa un DSL narrativo 5W1H nativo de nombres implementado en un kernel de 220 lineas (`thin_kernel.py`), que emite nombres canonicos de personajes y operaciones de grafo directamente. Los pesos se distribuyen en BF16 PyTorch (8,8 GB), MLX 4-bit (2,9 GB mas 84 MB del borrador MTP) y el paquete `omni-audio/` de 109 MB. La inferencia puede hacerse via Transformers, Pure-MLX (`clotho_mlx.py`, `clotho_omni_mlx.py`) y `clotho_cli.py`.

## Capacidades

- Comprension narrativa de formato largo sobre novelas en siete idiomas.
- Comprension de manga en ingles, japones y chino, con deteccion de globos de texto mediante el cabezal PixelFPN.
- Procesamiento de streams de video de anime.
- Procesamiento de streams audiovisuales nativos a 12,5 Hz con captura de voz y musica de fondo.
- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Decodificacion especulativa via Multi-Token Prediction (MTP) integrada en los pesos.
- Emision de nombres canonicos de personajes y operaciones de grafo mediante DSL 5W1H.
- Capacidades conversacionales y multi-turno.
- Extension de audio con encoder Whisper large-v3-turbo y proyector causal.
- Soporte de etiquetas think segun la model card.

## Casos de uso

- Analisis de novelas largas: el modelo puede procesar narrativa extensa en siete idiomas y extraer eventos, dialogos y relaciones entre personajes usando el DSL 5W1H, lo que resulta util para resumenes estructurados y grafos de personajes.
- Comprension de manga: el detector PixelFPN localiza globos de texto y el modelo integra esa informacion con la comprension visual para generar descripciones o transcripciones de paginas, util en digitalizacion y catalogacion.
- Analisis de streams de anime: con procesamiento de video y audio simultaneo a 12,5 Hz, puede generar resumenes de episodios o extraer dialogos con marcas temporales.
- Investigacion en procesamiento audiovisual: el modulo omni-audio permite estudiar modelos que integran vision y audio sin ASR intermedio, con un WER de 12,0% en LibriSpeech EN y 50,0% en GTZAN.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (2,62 GB) e IQ4_NL (2,71 GB) permiten ejecutar el modelo en GPUs de 8 GB o en Apple Silicon, segun la model card con menos de 5,10 GB de RAM unificada en un M4 de 16 GB.
- Prototipado de agentes multimodales: la decodificacion especulativa MTP integrada (49-63 tok/s) reduce la latencia en escenarios conversacionales y de agente donde se encadenan pasos de razonamiento.
- Generacion de resumenes y anotaciones de contenido multimedia: util en plataformas de streaming o archivos audiovisuales que necesitan indexar dialogos y eventos narrativos.

## Benchmarks y rendimiento

Los datos publicados en la model card son sobre benchmarks internos estrictamente held-out:

| Metrica | Valor |
|---|---|
| Schema pass rate | 92,0% |
| Event F1 | 0,8202 |
| Dialogue F1 | 0,8488 |
| Entity coreference accuracy | 100,0% |
| Zero-filter 5W1H pass rate | 97,7% |
| Opaque-ID leaks | 0,0% |
| WER LibriSpeech EN (omni-audio) | 12,0% |
| WER GTZAN (omni-audio) | 50,0% |
| Speech capture (omni-audio) | 100,0% |
| BGM false fallback (omni-audio) | 0,0% |
| RTF (omni-audio) | 0,339x-0,505x |
| Velocidad de decodificacion MTP | 49-63 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB con IQ2_XS/IQ2_S/IQ2_M, 2,0-2,6 GB con cuantizaciones de 3 bits, 2,6-2,7 GB con IQ4_XS/IQ4_NL, y 8,67 GB con BF16.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. La model card menciona ejecucion en Apple M4 de 16 GB con menos de 5,10 GB de RAM unificada para el paquete omni-audio.
- Cabe en GPU de consumo: si, con cuantizaciones de 4 bits o inferiores; las variantes de 2 y 3 bits caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, llama-cli, text-generation-inference, Transformers, Pure-MLX (`clotho_mlx.py`, `clotho_omni_mlx.py`) y `clotho_cli.py`.
- Latencia y throughput: 49-63 tok/s con decodificacion especulativa MTP; RTF de 0,339x-0,505x para la extension de audio.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Los modelos multimodales de ~4B comparables (por ejemplo, variantes de Qwen2.5-VL o PaliGemma) no aparecen referenciados en la model card, por lo que no es posible ofrecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Los benchmarks publicados son internos y sobre conjuntos held-out propios, no comparables directamente con resultados estandar de la comunidad.
- El WER de 50,0% en GTZAN indica un rendimiento limitado en audio musical.
- La longitud de contexto no esta especificada, lo que dificulta planificar escenarios de narrativa muy larga.
- El modelo esta especializado en narrativa (novelas, manga, anime); su rendimiento en tareas generales fuera de ese dominio no esta documentado.
- Las cuantizaciones de 2 bits (IQ2_*) tienen perdida de calidad notable segun la propia model card.
- El repo GGUF ocupa 86,2 GB, por lo que descargar todas las variantes requiere espacio considerable.
- Aunque la licencia es Apache 2.0, el modelo base Qwen/Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de uso comercial.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Clotho-4B-GGUF
- Modelo base: https://huggingface.co/ModaLeap/Clotho-4B
- Archivo BF16: https://huggingface.co/prithivMLmods/Clotho-4B-GGUF/blob/main/Clotho-4B.BF16.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/Clotho-4B-GGUF/blob/main/Clotho-4B.IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/prithivMLmods/Clotho-4B-GGUF/blob/main/Clotho-4B.IQ4_NL.gguf
