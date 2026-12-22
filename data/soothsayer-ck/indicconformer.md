# Soothsayer-CK/indicconformer

## Resumen

IndicConformer es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por AI4Bharat y redistribuido en este repositorio por Soothsayer-CK para su uso en el proyecto Soothsayer Saga. Cubre doce idiomas de la India y alrededores (assamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, panyabí, tamil, telugu y urdu), con un modelo independiente por idioma en lugar de un único modelo multilingüe.

El repositorio ofrece dos formatos de despliegue: ficheros GGUF cuantizados a Q8_0 (0,15 GB por idioma) y modelos ONNX int8 (0,19 GB por idioma) con el preprocesado de audio integrado, pensados para CPU sin AVX2. Esta doble distribución lo hace relevante para entornos con recursos limitados donde se necesita transcripción en lenguas indias sin depender de infraestructura GPU.

La arquitectura subyacente es Conformer, según indica el nombre del modelo y su procedencia del repositorio IndicConformerASR de AI4Bharat. No se dispone de detalles sobre el número de parámetros, los datos de entrenamiento ni el rendimiento en benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (según nombre y procedencia; detalles no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0; ONNX int8 (pesos redondeados a 7 bits por canal, algunas capas en float16) |
| Idiomas soportados | assamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, panyabí, tamil, telugu y urdu (un modelo por idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF y ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Conformer, una combinación de bloques de atención y convoluciones diseñada para tareas de reconocimiento de voz. Los pesos proceden de los checkpoints NeMo publicados por AI4Bharat, según indica la model card del repositorio. La conversión a GGUF se realizó cuantizando a Q8_0, mientras que la exportación a ONNX aplicó una cuantización int8 con pesos redondeados a 7 bits por canal y algunas capas mantenidas en float16, además de integrar la preparación de audio para aceptar directamente muestras a 16 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas específicas más allá de lo descrito. Tampoco hay versión ONNX para assamés.

## Capacidades

- Reconocimiento automático del habla en doce idiomas indios, con un modelo dedicado por idioma.
- Entrada de audio a 16 kHz en la versión ONNX (preprocesado integrado).
- Ejecución en CPU sin AVX2 mediante la versión ONNX int8.
- Despliegue mediante GGUF Q8_0 en entornos compatibles con ese formato.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, tool calling ni razonamiento multietapa.

## Casos de uso

- Transcripción de audio en hindi o bengalí en servidores sin GPU: la versión ONNX int8 de 0,19 GB se ejecuta en CPU sin AVX2, lo que permite desplegar transcripción en máquinas modestas.
- Subtitulado de contenido en lenguas indias: cada modelo por idioma procesa audio a 16 kHz y genera transcripciones para vídeo o podcast en tamil, telugu, maratí, etc.
- Atención al cliente en centros de llamadas regionales: la ligereza de los modelos (0,15 GB en GGUF) permite instanciar varios idiomas en paralelo en un mismo servidor.
- Archivado y búsqueda de grabaciones: transcripción por lotes de audio histórico en nepalí, panyabí o urdu para indexar y buscar contenido.
- Integración en aplicaciones móviles o embebidas: el tamaño reducido de los ficheros GGUF Q8_0 facilita su empaquetado en dispositivos con memoria limitada.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en comunidades lingüísticas indias.
- Evaluación comparativa de ASR: como referencia ligera para medir calidad de transcripción en lenguas de bajos recursos frente a modelos multilingües más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la versión ONNX int8 (diseñada para CPU); la versión GGUF Q8_0 ocupa 0,15 GB por idioma en disco y puede ejecutarse en CPU o GPU según el runtime.
- GPU recomendadas: no disponible; el modelo está orientado a CPU.
- Cabe en cualquier GPU consumer y en CPU sin AVX2 (versión ONNX).
- Opciones de despliegue: runtime ONNX para los ficheros `.onnx`; runtime compatible con GGUF para los ficheros `.gguf`. No se especifican herramientas concretas como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Tamaño por idioma | Formatos | Licencia |
|---|---|---|---|---|
| IndicConformer (este repo) | 12 idiomas indios | 0,15 GB (GGUF Q8_0) / 0,19 GB (ONNX int8) | GGUF, ONNX | MIT |
| Whisper (OpenAI) | Multilingüe (~99 idiomas) | Desde ~75 MB (tiny) a ~3 GB (large) | Safetensors, GGUF, ONNX | MIT |
| IndicWav2Vec (AI4Bharat) | Lenguas indias | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar numéricamente con Whisper ni con IndicWav2Vec en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una redistribución no oficial: AI4Bharat no respalda esta copia, según la propia model card.
- No existe versión ONNX para assamés.
- Un modelo por idioma implica que no hay detección automática de idioma; el usuario debe seleccionar el fichero correcto.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o duración de audio.
- La licencia MIT permite uso comercial, pero conviene verificar los términos del proyecto original de AI4Bharat.
- No hay información sobre calidad de transcripción, puntuación ni manejo de ruido de fondo.
- Los recuentos de descargas (321) y likes (0) indican una adopción muy limitada; no hay evidencia de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Soothsayer-CK/indicconformer
- Repositorio original de AI4Bharat: https://github.com/AI4Bharat/IndicConformerASR
