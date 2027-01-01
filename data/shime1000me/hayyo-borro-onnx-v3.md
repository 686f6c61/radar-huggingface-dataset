# Shime1000me/hayyo-borro-onnx-v3

## Resumen

hayyo-borro-onnx-v3 es una exportación a ONNX con cuantización INT8 del modelo de reconocimiento automático de voz whisper-tiny-waxal-sid, un Whisper Tiny monolingüe entrenado para el idioma sidama (Sidaamu Afoo) por los autores del benchmark WAXAL. Lo publica el usuario Shime1000me en Hugging Face con el objetivo de ofrecer una versión ligera y portable del modelo original, adecuada para inferencia en entornos con recursos limitados. El modelo original cuenta con 37,8 millones de parámetros y deriva de la arquitectura Whisper Tiny de OpenAI, adaptada mediante ajuste fino al sidama.

La relevancia de esta ficha radica en que el sidama es un idioma etíope con escasos recursos digitales y casi sin modelos ASR públicos; disponer de una exportación ONNX INT8 de un Whisper Tiny facilita su despliegue en dispositivos de borde, navegadores o servidores sin GPU. Sin embargo, la información pública disponible es muy escasa: el repositorio no incluye pipeline declarado, licencia explícita ni idiomas en los metadatos, y el tamaño total del repositorio es de aproximadamente 0,1 GB.

El modelo está pensado exclusivamente para voz no encubierta y obtenida con consentimiento, según la propia model card. No se dispone de datos de benchmarks, latencia ni calidad de transcripción en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (transformer encoder-decoder) exportado a ONNX; cuantización INT8 |
| Parametros totales | 37,8 M (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Tiny estándar: ventana de audio de 30 s; no confirmado en la información) |
| Tipos de cuantizacion | INT8 (exportación ONNX) |
| Idiomas soportados | sidama (Sidaamu Afoo), monolingüe |
| Licencia | CC-BY-4.0 (heredada del modelo original); no disponible en metadatos del repositorio |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

El modelo subyacente es whisper-tiny-waxal-sid, una adaptación de Whisper Tiny de OpenAI al sidama, realizada por los autores del benchmark WAXAL. Whisper Tiny es un transformer encoder-decoder con 37,8 millones de parámetros que procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel de 80 canales, y genera tokens de texto de forma autorregresiva. La exportación publicada aquí convierte los pesos a formato ONNX y aplica cuantización INT8 para reducir el tamaño y acelerar la inferencia en CPU.

No se dispone de información sobre el número de tokens de audio utilizados en el ajuste fino, la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La model card únicamente indica que el modelo original fue desarrollado en el contexto del benchmark WAXAL y que su licencia es CC-BY-4.0. Tampoco se detalla el procedimiento exacto de cuantización (por ejemplo, si es dynamic quantization o static quantization con calibración).

## Capacidades

- Reconocimiento automático de voz (ASR) en sidama, idioma etíope de la familia cushítica.
- Transcripción de audio en formato estándar compatible con Whisper (ventanas de hasta 30 segundos por segmento).
- Ejecución en formato ONNX, lo que permite inferencia en CPU, dispositivos de borde y entornos web mediante ONNX Runtime.
- Cuantización INT8 que reduce el tamaño del modelo y el consumo de memoria en comparación con la versión en punto flotante.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio bidireccional ni modo de pensamiento; se trata de un modelo ASR puro.
- Capacidades multilingües: no disponibles; el modelo es monolingüe en sidama según la model card.

## Casos de uso

- Transcripción de grabaciones de campo en sidama: el modelo permite convertir entrevistas, encuestas o testimonios orales en texto para proyectos de documentación lingüística, aprovechando su pequeño tamaño para procesar horas de audio en CPU.
- Subtitulado y accesibilidad para contenido en sidama: puede generar transcripciones automáticas de vídeos o podcasts en este idioma, un recurso escaso en plataformas actuales.
- Integración en aplicaciones móviles o web sin conectividad: al estar en ONNX INT8, puede ejecutarse en el navegador o en dispositivos de bajo consumo mediante ONNX Runtime Web o móvil.
- Sistemas de atención ciudadana en Etiopía: permite transcribir llamadas o mensajes de voz en sidama para su posterior clasificación o archivado en servicios públicos.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible y ligera para comparar técnicas de adaptación o cuantización en idiomas con pocos datos.
- Pipelines de procesamiento por lotes en servidores sin GPU: la versión INT8 reduce los requisitos de memoria y permite desplegar transcripción masiva en infraestructura CPU estándar.
- Educación y preservación cultural: digitalización de material oral (cuentos, canciones, tradición oral) en sidama con coste computacional mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 37,8 millones de parámetros en INT8, el peso del modelo ronda los 38 MB, por lo que la memoria necesaria para inferencia es muy reducida (del orden de cientos de MB incluyendo buffers de activación y espectrogramas, estimación orientativa no confirmada).
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) puede ejecutarlo, aunque el modelo está optimizado para CPU.
- Cabe en GPU de consumo: sí, con amplio margen, en cualquier GPU consumer actual e incluso en dispositivos integrados.
- Opciones de despliegue: ONNX Runtime (CPU, GPU, Web, Mobile); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados o no están soportados para este formato ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayyo-borro-onnx-v3 | 37,8 M | ventana Whisper Tiny (30 s, no confirmado) | sidama | CC-BY-4.0 (heredada) | Hugging Face, ONNX INT8 |
| whisper-tiny-waxal-sid (original) | 37,8 M | ventana Whisper Tiny | sidama | CC-BY-4.0 | Hugging Face, pesos originales |
| Whisper Tiny (OpenAI) | 39 M | 30 s | multilingüe (99 idiomas) | MIT | Hugging Face, múltiples formatos |
| Otros Whisper Tiny ajustados a idiomas de bajos recursos | ~39 M | 30 s | variable | variable según autor | Hugging Face |

La comparación se basa únicamente en datos públicos de la model card y en características conocidas de la familia Whisper Tiny; no hay benchmarks disponibles para comparar calidad de transcripción.

## Limitaciones y advertencias

- La información pública es mínima: no hay métricas de error (WER), ni datos de evaluación, ni descripción del dataset de entrenamiento.
- El modelo es monolingüe en sidama; no debe esperarse buen rendimiento en amárico, oromo u otros idiomas.
- La cuantización INT8 puede degradar ligeramente la precisión de transcripción respecto a la versión en punto flotante original.
- Riesgo de alucinación típico de Whisper en segmentos de silencio, ruido o audio de baja calidad; conviene aplicar detección de voz (VAD) antes de la transcripción.
- Sesgos: no documentados, pero al derivar de Whisper Tiny y de un dataset de bajos recursos, es probable que el rendimiento varíe según acento, género y condiciones de grabación.
- Licencia: la model card indica CC-BY-4.0 para el modelo original, pero los metadatos del repositorio no declaran licencia; es necesario verificar antes de uso comercial y atribuir a los autores de WAXAL.
- Restricción ética explícita: uso solo con voz no encubierta y obtenida con consentimiento.
- No se declara pipeline en los metadatos de Hugging Face, por lo que herramientas automáticas pueden no reconocerlo como modelo ASR.
- No hay soporte documentado de herramientas de agentes, tool calling ni otras capacidades más allá de la transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/Shime1000me/hayyo-borro-onnx-v3
- Modelo original citado en la model card: waxal-benchmarking/whisper-tiny-waxal-sid (referencia textual; no se proporciona URL directa en la información disponible)
