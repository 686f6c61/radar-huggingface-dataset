# suwot/Dictatool-GigaAM-Multilingual-v2-MLX-INT8

## Resumen

Dictatool-GigaAM-Multilingual-v2-MLX-INT8 es una distribucion cuantizada en INT8 del modelo de reconocimiento automatico del habla (ASR) GigaAM-Multilingual-v2, desarrollado originalmente por Giga (Sber) y convertido a MLX por Alex Yakovlev (aystream). No es un modelo entrenado desde cero: es un artefacto derivado que aplica cuantizacion weight-only INT8 a los modulos Linear del encoder para reducir el peso en disco un 42,5% y facilitar la inferencia local en Apple Silicon.

El modelo emplea una arquitectura RNNT (Recurrent Neural Network Transducer) end-to-end con soporte nativo de streaming a 160, 320 y 640 ms, ademas de modo de contexto completo. La cuantizacion afecta a 232 modulos Linear del encoder con grupos de 64 y 8 bits, manteniendo el resto de parametros en su precision original y el computo en runtime en float32. El tokenizador y el condicionamiento por idioma no se han modificado respecto al modelo base.

Su relevancia radica en que permite ejecutar un modelo ASR multilingue de unos 897 MB en portatiles y equipos con chip Apple Silicon (validado en M4 Pro), con un pico de memoria del allocator MLX de 1.616 MiB en streaming, lo que lo hace viable para dictado local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) end-to-end |
| Parametros totales | no disponible (peso en disco de 896.714.046 bytes tras cuantizacion; 1.559.379.360 bytes en el modelo MLX original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta streaming nativo de 160/320/640 ms y contexto completo) |
| Tipos de cuantizacion | INT8 weight-only, affine, group size 64, aplicada a 232 modulos Linear del encoder; computo en float32 |
| Idiomas soportados | 21 idiomas mas modo auto: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tokenizer en SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo base es un RNNT end-to-end de GigaAM-Multilingual-v2, disenado para transcripcion de voz multilingue con soporte de streaming de baja latencia. La arquitectura combina un encoder que procesa la senal de audio con un predictor y una capa conjunta que emite tokens de transcripcion. El condicionamiento por idioma se realiza mediante hints que pueden ser un idioma fijo (`"en"`, `"ru"`), modo automatico (`"auto"`), combinaciones (`"ru-en"`) o mezclas ponderadas (`{"ru": 0.3, "en": 0.7}`). El hint de idioma no implica traduccion, solo sesga el reconocimiento.

Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint MLX de aystream, que a su vez deriva de la revision RNNT `c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8` del modelo original de ai-sage. La cuantizacion se aplica solo a los modulos Linear elegibles del encoder (232 en total), dejando el resto de parametros en su precision almacenada original (float16 o bfloat16) y ejecutando el computo en float32. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla multilingue en 21 idiomas mas modo automatico de deteccion.
- Streaming nativo con ventanas de 160, 320 y 640 ms, ademas de modo de contexto completo para maxima precision.
- Condicionamiento por idioma mediante hints fijos, combinados o mezclas ponderadas.
- Manejo de habla espontanea y enunciados mixtos con marcas y terminos tecnicos en varios idiomas.
- Integracion en pipelines de dictado local en Apple Silicon mediante la libreria `gigaam-mlx`.
- No soporta tool calling, generacion de texto, vision ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado local en portatiles Apple Silicon: el modelo cabe en memoria unificada con un pico de allocator MLX de 1.616 MiB en streaming a 320 ms, lo que permite transcripcion en tiempo real sin conexion a internet.
- Aplicaciones de notas de voz y transcripcion de reuniones: el modo de contexto completo ofrece un WER del 10,55% en la evaluacion local, adecuado para generar actas o resumenes posteriores.
- Subtitulado y transcripcion en directo: el streaming a 160/320 ms permite alimentar interfaces de subtitulos con latencia baja en equipos M4 Pro.
- Atencion al cliente con habla mixta: el condicionamiento por mezclas ponderadas (por ejemplo `{"ru": 0.3, "en": 0.7}`) permite transcribir conversaciones donde se alternan idiomas o se citan marcas y terminos tecnicos.
- Procesamiento por lotes de grabaciones en servidores con Apple Silicon: el formato MLX y la carga en 49 ms en proceso fresco facilitan el despliegue en granjas de Mac mini o Mac Studio.
- Herramientas de accesibilidad: dictado por voz en sistemas operativos o aplicaciones de escritorio para usuarios con movilidad reducida, con ejecucion local que evita enviar audio a la nube.
- Transcripcion de contenido audiovisual multilingue: el soporte de 21 idiomas permite procesar material en ruso, ingles, kazajo, espanol, frances, aleman, etc., aunque la precision solo esta verificada para ruso e ingles.

