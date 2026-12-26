# Suarify/kuih-tts-yiklun-rojak-9mb-v0.1

## Resumen

kuih-tts-yiklun-rojak-9mb-v0.1 es un modelo de síntesis de voz (TTS) en formato ONNX int8 con un tamaño de 9,27 MB, desarrollado por el usuario Suarify. Se trata de la voz masculina "Yeelun" (yeelun_v1) dentro del proyecto Kuih TTS, entrenada para manejar code-switching trilingüe entre inglés (EN), bahasa melayu (BM) y chino (ZH), incluyendo las mezclas MIX_TRI (las tres lenguas simultáneamente). El modelo se distribuye bajo licencia Apache-2.0 y está pensado para ejecutarse en local con `onnxruntime`.

La arquitectura sigue la ruta "skip-teacher": una etapa de texto y una etapa de sonido basada en GAN, afinadas directamente a partir de Crystal v0.2 sobre 4.103 clips de clonación de VoxCPM2 de la voz Yeelun (K 96 armónicos, voicing a 70 Hz para voz masculina). Incluye controles de tono (pitch, range) y velocidad, y produce audio mono a 24 kHz. Su relevancia radica en ser un modelo extremadamente ligero (menos de 10 MB) con soporte de code-switching trilingüe y controles prosódicos ajustables.

