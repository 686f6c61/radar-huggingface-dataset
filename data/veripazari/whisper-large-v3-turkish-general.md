# veripazari/whisper-large-v3-turkish-general

## Resumen
`whisper-large-v3-turkish-general` (denominado M1 en su documentación) es un ajuste fino en turco del modelo `openai/whisper-large-v3` para reconocimiento automático del habla (ASR). Fue desarrollado originalmente por el proyecto TurkMedSTT (Muhammed Kumcu y Yağmur Tuncer) y está archivado en Hugging Face por VeriPazarı manteniendo la documentación original. El modelo aborda la transcripción de voz en turco general mediante una adaptación LoRA sobre el encoder-decoder de Whisper Large V3, posteriormente fusionada en los pesos completos del modelo.

La relevancia del modelo radica en su mejora medible frente al modelo base: reduce el WER de 0,1213 a 0,0792 y el CER de 0,0546 a 0,0226 sobre 320 clips reales de turco no médico. Forma parte de una ablación controlada junto a un modelo hermano con datos médicos (M2), lo que permite evaluar el efecto de datos de dominio en el rendimiento general del ASR turco. El repositorio contiene pesos completos en `safetensors` (3,1 GB), sin necesidad de cargar adaptadores LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large V3 (encoder-decoder transformer, ajuste fino LoRA fusionado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos `safetensors`; admite cuantizacion posterior con herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura encoder-decoder de Whisper Large V3 de OpenAI, orientada a ASR y traducción de voz. Se aplicó un ajuste fino con LoRA sobre los módulos `q_proj` y `v_proj`, con rango `r=64`, `alpha=128`, dropout `0.05` y tasa de aprendizaje `1e-4` durante 1 época. Después del entrenamiento, el adaptador LoRA se fusionó en los pesos del modelo base, de modo que el repositorio expone el modelo completo listo para inferencia con `transformers`.

El corpus de entrenamiento consistió en aproximadamente 140 horas de voz turca equilibrada procedente de Common Voice, ISSAI y OpenSLR. La receta de preparación de datos (fuentes, licencias, reglas de limpieza y reproducibilidad) está documentada en el repositorio GitHub del proyecto. No se menciona el uso de RLHF, DPO ni innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Reconocimiento automático del habla en turco (transcripción de audio a texto).
- Inferencia mediante `pipeline("automatic-speech-recognition")` de `transformers` con `language="tr"` y `task="transcribe"`.
- Compatible con la API de inferencia de Hugging Face (`endpoints_compatible`).
- Soporte de GPU y CPU (GPU recomendada por el tamaño de Large V3).
- Capacidades de traducción o detección de idioma: no documentadas específicamente para este ajuste.
- Soporte de tool calling, agentes, visión o audio más allá del ASR: no aplica o no disponible.

## Casos de uso
- Transcripción offline de grabaciones en turco para investigación: el modelo permite procesar lotes de audio localmente sin depender de servicios en la nube, con un WER declarado de 0,0792 en clips reales.
- Evaluación comparativa de sistemas ASR en turco: sirve como referencia M1 frente al modelo base (M0) y al modelo médico (M2) en experimentos de ablación controlados.
- Punto de partida para ajustes de dominio: al estar fusionado en pesos completos y bajo Apache-2.0, puede servir como base para adaptaciones a terminologías específicas (legal, técnico, etc.).
- Generación asistida de subtítulos con supervisión humana: el CER de 0,0226 en caracteres reduce el esfuerzo de corrección manual en flujos de transcripción.
- Análisis de errores y diagnóstico de ASR: la disponibilidad del benchmark de 1.060 clips en turco general permite comparar y analizar patrones de error.
- Integración en pipelines de transcripción de contenidos en turco: mediante `transformers` o endpoints compatibles, puede desplegarse en servicios que conviertan audio en texto para archivo o búsqueda.
- Investigación académica sobre adaptación LoRA en modelos de voz: la documentación detalla hiperparámetros y receta de datos reproducibles.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre 320 clips reales de turco general no médico (media macro por clip):

| Modelo | WER | CER |
|---|---:|---:|
| M0 `openai/whisper-large-v3` | 0,1213 | 0,0546 |
| M1 `whisper-large-v3-turkish-general` (este modelo) | 0,0792 | 0,0226 |
| M2 `whisper-large-v3-turkish-medical` | 0,0795 | 0,0228 |

El modelo M1 mejora el WER del base en 0,0421 puntos absolutos (un 34,7 % relativo) y el CER en 0,0320 puntos absolutos (un 58,6 % relativo). Existe un benchmark más amplio del proyecto con 20 modelos y 1.060 clips de turco general en `turkmedstt/turkish-asr-benchmark`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,1 GB en `safetensors`, lo que orienta a un requisito en torno a ese orden en FP16 (estimación no confirmada por el autor).
- GPU recomendadas: no especificadas; el autor recomienda GPU y señala que CPU es posible pero lenta por el tamaño de `large-v3`.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, encajaría en GPUs con 8-16 GB en FP16, aunque el dato no está declarado.
- Opciones de despliegue: `transformers` (pipeline oficial), endpoints compatibles de Hugging Face; otras herramientas (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (turco general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openai/whisper-large-v3` (M0) | no disponible | 30 s audio | 0,1213 | MIT | Público en HF |
| `whisper-large-v3-turkish-general` (M1) | no disponible | 30 s audio | 0,0792 | Apache-2.0 | Público en HF (23 descargas) |
| `whisper-large-v3-turkish-medical` (M2) | no disponible | 30 s audio | 0,0795 | no disponible | Público en HF |

La comparativa se limita a los tres modelos de la ablación del proyecto; no se dispone de datos de otros modelos ASR turcos en la información proporcionada.

## Limitaciones y advertencias
- No está diseñado para uso clínico ni para toma de decisiones automáticas.
- El rendimiento puede degradarse con acentos, ruido, solapamiento de voz y terminología fuera de dominio.
- Los resultados de WER y CER miden corrección lingüística, no veracidad factual ni clínica del texto.
- No se ha evaluado la identificación de hablante, marcas de tiempo, diarización ni precisión de puntuación.
- Los datos de entrenamiento no se redistribuyen en el repositorio; aplican las licencias de cada fuente (Common Voice, ISSAI, OpenSLR).
- El modelo base es MIT y el ajuste fusionado se publica bajo Apache-2.0; conviene revisar condiciones de terceros en uso comercial.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Solo soporta turco; el comportamiento en otros idiomas no está documentado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/veripazari/whisper-large-v3-turkish-general
- Modelo original: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general
- Modelo médico (M2): https://huggingface.co/turkmedstt/whisper-large-v3-turkish-medical
- Benchmark turco: https://huggingface.co/datasets/turkmedstt/turkish-asr-benchmark
- Receta de datos: https://github.com/muhammedkumcu/turkmedstt/blob/main/docs/DATA_PIPELINE.md
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Plataforma VeriPazarı: https://veripazari.com.tr
