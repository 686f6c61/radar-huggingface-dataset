# Suarify/kucing-tts-gary-0.2

## Resumen

Kucing TTS: Gary es un modelo de síntesis de voz en malayo desarrollado por Suarify, presentado como una voz andrógina con una frecuencia fundamental (F0) natural más alta dentro de la serie Kucing TTS. El modelo resuelve la generación de voz sintética en un formato extremadamente compacto: un único archivo ONNX de 8,46 MB que puede ejecutarse en un navegador (WebGPU o WASM) o en un único hilo de CPU en Node.js y Python.

Se distribuye bajo licencia Apache 2.0, con pesos cuantizados a int8 y constantes en fp16, y una arquitectura de decodificador compacto source-filter para voz en malayo. Su relevancia actual radica en la combinación de tamaño mínimo (aproximadamente 7,9 millones de pesos) y portabilidad multiplataforma, lo que permite integrar TTS en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter con front end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes) |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador compacto de tipo source-filter diseñado específicamente para voz en malayo. El front end de texto es un sistema G2P (grapheme-to-phoneme) basado en reglas, propiedad del proyecto Kucing TTS. El archivo ONNX ocupa 8.456.419 bytes (8,46 MB, 8,06 MiB) e incluye bases DFT generadas, pesos int8 y constantes fp16.

La versión 0.2 introduce un grafo compatible con WebGPU: elimina operaciones en float64 y acota los límites de corte int64. Los pesos no cambian respecto a la versión 0.1. No se dispone de información detallada sobre el conjunto de datos de entrenamiento, el número de tokens o el uso de técnicas de RLHF/DPO.

## Capacidades

- Síntesis de voz en malayo a 24 kHz, con salida en float32.
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python en un único hilo de CPU.
- Interfaz de uso sencilla: `Kucing.from_pretrained("Suarify/kucing-tts-gary-0.2")` en Python y `speak()` en JavaScript.
- Voz andrógina con F0 natural más alta dentro de la serie.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad.

## Casos de uso

- Integración de TTS en aplicaciones web: el modelo se ejecuta en el navegador con WebGPU o WASM, lo que permite generar voz en cliente sin enviar texto a un servidor, reduciendo latencia y preservando la privacidad.
- Asistentes de voz locales en malayo: al ejecutarse en un solo hilo de CPU en Node.js o Python, es adecuado para dispositivos con recursos limitados o entornos sin GPU.
- Automatización de avisos y notificaciones en malayo: la velocidad de aproximadamente 24 veces el tiempo real en CPU permite generar mensajes de audio en lote en pipelines de servidor.
- Prototipado rápido de interfaces conversacionales: su tamaño de 8,46 MB y su API minimalista facilitan la inclusión en demos y pruebas de concepto sin infraestructura dedicada.
- Sistemas embebidos y edge computing: el requisito de memoria reducido permite desplegar TTS en dispositivos con poca RAM.
- Educación y accesibilidad: generación de audio para contenidos en malayo dirigidos a personas con discapacidad visual, siempre que se indique que la voz es sintética.

## Benchmarks y rendimiento

Se han publicado mediciones con ASR large-v3 sobre 40 frases malayas reservadas, únicamente para la voz Gary:

| Metrica | Valor |
|---|---|
| CER medio | 24,97 % |
| CER mediana | 19,55 % |
| Velocidad en CPU (ONNX Runtime, un hilo) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |

Nota: la métrica es CER, no WER. La transcripción ASR es un proxy imperfecto de la escucha humana; el autor indica que el tono alto andrógino es más difícil para el ASR y recomienda la escucha como criterio principal de calidad. Las mediciones de velocidad se realizaron sobre Elena, no por voz individual.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo usa CPU o WebGPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en cualquier GPU compatible con WebGPU para la ruta de navegador.
- Cabe en cualquier equipo: el archivo ONNX ocupa 8,46 MB y el repositorio completo aproximadamente 8,7 MB.
- Opciones de despliegue: ONNX Runtime (Python, Node.js), navegador con WebGPU o WASM.
- Latencia y throughput estimados: aproximadamente 24x tiempo real en un hilo de CPU; aproximadamente 4,4x en navegador con WASM.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre modelos comparables de TTS en malayo de tamaño o características similares.

## Limitaciones y advertencias

- Calidad no de nivel de estudio; el autor lo indica explícitamente.
- Los nombres, acrónimos y préstamos del inglés pueden pronunciarse incorrectamente debido al G2P basado en reglas.
- No hay puntuación publicada de code-switching.
- El texto largo se divide en fragmentos, lo que puede alterar el ritmo de la locución.
- El CER medio de 24,97 % refleja una precisión limitada en la transcripción ASR, especialmente con el tono alto andrógino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "AS IS", sin garantía de ningún tipo ni cobertura de responsabilidad por parte de Suarify.
- Al tratarse de voz sintética, debe indicarse explícitamente al usuario cuando se utilice.
- Solo soporta malayo; no se documenta soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Atribución y términos: archivos `NOTICE` y `LICENSE` en el repositorio del modelo.