La etapa de sonido fue limitada temporalmente a 2.698 pasos, por lo que el autor advierte de que la voz suena algo suave o difusa en la banda de 1-4 kHz, con una versión v1.1 más entrenada prevista como siguiente paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas (etapa de texto + etapa de sonido GAN), ruta skip-teacher, basada en Kokoro v1.1 / Crystal v0.2 |
| Parametros totales | no disponible (peso ONNX int8 de 9,27 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de contexto largo) |
| Tipos de cuantizacion | int8 ONNX |
| Idiomas soportados | ingles, bahasa melayu, chino (con code-switching y mezcla trilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX int8 (`yeelun_v1_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea la "skip-teacher route": una etapa de texto (procesamiento de tokens con vocabulario Kokoro v1.1 tras una capa local) y una etapa de sonido basada en GAN, afinada siguiendo el pipeline de Crystal v0.2. La etapa de sonido modela la voz con K = 96 armónicos y voicing fijado a 70 Hz para voz masculina. La inferencia depende de `input_ids` (int64 [1,T]) generados a partir del tokenizador Kokoro v1.1, junto con controles continuos de `speed`, `pitch` (semitonos, por defecto 0) y `range` (movimiento de tono: 1 normal, 0.5 más plano, 1.5 más vivo).

El entrenamiento de la etapa de sonido se realizó sobre 4.103 clips de clonación de VoxCPM2 de la voz Yeelun y se limitó a 2.698 pasos por restricción de tiempo. No se menciona uso de RLHF ni DPO. Como resultado de ese límite, el autor reporta una calidad "un poco suave/difusa" entre 1 y 4 kHz y anuncia un ajuste más largo en v1.1. No se indican el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Síntesis de voz (TTS) de un solo hablante masculino ("Yeelun") en inglés, bahasa melayu y chino.
- Code-switching natural entre las tres lenguas, incluyendo mezclas de dos y tres idiomas en una misma frase (EN/BM, ZH/EN, ZH/BM y MIX_TRI).
- Control de prosodia: velocidad (`speed`), tono en semitonos (`pitch`) y rango de movimiento tonal (`range`).
- Salida de audio mono a 24 kHz.
- Post-filtrado de ecualización (`--eq` con modos `match`, `bright` u `off`); el modo `match` aplica una curva por voz ajustada sobre 120 clips comparados con el clon original (diferencias <= ~1,4 dB), y `bright` añade ~3 dB en torno a 3,2 kHz.
- No dispone de capacidades de razonamiento, generación de texto, código, matemáticas, visión ni tool calling; es exclusivamente un modelo TTS.

## Casos de uso

- Sistemas de atención al cliente multilingüe en Malasia y Singapur: el modelo puede leer respuestas en inglés, malayo o chino dentro de una misma conversación, e incluso mezclarlos en una frase, gracias a su soporte de code-switching.
- Asistentes de voz embebidos en dispositivos con recursos limitados: con 9,27 MB en ONNX int8 se puede desplegar en móviles, sistemas embebidos o Raspberry Pi sin GPU dedicada.
- Audiolibros y narration de contenido educativo en contextos patrioticos de habla inglesa, malaya y china: el control de `speed` y `range` permite ajustar el ritmo y la expresividad de la locución.
- Generación de avisos o alarmas en vehículos o interfaz de automoción (el ejemplo "BUS" de los samples sugiere avisos cortos), donde el espacio de almacenamiento es crítico.
- Dooble de voz para contenido turístico: mensajes de guía en inglés, chino y malayo con prosodia controlable para adaptar el tono a cada idioma.
- Pruebas A/B de prosodia en producción: los parámetros `pitch` y `range` permiten experimentar con intonación sin reentrenar el modelo, útil para evaluar preferencias de usuarios.
- Prototipado rápido de productos TTS: al ser Apache-2.0 y descargable sin autenticación, sirve como base para validar pipelines de voz antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son medidas de calidad mediante el reconocedor STT Scicom Tiny-Malaysian-STT (tasa de error de caracteres, menor es mejor):

| Escenario | CER |
|---|---|
| 10 frases nuevas solo texto (`samples/`) | mediana 0,00; único fallo: "lima belas" transcrito como "15" |
| 120 líneas held-out de clonación (decoder con timing/pitch del clip) | estudiante 0,077 vs clon 0,028 |
| Mezcla MIX_TRI (peor caso) | 0,38 |
| Mezcla MIX_ZH_BM | 0,16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX int8 de 9,27 MB, el consumo de memoria es mínimo y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; no requiere GPU, funciona con `onnxruntime` en CPU.
- Cabe en cualquier GPU consumer y en hardware embebido; también en CPU sin aceleración.
- Opciones de despliegue: `onnxruntime` con Python; dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. Se proporciona `synth.py` como script de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklun-rojak-9mb-v0.1 | no disponible (9,27 MB ONNX int8) | no disponible | EN, BM, ZH (code-switching) | Apache-2.0 | Hugging Face |
| Kokoro v1.1 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Crystal v0.2 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| VoxCPM2 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes (parámetros, contexto, benchmarks) de los modelos citados en la model card como upstream (Kokoro v1.1, Crystal v0.2, VoxCPM2) para ofrecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La etapa de sonido se limitó a 2.698 pasos de entrenamiento, lo que produce una voz "un poco suave/difusa" en la banda de 1-4 kHz; el autor anuncia una v1.1 con ajuste más largo.
- El CER de estudiante (0,077) frente al clon original (0,028) indica una brecha de calidad notable frente a la fuente de clonación, especialmente en mezclas trilingües (MIX_TRI 0,38, MIX_ZH_BM 0,16).
- El único hablante disponible es masculino ("Yeelun"); no hay voces femeninas ni otros timbres en esta versión.
- El archivo `yeelun_v1_int8.onnx` no está incluido en el repositorio git (los `*.onnx` están ignorados); debe descargarse aparte y colocarse junto a `synth.py`.
- La model card cita licencias upstream de terceros (por ejemplo CC BY-SA 4.0 de Wiktionary o lexicones hokkien, y CC BY 4.0 de fuentes cantonés) cuyos términos completos están en el repositorio GitHub `suarify/kuih-tts` (`LICENSE` y `NOTICE`); si se usan esos recursos, las condiciones de atribución y compartición son aplicables.
- No se han detectado sesgos específicos documentados, pero al estar entrenado sobre clips de una única voz y un dominio limitado, la generalización a dominios acústicos muy distintos (grabaciones ruidosas, español/euskera/catalán, por ejemplo) no está garantizada.
- El modelo solo produce audio; no puede razonar, generar texto ni llamar herramientas, por lo que en producciones con requisitos de idioma fuera de EN/BM/ZH o de voces diversas no es adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Samples de audio (BM, EN, ZH, MIX, BUS): disponibles en el directorio `samples/` del repositorio de Hugging Face (por ejemplo, `samples/01_BM.wav`, `samples/07_MIX_TRI.wav`, `samples/08_BUS.wav`).
