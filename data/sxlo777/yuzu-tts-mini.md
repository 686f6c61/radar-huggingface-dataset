# Sxlo777/Yuzu-TTS-Mini

## Resumen
Yuzu-TTS Mini es un modelo text-to-speech (TTS) de un único hablante entrenado desde cero por un autor individual (Sxlo777) sobre una NVIDIA RTX 2070 de 8 GB VRAM. Genera voz en inglés a 24 kHz, mono, con un total de 1.994.189 parámetros entrenables y un archivo de pesos de 8,21 MB en formato `.npz`. Está diseñado para inferencia en CPU y no requiere grabación de referencia, lo que lo convierte en una solución extremadamente ligera para producir voz sintetizada localmente.

El modelo se entrena con 10.133 clips reales (8 h 58 min) de un único lector del corpus NVIDIA Hi-Fi TTS; no emplea voice conversion, destilación ni audio sintético de profesor. La arquitectura es personalizada (predicción de duración y tono, bloques compartidos y vocoder source-filter de fase mixta) y viene acompañada de un diccionario de pronunciación independiente bajo CC BY 4.0. La versión publicada es «Run 012 Encore», seleccionada mediante comparaciones ciegas de escucha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo personalizado PyTorch: predicción de duración y tono, bloques compartidos y vocoder source-filter de fase mixta |
| Parametros totales | 1.994.189 parámetros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye con pesos en `.npz` de 8.205.522 bytes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (código y pesos); el diccionario de pronunciación se publica bajo CC BY 4.0 con atribución en NOTICE |
| Formato de pesos | `.npz` (NumPy), 8,21 MB; no proporciona GGUF, safetensors ni adaptador de pipeline de Transformers |

## Arquitectura y entrenamiento
Yuzu-TTS Mini utiliza una arquitectura propia orientada a la síntesis de voz, no un Transformer estándar. Según la model card, la cadena incluye predicción de duración y tono, bloques compartidos de lectura y un vocoder source-filter de fase mixta que produce 24.000 muestras por segundo en mono. El modelo es de un único hablante con voz fija de audiolibro en inglés.

El entrenamiento se realizó desde cero sobre el hablante 92 del dataset NVIDIA Hi-Fi TTS, con 10.133 clips reales de cuatro libros (8 h 58 min). Dos libros se reservaron para desarrollo y un séptimo para pruebas. No hubo corrector sintético, destilación ni audio de maestro TTS. Las etapas seleccionadas suman aproximadamente 1 h 57 min en los registros; todas las etapas medidas de las ejecuciones 007, 011 y 012 suman unas 4 h 21 min, excluyendo preparación de datos y trabajo previo. Se usó Montreal Forced Aligner y Whisper tiny.en para cribado y alineación.

## Capacidades
- Síntesis de voz en inglés a 24 kHz, mono, en formato WAV PCM de 16 bits desde el CLI.
- Voz fija de audiolibro; no soporta selección de hablante ni clonación con audio de referencia.
- Entrada: una frase en inglés de hasta 500 caracteres.
- Funcionamiento en CPU con un único hilo y sin GPU obligatoria.
- Diccionario de pronunciación incluido para cobertura léxica.
- Módulo Python (`yuzu_tts`) con API básica (`YuzuMini().say()` y `.save()`).
- No incorpora tool calling, capacidades de agente, razonamiento, visión, audio de entrada ni etiquetas think.

## Casos de uso
- Audiolibros y narración local: con 47,4× tiempo real en un solo hilo y una voz fija de audiolibro, el modelo permite renderizar capítulos completos sin GPU ni servicio en la nube.
- Asistentes y sistemas embebidos sin GPU: con menos de 9 MB de pesos y dependencias mínimas (Python, PyTorch, NumPy), encaja en Raspberry Pi, contenedores ligeros o máquinas sin aceleración.
- Prototipado de interfaces de voz: el CLI en un archivo y el API mínima permiten generar avisos y mensajes de prueba rápidamente en entornos de desarrollo.
- Generación de locuciones para vídeo o podcast automatizado en lotes: el throughput medido sobre una frase completa permite procesar guiones moderados en CPU.
- Pruebas de accesibilidad: convertir textos breves a voz para validar experiencias de lectura asistida en inglés.
- Educación y demos de IA en entornos con recursos limitados: útil como punto de partida para enseñar TTS desde cero con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento
El autor publica mediciones sobre un panel de 72 frases cubiertas por el diccionario, con 645 palabras normalizadas, sin coincidencias con las líneas de entrenamiento:

