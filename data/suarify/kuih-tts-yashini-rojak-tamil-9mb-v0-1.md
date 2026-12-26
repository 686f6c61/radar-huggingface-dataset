# Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1

## Resumen

Kuih TTS yashini-rojak-tamil-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) de la familia Kuih TTS, publicado por Suarify en Hugging Face. Se trata de un modelo compacto de 9,27 MB en formato ONNX con cuantización int8, diseñado para generar voz femenina (voz Yashini, inicializada con la voz Crystal) en entornos con recursos muy limitados. El modelo está orientado al code-switching lingüístico en el contexto malasio: inglés, malayo (BM), chino mandarín y tamil, incluyendo mezclas de tres idiomas en una misma frase ("rojak").

La relevancia de este modelo radica en su tamaño reducido (9,27 MB) para una tarea de TTS multilingüe con controles de tono (pitch y range) y velocidad, lo que permite su despliegue en dispositivos de borde o servicios con requisitos mínimos de memoria. Incorpora una capa de frontend para script tamil que convierte escritura tamil en romanización de chat malasio, sin modificar el modelo. Es un lanzamiento experimental de la versión 0.1, con fecha de creación en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (TTS basada en text stage + sound stage GAN, según la model card) |
| Parametros totales | No disponible (tamaño de fichero ONNX int8: 9,27 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Inglés, malayo (BM), chino mandarín, tamil, con code-switching entre ellos |
| Licencia | Apache-2.0 (con posibles restricciones de licencias upstream: CC BY-SA 4.0 para léxicos de Wiktionary/Hokkien, CC BY 4.0 para fuentes en cantonés) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue una ruta de entrenamiento "skip-teacher" con dos etapas: una etapa de texto y una etapa de sonido basada en GAN, ambas ajustadas finamente desde Crystal v0.2 directamente sobre aproximadamente 2.000 clips clonados con VoxCPM2 de la voz Yashini (cuenta de Kaggle seanlon). La etapa de sonido se entrenó con un límite temporal de 110 minutos, alcanzando 2.651 pasos, con una reducción de `held_spec_loss` de 4,36 a 2,27.

La entrada del modelo se compone de `input_ids` (ids del vocabulario Kokoro v1.1 tras una capa local), y tres controles: `speed` (velocidad, 1 = normal), `pitch` (en semitonos, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo). La salida es audio mono a 24 kHz. El soporte de tamil se implementa mediante un frontend (`frontend/tamil_layer.py`) que convierte escritura tamil a romanización de chat malasio (por ejemplo, "என்ன மச்சான்" a "enna machan") y aplica reglas de letras malayas a palabras tamil romanizadas, sin cambios en el modelo. El modelo se entrenó adicionalmente con 720 líneas de tamil-mix clonadas con VoxCPM2. Los controles de ecualización (`--eq`) son un postfiltro en `synth.py`, no forman parte del ONNX; `match` ajusta una curva por voz sobre 120 clips retenidos con diferencias de hasta ~1 dB, y `bright` añade ~3 dB alrededor de 3,2 kHz.

## Capacidades

- Síntesis de voz femenina (voz Yashini) a partir de texto, en formato de audio mono a 24 kHz.
- Code-switching multilingüe entre inglés, malayo, chino mandarín y tamil, incluyendo frases con mezcla de tres idiomas.
- Soporte de script tamil mediante romanización previa a la inferencia (`frontend/tamil_layer.py`).
- Controles de prosodia: velocidad (`speed`), tono en semitonos (`pitch`) y movimiento de tono (`range`).
- Ecualización configurable mediante postfiltro en el script de inferencia (`match`, `bright`, `off`).
- Modelo compacto (9,27 MB int8 ONNX) ejecutable con `onnxruntime`.

## Casos de uso

- **Atención al cliente en Malasia multilingüe**: el modelo puede generar respuestas de voz en inglés local, malayo, chino mandarín o tamil, y mezclar idiomas en una misma frase, lo que encaja con el habla real de clientes malasios en banca, telecomunicaciones o comercio electrónico.
- **Sistema de megafonía y avisos en establecimientos**: por su tamaño de 9 MB y ejecución con ONNX Runtime, se puede desplegar en un dispositivo de borde (Raspberry Pi o similar) para anuncios con velocidad y tono ajustables.
- **Agentes de voz para IVR**: integrado en un pipeline de atención telefónica, el modelo genera prompts de voz con controles de velocidad para adaptarse a la latencia percibida por el usuario.
- **Prototipado rápido de voces en aplicaciones móviles**: el tamaño int8 permite su inclusión en apps sin depender de servicios en la nube, generando audio localmente.
- **Locuciones de contenido educativo plurilingüe**: creación de audios para materiales de aprendizaje en Malasia que mezclan inglés, malayo, chino y tamil, con control de prosodia para adaptar el estilo narrativo.
- **Pruebas de accesibilidad y lectura en voz alta**: conversión de textos mixtos (como chats o correos) en audio con velocidad regulable para usuarios con discapacidad visual.
- **Generación de demos y samples**: el autor incluye ejemplos de audio en la model card con 10 frases tipo en diferentes combinaciones lingüísticas, útiles para evaluar antes de integrar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de referencia en la información disponible. La model card incluye evaluaciones propias con CER (Character Error Rate) usando Scicom Tiny-Malaysian-STT sobre 10 frases solo de texto (eq off, mediana 0,00):

| Lengua | CER | Frase |
|---|---|---|
| BM | 0,0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,088 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0,067 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0,068 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 请问你们几点开门？ |

Comparación con Yamini v1 en líneas tamil-mix (Scicom CER; el modelo de Scicom no lee tamil, por lo que el CER en líneas ta_* subestima a Yashini, ya que Yamini v1 omite palabras en script tamil y Yashini las pronuncia):

| Línea | Yamini v1 | Yashini v1 |
|---|---|---|
| manglish_1 | 0,000 | 0,018 |
| manglish_2 | 0,083 | 0,042 |
| zh_mix_1 | 0,000 | 0,000 |
| zh_mix_2 | 0,000 | 0,000 |
| ta_mix_1 | 0,083 | 0,095 |
| ta_mix_2 | 0,226 | 0,214 |

## Requisitos de hardware

- **VRAM estimada**: el fichero ONNX int8 ocupa 9,27 MB; el modelo cabe en cualquier dispositivo con CPU moderna, sin necesidad de GPU.
- **GPU recomendadas**: no se requiere GPU; puede ejecutarse en CPU con `onnxruntime`. Cualquier GPU consumer (GTX 1050 en adelante) permitiría aceleración opcional.
- **Cabe en consumer GPU**: sí, en todas las GPU actuales y en dispositivos de borde con pocos megabytes libres de RAM.
- **Opciones de despliegue**: `onnxruntime` (Python, C++, etc.), integrable en scripts con `soundfile` y `numpy`; dependencias: `misaki==0.9.4`, `jieba`, `pypinyin`.
- **Latencia y throughput**: no disponibles; el tamaño reducido sugiere latencia baja en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS yashini-rojak-tamil 9MB v0.1 | 9,27 MB (int8) | EN, BM, ZH, TA (code-switching) | Apache-2.0 | ONNX int8 | Hugging Face (público) |
| Yamini v1 | No disponible | EN, BM, ZH (sin soporte tamil efectivo) | No disponible | No disponible | Referenciado en la model card |
| Crystal v0.2 | No disponible | No disponible | No disponible | No disponible | Modelo base del que se deriva |
| VoxCPM2 | No disponible | No disponible | No disponible | Usado para clonar voz | Referenciado como origen de los clips |

## Limitaciones y advertencias

- **Sin verificación auditiva del propietario**: la model card indica explícitamente "Not yet ear-checked by the owner", por lo que la calidad subjetiva no está validada por el autor.
- **Versión 0.1 experimental**: es un lanzamiento inicial (0.1) con 0 descargas y 0 likes en el momento de la consulta.
- **Dependencias de código externo**: `synth.py` y `frontend/tamil_layer.py` no están en el repo de Hugging Face; el fichero ONNX debe copiarse manualmente (según la model card, desde una ruta local del autor).
- **Licencias upstream**: aunque la licencia principal es Apache-2.0, existen fuentes con licencias CC BY-SA 4.0 (léxicos de Wiktionary/Hokkien) y CC BY 4.0 (cantonés), cuyos términos están en el repositorio GitHub (`LICENSE` y `NOTICE`). Es necesario revisarlos para uso comercial.
- **Cobertura tamil limitada**: el soporte tamil se basa en romanización vía frontend y el modelo se entrenó con 720 líneas tamil-mix; la evaluación con Scicom CER no puede validar tamil correctamente (subestima el rendimiento).
- **Riesgo de alucinación y errores de pronunciación**: no hay evaluación de inteligibilidad subjetiva ni de naturalidad prosódica publicada; los CER de hasta 0,088 en inglés local y 0,095–0,214 en tamil-mix indican errores de pronunciación en ciertos contextos.
- **Sin dato de licencia sobre la voz clonada**: la voz Yashini procede de clips de una cuenta de Kaggle; no se detalla si existe consentimiento o licencia de la hablante original para uso comercial.
- **Idiomas en frontmatter**: el campo de idiomas del repositorio no está poblado; la lista de idiomas se infiere de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Samples de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1/resolve/main/samples/ (01_BM.wav a 10_ZH_MY.wav)
