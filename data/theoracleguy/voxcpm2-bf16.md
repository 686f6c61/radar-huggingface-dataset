# theoracleguy/VoxCPM2-bf16

## Resumen

VoxCPM2-bf16 es la conversión a BFloat16 para Apple MLX del modelo de síntesis de voz VoxCPM2, desarrollado originalmente por OpenBMB y redistribuido por el usuario theoracleguy. Se trata de un modelo text-to-speech de 2.000 millones de parámetros con arquitectura de difusión autorregresiva sin tokenizador, capaz de generar audio a 48 kHz con clonación de voz zero-shot y diseño de voz mediante descripciones en lenguaje natural.

La relevancia de esta variante concreta radica en que conserva los pesos originales en BF16 sin cuantización de bajo bit, lo que la hace adecuada para producción de audio profesional, investigación y evaluación de referencia. Está optimizada para inferencia local en Macs con Apple Silicon mediante la librería mlx-audio, con soporte para 30 idiomas y ejecución completamente offline.

El repositorio ocupa 5,5 GB y se publica bajo licencia Apache 2.0, lo que permite uso comercial. La model card está orientada a promocionar la aplicación de escritorio OpenVox AI, que actúa como interfaz gráfica para ejecutar el modelo sin código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autorregresiva de difusion sin tokenizador |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin cuantizacion de bajo bit (existen variantes 4-bit y 8-bit en otros repos) |
| Idiomas soportados | 30: ar, my, zh, da, nl, en, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria mlx-audio |
| Tamano del modelo | 4,96 GB |
| Frecuencia de salida de audio | 48 kHz |
| Modelo base | openbmb/VoxCPM2 |

## Arquitectura y entrenamiento

VoxCPM2 emplea una arquitectura de difusión autorregresiva sin tokenizador (tokenizer-free diffusion autoregressive TTS). A diferencia de los sistemas TTS clásicos que discretizan el audio en tokens acústicos y entrenan un modelo de lenguaje sobre ellos, esta aproximación modela la señal de audio de forma continua mediante difusión condicionada por el texto, lo que permite generar audio a 48 kHz con mayor fidelidad que los enfoques basados en códecs de 16-24 kHz.

El modelo tiene 2.000 millones de parámetros y fue desarrollado por OpenBMB. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones concretas como decodificación especulativa o atención lineal. Esta variante concreta (VoxCPM2-bf16) es una conversión de pesos de openbmb/VoxCPM2 al formato MLX en precisión BFloat16, sin cuantización adicional, realizada para ejecución en Apple Silicon.

## Capacidades

- Síntesis de voz multilingüe en 30 idiomas con salida de audio a 48 kHz.
- Clonación de voz zero-shot a partir de grabaciones de referencia cortas y autorizadas.
- Diseño de voz (voice design) mediante descripciones en lenguaje natural.
- Control de estilo expresivo: emoción, tono, ritmo y estilo de habla.
- Generación de voz completamente offline y en local.
- Soporte para conversaciones multi-hablante (podcasts, entrevistas, diálogos de personajes).
- Flujos de doblaje multilingüe basados en subtítulos.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso, al ser un modelo exclusivamente de TTS.

## Casos de uso

- Locución profesional para vídeo y documentales: el modelo genera narración expresiva a 48 kHz con control de tono y ritmo, adecuado para contenido donde la calidad de audio es crítica.
- Generación de audiolibros: puede convertir libros y documentos extensos en audio narrado manteniendo coherencia de voz a lo largo de todo el texto.
- Clonación de voz autorizada para accesibilidad: permite reproducir la voz de un usuario con grabaciones breves, útil para personas que pierden la capacidad de hablar.
- Doblaje multilingüe de vídeo: con flujos basados en subtítulos, puede generar pistas de voz en varios de los 30 idiomas soportados.
- Producción de podcasts y diálogos multi-hablante: sintetiza conversaciones con varias voces diferenciadas para entrevistas, ficción sonora o material educativo.
- Prototipado de asistentes de voz offline: al ejecutarse en local sin dependencia de la nube, es adecuado para aplicaciones con requisitos estrictos de privacidad.
- Investigación en síntesis de voz: la variante BF16 sin cuantizar sirve como referencia de calidad para evaluar el impacto de cuantizaciones 4-bit y 8-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo pesa 4,96 GB en BF16, por lo que se necesita al menos esa cantidad de memoria unificada más overhead de inferencia (estimación práctica: 6-8 GB de memoria disponible).
- Diseñado específicamente para Apple Silicon mediante MLX; no está pensado para GPU NVIDIA.
- Cabe en Macs con Apple Silicon de gama alta (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con 16 GB o más de memoria unificada; en configuraciones de 8 GB puede resultar ajustado.
- Despliegue mediante la librería mlx-audio y la aplicación de escritorio OpenVox AI (Mac y Windows; en Windows usa un backend de inferencia compatible, no MLX).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Frecuencia de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-bf16 (este) | 2B | 30 | 48 kHz | Apache 2.0 | Hugging Face, MLX |
| openbmb/VoxCPM2 | 2B | 30 | 48 kHz | Apache 2.0 | Hugging Face (modelo base) |
| Variantes 4-bit / 8-bit de VoxCPM2 | 2B | 30 | 48 kHz | Apache 2.0 | Hugging Face (citadas en la model card) |

No se dispone de datos comparativos frente a otros modelos TTS (por ejemplo, de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- La model card está fuertemente orientada a la promoción de la aplicación OpenVox AI; la información técnica sobre entrenamiento y evaluación es escasa.
- No se han publicado benchmarks objetivos en la información disponible, por lo que el rendimiento relativo frente a otros TTS no está verificado.
- La clonación de voz requiere grabaciones de referencia autorizadas; su uso indebido plantea riesgos legales y éticos (suplantación de identidad, deepfakes de audio).
- Aunque la licencia Apache 2.0 permite uso comercial, la responsabilidad sobre el uso de voces clonadas recae en el usuario.
- Esta variante está optimizada para Apple Silicon (MLX); en otras plataformas requiere backends alternativos o el modelo base original.
- No se especifica la longitud máxima de texto por generación ni el contexto disponible.
- Los idiomas con menor representación (por ejemplo, birmano, jemer, lao, suajili, tagalo) pueden tener calidad inferior a los principales (inglés, chino, español).
- El tamaño del repo (5,5 GB) y la ausencia de cuantización implican requisitos de memoria superiores a las variantes 4-bit y 8-bit.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/VoxCPM2-bf16
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- OpenVox AI: https://openvoxai.com/
- OpenVox AI para Mac: https://openvoxai.com/text-to-speech-for-mac
- OpenVox AI para Windows: https://openvoxai.com/offline-tts-for-windows
- Guía del modelo VoxCPM2 en OpenVox: https://openvoxai.com/models/voxcpm2
- Catálogo de modelos de OpenVox: https://openvoxai.com/models
- Precios de OpenVox: https://openvoxai.com/pricing
- Soporte y documentación de OpenVox: https://openvoxai.com/support
- Repositorio MLX: https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
