# vuhoanhuy/ZeroTTS

## Resumen

ZeroTTS es un modelo de síntesis de voz (text-to-speech) zero-shot especializado en vietnamita, publicado por el usuario vuhoanhuy en Hugging Face con licencia MIT. Resuelve el problema de la clonación de voz y la síntesis natural de calidad en vietnamita sin necesidad de ajuste fino ni entrenamiento por hablante: basta con entre 3 y 30 segundos de audio de referencia para generar voz en el timbre de esa persona. Con 224,67 millones de parámetros y un tamaño de repositorio de 2,0 GB, está pensado para inferencia en CPU en tiempo real (RTF de 0,5×) y con soporte de streaming (primer fragmento de audio en torno a 70 ms).

El modelo se distribuye en formato ONNX con pesos también en safetensors, lo que permite despliegues ligeros con onnxruntime además de PyTorch. Su relevancia actual radica en que es uno de los pocos sistemas abiertos de TTS zero-shot centrados en un idioma de bajos recursos como el vietnamita, con manejo explícito de tonos, cambio de código vietnamita-inglés y lectura de entidades como fechas y siglas sin normalizador de texto. Su ficha declara métricas en el conjunto ZeroBench-TTS, con un WER del 0,16 % en vietnamita monolingüe y una similitud de hablante (coseno con WavLM-SV) de 0,936.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de TTS; se distribuye en ONNX y safetensors, sin detalle arquitectónico en la información proporcionada) |
| Parametros totales | 224.671.744 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de texto; acepta prompts de voz de 3 a 30 segundos de audio de referencia) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | vietnamita (vi), con capacidad de cambio de código vietnamita-inglés y prompt de voz entre idiomas |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Librería / runtime | onnx, onnxruntime, pytorch |
| Tarea (pipeline) | text-to-speech |
| Tamaño del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de backbone, códec o vocoder, mecanismo de condicionamiento del hablante). Lo que sí se documenta es que la voz se representa como un array latente pequeño: el usuario introduce una referencia de audio de entre 3 y 30 segundos y el modelo sintetiza en ese timbre sin ajuste fino ni entrenamiento por hablante. El modelo se exporta a ONNX para inferencia con onnxruntime, con pesos también en safetensors para uso en PyTorch, y genera audio a 48 kHz con soporte de streaming incremental.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas concretas más allá de la síntesis zero-shot con condicionamiento por latente de voz y la capacidad de leer fechas, siglas y cambio de código sin normalizador de texto previo. Existe una referencia a un artículo en arXiv (arxiv:2602.10934) en las etiquetas del modelo, pero su contenido no se incluye en esta ficha.

## Capacidades

- Síntesis de voz vietnamita de alta naturalidad, con modelado explícito de los tonos del idioma.
- Clonación de voz zero-shot a partir de 3 a 30 segundos de audio de referencia, mediante un array latente pequeño y sin ajuste fino.
- Cambio de código vietnamita-inglés (code-switching) con WER declarado del 0,97 % en la configuración code_switch de ZeroBench-TTS.
- Prompt de voz entre idiomas (cross-lingual): audio de referencia en vietnamita para generar salida en inglés, con WER declarado del 1,42 %.
- Lectura de fechas, números, siglas y nombres propios sin normalizador de texto (por ejemplo, `31/12/2025` y `ZeroTTS`), con WER declarado del 1,75 % en la configuración challenging.
- Streaming de audio con primer fragmento en torno a 70 ms.
- Inferencia en CPU más rápida que el tiempo real (RTF de 0,5×, aproximadamente 2× tiempo real).
- Voces predefinidas (por ejemplo, `voice="maichi"`) y clonación desde referencia.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de voz de referencia.

## Casos de uso

- Atención al cliente en vietnamita: el modelo puede gestionar respuestas de voz en tiempo real gracias al streaming con primer fragmento en ~70 ms, lo que permite conversaciones fluidas en centralitas telefónicas o chats con salida de audio sin esperar la síntesis completa.
- Audiolibros y narración de formato largo: con RTF de 0,5× en CPU se puede narrar texto extenso en servidores sin GPU, manteniendo el timbre de un narrador clonado a partir de unos segundos de referencia.
- Contenido para creadores: clonar la voz de un creador con 3 a 30 segundos de audio para doblar vídeos o generar locuciones sin grabar de nuevo cada pieza.
- Sistemas de accesibilidad: lectura en voz alta de texto en pantalla en dispositivos de gama baja, ya que el modelo corre en CPU de portátil más rápido que el tiempo real y sin GPU.
- Doblaje con cambio de código: lectura de guiones periodísticos o técnicos que mezclan vietnamita e inglés (siglas, marcas, términos técnicos), gracias al soporte code-switching declarado (WER del 0,97 %).
- Automatización de avisos y recordatorios: generación de mensajes de voz con fechas, importes y números (por ejemplo, `31/12/2025`) sin pipeline de normalización de texto, útil en notificaciones bancarias o logísticas.
- Prototipado de asistentes conversacionales multilingües: emplear un prompt de voz en vietnamita para generar salida en inglés (cross-lingual) en pruebas de demos bilingües.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre el conjunto ZeroBench-TTS (split test):

