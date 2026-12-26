# Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1

## Resumen

Kuih TTS yogeshan v1 es un modelo de sintesis de voz (TTS) de 9,27 MB en formato ONNX int8, desarrollado por Suarify. Genera voz femenina llamada Yogeshan, inicializada desde la voz Crystal v0.2, con soporte para malayo (BM), ingles local, chino mandarin (ZH) y mezclas de codigo entre estos idiomas, ademas de una capa especifica para tamil en chat malasio. El modelo usa una ruta "skip-teacher" con etapa de texto y etapa de sonido (GAN) ajustadas sobre aproximadamente 2.000 clips clonados con VoxCPM2.

Su relevancia principal viene de su tamano reducido (9,27 MB) y de sus controles de tono (pitch en semitonos y rango de movimiento de tono) integrados como entradas del grafo ONNX. Incluye ademas un post-filtro de ecualizacion (`match`, `bright`, `off`) aplicado en `synth.py` que ajusta la curva de respuesta comparando con 120 clips de referencia y reduce huecos de hasta ~1 dB.

El modelo incluye muestras de audio publicadas en el repositorio y datos de calidad medidos con CER usando Scicom Tiny-Malaysian-STT, con valores medianos de 0,00 en varias categorias de texto. El propietario no ha verificado aun las muestras de oido, segun indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etapas de texto y sonido/GAN, formato ONNX) |
| Parametros totales | No disponible (peso int8 ONNX de 9,27 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ONNX |
| Idiomas soportados | Malayo (BM), ingles local, chino mandarin (ZH), mezclas BM/EN/ZH, tamil en romanizacion tipo chat malasio |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8); archivo `yogeshan_v1_int8.onnx` |

## Arquitectura y entrenamiento

La arquitectura emplea una ruta "skip-teacher" con dos etapas: una etapa de texto y una etapa de sonido basada en GAN. El modelo parte de Crystal v0.2 y se ajusta directamente sobre aproximadamente 2.000 clips clonados de Yogeshan con VoxCPM2. La etapa de sonido se limito a 110 minutos de entrenamiento, alcanzando 2.651 pasos y reduciendo el `held_spec_loss` de 4,36 a 2,27.

La entrada textual se procesa como `input_ids` (int64 [1,T]) siguiendo el vocabulario Kokoro v1.1 tras una capa local. El modelo recibe ademas controles de `speed` (1 = normal, >1 = mas rapido), `pitch` (semitonos, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas animado). Para tamil se añadieron 720 lineas clonadas con VoxCPM2 que mezclan tamil con ingles, malayo y chino, y se incorpora `frontend/tamil_layer.py`, que convierte escritura tamil a romanizacion malasia de chat (por ejemplo, "என்ன மச்சான்" -> "enna machan") y aplica las reglas de letras malayas sin modificar el modelo.

El post-filtro de ecualizacion se implementa en `synth.py`, no en el grafo ONNX: `match` aplica una curva por voz ajustada sobre 120 clips mantenidos (estudiante frente a clon, huecos <= ~1 dB), `bright` añade ~3 dB alrededor de 3,2 kHz y `off` devuelve la salida raw.

## Capacidades

- Sintesis de voz femenina (Yogeshan) a 24 kHz mono.
- Soporte multilingue para malayo, ingles local y chino mandarin.
- Manejo de mezclas de codigo entre ingles y malayo, chino e ingles, chino y malayo, y mezclas trilinguies.
- Soporte de tamil mediante romanizacion tipo chat malasio con `frontend/tamil_layer.py`.
- Controles de expresion: velocidad, tono en semitonos y rango de movimiento de tono.
- Ecualizacion ajustable (`match`, `bright`, `off`) como post-filtro.
- Inferencia mediante `onnxruntime` con dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente (es un modelo TTS).
- No soporta vision ni audio de entrada.

## Casos de uso

- Atajos de voz para asistentes locales en malasio y mezclas BM/EN: el modelo puede sintetizar respuestas cortas en 9,27 MB de int8 ONNX, adecuado para dispositivos con recursos limitados.
- Atencion al cliente en chat multilingue (BM, EN, ZH): puede generar mensajes de bienvenida como "Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu?" con CER medido de 0,0.
- Sistemas de anuncios o mensajes en punto de venta en Malasia: la salida en 24 kHz mono permite reproducir avisos de apertura o cierre con mezcla de chino mandarin y malayo.
- Contenido educativo o de divulgacion con mezcla de idiomas: la sintesis de frases tipo "Tolong check email dulu, I need the report by petang ni" es adecuada para ejemplos de aprendizaje de jerga local.
- Generacion de audiolibros o narraciones con control de tono y rango: los parametros `pitch` y `range` permiten ajustar expresividad para mantener consistencia entre fragmentos.
- Prototipado de voz para personajes en contenido en tamil romanizado: la capa `tamil_layer.py` convierte texto tamil a romanizacion malasia y aprovecha las reglas de pronunciacion malaya.
- Evaluacion y pruebas de pipelines ASR/TTS: los CER publicos por idioma y el post-filtro de ecualizacion permiten medir calidad de sintesis de forma reproducible con Scicom Tiny-Malaysian-STT.

