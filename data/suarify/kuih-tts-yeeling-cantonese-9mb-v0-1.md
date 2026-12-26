# Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1

## Resumen

kuih-tts-yeeling-cantonese-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) especializado exclusivamente en cantonés, publicado por el usuario Suarify en Hugging Face el 23 de diciembre de 2026. Se trata de un modelo compacto de 9,27 MB en formato ONNX cuantizado a int8, derivado de la familia Kuih TTS (voz Yeeling, voz femenina, inicialización Yeeling con K 64) y orientado a entornos con recursos muy limitados. Acepta texto en hanzi (tradicional o simplificado) y devuelve audio mono a 24 kHz con controles de velocidad, tono (pitch en semitonos) y rango de entonación.

El modelo se construyó mediante destilación a partir de un profesor: OmniVoice (`k2-fsa/OmniVoice`, idioma `yue`) clonó una voz de referencia sobre 2.000 frases cotidianas en cantonés del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0); SenseVoiceSmall (`iic/SenseVoiceSmall`, idioma `yue`) filtró las grabaciones y se retuvieron 1.741 con error de caracteres ≤ 0,35 (mediana 0,15). Sobre esas muestras se ajustaron las etapas de texto y sonido del estudiante.

Su relevancia actual reside en que demuestra que es posible obtener TTS de cantonés con huella mínima (menos de 10 MB) y licencia permisiva, algo poco común en un idioma con cobertura escasa en modelos de voz open source. Es un lanzamiento muy reciente (0 descargas y 0 likes en el momento de la consulta) y, según declara el propio autor, todavía no ha sido validado auditivamente de oído por el propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline TTS estilo Kokoro v1.1; modelo en dos etapas: etapa de texto y etapa de sonido, según la model card) |
| Parametros totales | No disponible (tamaño de pesos: 9,27 MB en int8 ONNX) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada por `input_ids` de longitud T variable) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Cantonés (`yue`); solo hanzi, tradicional o simplificado |
| Licencia | CC-BY-4.0 (según frontmatter; la model card menciona además Apache-2.0 para pesos y código de ejecución, salvo donde una licencia upstream lo sustituya) |
| Formato de pesos | ONNX (int8) |
| Frecuencia de salida | 24 kHz, mono |
| Entradas | `input_ids` (int64 [1,T]), `speed` (float32), `pitch` (float32, semitonos), `range` (float32) |
| Front end | Hanzi → Jyutping (ToJyutping tras OpenCC s2hk) → IPA con marcas de tono |
| Libreria | ONNX Runtime (`onnxruntime`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se trata de un TTS ONNX con vocabulario Kokoro v1.1 (ids generados por `frontend/cantonese_layer.py`) y que el estudiante se compone de una "etapa de texto" y una "etapa de sonido" ajustadas por separado. La etapa de sonido se entrenó durante 60 minutos sobre el conjunto filtrado, con una evolución de `held_spec_loss` de 4,08 a 2,49.

El proceso de entrenamiento fue en dos fases: primero, el modelo profesor OmniVoice (`k2-fsa/OmniVoice`, idioma `yue`) clonó la voz de referencia de Yeeling sobre 2.000 líneas cotidianas en cantonés del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0); después, SenseVoiceSmall (`iic/SenseVoiceSmall`, idioma `yue`) transcribió cada clip y se conservaron 1.741 con error de caracteres ≤ 0,35 (mediana 0,15). La capa de front end convierte hanzi en Jyutping mediante ToJyutping (tras normalizar con OpenCC s2hk) y luego a IPA dentro del vocabulario del modelo; los tonos 1, 2 y 4 reutilizan las marcas de tono mandarín con formas de contorno similares (55, 25, 21) y los tonos 3, 5 y 6 emplean tres marcas nuevas (₃, ₅, ₆; ids 26-28).

## Capacidades

- Síntesis de voz en cantonés exclusivamente, con entrada en hanzi tradicional o simplificado.
- Control de velocidad (`speed` >1 acelera), tono (`pitch` en semitonos, por defecto 0) y rango melódico (`range`: 0,5 más plano, 1,5 más vivo).
- No habla inglés, malayo, mandarín ni hokkien; para esos idiomas el autor remite a otros modelos de la familia (Yeeling "rojak" o Yeelian para hokkien).
- Salida de audio a 24 kHz mono, adecuada para voz telefónica, avisos y lectura de texto.
- Ejecución en CPU con ONNX Runtime (no requiere GPU para inferirse en el tamaño indicado; no se ofrecen cifras de throughput).
- No dispone de clonación de voz en tiempo de inferencia, ni de tool calling, agentes, visión o audio de entrada.

## Casos de uso

- Locución de avisos ferroviarios o de transporte público en cantonés: el modelo genera frases cortas con entonación controlable gracias a las entradas `speed`, `pitch` y `range`, apropiadas para anuncios de estación reproducidos por megafonía o por aplicaciones móviles.
- Lectura en voz alta de noticias y artículos en hanzi simplificado o tradicional: la capa `cantonese_layer.py` normaliza la escritura con OpenCC s2hk y convierte a Jyutping antes de la síntesis, de modo que el usuario puede pasar texto sin anotación fonética.
- Integración en asistentes de voz para dispositivos embebidos: con un fichero ONNX de 9,27 MB y estado en CPU, el modelo encaja en Raspberry Pi o teléfonos de gama baja, donde se ejecuta con `onnxruntime` sin GPU.
- Accesibilidad para hablantes de cantonés: lectura de pantalla o mensajes de correo con voz femenina natural, útil para personas con dificultades de lectura o hispanohablantes que aprenden cantonés y usan el modelo como referencia de pronunciación.
- Generación de audio para estudios de idiomas o flashcards: el control de `speed` (<1 ralentiza) permite producir versiones pausadas de frases para ejercicios de repetición.
- Doblaje y postproducción de podcast o vídeos cortos en cantonés: la voz única (Yeeling) permite hacer narraciones consistentes con un presupuesto de espacio de disco mínimo y sin depender de servicios de nube.
- Datasets y evaluación: los ficheros `samples/bench_qc.json` y la descripción de la métrica de calidad permiten reproducir la evaluación con SenseVoice como referencia, útil para grupos que investiguen TTS de bajo recurso.

