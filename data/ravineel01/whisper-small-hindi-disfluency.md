# ravineel01/whisper-small-hindi-disfluency

## Resumen

Whisper-small-hindi-disfluency es un ajuste fino (fine-tuning) del modelo Whisper Small de OpenAI, publicado por el usuario ravineel01 en Hugging Face. El nombre indica que está especializado en transcripción de hindi con tratamiento de disfluencias (muletillas, repeticiones y falsos comienzos propios del habla espontánea), aunque la model card publicada no aporta documentación adicional sobre el proceso de entrenamiento ni sobre el conjunto de datos empleado. El repositorio tiene un tamaño de 1,0 GB y contiene pesos en formato safetensors con 241.734.912 parámetros, coherentes con la arquitectura Whisper Small.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper Small, diseñada para reconocimiento automático del habla (ASR) multilingüe, y parte de la licencia MIT del modelo original. Su relevancia práctica radica en la posibilidad de transcribir audio en hindi preservando o normalizando disfluencias, una tarea útil para subtitulado, análisis de conversaciones y corpus lingüísticos, si bien la ausencia de métricas publicadas obliga a validarlo empíricamente antes de usarlo en producción.

El modelo se creó el 29 de noviembre de 2026 y cuenta con 27 descargas y ningún "like", lo que indica que es un artefacto reciente y de baja adopción. No hay información publicada sobre el pipeline declarado ni sobre los idiomas soportados más allá de lo que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small original: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (el nombre indica hindi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Whisper Small, un transformer encoder-decoder con atención completa que procesa espectrogramas mel de audio de 30 segundos y genera tokens de texto de forma autorregresiva. Whisper Small dispone de 12 capas en el encoder y 12 en el decoder, con una dimensión de modelo de 768 y 12 cabezas de atención, lo que justifica el recuento de 241,7 millones de parámetros observado en los safetensors. La innovación declarada por el autor es el ajuste específico para disfluencias en hindi, pero no se documentan ni el número de tokens de audio de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR).

No se dispone de información sobre la estrategia de fine-tuning, la tasa de aprendizaje, el número de épocas ni el origen de los datos. Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa, atención lineal o destilación. Cualquier afirmación sobre el entrenamiento más allá de lo indicado sería especulativa.

## Capacidades

- Reconocimiento automático del habla en hindi, presumiblemente con manejo explícito de disfluencias (repeticiones, muletillas y falsos inicios).
- Transcripción de audio de hasta 30 segundos por segmento, según la arquitectura Whisper Small.
- Generación de texto a partir de audio (speech-to-text) con puntuación y mayúsculas dependientes del ajuste.
- Capacidad multilingüe heredada de Whisper Small, aunque no confirmada para este ajuste concreto.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documenta modo de razonamiento (thinking), visión ni audio más allá de la entrada de voz.
- No se documenta traducción de voz a texto entre idiomas en este ajuste específico.

## Casos de uso

- Subtitulado de contenido en hindi: el modelo puede transcribir entrevistas, pódcast o vídeos en hindi y, gracias al ajuste en disfluencias, generar subtítulos más legibles al normalizar repeticiones y muletillas.
- Análisis lingüístico de habla espontánea: útil para corpus de investigación donde interesa identificar y estudiar disfluencias en hindi, ya que el ajuste está orientado a ese fenómeno.
- Transcripción de atención al cliente: permite convertir grabaciones de llamadas en hindi en texto para auditoría de calidad, siempre que se validen las tasas de error en el dominio concreto.
- Generación de actas de reuniones: transcripción de reuniones cortas en hindi con segmentación de 30 segundos, adecuada para equipos que documentan conversaciones internas.
- Accesibilidad: conversión de audio en hindi a texto para personas con discapacidad auditiva en entornos donde el hindi es la lengua principal.
- Preprocesado para pipelines de NLP: transcripción de audio hindi como paso previo a análisis de sentimiento, resumen o indexación de contenido, usando el texto generado como entrada de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precisión fp32 (241,7 M de parámetros), alrededor de 0,5 GB en fp16 y menos de 0,3 GB en cuantización de 8 bits, aunque no se han publicado pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias dado el tamaño reducido.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper, whisper.cpp y Ollama no soporta Whisper de forma nativa; vLLM y TGI no están orientados a ASR. La vía más directa es transformers o faster-whisper.
- Latencia y throughput estimados: no disponibles; dependerán de la GPU, la longitud del audio y el backend. En una T4 se espera un rendimiento del orden de decenas de veces tiempo real para Whisper Small, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ravineel01/whisper-small-hindi-disfluency | 241,7 M | 30 s de audio | hindi (presunto) | MIT | Hugging Face, 27 descargas |
| openai/whisper-small | 241,7 M | 30 s de audio | multilingüe (99 idiomas) | MIT | Hugging Face, ampliamente usado |
| openai/whisper-medium | 769 M | 30 s de audio | multilingüe | MIT | Hugging Face |
| ai4bharat/indicwhisper-small | ~241 M | 30 s de audio | hindi y otras lenguas índicas | MIT (según repo) | Hugging Face |

La comparación con whisper-small es la más directa: comparten arquitectura y tamaño, pero el ajuste de ravineel01 está especializado en hindi y disfluencias, mientras que el original es multilingüe generalista. IndicWhisper de AI4Bharat es la alternativa más cercana en dominio (hindi), aunque no se dispone de métricas comparativas publicadas para este ajuste concreto.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos, cobertura dialectal o calidad de las etiquetas.
- Riesgo de alucinación y de errores de transcripción en audio con ruido, acentos regionales o cambios de código (hindi-inglés), no cuantificado.
- Ventana de audio limitada a 30 segundos por segmento, heredada de Whisper Small; requiere segmentación para audios largos.
- No se confirma el comportamiento multilingüe: el ajuste puede degradar el rendimiento en otros idiomas respecto al Whisper Small original.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio objetivo antes de producción.
- El modelo tiene muy baja adopción (27 descargas, 0 likes) y fue creado recientemente, por lo que no hay evidencia comunitaria de su calidad.
- No se han publicado pesos cuantizados ni integraciones con backends de alto rendimiento, lo que limita el despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/ravineel01/whisper-small-hindi-disfluency
- Modelo base Whisper Small: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