## Benchmarks y rendimiento

Evaluacion comparativa local sobre las mismas 230 grabaciones (unos 62 minutos, 7.023 palabras de referencia) en modo con hint de ingles, incluyendo habla espontanea en ruso e ingles y un pequeno cohorte sintetico de TI:

| Metrica | MLX original | INT8 MLX |
|---|---:|---:|
| WER streaming 320 ms | 11,69% | 11,62% |
| WER contexto completo | 10,51% | 10,55% |
| Pico de allocator MLX en caliente | 3.819 MiB | 1.616 MiB |
| Computo en streaming p50 | 1.228 ms | 639 ms |

La validacion en proceso fresco del artefacto serializado reprodujo los 64 resultados de transcripcion (32 grabaciones seleccionadas en dos modos) obtenidos con el candidato INT8 en memoria. La carga en proceso fresco fue de 49 ms y el pico de allocator MLX de 870 MiB en esa ejecucion. Los tiempos dependen de hardware, cache y contexto; la memoria del allocator no equivale a la memoria total del proceso.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de allocator MLX de 1.616 MiB en streaming en caliente y 870 MiB en carga en proceso fresco; el peso en disco es de 896.714.046 bytes.
- GPU recomendadas: Apple Silicon; validado en Apple M4 Pro. No se han publicado resultados en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 8 GB o superior; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: libreria `gigaam-mlx` (version verificada 0.4.1) con MLX 0.33.0; el cargador estandar `gigaam_mlx.load_model` no inicializa aun los modulos Linear cuantizados empaquetados, por lo que hay que usar el cargador explicito descrito en la model card. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: computo en streaming p50 de 639 ms con INT8 frente a 1.228 ms con el modelo original; carga en proceso fresco de 49 ms.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dictatool-GigaAM-Multilingual-v2-MLX-INT8 | 896,7 MB en disco (INT8 weight-only) | 160/320/640 ms y contexto completo | 21 + auto | MIT | Hugging Face, solo MLX |
| aystream/GigaAM-Multilingual-v2-mlx | 1.559,4 MB en disco | 160/320/640 ms y contexto completo | 21 + auto | MIT | Hugging Face, MLX |
| ai-sage/GigaAM-Multilingual-v2 | no disponible | no disponible | 21 + auto | no disponible | Hugging Face, checkpoint original RNNT |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros sistemas ASR como Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- La precision solo esta verificada para ruso e ingles a 320 ms y contexto completo en Apple M4 Pro; la precision en los otros 19 idiomas no esta verificada de forma independiente.
- El hint de idioma no traduce: solo sesga el reconocimiento, por lo que elegir un hint incorrecto puede degradar la transcripcion.
- La evaluacion es una comparativa de cuantizacion sobre 230 grabaciones, no un benchmark universal del modelo; los numeros de WER no son directamente comparables con otros sistemas.
- El cargador estandar `gigaam_mlx.load_model` no inicializa los modulos cuantizados empaquetados; es necesario usar el cargador explicito o un cargador de aplicacion equivalente.
- El computo se ejecuta en float32 tras cargar los pesos, por lo que la ganancia de memoria es de almacenamiento y allocator, no de velocidad de computo garantizada en todos los contextos.
- Los tiempos y la memoria del allocator dependen de hardware, cache y contexto; la memoria del allocator MLX no es la memoria total del proceso.
- No hay soporte documentado para GPUs NVIDIA, CUDA ni para frameworks de despliegue como vLLM, llama.cpp, Ollama o TGI.
- El modelo es exclusivamente ASR: no genera texto libre, no hace tool calling ni razonamiento, y no debe usarse para tareas fuera de la transcripcion.
- Aunque la licencia es MIT, se recomienda revisar los avisos de atribucion de Giga/Sber y de aystream incluidos en `LICENSE` y `LICENSE-AYSTREAM`; no hay afiliacion ni respaldo implicito de los autores originales.

## Enlaces

- Hugging Face: https://huggingface.co/suwot/Dictatool-GigaAM-Multilingual-v2-MLX-INT8
- Modelo base MLX: https://huggingface.co/aystream/GigaAM-Multilingual-v2-mlx
- Modelo original: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio de inferencia: https://github.com/aystream/gigaam-mlx