| Tarea | WER (%) | Otras metricas |
|---|---|---|
| Zero-Shot Text-to-Speech (general) | 1,03 | UTMOSv2: 2,91; similitud de hablante (WavLM-SV coseno): 0,936; exceso de silencio: 0,029 s |
| Zero-Shot TTS — vietnamita monolingüe | 0,16 | no disponible |
| Zero-Shot TTS — code-switching vietnamita/inglés | 0,97 | no disponible |
| Zero-Shot TTS — prompt de voz cross-lingual | 1,42 | no disponible |
| Zero-Shot TTS — siglas, fechas, números (challenging) | 1,75 | no disponible |

Rendimiento de inferencia declarado por el autor:

| Metrica | Valor |
|---|---|
| RTF (tiempo real factor) en CPU | 0,5× (~2× más rápido que tiempo real) |
| Latencia al primer fragmento en streaming | ~70 ms |

No se han publicado en la información disponible comparaciones numéricas con modelos similares en estos benchmarks; el autor afirma que el modelo tiene "4× menos errores de palabra que el siguiente mejor modelo" y "2,91 UTMOS por encima de cualquier otro sistema abierto en vietnamita", pero no se aportan las cifras de los modelos de referencia.

## Requisitos de hardware

- Inferencia en CPU: el modelo está optimizado para CPU y declara RTF de 0,5× en CPU de portátil, sin necesidad de GPU. Es viable en portátiles convencionales.
- VRAM estimada: no disponible de forma explícita. Con 224,67 millones de parámetros y 2,0 GB de repositorio (incluyendo pesos ONNX y safetensors), la huella en memoria es del orden de unos pocos GB como máximo si se cargan todos los formatos; en inferencia se espera muy por debajo de eso.
- GPU recomendadas: no disponible. Al ser un modelo de ~225 M de parámetros, cabe en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) y en GPUs de centro de datos (A100, H100), pero no se publican cifras de latencia o throughput en GPU.
- Despliegue: onnxruntime (formato ONNX nativo), PyTorch (pesos safetensors), paquete `zerotts` con soporte de streaming y ejemplo de integración con `sounddevice`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- Latencia: primer fragmento en ~70 ms en streaming sobre CPU; throughput aproximado de 2× tiempo real en CPU.
- GPU CUDA: la model card indica la existencia de una instalación opcional con extra de PyTorch (`pip install "zerotts[torch]"`), aunque no se detallan requisitos de VRAM ni rendimiento en GPU.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos de TTS en vietnamita (por ejemplo, sistemas abiertos de síntesis zero-shot o multilingües). La model card afirma que ZeroTTS supera a "el siguiente mejor sistema abierto en vietnamita" en UTMOS y en tasa de errores de palabra, pero no nombra ni cuantifica los modelos comparados.

| Modelo | Parametros | Contexto / referencia de voz | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroTTS (vuhoanhuy) | 224,67 M | Prompt de voz de 3-30 s | WER 0,16 % (vi monolingüe); UTMOS 2,91; similitud 0,936 | MIT | ONNX y safetensors en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks declarados (WER, UTMOS, similitud de hablante, exceso de silencio) figuran como no verificados en la model card y proceden del propio autor sobre su conjunto ZeroBench-TTS, lo que introduce un posible sesgo de evaluación.
- El modelo está especializado en vietnamita; su cobertura de otros idiomas se limita al cambio de código con inglés y al prompt cross-lingual, sin datos sobre la calidad en otros idiomas.
- Al ser un sistema de clonación de voz zero-shot, existe riesgo de uso indebido (suplantación de identidad, deepfakes de audio). La licencia MIT no impone restricciones de uso, por lo que las salvaguardas deben implementarse en la capa de aplicación.
- No se documentan sesgos de género, acento o dialecto en los datos de entrenamiento; dado que el entrenamiento no está detallado, no es posible evaluar la cobertura de variantes regionales del vietnamita.
- No se documentan tasas de alucinación ni de fallos en texto fuera de dominio; el WER del 1,75 % en la configuración challenging (siglas, fechas, números) indica que los casos complejos degradan la precisión respecto al vietnamita estándar.
- La licencia MIT permite uso comercial sin restricciones adicionales, siempre que se mantenga el aviso de copyright.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el autor (vuhoanhuy) no coincide con la cuenta zeroweight-ai referenciada en la model card; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- La información sobre arquitectura, cuantizaciones y entrenamiento es escasa; para despliegues críticos se recomienda validar el modelo contra un conjunto propio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vuhoanhuy/ZeroTTS
- Repositorio de código y demo en navegador: https://github.com/zeroweight-ai/ZeroTTS
- Dataset de benchmark ZeroBench-TTS: https://huggingface.co/datasets/zeroweight-ai/ZeroBench-TTS
- Blog del autor: https://zeroweight.ai/blog/zero-tts
- Artículo en arXiv (referenciado en las etiquetas, contenido no disponible en esta ficha): arxiv:2602.10934
