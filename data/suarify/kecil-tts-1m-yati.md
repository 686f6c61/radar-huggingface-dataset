# Suarify/kecil-tts-1m-yati

## Resumen

kecil-tts-1m-yati es un modelo de síntesis de voz (text-to-speech) en malayo de Malasia, desarrollado por Suarify. Se trata de una voz femenina sintética llamada Yati, construida sobre el modelo base Suarify/kecil-tts-yati-v0.5.0 y publicada en formato ONNX cuantizado para su uso con transformers.js y en navegador. El modelo resuelve la generación de voz en malayo con un presupuesto de tamaño extremadamente reducido: el archivo de pesos pesa 991.945 bytes (menos de 1 MB).

La propuesta es relevante por su enfoque en despliegue local y offline: una vez descargado, el modelo funciona sin conexión, con una red convolucional INT8 compacta que sustituye cuatro bloques acústicos del modelo original de 1,5 MB. El modelo no requiere grabación de referencia, vector de hablante ni profesor en inferencia; la configuración de consonantes fuertes (C = 1,6) está integrada directamente en el grafo de la voz.

El modelo está orientado a aplicaciones ligeras de TTS en malayo, como demos web, asistentes embebidos y prototipos de bajo consumo, y se distribuye bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional compacta INT8 (decodificador de voz sobre estados ocultos del modelo base) |
| Parametros totales | No disponible (presupuesto de modelo de ~1 MB; el tamaño del archivo ONNX cuantizado es de 991.945 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (ms) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX cuantizado (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un decodificador de voz de tipo red convolucional compacta cuantizada a INT8. Según la model card, el decodificador v2 se entrenó sobre estados ocultos del modelo Yati de 1,5 MB correspondiente, y sustituye cuatro bloques acústicos del modelo original. Se conservan el timing, el tono, el generador de forma de onda y el énfasis en consonantes del modelo profesor.

La inferencia no necesita grabación de referencia, vector de hablante ni modelo profesor. La configuración de consonantes fuertes C (1,6) está incorporada directamente en el grafo de la voz. El presupuesto de modelo excluye el frontend compartido y el runtime. La salida es una forma de onda mono a 24 kHz en float32, y las entradas son `input_ids` (int64, forma [1, tokens]) y `speed` (float32, forma [1]).

## Capacidades

- Síntesis de voz (text-to-speech) en malayo de Malasia con voz femenina sintética (Yati).
- Generación de forma de onda mono a 24 kHz en float32.
- Control de velocidad mediante la entrada `speed`.
- Funcionamiento offline una vez descargado el modelo.
- Ejecución en navegador mediante transformers.js y paquete npm `@suarify/kecil-tts-1m`.
- Integración con el frontend Malay Kecil (estrés desactivado, r preservada, diptongos con glide y a final) y phoneme IDs con un cero en cada extremo.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Demos web de TTS en navegador: el modelo funciona con transformers.js y el paquete npm, por lo que puede integrarse en una página web para generar voz en malayo sin servidor, aprovechando su tamaño inferior a 1 MB.
- Asistentes de voz embebidos de bajo consumo: al caber en menos de 1 MB, es adecuado para dispositivos con memoria limitada que necesiten anuncios o respuestas habladas en malayo.
- Atención al cliente automatizada en malayo: puede generar mensajes pregrabados dinámicamente (saludos, avisos de grabación de llamadas) con la voz Yati, como muestran los ejemplos de la model card.
- Avisos y notificaciones de reparto: frases como "Rider kami tak jumpa rumah puan" pueden sintetizarse en el momento para aplicaciones de logística o mensajería.
- Prototipado rápido de interfaces de voz: gracias a la licencia CC BY 4.0 y al formato ONNX, permite experimentar con TTS en malayo sin infraestructura GPU.
- Aplicaciones offline en kioscos o terminales: el modelo funciona sin conexión tras la descarga, lo que facilita su uso en entornos sin red.
- Generación de contenido de audio sintético para pruebas: útil para crear muestras de voz en malayo en pipelines de test o validación de sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del archivo (991.945 bytes en ONNX INT8), la huella de memoria es mínima y compatible con CPU.
- GPU recomendadas: no disponible; no se requieren GPU para la inferencia según el enfoque de despliegue descrito.
- Compatibilidad con GPU de consumo: no disponible; el modelo está pensado para ejecución en CPU y navegador.
- Opciones de despliegue: transformers.js (navegador), paquete npm `@suarify/kecil-tts-1m`, loader de Python `kecil_tts` (`KecilTTS.from_pretrained`), y ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna del propio autor, existe el modelo base Suarify/kecil-tts-yati-v0.5.0 (1,5 MB) y las voces originales de 8 MB en el repositorio suarify/kecil-tts-js, pero no se dispone de métricas comparativas publicadas.

## Limitaciones y advertencias

- Es voz sintética en malayo de Malasia; la model card recomienda divulgar que la voz es sintética cuando se utilice.
- Se recomienda verificar de oído nombres propios, palabras en inglés y cantidades, lo que indica posibles errores en esos casos.
- El modelo solo soporta malayo de Malasia (ms); no hay soporte multilingüe declarado.
- El presupuesto de modelo excluye el frontend compartido y el runtime, por lo que el tamaño total de despliegue es mayor que el archivo de pesos.
- La licencia CC BY 4.0 exige atribución; deben consultarse NOTICE y LICENSE para los términos exactos.
- No se han publicado benchmarks, por lo que no hay métricas objetivas de calidad.
- El modelo requiere phoneme IDs con un cero en cada extremo y un frontend específico (Malay Kecil con estrés desactivado, r preservada, diptongos con glide y a final), lo que añade dependencias de preprocesado.
- La versión anterior del modelo permanece disponible para reproducibilidad, pero la v2 cambia el decodificador y puede requerir refrescar la caché de modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-yati
- Modelo base: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
- Versión anterior: https://huggingface.co/Suarify/kecil-tts-1m-yati/tree/f28300d81314bf5a9c0a8b31dc4e9d01612f99d3
