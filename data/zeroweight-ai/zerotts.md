# zeroweight-ai/ZeroTTS

## Resumen

ZeroTTS es un sistema de síntesis de voz (text-to-speech) zero-shot desarrollado por zeroweight-ai, especializado en vietnamita y con soporte de clonación de voz a partir de tan solo 3 segundos de audio de referencia (hasta 30 segundos). El modelo resuelve el problema de generar voz natural en vietnamita con tonos correctos, cambios de código a inglés y lectura de formatos numéricos y fechas sin normalizador de texto previo, algo que la mayoría de sistemas abiertos para este idioma no cubren.

Con 224,7 millones de parámetros y un repositorio de 2,6 GB, ZeroTTS se distribuye en formatos ONNX y safetensors/PyTorch, con una librería Python propia (`zerotts`) y un modo de streaming que entrega el primer fragmento de audio en torno a 70 ms. Su relevancia actual radica en que alcanza un UTMOSv2 de 2,91 y un WER del 1,03 % en el benchmark ZeroBench-TTS, además de ejecutarse aproximadamente al doble de velocidad que el tiempo real en CPU de portátil (RTF 0,5×), sin necesidad de GPU. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 224.671.744 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | vietnamita (vi); con cambios de código a inglés |
| Licencia | MIT |
| Formato de pesos | ONNX, safetensors (PyTorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención o diseño del codificador de habla). Sí se indica que el sistema funciona en modo zero-shot: una voz se representa como un pequeño vector latente que se inyecta en el modelo, de modo que la clonación se realiza sin ajuste fino ni entrenamiento por hablante, a partir de 3 a 30 segundos de audio de referencia. El repositorio incluye pesos en ONNX (para inferencia con onnxruntime, optimizada para CPU) y en safetensors/PyTorch.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. Como innovación técnica destacable, la model card menciona la capacidad de leer fechas como `31/12/2025` y acrónimos como `ZeroTTS` sin normalizador de texto, así como streaming con latencia de primer fragmento de unos 70 ms sobre CPU.

## Capacidades

- Síntesis de voz en vietnamita con manejo de tonos.
- Clonación de voz zero-shot desde 3 segundos de audio de referencia (hasta 30 segundos), sin ajuste fino.
- Cambio de código vietnamita/inglés dentro de una misma frase.
- Clonación de voz entre idiomas (cross-lingual): prompt de voz en vietnamita y salida en inglés.
- Lectura directa de números, fechas y acrónimos sin normalizador de texto.
- Streaming de audio con el primer fragmento en aproximadamente 70 ms.
- Generación de audio a 48 kHz en formato float32.
- Inferencia en CPU con RTF de aproximadamente 0,5× (unas 2 veces más rápido que el tiempo real).
- No es un modelo de lenguaje: no tiene tool calling, razonamiento multi-paso ni otras capacidades de texto.

## Casos de uso

- Atención al cliente automatizada en vietnamita: integración en IVR o chatbots por voz para pronunciar respuestas en tiempo real; el RTF de 0,5× en CPU permite desplegar en servidores sin GPU y el streaming reduce la latencia percibida a ~70 ms.
- Narración de contenidos largos (audiolibros, noticias, artículos): el modelo mantiene calidad en formato largo y gestiona fechas y cifras sin normalizador, lo que simplifica el pipeline de texto a voz sobre feeds de noticias.
- Clonación de voz para creadores de contenido: a partir de una muestra de 3 a 30 segundos del propio locutor, se puede generar narración consistente sin entrenamiento previo de un modelo personalizado.
- Locuciones para publicidad y vídeo con cambio de código: frases que mezclan vietnamita e inglés (marcas, términos técnicos) se leen de forma natural, algo habitual en el mercado vietnamita.
- Asistentes de voz embebidos y aplicaciones de escritorio: la distribución ONNX y la ejecución en CPU de portátil permiten incluir TTS offline sin dependencias de la nube.
- E-learning y plataformas de accesibilidad: síntesis de materiales educativos o de lectura de pantalla para usuarios vietnamitas con discapacidad visual.
- Localización de personajes en videojuegos o podcast: varias voces pueden almacenarse como latentes pequeños e intercambiarse en tiempo de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente) sobre el benchmark ZeroBench-TTS (split test):

