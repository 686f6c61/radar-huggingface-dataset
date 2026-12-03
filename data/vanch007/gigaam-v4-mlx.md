# vanch007/GigaAM-v4-MLX

## Resumen

GigaAM-v4-MLX es una conversión a formato MLX de los pesos del modelo de reconocimiento automático del habla (ASR) GigaAM-v4, desarrollado originalmente por el equipo Giga (ai-sage). El trabajo de conversión y el runtime puro en MLX corre a cargo de vanch007, que publica tanto los pesos en `safetensors` como un entorno de ejecución sin dependencias de PyTorch ni Torchaudio, orientado exclusivamente a Apple Silicon. El modelo base es un sistema ASR de tipo Conformer con cabezas RNN-T duales (`raw` y `e2e`) y soporte de streaming con estado en fragmentos de 160, 320 y 640 ms.

El problema que resuelve esta variante es la portabilidad: permite ejecutar un modelo ASR de calidad en Macs con chips M-series sin necesidad de instalar el stack de PyTorch, con un rendimiento medido en un M3 Max de RTF 0,0049 en cuantización Q8 (unas 199 veces más rápido que tiempo real en `float16`). El repositorio incluye además un modelo VAD (detección de actividad de voz) de tipo Conformer de 5,1 M de parámetros para segmentación de audio largo.

