# Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2

## Resumen

kuih-tts-yiklung-hokkien-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX, desarrollado por Suarify dentro del proyecto Kuih TTS. Convierte texto en caracteres chinos —tradicionales o simplificados— en audio mono a 24 kHz con una voz masculina en hokkien (minnan). Su rasgo diferencial es el tamaño: un único archivo ONNX de 992 KB, apto para ejecutarse en una sola hebra de CPU sin GPU.

El modelo reutiliza la voz y los pesos de la versión 1 MB v0.2, pero aplica una optimización aritmética en la etapa de síntesis sonora que lo hace aproximadamente el doble de rápido: sustituye 96 ondas sinusoidales por una fórmula cerrada y emplea una transformada de Fourier de dos pasos. Según el autor, alcanza 64 veces el tiempo real en una hebra de un Ryzen 7 7730U, frente a 27x de la versión v0.2 y 19x del modelo de 9,3 MB.

Es relevante para desarrolladores que necesiten TTS de bajo consumo en hokkien, un idioma con pocos recursos y escasa cobertura en herramientas comerciales, y que quieran desplegarlo en entornos sin aceleración por hardware (navegador, dispositivos embebidos, servidores modestos). El repo tiene un tamaño total de 0,0 GB y, en el momento de la consulta, 0 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS en dos etapas: frontend de texto a IDs de vocabulario Kokoro v1.1 y etapa de síntesis de audio en ONNX; no se detalla la arquitectura interna) |
| Parámetros totales | No disponible como cifra única; el autor indica 0,57 M de pesos en la parte sonora y 0,52 M en la parte de texto (≈1,09 M en total) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (entrada orientada a frases de texto, no a ventanas de contexto) |
| Tipos de cuantización | Empaquetado interno a 8 bits en la parte sonora y mayoritariamente 4 bits en la parte de texto, desempaquetado al cargar el archivo |
| Idiomas soportados | Hokkien (minnan) únicamente; entrada en caracteres chinos tradicionales o simplificados |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único archivo de 992 KB; pesos empaquetados a 8/4 bits) |

## Arquitectura y entrenamiento

El modelo se compone de dos partes. La parte sonora (0,57 M de pesos) parte del modelo Yiklun 1 MB y se ajustó a esta voz con unas 600 líneas leídas por el modelo kuih-tts-yiklung-hokkien-9mb-v0.1. La parte de texto (0,52 M de pesos) aprendió posteriormente el ritmo, el tono y las características del modelo de 9 MB a partir de 6.000 líneas.

La entrada no es texto crudo: el pipeline requiere convertir primero el texto en IDs de vocabulario de Kokoro v1.1 mediante el frontend incluido en el repositorio. Las entradas del archivo ONNX son `input_ids` (int64, forma [1,T]), `speed` (float32, [1]; 1 = normal, >1 más rápido), `pitch` (float32, [1]; semitonos arriba/abajo, por defecto 0) y `range` (float32, [1]; movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo).

La innovación técnica de la variante «Fast» está en la etapa de síntesis: calcula la misma función sonora con menos aritmética, usando una fórmula cerrada en lugar de 96 ondas sinusoidales y una transformada de Fourier de dos pasos. No se menciona en la información disponible el uso de RLHF, DPO ni otros métodos de alineación.

## Capacidades

- Síntesis de voz (TTS) a partir de texto en caracteres chinos tradicionales o simplificados.
- Voz masculina única (no se ofrecen voces múltiples en este archivo).
- Salida de audio mono a 24 kHz.
- Control de velocidad de habla (parámetro `speed`).
- Control de tono en semitonos (parámetro `pitch`).
- Control de rango/expresividad del tono (parámetro `range`).
- Conversión de grafía china tradicional/simplificada mediante `opencc-python-reimplemented` en el frontend.
- Ejecución en CPU (una hebra) con ONNX Runtime, sin GPU.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de audio.
- No soporta visión, voz clonada ni control de emoción más allá del ajuste de pitch y range.

## Casos de uso

- **Aplicaciones educativas de hokkien:** el modelo permite generar locuciones de frases en hokkien a partir de texto en chino tradicional o simplificado, útil para materiales de aprendizaje porque su reducido tamaño (992 KB) permite incrustarlo en aplicaciones de escritorio o móviles sin GPU.
- **Audiolibros y narración de contenido en minnan:** dado que produce audio a 24 kHz con control de velocidad y tono, puede narrar textos largos divididos en frases, ajustando `speed` y `range` para cambiar el ritmo y la expresividad.
- **Asistentes y avisos en entornos con hardware limitado:** con una velocidad de 64x tiempo real en una sola hebra de CPU, puede generar avisos cortos en dispositivos embebidos o servidores modestos donde otras soluciones TTS no caben por tamaño o latencia.
- **Generación de previsualizaciones de audio en el navegador:** al ser un archivo ONNX único y pequeño, es candidato a ejecutarse vía ONNX Web en cliente, aunque el autor advierte que la velocidad en navegador no se ha medido.
- **Herramientas de accesibilidad:** lectura en voz alta de mensajes para usuarios hispanohablantes de hokkien (por ejemplo, personas con discapacidad visual) en interfaces de bajo coste.
- **Investigación sobre lenguas minoritarias:** puede servir como línea base reproducible (Apache-2.0, repo pequeño) para experimentos de destilación o ajuste fino de sistemas TTS en hokkien, comparando contra el modelo de 9 MB o el 1 MB v0.2.
- **Prototipado de aplicaciones de traducción asistida con voz:** combinado con un traductor de texto, puede dar salida sonora a traducciones entre chino y hokkien en prototipos a pequeña escala.