| Evaluación | Métrica | Valor |
|---|---|---|
| Zero-shot TTS (global) | WER (%) — texto crudo | 1,03 |
| Zero-shot TTS (global) | UTMOSv2 (MOS de naturalidad) | 2,91 |
| Zero-shot TTS (global) | Similitud de hablante (coseno, WavLM-SV) | 0,936 |
| Zero-shot TTS (global) | Silencio excesivo (s) | 0,029 |
| Monolingüe vietnamita | WER (%) | 0,16 |
| Code-switching vietnamita/inglés | WER (%) | 0,97 |
| Prompt de voz cross-lingual | WER (%) | 1,42 |
| Acrónimos, fechas y números | WER (%) | 1,75 |

La model card afirma además que ZeroTTS tiene el 4× menos errores de palabra que el siguiente mejor modelo abierto en vietnamita y un UTMOS 2,91 por encima de cualquier otro sistema abierto en el idioma, pero no se proporcionan en esta ficha los resultados concretos de esos sistemas comparados.

## Requisitos de hardware

- Con 224,7 millones de parámetros, el modelo ocupa del orden de 0,9 GB en precisión completa (fp32) y menos de medio giga en fp16; encaja sin problema en GPUs consumer con 4 GB o más, y en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, serie RTX 30/40) o aceleradores tipo A100/H100 si se necesita escalar a muchas peticiones concurrencia; no obstante, el caso principal documentado es la inferencia en CPU.
- Ejecución en CPU: la propia model card indica ~2× más rápido que tiempo real (RTF 0,5×) en un portátil convencional y primer chunk en ~70 ms.
- Despliegue: ONNX Runtime (formato nativo del repositorio), PyTorch/CUDA mediante el extra `zerotts[torch]`, o la librería `zerotts` en Python.
- Throughput exacto y latencias para configuraciones GPU no están disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible los datos concretos de los modelos con los que ZeroTTS se compara en la model card (menciona que supera a "cualquier otro sistema abierto en vietnamita", sin nombrarlos ni dar cifras). Por tanto:

| Modelo | Parámetros | Contexto / idioma | Rendimiento | Licencia |
|---|---|---|---|---|
| ZeroTTS | 224,7 M | no disponible / vietnamita e inglés | WER 1,03 %; UTMOSv2 2,91 en ZeroBench-TTS | MIT |
| Alternativas open source para TTS en vietnamita | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados de forma independiente (`verified: false`); proceden del autor.
- El modelo está orientado al vietnamita; su uso fuera del idioma o del inglés en cambio de código no está documentado.
- No se detalla la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de hablantes (género, acento, registro) a partir de esta información.
- No se documenta el comportamiento del modelo ante textos fuera de distribución, por lo que se recomienda validar la pronunciación en producción antes de exponerlo al usuario final.
- La licencia MIT permite uso comercial y modificación; no se mencionan restricciones adicionales.
- La clonación de voz tiene implicaciones éticas y legales en cuanto al consentimiento de la persona cuya voz se replica; la licencia no impone salvaguardas técnicas sobre este uso.

## Enlaces

- Hugging Face: https://huggingface.co/zeroweight-ai/ZeroTTS
- Repositorio de código y demo en navegador: https://github.com/zeroweight-ai/ZeroTTS
- Dataset de benchmark ZeroBench-TTS: https://huggingface.co/datasets/zeroweight-ai/ZeroBench-TTS
- Blogpost: https://zeroweight.ai/blog/zero-tts
- Paper (referencia arXiv): arXiv:2602.10934
