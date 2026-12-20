# Zhu-FaceOnLive/Chotu-TTS-v0.3

## Resumen

Chotu-TTS v0.3 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Zhu-FaceOnLive, empaquetado como un único grafo ONNX de 0,99 MB en cuantización int8. Su propuesta principal es convertir texto en audio de 24 kHz con latencia muy baja (unos 5 ms hasta el primer fragmento) sobre un único núcleo de CPU, sin GPU ni vocoder externo, lo que lo hace apto para despliegue en navegador (WASM), aplicaciones móviles o placas Linux de gama baja.

El modelo integra en un solo archivo el modelo acústico y el vocoder, y admite streaming bidireccional: el texto puede llegar palabra a palabra (por ejemplo, desde la salida de un LLM) mientras el audio ya se está reproduciendo. Incluye 8 voces predefinidas de inglés estadounidense y británico, representadas como vectores de 896 bytes que pueden mezclarse entre sí para generar voces nuevas.

Su relevancia actual radica en el nicho de agentes de voz en el edge: frente a sistemas TTS de mayor tamaño que requieren GPU o servicios en la nube, Chotu-TTS v0.3 ofrece un consumo mínimo de recursos con licencia Apache-2.0 que permite uso comercial. La información pública disponible es limitada (0 descargas, 1 like en el momento de la consulta), por lo que varios detalles técnicos no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX único con modelo acústico y vocoder integrados) |
| Parametros totales | No disponible (tamaño del archivo cuantizado: 0,99 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (streaming de texto y audio; no se especifica ventana) |
| Tipos de cuantizacion | int8 (variantes `int8_all`, `int8_mm`) y fp32 |
| Idiomas soportados | Inglés (variantes US y UK) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Frecuencia de muestreo de salida: 24 kHz, mono, float32. Voces: 8 predefinidas (prefijos `af_*`, `am_*`, `bf_*`, `bm_*`), cada una un vector de 896 bytes combinable por pesos.

## Arquitectura y entrenamiento

El modelo se distribuye como un único grafo ONNX que combina el modelo acústico y el vocoder, lo que elimina la necesidad de un vocoder separado y reduce la huella a 0,99 MB en cuantización int8. La model card no detalla la arquitectura interna (tipo de red, capas, mecanismo de atención) ni el proceso de entrenamiento: no se especifican número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el streaming bidireccional: el modelo acepta texto de forma incremental (por ejemplo, piezas de texto generadas por un LLM) manteniendo un estado continuo entre fragmentos para evitar discontinuidades, y devuelve audio por fragmentos de unos pocos cientos de milisegundos. El pipeline de texto a fonemas utiliza spaCy (modelo inglés de 13 MB), `misaki`, `num2words`, `phonemizer-fork` y `espeakng-loader`. Las voces británicas aplican automáticamente pronunciación británica.

## Capacidades

- Síntesis de voz en inglés (US y UK) a 24 kHz, mono, con salida en WAV o array NumPy float32.
- Streaming de audio: generación por fragmentos con latencia de primer fragmento de aproximadamente 5 ms.
- Streaming de texto de entrada: `stream_text` acepta un iterador de piezas de texto y comienza a hablar tras las primeras palabras, manteniendo estado continuo.
- 8 voces integradas y mezcla arbitraria de voces mediante pesos (por ejemplo, `{"af_heart": 0.6, "am_adam": 0.4}`).
- Ejecución en CPU (un núcleo) y en navegador vía WASM; también expone un contrato ONNX crudo para C++, Rust, Swift, Kotlin o Go.
- Servidor compatible con OpenAI SDK para integración como endpoint TTS.
- Interfaz de línea de comandos incluida en el repositorio.
- No dispone de capacidades de visión, audio de entrada, tool calling ni razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Agentes de voz en el edge: el modelo se ejecuta en un núcleo de CPU con 0,99 MB de pesos, por lo que puede integrarse en placas Linux de gama baja o microcontroladores con Linux para asistentes locales sin conexión a la nube.
- Lectura en tiempo real de salida de LLM: mediante `stream_text`, el TTS comienza a hablar tras las primeras palabras de la respuesta del LLM mientras este sigue generando, reduciendo la latencia percibida en asistentes conversacionales.
- Aplicaciones web offline: al ejecutarse en WASM dentro del navegador, permite funcionalidades de lectura en voz alta sin servidor ni envío de texto a terceros, útil en aplicaciones de accesibilidad.
- Integración en pipelines existentes compatibles con OpenAI: el servidor incluido expone una API compatible con el SDK de OpenAI, lo que facilita sustituir servicios TTS en la nube por una instancia local en despliegues con requisitos de privacidad.
- Sistemas de notificación y avisos en dispositivos embebidos: la huella mínima y el bajo consumo permiten generar avisos hablados en dispositivos con recursos restringidos (electrodomésticos, terminales de punto de venta, señalización).
- Prototipado de voces personalizadas: la mezcla de los 8 vectores de voz permite generar timbres intermedios para demos y pruebas de producto sin entrenar un modelo nuevo.
- Integración en aplicaciones móviles nativas: el contrato ONNX crudo permite invocar el modelo desde Swift o Kotlin con ONNX Runtime, sin dependencias de Python en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento declarados en la model card son operativos: aproximadamente 100 veces más rápido que tiempo real en un núcleo de portátil, con un primer fragmento de audio listo en unos 5 ms. No se proporcionan métricas de calidad (MOS, WER, similitud de hablante) ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- CPU: funciona en un único núcleo; el autor indica que un hilo suele ser más rápido que varios para un modelo de este tamaño (`threads=1` por defecto).
- Memoria: los pesos cuantizados ocupan 0,99 MB; el pipeline completo de texto a fonemas añade un modelo spaCy de 13 MB.
- GPU recomendadas: no aplica; no se documenta soporte ni beneficio de GPU.
- Compatibilidad con GPU de consumo: no aplica (no requiere GPU).
- Opciones de despliegue: ONNX Runtime (Python), WASM en navegador, servidor compatible con OpenAI SDK incluido en el repositorio, CLI, y contrato ONNX crudo para C++, Rust, Swift, Kotlin, Go. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- Latencia y throughput: aproximadamente 5 ms hasta el primer fragmento y unas 100 veces más rápido que tiempo real en un núcleo de portátil, según el autor.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos TTS en la información disponible. Como referencia estructural (sin datos de rendimiento comparables en esta ficha):

| Modelo | Tipo | Tamaño | Licencia | Ejecución en CPU/edge |
|---|---|---|---|---|
| Chotu-TTS v0.3 | TTS ONNX, streaming | 0,99 MB (int8) | Apache-2.0 | Sí, un núcleo de CPU / WASM |
| Piper | TTS ONNX | No disponible en esta ficha | No disponible en esta ficha | Sí |
| Kokoro | TTS | No disponible en esta ficha | No disponible en esta ficha | Parcial |
| Coqui TTS (XTTS) | TTS multi-hablante | No disponible en esta ficha | No disponible en esta ficha | No orientado a edge |

La comparación de rendimiento y calidad entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (US y UK); no hay soporte documentado de otros idiomas.
- No se documentan sesgos del modelo ni evaluación de calidad (MOS, inteligibilidad, naturalidad).
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero no hay datos sobre errores de pronunciación en palabras fuera del vocabulario o nombres propios.
- La model card está truncada en la información disponible; no se documentan limitaciones conocidas, restricciones de uso ni advertencias de producción.
- El repositorio muestra 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente o poco validado por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de las dependencias del pipeline (spaCy, espeak-ng, misaki, phonemizer-fork) para su caso concreto.
- La instalación evita `misaki[en]` para no arrastrar PyTorch (unos 2 GB); conviene revisar las dependencias antes de desplegar en entornos con restricciones de tamaño.
- No hay información sobre estabilidad en producción, latencia bajo carga concurrente ni comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3
- Demo en navegador (Space): https://huggingface.co/spaces/Zhu-FaceOnLive/Chotu-TTS
- Script principal `chotu_tts.py`: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/blob/main/chotu_tts.py
- Ejemplo de reproducción en streaming: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/blob/main/examples/stream_playback.py
- Vídeo de demostración: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/resolve/main/demo.mp4