| Medición | Resultado |
|---|---:|
| UTMOS22 Strong medio (Encore) | 3.846 |
| UTMOS22 Strong medio (Coda) | 3.918 |
| Ediciones de palabra con Whisper tiny.en | 3 / 645 |
| Tasa de error de palabra medida | 0.47 % |
| Rendimiento en un solo hilo | 47,4× tiempo real |

El rendimiento es la mediana de tres pasadas en caliente sobre Ryzen 7 5700X, incluyendo procesamiento de texto y síntesis de frase completa, excluyendo carga y escritura en disco. Las pasadas oscilaron entre 45,0× y 56,6×. No se midió streaming ni latencia hasta el primer audio.

## Requisitos de hardware
- No requiere GPU: la inferencia está diseñada para CPU; se documenta el uso de un único hilo.
- Memoria: no se proporcionan cifras de RAM; los pesos ocupan 8,21 MB y las dependencias (PyTorch, NumPy) dominan el consumo.
- Entrenamiento documentado: una NVIDIA RTX 2070 con 8 GB VRAM.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el autor indica que no existe adaptador de pipeline de Transformers.
- Despliegue: paquete Python `yuzu_tts` y CLI `yuzu_tts.py`.
- Latencia y throughput: 47,4× tiempo real en un hilo (mediana en Ryzen 7 5700X); la latencia hasta el primer audio no está medida.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yuzu-TTS Mini | 1.994.189 entrenables (8,21 MB) | Frase en inglés de hasta 500 caracteres | Apache 2.0 (diccionario CC BY 4.0) | Hugging Face y GitHub con ZIP |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con otros modelos TTS; no se dispone de datos verificables de alternativas dentro de la información proporcionada.

## Limitaciones y advertencias
- Un solo hablante y una sola voz fija; no admite clonación ni cambio de hablante.
- Solo inglés; la entrada debe ser una frase de hasta 500 caracteres.
- Los propios ejemplos del autor señalan un borde raspado en vocales agudas y ruido en vocales sonoras.
- UTMOS no siempre coincide con la preferencia humana: en las comparaciones ciegas el autor eligió en cuatro de cinco ocasiones una versión con menor puntuación.
- La tasa de error de palabra (0,47 %) se midió con Whisper tiny.en sobre 645 palabras y no garantiza inteligibilidad general.
- No hay datos de sesgos; al estar entrenado con un único lector, el modelo hereda sus características prosódicas y de acento.
- No se probaron streaming, latencia de primer audio, ni despliegue en producción a gran escala.
- El diccionario de pronunciación tiene licencia CC BY 4.0, distinta de la Apache 2.0 del código y los pesos; debe respetarse la atribución en NOTICE.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de autor individual, en fase inicial.

## Enlaces
- [Hugging Face: Sxlo777/Yuzu-TTS-Mini](https://huggingface.co/Sxlo777/Yuzu-TTS-Mini)
- [Descarga del paquete y pesos (ZIP v1.0.0)](https://github.com/skins-777/Yuzu-TTS-Mini/releases/download/v1.0.0/Yuzu-TTS-Mini-v1.0.0.zip)
- [Pesos solo (yuzu-mini.npz, 8,21 MB)](https://huggingface.co/Sxlo777/Yuzu-TTS-Mini/resolve/main/yuzu-mini.npz?download=true)
- [Repositorio GitHub](https://github.com/skins-777/Yuzu-TTS-Mini)
- [Dataset NVIDIA Hi-Fi TTS (OpenSLR 109)](https://www.openslr.org/109/)
- [Muestra de audio intro.wav](https://huggingface.co/Sxlo777/Yuzu-TTS-Mini/resolve/main/samples/intro.wav)
