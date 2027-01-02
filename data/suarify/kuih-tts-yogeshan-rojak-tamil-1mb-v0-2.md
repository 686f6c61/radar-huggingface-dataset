# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2

## Resumen
Kuih TTS Yogeshan Rojak Tamil 1 MB v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que genera una voz masculina en un único fichero ONNX de 985 KB, con salida mono a 24 kHz y ejecución en CPU. Está diseñado para马来西亚 inglés, malayo, mandarín y sus mezclas (rojak), con soporte experimental de tamil. Su relevancia radica en el reducido tamaño del modelo y su capacidad de funcionar sin GPU, lo que lo hace apto para entornos con recursos muy limitados.

El modelo forma parte de la familia Kuih TTS y comparte la componente de audio (0,57 M pesos) con la voz Yogesh 1 MB, mientras que la componente de texto (0,52 M pesos) se ha entrenado para replicar el timing, pitch y características de la versión de 9 MB. Los pesos se empaquetan a 8 bits en la parte de audio y mayoritariamente a 4 bits en la de texto, descomprimiéndose al cargar el fichero. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componentes separadas de texto y audio sobre ONNX) |
| Parametros totales | 1,09 M (0,57 M audio + 0,52 M texto) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo TTS por líneas) |
| Tipos de cuantizacion | 8 bits (audio) y mayoritariamente 4 bits (texto), empaquetados en el fichero ONNX |
| Idiomas soportados | en (inglés malasio), ms (malayo), zh (mandarín), ta (tamil experimental) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero único de 985 KB) |

## Arquitectura y entrenamiento
Se trata de un modelo TTS compuesto por dos partes diferenciadas: una componente de audio de 0,57 M de pesos, heredada sin cambios de la voz Yogesh 1 MB, y una componente de texto de 0,52 M de pesos. La parte de texto aprendió el timing, el pitch y las características de la versión de 9 MB a partir de 1.700 líneas de entrenamiento. Los pesos se empaquetan a 8 bits en la parte de audio y mayoritariamente a 4 bits en la parte de texto, y se desempaquetan una sola vez al cargar el fichero.

La entrada del modelo son `input_ids` en formato int64 de dimensión [1,T], correspondientes a los IDs del vocabulario Kokoro v1.1 generados por el frontend incluido. Además acepta los parámetros `speed` (float32, 1 normal, >1 más rápido), `pitch` (float32 en semitonos, por defecto 0) y `range` (float32, movimiento de pitch: 1 normal, 0,5 más plano, 1,5 más vivo). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Síntesis de voz masculina en inglés malasio, malayo y mandarín, incluyendo mezclas de idiomas (rojak).
- Soporte experimental de tamil.
- Control de velocidad, tono (pitch en semitonos) y rango de movimiento de pitch.
- Salida de audio mono a 24 kHz.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No se dispone de información sobre soporte de tool calling, agentes, visión u otras capacidades adicionales.

## Casos de uso
- Atención al cliente automatizada en Malasia: el modelo puede generar respuestas habladas en inglés malasio, malayo o mezclas rojak para chats de voz o sistemas de respuesta telefónica, gracias a su reducido tamaño y ejecución en CPU.
- Asistentes de voz embebidos: al ocupar menos de 1 MB en disco y ejecutarse en CPU, puede integrarse en dispositivos con recursos limitados como routers, Raspberry Pi o sistemas IoT para generar avisos hablados.
- Aplicaciones de mensajería con text-to-speech en servidores modestos: permite convertir notificaciones o mensajes de texto en audio sin depender de GPUs.
- Generación de audio para contenidos multilingües informales: útil para crear anuncios, avisos o contenido en malayo, mandarín y mezclas rojak para comercios locales.
- Prototipado rápido de interfaces de voz: el modelo se carga y ejecuta en CPU, lo que facilita ciclos de desarrollo rápidos para aplicaciones de accesibilidad o lectura de texto.
- Pipelines de síntesis en entornos con prioridad de latencia y ahorro energético: su velocidad de 27x tiempo real en un hilo de CPU (Ryzen 7 7730U) permite generar audio en tiempo casi real sin aceleración hardware.

## Benchmarks y rendimiento
Los resultados publicados por el autor sobre 83 líneas no usadas en entrenamiento (60 con tamil y 23 sin tamil) son los siguientes:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,28 | 3,29 | 3,26 | 2,39 |
| Error de caracteres ASR sin tamil (media) | 6,1% | 5,6% | 5,8% | 8,3% |
| Error de caracteres ASR con tamil (media) | 35,2% | 34,1% | 35,9% | 39,9% |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 59x tiempo real | 27x | 20x | no ejecutado |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |

El autor advierte que el reconocedor de voz no es fiable para tamil, por lo que la fila de tamil es solo orientativa, y que UTMOS mide calidad de sonido, no acento ni tonos. Las puntuaciones dependen de las líneas de test, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware
- VRAM estimada: no aplica, el modelo está diseñado para ejecutarse en CPU; no requiere GPU.
- GPU recomendadas: no disponibles ni necesarias; no se especifican modelos de GPU porque el modelo no usa aceleración gráfica.
- Cabe en GPU consumer: sí, aunque no es necesario; el fichero ONNX ocupa 985 KB.
- Opciones de despliegue: ONNX Runtime con Python (`onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27x tiempo real en un hilo de CPU (Ryzen 7 7730U); la versión 1 MB Fast 0.2 alcanza 59x en el mismo hardware. La velocidad en navegador no está medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yogeshan Rojak Tamil 1 MB v0.2 | 1,09 M | no aplica | UTMOS 3,29; ASR 5,6% (sin tamil); 27x RT | Apache-2.0 | Hugging Face |
| Kuih TTS Yogeshan Rojak Tamil 1 MB Fast 0.2 | no disponible (mismo tamaño de fichero) | no aplica | UTMOS 3,28; ASR 6,1% (sin tamil); 59x RT | Apache-2.0 | Hugging Face |
| Kuih TTS Yogeshan Rojak Tamil 9 MB v0.1 | no disponible (fichero de 9,3 MB) | no aplica | UTMOS 3,26; ASR 5,8% (sin tamil); 20x RT | Apache-2.0 | Hugging Face |
| Kuih TTS Yogesh Rojak 1 MB v0.2 | 0,57 M (solo audio) | no aplica | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Tamil experimental: no es fiable según el propio autor; se recomienda que un hablante nativo revise las líneas o usar la versión de 9 MB.
- La componente de audio es compartida con la voz Yogesh, por lo que ambas voces pueden sonar parecidas.
- Algunas expresiones de jerga (slang) pueden pronunciarse incorrectamente.
- Riesgo de alucinación no aplica directamente (modelo TTS), pero la fidelidad de la síntesis depende de la calidad del frontend y de la lista de líneas.
- Sesgos conocidos: no se dispone de información publicada.
- Restricciones de licencia: Apache-2.0, libre para uso comercial y no comercial, salvo donde exista una licencia upstream indicada en el frontmatter de la model card; sin garantía de ningún tipo.
- La velocidad en navegador no ha sido medida; el código de runtime y los pesos se distribuyen sin garantía.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2
- Versión Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2
- Versión 9 MB: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Voz base Yogesh 1 MB: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2/resolve/main/samples/