## Benchmarks y rendimiento

Resultados publicados por el autor con Scicom Tiny-Malaysian-STT (CER, eq off), 10 frases solo de texto:

| Idioma | CER | Linea |
|---|---|---|
| BM | 0,188 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,206 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0,0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0,0 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 请问你们几点开门？ |
| Mediana | 0,00 | - |

Lineas de prueba con mezcla de tamil (el CER en `ta_*` subestima a Yogeshan porque Scicom no lee tamil):

| Linea | Yogesh v1 | Yogeshan v1 |
|---|---|---|
| manglish_1 | 0,070 | 0,035 |
| manglish_2 | 0,042 | 0,042 |
| zh_mix_1 | 0,000 | 0,000 |
| zh_mix_2 | 0,000 | 0,000 |
| ta_mix_1 | 0,119 | 0,155 |
| ta_mix_2 | 0,143 | 0,202 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- Tamaño del archivo ONNX int8: 9,27 MB, por lo que la huella de memoria del modelo es muy reducida.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del archivo cabe en cualquier GPU consumer actual e incluso en CPU.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime es susceptible de usarse.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090 y anteriores) y en CPU.
- Opciones de despliegue: `onnxruntime` con Python (`soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencia adicional: `yogeshan_v1_int8.onnx` no esta en git (los `.onnx` estan ignorados); debe copiarse junto a `synth.py`.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS yogeshan v1 (9,27 MB ONNX int8) | 9,27 MB | No aplica | BM, EN local, ZH, mezclas, tamil romanizado | Apache-2.0 | Hugging Face publico |
| Yogesh v1 (referencia en la model card) | No disponible | No aplica | BM, EN local, ZH, mezclas (sin tamil efectivo) | No disponible | Referenciado en la model card |
| Crystal v0.2 (voz base) | No disponible | No aplica | No disponible | No disponible | Referenciado en la model card |
| Kokoro v1.1 (vocabulario de referencia) | No disponible | No aplica | No disponible | No disponible | Referenciado en la model card |

No se dispone de mas datos comparativos (parametros, contexto, benchmarks) que los indicados. No se han evaluado modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no ha sido comprobado de oido por el propietario.
- La calidad en tamil es inferior o poco fiable: el CER de `ta_mix_1` (0,155) y `ta_mix_2` (0,202) empeora respecto a Yogesh v1, y el sintetizador de evaluacion (Scicom Tiny-Malaysian-STT) no lee tamil, por lo que las metricas subestiman el comportamiento real.
- El CER medido puede no reflejar inteligibilidad humana; depende del ASR de evaluacion.
- El checkpoints `yogeshan_v1_int8.onnx` no esta incluido en el repositorio git; el usuario debe colocar el archivo manualmente junto a `synth.py`.
- La ruta `D:\VoiceAITRaining\Yogeshan\yogeshan_v1\` citada en la model card corresponde al entorno del autor y no es transferible tal cual.
- El post-filtro de ecualizacion depende de `synth.py`, no del modelo ONNX; replicarlo requiere el script.
- El idioma tamil solo se soporta mediante romanizacion; texto tamil sin capa de conversion no se procesa correctamente.
- Existen posibles sesgos derivados del dataset de clonacion (~2.000 clips de una unica voz), no evaluados en la informacion disponible.
- No se ha publicado evaluacion de uso comercial ni de robustez ante entradas adversas.
- La licencia Apache-2.0 es compatible con uso comercial, pero la model card advierte de que pueden existir licencias upstream (CC BY-SA 4.0, CC BY 4.0) en diccionarios o lexicones de terceros cuyos terminos y creditos estan en el repositorio `suarify/kuih-tts` (`LICENSE` y `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1/resolve/main/samples/01_BM.wav (y analogos 02 a 10)
- Muestra comparativa tamil: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1/resolve/main/samples/yogesh_vs_yogeshan_tamil.mp3
- Cuenta de Kaggle referenciada en la model card: seanlon
- No se dispone de enlaces a papers, blogs ni demos adicionales en la informacion proporcionada.
