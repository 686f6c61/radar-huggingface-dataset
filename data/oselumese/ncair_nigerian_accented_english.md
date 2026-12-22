# oselumese/ncair_nigerian_accented_english

## Resumen

`oselumese/ncair_nigerian_accented_english` es una exportación en formato ONNX con cuantización INT8 del modelo `NCAIR1/NigerianAccentedEnglish`, un Whisper Small (244 millones de parámetros) ajustado para reconocimiento automático del habla (ASR) de inglés con acento nigeriano. Lo publica el usuario `oselumese` como derivado del modelo original desarrollado por Awarri Technologies en el marco de una iniciativa del Ministerio Federal de Comunicaciones, Innovación y Economía Digital de Nigeria.

El propósito de esta exportación es facilitar la inferencia offline mediante `sherpa-onnx`, un runtime de k2-fsa orientado a despliegue en dispositivos con recursos limitados. Al tratarse de un Whisper Small cuantizado a INT8, el paquete ocupa aproximadamente 0,4 GB, lo que permite ejecutarlo en CPU o GPUs modestas sin dependencias de servicios en la nube.

Su relevancia radica en dos factores: cubre una variante del inglés poco representada en los modelos ASR genéricos (el inglés nigeriano) y lo hace con un formato listo para producción local. La licencia, sin embargo, impone restricciones importantes (límite de usuarios finales activos y atribución obligatoria), por lo que conviene revisarla antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) exportado a ONNX |
| Parámetros totales | 244 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantización | INT8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Other (Open-Source Research and Innovation License, heredada del modelo base) |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `tokens.txt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small, un transformer encoder-decoder con 244 millones de parámetros, diseñado originalmente por OpenAI para transcripción y traducción de voz. En esta ficha no se detallan los datos de entrenamiento ni el proceso de ajuste fino que dio lugar a `NCAIR1/NigerianAccentedEnglish`; el autor solo indica que el modelo base fue desarrollado por Awarri Technologies y el Gobierno Federal de Nigeria, con atribución a la iniciativa N-ATLaS.

La contribución técnica de esta ficha concreta es la exportación a ONNX con cuantización INT8 y metadatos compatibles con `sherpa-onnx`. El repositorio incluye el encoder y el decoder cuantizados por separado, junto con el vocabulario tiktoken multilingüe de Whisper en `tokens.txt`. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con acento nigeriano.
- Transcripción offline mediante `sherpa-onnx`, sin conexión a servicios externos.
- Inferencia en CPU y en GPUs de gama baja gracias a la cuantización INT8.
- Soporte del pipeline `automatic-speech-recognition` de Hugging Face (etiqueta declarada).
- No se documentan capacidades de traducción, diarización, detección de idioma, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripción local de reuniones y llamadas en inglés nigeriano: el modelo puede procesar audio grabado en entornos sin conectividad usando `sherpa-onnx-offline`, lo que resulta útil en oficinas con requisitos de privacidad o redes inestables.
- Subtitulado de contenido audiovisual nigeriano: permite generar transcripciones de vídeos, pódcast o material educativo con acento local, donde los modelos Whisper genéricos suelen degradar su precisión.
- Atención al cliente en centros de llamadas: integrado en un pipeline de ASR en tiempo casi real sobre CPU, puede transcribir conversaciones de soporte en inglés nigeriano para su posterior análisis o archivado.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en directo de clases, conferencias o reuniones celebradas en inglés nigeriano.
- Procesamiento por lotes en servidores modestos: al ocupar 0,4 GB en INT8, es viable desplegar varias instancias en una sola máquina para transcribir archivos de audio de forma asíncrona.
- Investigación lingüística y evaluación de ASR: sirve como referencia para medir el rendimiento de modelos ASR en variantes del inglés poco representadas, comparando transcripciones contra corpus anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en INT8 (el paquete completo ocupa 0,4 GB); puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de memoria es suficiente, y en la práctica el modelo está pensado para inferencia en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060 o superiores), aunque no es necesario disponer de GPU.
- Opciones de despliegue: `sherpa-onnx` (runtime principal documentado), con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx` y `tokens.txt`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `oselumese/ncair_nigerian_accented_english` | 244 M (Whisper Small, INT8) | No disponible (ventana estándar de Whisper) | Other (con límite de usuarios y atribución) | ONNX para sherpa-onnx |
| `NCAIR1/NigerianAccentedEnglish` (modelo base) | 244 M (Whisper Small) | No disponible | Other (misma licencia) | Pesos originales en Hugging Face |
| Whisper Small original de OpenAI | 244 M | 30 s de audio | MIT | Múltiples formatos (safetensors, ONNX, GGUF) |

La comparativa se limita a estos tres porque la información disponible no incluye otros modelos ASR específicos para inglés nigeriano. Frente al Whisper Small original, esta ficha ofrece el ajuste al acento nigeriano y el formato ONNX INT8 listo para `sherpa-onnx`, a cambio de una licencia más restrictiva.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia heredada impone atribución a Awarri Technologies y al Gobierno Federal de Nigeria, obliga a que las obras derivadas se publiquen en los mismos términos, exige el sufijo "Powered by Awarri." en derivados renombrados y limita el uso no comercial a 1.000 usuarios finales activos en una ventana móvil de 30 días. Superar ese umbral requiere licencia comercial.
- Jurisdicción: la licencia se rige por las leyes de la República Federal de Nigeria, lo que puede complicar su aplicación en otros países.
- Sesgos y cobertura: el modelo está especializado en inglés con acento nigeriano; su rendimiento en otras variantes del inglés o en otros idiomas no está documentado y previsiblemente será inferior.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso, con solapamiento de voces o con segmentos musicales; conviene validar en producción.
- Contexto de audio: no se documenta explícitamente la ventana máxima; se asume la estándar de Whisper (30 s por segmento), pero no está confirmado en la ficha.
- Metadatos escasos: el repositorio tiene 0 descargas y 0 likes, sin benchmarks publicados ni documentación de evaluación; el autor no ofrece garantías de calidad.
- Formato: al ser una exportación ONNX para `sherpa-onnx`, no es directamente cargable con las librerías estándar de `transformers` sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oselumese/ncair_nigerian_accented_english
- Modelo base: https://huggingface.co/NCAIR1/NigerianAccentedEnglish
- Repositorio de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
