# Suarify/kucing-tts-gita-0.2

## Resumen

Kucing TTS: Gita es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido como un único fichero ONNX cuantizado de 8,46 MB. Forma parte de la serie Kucing TTS, en la que cada voz se empaqueta por separado; Gita corresponde a una voz femenina descrita por el autor como suave y delicada. El modelo resuelve la generación de audio hablado en malayo en entornos con recursos muy limitados: está diseñado para ejecutarse en un navegador (WebGPU o WASM) o en un solo hilo de CPU en Node.js y Python.

Técnicamente es un decodificador compacto de tipo source-filter con unos 7,9 millones de pesos en int8, acompañado de un front-end G2P basado en reglas para el malayo. El repositorio completo ocupa unos 8,7 MB e incluye el modelo, el G2P, la configuración y el código de inferencia. Su relevancia actual radica en su huella mínima y en su licencia Apache 2.0, que permiten integrarlo en aplicaciones web y dispositivos sin GPU dedicada, aunque el propio autor advierte de que la calidad no está verificada con métricas objetivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto para voz en malayo, con front-end G2P basado en reglas |
| Parametros totales | ~7,9 M (7.795.388 pesos int8 contados del fichero ONNX liberado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se trocea en fragmentos) |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.461.467 bytes / 8,46 MB) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador source-filter compacto orientado a voz en malayo. El texto de entrada pasa por un front-end G2P (grafema a fonema) basado en reglas propio del proyecto, que incluye correcciones específicas para la palabra "setengah" (sin /h/ final) y para el anglicismo "confirmed" (pronunciado "kohn-firm"). La salida de audio es float32 a 24 kHz.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. La versión 0.2 no modifica los pesos respecto a la 0.1: los cambios se limitan al grafo ONNX, que se hace seguro para WebGPU eliminando operaciones float64 y acotando los límites de slice int64. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida de audio float32 a 24 kHz.
- Voz femenina suave y delicada (perfil "Gita" de la serie Kucing TTS).
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python en un solo hilo de CPU mediante ONNX Runtime.
- API de alto nivel en Python (`Kucing.from_pretrained`) y en JavaScript (`speak` de `@suarify/kucing-tts`).
- Front-end G2P basado en reglas con correcciones puntuales para malayo y algún préstamo del inglés.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de visión o audio de entrada.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones web en malayo: el modelo se ejecuta en el navegador con WebGPU o WASM y un fichero de 8,46 MB, por lo que puede cargarse sin infraestructura de servidor y sintetizar frases cortas como saludos o alertas.
- Asistentes de voz embebidos en dispositivos con CPU limitada: al funcionar en un solo hilo de CPU con ONNX Runtime y a unas 24 veces el tiempo real, es adecuado para sistemas con poca memoria y sin GPU.
- Generación de audio para contenidos educativos o de accesibilidad en malayo: permite convertir textos en voz para lectores de pantalla o material didáctico, troceando el texto largo en fragmentos.
- Integración en bots de mensajería en Node.js: la API `speak` devuelve un WAV directamente, lo que simplifica la respuesta de voz en servicios backend ligeros.
- Prototipado de interfaces conversacionales en malayo: el tamaño reducido y la licencia Apache 2.0 facilitan pruebas rápidas en entornos de desarrollo sin coste de infraestructura.
- Síntesis de voz en el cliente para aplicaciones de bajo consumo: al no requerir servidor, se reducen la latencia de red y los costes de cómputo en la nube, a cambio de una calidad no verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha medido CER para Gita y que no hay puntuación publicada; tampoco se han medido UTMOS ni pruebas de escucha humana.

Los únicos datos de rendimiento publicados son de velocidad, medidos sobre la voz Elena y no cronometrados por separado para Gita:

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hilo, ONNX Runtime) | ~24x tiempo real |
| Velocidad en navegador (WASM) | ~4,4x tiempo real |
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU y navegador, con un fichero ONNX de 8,46 MB.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en navegador con WebGPU, sin GPU dedicada concreta indicada.
- Cabe en cualquier GPU consumer y en CPU de un solo hilo; el repositorio completo ocupa unos 8,7 MB.
- Opciones de despliegue: ONNX Runtime en Python, Node.js (`@suarify/kucing-tts`), navegador con WebGPU o WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~24x tiempo real en un hilo de CPU con ONNX Runtime y ~4,4x en navegador con WASM (medidos sobre Elena, no por voz).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado datos de parámetros, contexto, rendimiento ni licencia de alternativas en la información disponible.

## Limitaciones y advertencias

- Calidad no verificada: el autor indica que no hay CER ni UTMOS publicados y recomienda escuchar el resultado antes de desplegarlo.
- No es calidad de estudio; la voz es sintética y debe indicarse como tal cuando se use.
- Los nombres propios, siglas y préstamos del inglés pueden pronunciarse mal debido al G2P basado en reglas; no hay puntuación publicada de code-switching.
- El texto largo se trocea en fragmentos, lo que puede alterar el ritmo de la locución.
- Solo soporta malayo (ms); no hay capacidades multilingües declaradas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; el autor remite a `NOTICE` y `LICENSE` para los términos.
- La versión 0.2 solo cambia el grafo ONNX (sin operaciones float64 y con límites de slice int64 acotados); los pesos son idénticos a la 0.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