## Benchmarks y rendimiento

La model card solo publica métricas de calidad evaluadas con SenseVoice sobre 125 líneas de validation (nunca vistas en entrenamiento), con normalización a chino simplificado:

| Métrica | Valor |
|---|---|
| Error de caracteres mediano (125 líneas held-out) | 0,15 |
| Error de caracteres mediano en clips del profesor | 0,15 |
| Líneas con error ≤ 0,35 | 106 / 125 |
| Error de caracteres mediano en líneas de ≤ 5 caracteres | 0,38 (6 líneas) |
| `held_spec_loss` (etapa de sonido) | 4,08 → 2,49 tras 60 minutos de ajuste |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar, que no son aplicables a un modelo TTS. Tampoco hay valores de MOS ni de WER humanos; el propio autor indica que la salida "not yet ear-checked by the owner". Parte del error proviene de variantes de caracteres que el ASR transcribe de forma distinta (返 frente a 翻, 嘅 frente a 噶) y no de una pronunciación incorrecta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, pero por el tamaño del fichero ONNX int8 (9,27 MB) el modelo entra ampliamente en CPU sin GPU; el consumo de memoria adicional corresponde a ONNX Runtime y al vocabulario de front end, no desglosado por el autor.
- GPU recomendadas: no se indican; el modelo no está pensado para GPU, aunque puede ejecutarse sobre ella si el runtime ONNX lo permite.
- Cabe en consumer GPU: sí, cabe en cualquier GPU doméstica, y también en dispositivos sin GPU; el caso realista es CPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), más las dependencias declaradas `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son motores de modelos de lenguaje).
- Latencia y throughput estimados: no disponibles; el autor no publica tiempos de síntesis ni caracteres por segundo.
- Comando de ejemplo proporcionado por el autor: `python synth.py "你今日食咗飯未呀？" out.wav`.

## Comparativa con modelos similares

No se han publicado comparativas del autor con otros modelos TTS en cantonés, y la información disponible no incluye datos de referencia de modelos contemporáneos comparables. La propia model card menciona la existencia de otros modelos de la misma familia Kuih TTS (Yeeling "rojak" para mezcla de idiomas y Yeelian para hokkien), pero no aporta tablas de parámetros ni de rendimiento con las que contrastarlos.

| Modelo | Idioma | Tamaño | Licencia | Estado |
|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-9mb-v0.1 | Cantonés (yue) | 9,27 MB int8 ONNX | CC-BY-4.0 | Publicado en HF (0 descargas) |
| Yeeling (rojak) | Mixto (cantonés y otros) | No disponible | No disponible | Citado en la model card |
| Yeelian (hokkien) | Hokkien | No disponible | No disponible | Citado en la model card |
| OmniVoice (`k2-fsa/OmniVoice`, idioma yue) | Cantonés y otros | No disponible | No disponible (usado como profesor) | No disponible |

## Limitaciones y advertencias

- Solo habla cantonés: no procesa inglés, malayo, mandarín ni hokkien, y no se ha indicado comportamiento para texto mixto.
- La validación auditiva humana no se ha realizado; las métricas se apoyan en ASR (SenseVoice), que penaliza variantes ortográficas de caracteres y no refleja la naturalidad percibida ni posibles artefactos.
- En líneas cortas (≤ 5 caracteres) la mediana de error sube a 0,38, lo que sugiere menor precisión en frases muy breves o aisladas.
- Una sola voz (femenina, Yeeling), sin clonación en tiempo de inferencia; cualquier otra voz exigiría otro modelo o reentrenamiento.
- La licencia del frontmatter es CC-BY-4.0, pero el texto de la model card habla de Apache-2.0 para pesos y código con excepciones cuando aplique una licencia upstream; esta coexistencia exige revisar `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts` antes de un uso comercial en producción.
- El modelo se publicó el 23 de diciembre de 2026 con 0 descargas y 0 likes, y el repositorio aparece como 0,0 GB en HF aunque la model card indica 9,27 MB; conviene verificar la integridad de los ficheros descargados.
- El front end depende de OpenCC y de ToJyutping; errores de conversión (hanzi raros, neologismos, texto con números o emojis) pueden producir pronúnciaciones inesperadas, riesgo no mitigado en la documentación.
- No hay información sobre sesgos lingüísticos ni sobre el ámbito de vocabulario, pero el corpus de entrenamiento (escenarios cotidianos) y el filtrado a 1.741 clips limitan la cobertura registral y dialectal.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub de la familia de modelos: https://github.com/suarify/kuih-tts
- Muestras de audio (`samples/01_HK.wav` a `samples/10_HK.wav`): https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav (y análogos hasta `samples/10_HK.wav`)
- Resultados por línea de la evaluación: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1/resolve/main/samples/bench_qc.json
- Modelo profesor OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Modelo de verificación SenseVoiceSmall: https://huggingface.co/iic/SenseVoiceSmall
- Corpus de entrenamiento (CC-BY-4.0): https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- ToJyutping: https://pypi.org/project/ToJyutping/
- OpenCC Python: https://pypi.org/project/opencc-python-reimplemented/