Los pesos ASR suman 239,4 M de parámetros (el repo declara 238 M para el modelo upstream) y el repo ocupa 0,5 GB. El modelo base está entrenado para ruso e inglés, según la model card, y esta conversión conserva la licencia MIT. Es relevante para desarrolladores que quieran integrar transcripción en tiempo real en aplicaciones nativas de macOS sin dependencias pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + RNN-T (cabezas duales `raw` y `e2e`), con VAD Conformer separado |
| Parametros totales | 239.446.811 (ASR); VAD adicional de 5,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; streaming con estado en fragmentos de 160/320/640 ms) |
| Tipos de cuantizacion | float32, float16, 8-bit (Q8) en MLX |
| Idiomas soportados | ruso e ingles (segun la model card del modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con `vad.safetensors` separado |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 emplea una arquitectura Conformer (convolución + atención) con decodificación RNN-T y dos cabezas de salida: `raw` (transcripción directa) y `e2e` (salida de extremo a extremo, presumiblemente con puntuación y normalización). El modo streaming es stateful, con tamaños de fragmento configurables de 160, 320 y 640 ms, lo que permite transcripción incremental de baja latencia. La variante MLX reproduce esta arquitectura en el framework de Apple y añade un VAD Conformer independiente para segmentar audio largo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, más allá de lo indicado en su model card. La innovación técnica destacable de esta conversión es la paridad numérica exacta con PyTorch: la model card reporta coincidencia del 100 % en las salidas `raw` y `e2e` en `float16` (diferencia de 1,43e-5, coseno 1,000) y en Q8, y una diferencia máxima absoluta de 5,364e-7 en el VAD con fronteras de segmentación idénticas.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Streaming ASR con estado en fragmentos de 160, 320 y 640 ms.
- Dos modos de decodificación: `raw` (transcripción literal) y `e2e` (salida procesada de extremo a extremo).
- Detección de actividad de voz (VAD) mediante un Conformer separado para segmentación de audio largo.
- Inferencia pura en MLX sin dependencias de PyTorch ni Torchaudio.
- Cuantización a 8 bits con paridad numérica respecto a `float16`.
- Ejecución en Apple Silicon (chips M-series) con API Python y CLI.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones nativas de macOS: el modelo procesa fragmentos de 160 ms con estado, lo que permite subtitulado en vivo dentro de apps Swift/Python sin instalar PyTorch.
- Dictado por voz en herramientas de productividad para Mac: la latencia de 11,56 ms por fragmento en `float16` en un M3 Max hace viable la inserción de texto casi instantánea.
- Segmentación y transcripción de reuniones largas: el VAD Conformer identifica regiones con voz y permite dividir el audio en segmentos antes de pasarlos al ASR, reduciendo cómputo en silencios.
- Procesamiento por lotes de archivos de audio en pipelines locales: el RTF de 0,0049 en Q8 permite transcribir horas de audio en minutos en un solo equipo.
- Prototipado de investigación en ASR sobre Apple Silicon: la paridad numérica con PyTorch permite comparar resultados entre backends sin desviaciones.
- Aplicaciones de accesibilidad: transcripción offline de conversaciones en ruso o inglés sin enviar audio a servicios en la nube, con memoria activa de 256,3 MB en Q8.
- Integración en herramientas de análisis de llamadas o podcasts en ruso/inglés, usando la cabeza `e2e` para obtener salidas con formato.

## Benchmarks y rendimiento

Datos de la model card medidos en un Apple M3 Max con audio de 6,08 s:

| Precision / backend | Media contexto completo (ms) | RTF | Fragmento streaming 160 ms (ms) | Memoria activa | Paridad `raw`/`e2e` vs PyTorch |
|---|---:|---:|---:|---:|---|
| MLX 8-bit Q8 | 29,6 | 0,0049 | 11,73 | 256,3 MB | 100 % exacta |
| MLX float16 | 30,5 | 0,0050 (~199x tiempo real) | 11,56 (4,7x vs MPS) | 535,6 MB | 100 % exacta (dif. 1,43e-5, cos=1,000) |
| MLX float32 | 33,2 | 0,0055 | 16,81 | 1.028,6 MB | 100 % exacta |
| PyTorch MPS (fp32) | 563,6 | 0,0927 | 54,47 | 1.278,1 MB | Baseline (18,5x mas lento que MLX fp16) |
| PyTorch CPU (fp32) | 1.056,2 | 0,1737 | 428,08 | 1.815,6 MB RSS | Baseline (34,6x mas lento que MLX fp16) |

El VAD Conformer reproduce las fronteras de segmentación de PyTorch con una diferencia máxima absoluta de 5,364e-7 (coseno 1,000000000). No se han publicado resultados de benchmarks estándar (WER, CER) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 256,3 MB en Q8, 535,6 MB en `float16` y 1.028,6 MB en `float32` (memoria activa MLX).
- Hardware objetivo: Apple Silicon (M-series). Los datos de rendimiento corresponden a un M3 Max.
- No está pensado para GPU NVIDIA ni para CPU x86; el runtime es MLX puro.
- Cabe holgadamente en cualquier Mac con chip M-series, incluidos modelos base con 8 GB de memoria unificada.
- Despliegue mediante el paquete `mlx-gigaam` (instalación con `uv`, CLI y API Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 11,56 ms por fragmento de 160 ms en `float16`; throughput RTF de 0,0049-0,0055 según precisión.
- Requiere Python 3.12 según las instrucciones de instalación.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Entorno |
|---|---|---|---|---|---|
| GigaAM-v4-MLX (esta ficha) | 239,4 M (ASR) + 5,1 M (VAD) | Ruso, ingles | Si (160/320/640 ms) | MIT | MLX / Apple Silicon |
| ai-sage/GigaAM-v4 (base) | 238 M | Ruso, ingles | Si | MIT | PyTorch |
| vanch007/GigaAM-Multilingual-v2-MLX | 776 M | 21 idiomas (segun la model card) | no disponible | no disponible | MLX / Apple Silicon |
| Whisper (variantes pequenas) | no disponible en la informacion | Multilingue | No nativo (por ventanas) | MIT | Multiples backends |

La comparación con Whisper es orientativa: no se dispone de datos de WER ni de especificaciones detalladas en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se debe asumir soporte para otros idiomas.
- No se han publicado métricas de calidad (WER/CER) en la información disponible, por lo que el rendimiento en condiciones ruidosas o con acentos no está cuantificado.
- Riesgo de alucinación en ASR: posibles transcripciones inventadas en silencios o audio de baja calidad; el VAD ayuda a mitigarlo pero no lo elimina.
- Dependencia exclusiva de Apple Silicon y del framework MLX; no es portable a CUDA ni a CPU x86 sin reconversión.
- El modelo base upstream puede tener sus propios términos y atribuciones; esta conversión conserva la licencia MIT con atribución a Giga.
- El repositorio tiene muy pocas descargas (51) y ningún like, lo que sugiere poca validación comunitaria.
- No se documentan garantías de mantenimiento ni hoja de ruta del runtime `mlx-gigaam`.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/GigaAM-v4-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Runtime y benchmarks: https://github.com/vanch007/mlx-gigaam
- Hermano multilingüe: https://huggingface.co/vanch007/GigaAM-Multilingual-v2-MLX
