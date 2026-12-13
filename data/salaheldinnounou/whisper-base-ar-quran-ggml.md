# SalaheldinNounou/whisper-base-ar-quran-ggml

## Resumen

whisper-base-ar-quran-ggml es una conversión al formato ggml del modelo de reconocimiento automático de voz tarteel-ai/whisper-base-ar-quran, desarrollado originalmente por Tarteel AI y convertido por SalaheldinNounou. El modelo resuelve la transcripción de recitación coránica en árabe sobre hardware limitado, en concreto en dispositivos móviles mediante la librería whisper.rn. La conversión está cuantizada a q5_0 y se distribuye como un único fichero binario de 55.295.433 bytes (aproximadamente 52,7 MiB).

El modelo se basa en la arquitectura Whisper base de OpenAI, un transformer encoder-decoder con 74 millones de parámetros, afinado específicamente para árabe coránico por Tarteel AI. La conversión mantiene los pesos sin modificar y solo aplica transformación de formato y cuantización, por lo que las capacidades y limitaciones heredan las del modelo original.

Su relevancia práctica es acotada pero clara: permite inferencia completamente offline en el teléfono, sin que el audio salga del dispositivo. El autor lo utiliza en Mutqin, una aplicación personal de memorización del Corán que verifica la recitación en el propio terminal. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 74 millones (variante base de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper base) |
| Tipos de cuantizacion | q5_0 (unica incluida en el repositorio) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (fichero `ggml-tarteel-base-quran-q5_0.bin`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper base: un encoder y un decoder transformer con atención multi-cabeza, entrenado originalmente por OpenAI sobre audio y transcripciones multilingües y posteriormente afinado por Tarteel AI para árabe coránico. El modelo procesa ventanas de audio de 30 segundos y genera la transcripción de forma autorregresiva. No se dispone en la información proporcionada de detalles sobre el volumen de datos de afinado, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

Esta ficha corresponde a una conversión de formato, no a un reentrenamiento. El autor indica explícitamente que los pesos no se han modificado más allá de la cuantización a q5_0, y remite a la model card original para datos de entrenamiento y limitaciones. La innovación técnica del artefacto es la propia conversión a ggml y su empaquetado para whisper.cpp y whisper.rn, que habilita ejecución en CPU de móvil sin dependencias de servidor. El fichero incluye una suma SHA-256 publicada para verificación de integridad.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, especializado en recitación coránica.
- Transcripción offline en dispositivo, sin envío de audio a servicios externos.
- Ejecución mediante whisper.cpp y whisper.rn en CPU, sin requisito de GPU.
- Integración en aplicaciones móviles a través de whisper.rn.
- Verificación de recitación para aplicaciones de memorización del Corán.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión ni audio más allá de la propia entrada de voz.
- Capacidad multilingüe limitada al árabe; no cubre otros idiomas de Whisper.

## Casos de uso

- Verificación de recitación coránica en el dispositivo: la aplicación Mutqin compara la recitación del usuario con el texto esperado usando el modelo en local, de modo que el audio nunca abandona el teléfono. Es el caso de uso declarado por el autor.
- Aplicaciones de memorización con privacidad estricta: al ejecutarse vía whisper.rn sobre ggml, encaja en contextos donde el tratamiento de audio en servidores externos no es aceptable por motivos religiosos, legales o de confianza.
- Transcripción de sesiones de estudio coránico: grabaciones de recitación en entornos sin conectividad pueden transcribirse y revisarse posteriormente en el propio terminal.
- Herramientas de corrección de tajwid asistida: la transcripción del modelo puede alimentar una capa de comparación contra el texto canónico para señalar discrepancias en la recitación.
- Distribución de bajo coste: el fichero de 52,7 MiB y la cuantización q5_0 permiten incluirlo en aplicaciones móviles sin infraestructura de inferencia en la nube.
- Prototipado de ASR árabe en entornos embebidos: sirve como punto de partida para desarrolladores que necesiten un modelo de voz árabe ejecutable en CPU dentro de whisper.cpp antes de escalar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la conversión está pensada para inferencia en CPU mediante whisper.cpp.
- Tamaño en disco: 55.295.433 bytes (aproximadamente 52,7 MiB) para el fichero q5_0.
- GPU recomendadas: no disponibles; no se documenta uso de GPU para esta conversión.
- Cabe en GPU de consumo: no aplica en el flujo previsto; el despliegue objetivo es CPU de móvil.
- Opciones de despliegue: whisper.cpp y whisper.rn (integración móvil); no se documentan otras.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| whisper-base-ar-quran-ggml (este) | 74 M | ventana de audio de 30 s (Whisper base) | ar | Apache 2.0 | ggml q5_0 | Conversión cuantizada para móvil |
| tarteel-ai/whisper-base-ar-quran | 74 M | ventana de audio de 30 s (Whisper base) | ar | Apache 2.0 | safetensors (formato original) | Modelo base del que deriva esta conversión |
| openai/whisper-base | 74 M | ventana de audio de 30 s | multilingüe | Apache 2.0 | safetensors, ggml en terceros | Uso general, sin afinado coránico |

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al estar afinado solo con recitación coránica, el dominio y los hablantes representados están acotados.
- Riesgo de alucinación: inherente a los modelos Whisper en pasajes con ruido, silencios o audio fuera de distribución; no se han publicado evaluaciones específicas para esta conversión.
- Limitaciones de idioma: solo árabe; no cubre el resto de idiomas de Whisper base.
- Limitaciones de contexto: ventana de audio de 30 segundos propia de Whisper base; no se documentan mecanismos de segmentación de audio largo en esta conversión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución a Tarteel AI como autor del modelo original.
- Caveat de producción: repositorio con cero descargas y cero likes, sin benchmarks publicados; conviene validar la calidad de transcripción en el dominio concreto antes de desplegar.
- La cuantización q5_0 introduce pérdida de precisión respecto a los pesos originales; no se documenta la magnitud de esa degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SalaheldinNounou/whisper-base-ar-quran-ggml
- Modelo base original: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- whisper.rn: https://github.com/mybigday/whisper.rn
