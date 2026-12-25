# Suarify/kapas-kamarul-0.1

## Resumen

Kapas Kamarul 0.1 es un modelo de texto a voz (TTS) en bahasa malasia desarrollado por Suarify, publicado en Hugging Face bajo el identificador `Suarify/kapas-kamarul-0.1`. Se trata de una variante de voz masculina derivada del modelo Katijah (mismos pesos), con un desplazamiento de tono de 4 semitonos hacia abajo aplicado en tiempo de ejecución. El modelo se basa en la arquitectura VITS de Piper y toma como referencia el checkpoint `csukuangfj/vits-piper-id_ID-news_tts-medium`.

Su relevancia radica en su huella extremadamente reducida: 513.131 parámetros y apenas 550.383 bytes de pesos, lo que permite inferencia en dispositivos con recursos muy limitados. El modelo acepta secuencias de identificadores de fonemas generadas por el frontend `espeak-ng -v ms` y produce audio a 22.050 Hz. Está orientado a aplicaciones embebidas o de bajo coste que necesiten síntesis de voz en malayo con una única voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto a voz extremo a extremo, estilo Piper) |
| Parametros totales | 513.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por fonemas, sin ventana de contexto) |
| Tipos de cuantizacion | híbrida: duración en fp16, acústico y decodificador en int8 por tensor |
| Idiomas soportados | malayo (ms) |
| Licencia | MIT (pesos); runtime sanoTTS MIT; herramientas bajo sus propias licencias |
| Formato de pesos | `roota.raw-mixed.v1` (raw con `manifest.json` de offsets, shapes y escalas); tags de repo: ONNX, Piper |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un esquema de síntesis neuronal extremo a extremo que combina un codificador de texto, un predictor de duración, un módulo de flujo normalizador y un decodificador de waveform. Hereda la estructura de Piper (VITS) del checkpoint base `csukuangfj/vits-piper-id_ID-news_tts-medium`, adaptado al idioma malayo mediante el frontend de fonemas de `espeak-ng -v ms`.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o pasos, ni sobre el uso de técnicas de ajuste como RLHF o DPO. La model card indica explícitamente que Kamarul comparte los pesos entrenados con Katijah y que la diferencia de voz masculina se obtiene mediante un postprocesado de tono en tiempo de ejecución (4 semitonos más grave), no mediante un entrenamiento separado.

## Capacidades

- Síntesis de voz (texto a waveform) en bahasa malasia a partir de identificadores de fonemas Piper.
- Frontend de fonemas `espeak-ng -v ms` incluido para convertir texto en identificadores de fonemas.
- Salida de audio a 22.050 Hz.
- Voz única (masculina, variante de tono de Katijah).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo).
- No soporta visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada exclusivamente al malayo.

## Casos de uso

- Sistemas embebidos de aviso por voz: con 550 KB de pesos y 513k parámetros, el modelo cabe en microcontroladores o dispositivos IoT que necesiten anuncios hablados en malayo sin conexión.
- Aplicaciones móviles offline de accesibilidad: lectura de texto en pantalla para usuarios con discapacidad visual en Malasia, sin depender de servicios en la nube.
- Automatización de interfaz de voz en kioscos: síntesis de mensajes cortos y predefinidos en entornos con recursos de cómputo muy limitados.
- Prototipado rápido de asistentes de voz en malayo: al requerir un runtime mínimo y licencia MIT, sirve para validar flujos de TTS antes de escalar a modelos de mayor calidad.
- Generación de locuciones para contenido educativo o noticias breves: el modelo base está orientado a estilo noticias (`news_tts`), adecuado para leer titulares o párrafos cortos.
- Pruebas de integración en pipelines de CI/CD: su tamaño reducido permite incluirlo en tests automatizados de audio sin coste significativo de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; los pesos ocupan 550.383 bytes y el modelo completo ronda los 0,1 GB de repositorio.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer y en dispositivos de muy bajos recursos (microcontroladores, Raspberry Pi, móviles).
- Opciones de despliegue: runtime sanoTTS (librería declarada), formatos Piper/ONNX según los tags del repositorio; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kapas Kamarul 0.1 | 513.131 | malayo (ms) | no aplica | MIT | Hugging Face (Suarify) |
| vits-piper-id_ID-news_tts-medium (base) | no disponible | indonesio (id) | no aplica | no disponible | Hugging Face (csukuangfj) |
| Katijah (variante de origen) | 513.131 (mismos pesos) | malayo (ms) | no aplica | MIT | no disponible en la información |

La comparativa con otros modelos TTS en malayo de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Voz única y únicamente en malayo; no hay soporte multilingüe.
- El texto largo debe dividirse en frases; no gestiona párrafos extensos de forma directa.
- Los números y abreviaturas deben escribirse como palabras antes de la síntesis.
- La calidad está limitada por el presupuesto de 513k parámetros; no alcanza naturalidad humana.
- Kamarul es una variante con desplazamiento de tono de los mismos pesos entrenados, no un modelo entrenado por separado; la diferencia de voz es un postprocesado.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí puede haber errores de pronunciación derivados del frontend de fonemas.
- Licencia MIT para los pesos; el runtime y las herramientas tienen sus propias condiciones que deben revisarse para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kapas-kamarul-0.1
- Modelo base: https://huggingface.co/csukuangfj/vits-piper-id_ID-news_tts-medium
