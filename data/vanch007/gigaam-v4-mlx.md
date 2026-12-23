# vanch007/GigaAM-v4-MLX

## Resumen

GigaAM-v4-MLX es una conversión a MLX del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-v4`, publicada por el usuario vanch007 para ejecutarse de forma nativa en Apple Silicon. El paquete incluye los pesos del modelo ASR (`model.safetensors`, unos 464M de parámetros) y un detector de actividad de voz Conformer (`vad.safetensors`, unos 5,1M), con un total de 239.446.811 parámetros reportados en los metadatos del Hub y un tamaño de repositorio de 0,5 GB.

El modelo base GigaAM-v4 es un sistema ASR con arquitectura RNN-T y cabeceras duales `raw` y `e2e`, que soporta streaming con estado en ventanas de 160 ms, 320 ms y 640 ms. La conversión a MLX elimina las dependencias de PyTorch y Torchaudio en tiempo de ejecución, lo que permite inferencia local en Macs con chip Apple Silicon con un rendimiento muy superior al backend MPS de PyTorch según los datos del autor.

Su relevancia actual radica en que ofrece una alternativa ligera (~256 MB de memoria activa en cuantización de 8 bits) para transcripción de voz en tiempo real en equipos de consumo Apple, con paridad numérica exacta respecto al modelo original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Transducer) con cabeceras duales `raw` y `e2e`; VAD Conformer independiente |
| Parametros totales | 239.446.811 (metadatos Hub); ~464M ASR + ~5,1M VAD según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; streaming con estado en ventanas de 160/320/640 ms) |
| Tipos de cuantizacion | float32, float16, 8-bit (Q8) |
| Idiomas soportados | Ruso e inglés (según la model card del modelo base) |
| Licencia | MIT (con atribución a `ai-sage/GigaAM-v4`, Copyright (c) 2026 Giga) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo ASR emplea una arquitectura RNN-T (Recurrent Neural Network Transducer) con dos cabeceras de salida, `raw` y `e2e`, que permiten obtener transcripciones en dos modos distintos. El componente de detección de actividad de voz (VAD) es un Conformer independiente empaquetado en `vad.safetensors`, que reproduce los límites de segmentación de audio largo del modelo original con una diferencia máxima absoluta de 5,364e-7 y coseno de 1,000000000 frente a PyTorch.

La conversión a MLX es obra de vanch007 y se distribuye junto con el runtime `mlx-gigaam`, que no requiere PyTorch ni Torchaudio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base; estos datos no están disponibles en la información proporcionada. La innovación técnica destacable de esta versión es la paridad numérica exacta con el modelo PyTorch original (diferencia de 1,43e-5 y coseno 1,000 en float16) manteniendo un rendimiento entre 18,5 y 34,6 veces superior según el backend de referencia.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Streaming ASR con estado en ventanas de 160 ms, 320 ms y 640 ms.
- Detección de actividad de voz (VAD) mediante Conformer para segmentación de audio largo.
- Cabeceras duales `raw` y `e2e` para dos modos de transcripción.
- Inferencia nativa en Apple Silicon mediante MLX, sin dependencias de PyTorch ni Torchaudio.
- Cuantización a 8 bits (Q8) y precisión float16/float32.
- Salida en JSON desde la CLI del runtime `mlx-gigaam`.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real en Mac: el modelo procesa audio en streaming con ventanas de 160 ms y un RTF de 0,0049 en cuantización Q8 sobre M3 Max, lo que permite subtitulado o dictado en directo con latencia mínima en equipos Apple Silicon.
- Dictado por voz en aplicaciones de escritorio: con 256,3 MB de memoria activa en Q8, puede integrarse en apps macOS nativas sin requerir GPU dedicada ni servidores externos.
- Procesamiento de audio largo con VAD: el componente `vad.safetensors` segmenta grabaciones extensas en intervalos de voz, facilitando la transcripción por lotes de reuniones o podcasts.
- Pipelines de accesibilidad: transcripción de contenido audiovisual para generar subtítulos en ruso e inglés en entornos locales con licencia MIT, sin restricciones de uso comercial.
- Prototipado e investigación en ASR: la paridad numérica exacta con PyTorch permite validar experimentos en MLX sin divergencias respecto al modelo de referencia.
- Automatización de notas de voz: integración en flujos de trabajo que convierten grabaciones cortas en texto estructurado (JSON) mediante la CLI `mlx-gigaam`.
- Evaluación comparativa de backends: sirve como referencia para medir el rendimiento de MLX frente a MPS y CPU en tareas de ASR sobre hardware Apple.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor sobre M3 Max con audio de 6,08 s:

| Precisión / Backend | Media contexto completo (ms) | RTF | Fragmento streaming 160 ms (ms) | Memoria activa | Paridad `raw` y `e2e` vs PyTorch |
|---|---:|---:|---:|---:|---|
| MLX 8-bit Q8 | 29,6 | 0,0049 | 11,73 | 256,3 MB MLX | 100% exacta |
| MLX float16 | 30,5 | 0,0050 (~199x RT) | 11,56 (4,7x MPS) | 535,6 MB MLX | 100% exacta (diff 1,43e-5, cos=1,000) |
| MLX float32 | 33,2 | 0,0055 | 16,81 | 1.028,6 MB MLX | 100% exacta |
| PyTorch MPS (fp32) | 563,6 | 0,0927 | 54,47 | 1.278,1 MB MPS | Línea base (18,5x más lento que MLX fp16) |
| PyTorch CPU (fp32) | 1.056,2 | 0,1737 | 428,08 | 1.815,6 MB RSS | Línea base (34,6x más lento que MLX fp16) |

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria activa estimada: 256,3 MB en MLX 8-bit Q8; 535,6 MB en float16; 1.028,6 MB en float32.
- Hardware objetivo: Apple Silicon (mediciones realizadas en M3 Max).
- Cabe en cualquier Mac con chip Apple Silicon; no requiere GPU dedicada NVIDIA.
- Despliegue: runtime `mlx-gigaam` (CLI y API Python), sin dependencias de PyTorch ni Torchaudio.
- Latencia y throughput: RTF de 0,0049 en Q8 (~199x tiempo real en float16); fragmento de streaming de 160 ms procesado en 11,73 ms en Q8.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI, ya que el modelo está orientado a MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4-MLX (este) | 239,4M (metadatos Hub) | Streaming 160/320/640 ms | RTF 0,0049 en M3 Max (Q8) | MIT | Hugging Face + GitHub `mlx-gigaam` |
| ai-sage/GigaAM-v4 (base) | 238M | Streaming 160/320/640 ms | Línea base PyTorch | MIT (según atribución) | Hugging Face |
| GigaAM-Multilingual-v2-MLX | 776M | No disponible | No disponible | No disponible | Hugging Face (`vanch007/GigaAM-Multilingual-v2-MLX`) |

No se dispone de datos de benchmarks de precisión para comparar con otros modelos ASR de la misma categoría.

## Limitaciones y advertencias

- Solo soporta ruso e inglés según la model card del modelo base; no se especifican otros idiomas.
- No se han publicado métricas de precisión (WER) en la información disponible, por lo que no se puede evaluar la calidad de transcripción frente a alternativas.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio ruidoso o con acentos no representados en el entrenamiento.
- Restricción de plataforma: el runtime MLX está diseñado para Apple Silicon; no es portable a GPUs NVIDIA ni a CPU convencional sin reconversión.
- La licencia MIT permite uso comercial, pero se debe preservar la atribución a `ai-sage/GigaAM-v4` (Copyright (c) 2026 Giga).
- El modelo tiene pocas descargas (143) y 0 likes en el momento de la consulta, lo que indica una adopción limitada y menor validación comunitaria.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/GigaAM-v4-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Runtime MLX en GitHub: https://github.com/vanch007/mlx-gigaam
- Modelo hermano multilingüe: https://huggingface.co/vanch007/GigaAM-Multilingual-v2-MLX
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
