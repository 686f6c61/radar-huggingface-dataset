# SokaAudio/soka-voice-pack

## Resumen

Soka Audio voice pack es un paquete de ficheros de inferencia en formato ONNX (aproximadamente 0,3 GB) que la aplicación Soka Audio descarga para funcionar en modo offline. No es un modelo entrenado desde cero, sino una conversión y cuantización de varios componentes de terceros: los grafos de VieNeu-TTS v3 Turbo (síntesis de voz) y MOSS-Audio-Tokenizer-Nano (tokenizador de audio), junto con el diccionario de conversión grafema-fonema sea-g2p.

El paquete está pensado para ejecutar síntesis de voz en local sin conexión, empaquetando en un único repositorio todos los artefactos que la aplicación necesita para leer texto en voz alta. La licencia Apache-2.0 se hereda de los proyectos originales, que se acreditan explícitamente en el README y en el fichero NOTICE.

Su relevancia es práctica: facilita el despliegue de TTS en dispositivos con recursos limitados mediante grafos ONNX cuantizados, evitando dependencias de frameworks pesados y permitiendo su integración en aplicaciones de escritorio o móviles. La información pública disponible es escasa (sin pipeline declarado, sin idiomas declarados y sin métricas de benchmarks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos ONNX convertidos y cuantizados a partir de VieNeu-TTS v3 Turbo y MOSS-Audio-Tokenizer-Nano (detalles de arquitectura interna no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion aplicada en la conversion a ONNX (tipos concretos no disponibles) |
| Idiomas soportados | no disponible (el diccionario sea-g2p sugiere soporte para lenguas del sudeste asiatico, sin confirmar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos cuantizados) |

## Arquitectura y entrenamiento

El paquete no describe un entrenamiento propio: los grafos se han convertido y cuantizado a partir de los modelos originales. VieNeu-TTS v3 Turbo es un modelo de síntesis de voz (text-to-speech) y MOSS-Audio-Tokenizer-Nano es un tokenizador de audio; el diccionario sea-g2p aporta la conversión de grafemas a fonemas necesaria para el pipeline de TTS.

El manifiesto `vieneu-turbo-1/manifest.json` enumera todos los ficheros que componen el paquete. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la cuantización de los grafos ONNX.

## Capacidades

- Síntesis de voz (text-to-speech) offline mediante VieNeu-TTS v3 Turbo.
- Tokenización de audio mediante MOSS-Audio-Tokenizer-Nano.
- Conversión grafema-fonema mediante el diccionario sea-g2p.
- Ejecución local sin conexión a través de grafos ONNX cuantizados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no declaradas).
- Modo thinking, visión o audio de entrada: no disponible (el paquete es de audio de salida/TTS).

## Casos de uso

- Lectura en voz alta offline en aplicaciones de escritorio: la app Soka Audio descarga el paquete y usa los grafos ONNX para sintetizar voz sin conexión, lo que resulta adecuado porque todos los artefactos están empaquetados y cuantizados para reducir el tamaño (0,3 GB).
- Integración en aplicaciones móviles o embebidas: al estar en ONNX, los grafos pueden ejecutarse con runtimes ligeros (ONNX Runtime) en dispositivos con recursos limitados, sin necesidad de GPU dedicada.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en local para lectores de pantalla, aprovechando que el paquete no requiere red.
- Asistentes de voz sin conexión: pipelines de TTS para asistentes que deben funcionar en entornos aislados o con privacidad estricta, donde no se permite enviar texto a servicios en la nube.
- Preprocesado fonético para pipelines de audio: el diccionario sea-g2p puede usarse para generar transcripciones fonéticas en lenguas del sudeste asiático antes de alimentar el sintetizador.
- Prototipado y evaluación de TTS: investigadores pueden cargar los grafos ONNX para comparar la calidad de VieNeu-TTS v3 Turbo cuantizado frente a los modelos originales en un entorno reproducible.
- Distribución de actualizaciones de voz: el manifiesto `manifest.json` permite a la aplicación verificar y descargar versiones concretas del paquete de voz de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere que la inferencia en CPU es viable con ONNX Runtime.
- GPU recomendadas: no disponible. Al ser grafos ONNX cuantizados, deberían poder ejecutarse en CPU y en GPU consumer mediante ONNX Runtime o TensorRT, aunque no hay datos publicados.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 0,3 GB, pero no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (formato nativo del paquete). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Soka Audio voice pack | Paquete TTS ONNX cuantizado | no disponible | no disponible | Apache-2.0 | ONNX |
| VieNeu-TTS v3 Turbo (original) | Modelo TTS | no disponible | no disponible | no disponible | no disponible |
| MOSS-Audio-Tokenizer-Nano (original) | Tokenizador de audio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo original: es una conversión y cuantización de modelos de terceros, por lo que la calidad final depende de los modelos fuente y del proceso de cuantización.
- No se declaran idiomas soportados; el uso en castellano no está confirmado y probablemente no esté cubierto por el diccionario sea-g2p.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto, ya que el paquete no es un modelo generativo de texto.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones y el fichero NOTICE con los créditos a VieNeu-TTS, MOSS-Audio-Tokenizer y sea-g2p.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documentan requisitos de hardware, latencia ni calidad subjetiva de la voz sintetizada.
- El pipeline no está declarado en Hugging Face, lo que dificulta su descubrimiento y uso automatizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SokaAudio/soka-voice-pack
- VieNeu-TTS v3 Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- MOSS-Audio-Tokenizer-Nano: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Diccionario sea-g2p: https://github.com/pnnbao97/sea-g2p