## Benchmarks y rendimiento

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,51 | 1,51 | 1,61 |
| Similitud de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Líneas entendidas por MERaLiON-3-3B-ASR (error de carácter ≤ 35 %) | 25 de 42 | no ejecutado | 26 de 42 |
| Error medio de carácter en las mismas líneas | 54 % | no ejecutado | 45 % |
| Velocidad, 1 hebra de CPU (Ryzen 7 7730U) | 64x tiempo real | 27x | 19x |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB |

El conjunto de evaluación son 125 líneas de hokkien no usadas en entrenamiento. El autor advierte de que el reconocedor a menudo confunde hokkien con otro idioma y que el conjunto es pequeño, por lo que las dos columnas de ASR deben considerarse aproximadamente iguales. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- **VRAM estimada:** no aplica; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- **GPU recomendadas:** no disponible; no se menciona ningún requisito ni uso de GPU.
- **Cabe en GPU de consumo:** no se indican requisitos de GPU; sobran recursos en cualquier GPU al ser un archivo de menos de 1 MB, pero no hay datos de rendimiento acelerado.
- **Opciones de despliegue:** ONNX Runtime (Python, con `onnxruntime`, `soundfile`, `numpy` y `opencc-python-reimplemented`); potencialmente ONNX Web en navegador (velocidad no medida); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- **Latencia y throughput:** 64x tiempo real en una hebra de CPU Ryzen 7 7730U.
- **Requisito de frontend:** debe usarse el frontend de`frontend/` para generar los `input_ids` (vocabulario Kokoro v1.1) antes de llamar al modelo ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño de archivo | Velocidad (1 hebra CPU) | Contexto / idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yiklung-hokkien-1mb-fast-0.2 | ≈1,09 M (0,57 M sonido + 0,52 M texto) | 992 KB | 64x tiempo real | Hokkien únicamente | Apache-2.0 | Hugging Face |
| kuih-tts-yiklung-hokkien-1mb-v0.2 | Misma arquitectura, mismos pesos | 985 KB | 27x tiempo real | Hokkien únicamente | no disponible en la información | Hugging Face (enlazado por el autor) |
| kuih-tts-yiklung-hokkien-9mb-v0.1 | Mayor (no se detalla) | 9,3 MB | 19x tiempo real | Hokkien únicamente | no disponible en la información | Hugging Face (enlazado por el autor) |
| MERaLiON-OmniVoice-Hokkien-TTS | no disponible | no disponible | no disponible | Hokkien | uso confirmado por el propietario (fecha 2026-12-23) | fuente del audio profesor |

La comparativa directa más fiable es la de la tabla de calidad de la propia model card: el modelo Fast iguala la naturalidad (UTMOS 1,51) y la similitud de voz (0,95) de la versión 1 MB v0.2 con el doble de velocidad, y se queda por debajo del 9 MB en naturalidad (1,51 frente a 1,61) y ligeramente por detrás en reconocimiento ASR (54 % frente a 45 % de error medio de carácter).

## Limitaciones y advertencias

- Solo habla hokkien; no admite otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- El autor indica explícitamente que el modelo **no ha sido verificado por un hablante nativo de hokkien**.
- El UTMOS es bajo (1,51) también en el modelo de 9 MB, lo que indica naturalidad limitada intrínseca a esta voz.
- Los resultados de ASR provienen de un conjunto pequeño (42 líneas evaluadas) y de un reconocedor que confunde hokkien con otros idiomas; deben interpretarse con cautela.
- La velocidad en navegador no está medida.
- Licencia Apache-2.0 para pesos y código, salvo donde se declare una licencia upstream en el frontmatter de la model card; el audio profesor viene de MERaLiON-OmniVoice-Hokkien-TTS con uso confirmado por el propietario. El diccionario lexicográfico proviene de Taiwan MoE Dictionary (CC BY-SA 4.0), lo que puede imponer obligaciones de atribución y compartición para componentes derivados del frontend.
- El modelo no es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes.
- En el momento de la consulta tiene 0 descargas y 0 likes: no hay historial de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2
- Modelo 1 MB v0.2 (misma voz y pesos): https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2
- Modelo 9 MB (referencia de calidad y fuente de entrenamiento de la parte de texto): https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Modelo Yiklun 1 MB (origen de la parte sonora): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Repositorio GitHub del proyecto Kuih TTS (código, LICENSE, NOTICE): https://github.com/suarify/kuih-tts
- Frontend de G2P en hokkien (Apache-2.0, sivasub987/paradee-hokkien-tts): https://github.com/sivasub987/paradee-hokkien-tts
- Diccionario de taiwanés/minnan del Ministerio de Educación de Taiwán (CC BY-SA 4.0, g0v/moedict-data-twblg): https://github.com/g0v/moedict-data-twblg
- Ejemplos de audio del modelo: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2/tree/main/samples
