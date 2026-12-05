# takuma104/pmvc-tts

## Resumen
PMVC-TTS es un sistema de texto a voz (TTS) en japones e ingles desarrollado por takuma104, disponible en Hugging Face bajo licencia CC BY 4.0. A diferencia de los TTS convencionales, sus modelos no generan una forma de onda: producen una pista de control de 21 canales a 100 fotogramas por segundo que describe como se mueven la lengua, la mandibula, los labios, el paladar blando y las cuerdas vocales, y con cuanto empuje actuan los pulmones. El sonido se sintetiza a partir de esa pista mediante CHIMERA, una simulacion fisica de la via aerea creada por Jameson Hodge (licencia MIT), sin vocoder neuronal ni audio grabado en ningun punto de la cadena.

El proyecto nace de un estudio sobre un codec neuronal de voz cuyo decodificador es un modelo fisico: si el latente describe el movimiento del tracto vocal, un latente parcialmente erroneo sigue produciendo un sonido que una persona podria haber emitido. Cada modelo de TTS pesa 19 millones de parametros y se apoya en un encoder (45 millones de parametros adicionales sobre wav2vec 2.0) que convierte grabaciones en pistas de control sin transcripcion. El codigo, los experimentos y un informe tecnico estan en el repositorio del proyecto.

Es relevante porque representa una via alternativa a los TTS basados en vocoders: la salida es interpretable (articuladores), editable en tiempo real (tono, brillo, ritmo) y ejecutable directamente en el navegador mediante WebAssembly, sin instalar nada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech 2 (fonemas → duraciones → fotogramas) + encoder wav2vec 2.0 ajustado con red recurrente |
| Parametros totales | 19 M por modelo TTS (ja, en); encoder: 45 M adicionales sobre wav2vec2-base-960h |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (salida a 100 fotogramas/s, 21 canales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY 4.0 (CHIMERA: MIT; wav2vec2-base-960h: Apache-2.0) |
| Formato de pesos | safetensors + archivos JSON de configuracion |

## Arquitectura y entrenamiento
El sistema consta de tres piezas. El encoder (J2) convierte una grabacion en una pista de control: pasa por wav2vec 2.0 (facebook/wav2vec2-base-960h, con sus ultimas seis capas ajustadas) y una red recurrente. Se entrena en bucle cerrado: la pista generada se reproduce mediante un sustituto diferenciable de la voz simulada y el resultado se compara con la grabacion original usando caracteristicas de un modelo auto-supervisado (hubert-base-jtube, solo como referencia durante el entrenamiento). Los datos del encoder son la base TSP (Simplified BSD) y 3.600 clips de Emilia-YODAS, mitad japoneses y mitad ingleses (CC BY 4.0).

Los modelos de TTS tienen forma FastSpeech 2 (fonemas → duraciones → fotogramas) y aprenden de las pistas que el encoder genero para las grabaciones junto con su texto, con una segunda perdida a traves del mismo sustituto diferenciable. El modelo japones se entreno con Emilia-YODAS japones (7.045 clips, 11,9 horas, 799 hablantes; CC BY 4.0) y Mozilla Common Voice japones 27.0 (8.234 clips, 10,2 horas, 600 hablantes; CC0). El modelo ingles uso LibriTTS-R train-clean-100 (7.534 frases, 12,9 horas, 240 lectores; CC BY 4.0). Los hablantes no estan en los modelos publicados: la voz se define mediante dos configuraciones (voz grave y voz aguda) que resumen los valores de tono, ritmo y excursion de tono en la mediana de hombres y mujeres.

Una caracteristica destacable es que la salida no es audio sino una pista de control articulatoria, y la sintesis final la hace CHIMERA, una simulacion fisica del aire en un tubo conformado por los articuladores. El motor esta compilado a WebAssembly, lo que permite reproducir la voz en el navegador y ajustar tono y brillo mientras habla.

## Capacidades
- Texto a voz en japones e ingles mediante generacion de pistas de control articulatorio (21 canales, 100 fps).
- Control parametrico de la voz mediante cuatro diales: cuerpo (proporcion de voz aguda, 0-1), tono (Hz, canal propio de la pista), ritmo (fonemas por segundo) y brillo.
- Codificacion inversa: el encoder J2 convierte una grabacion en su pista de control sin necesidad de transcripcion.
- Ejecucion en navegador via WebAssembly (motor Rust), con ajuste de tono y brillo en tiempo real durante la reproduccion.
- Trazabilidad de datos: los hablantes de entrenamiento no estan embebidos en los modelos; la voz se define solo por las dos configuraciones de referencia (grave y aguda).
- No hay informacion sobre tool calling, agentes ni capacidades de razonamiento: es un modelo especializado en sintesis de voz.

## Casos de uso
- Sintesis de voz editable en tiempo real: un locutor o desarrollador puede ajustar tono y brillo mientras la voz habla, algo imposible con TTS de vocoder tradicionales, porque el tono es un canal de la pista.
- Investigacion en sintesis articulatoria: las pistas de control son interpretables y pueden analizarse o modificarse para estudiar como los movimientos de lengua, mandibula y labios producen el sonido.
- Demos web sin instalacion: el motor WebAssembly permite incrustar la voz simulada directamente en una pagina web; el Space oficial lo demuestra.
- Conversion de grabaciones a representaciones articulatorias: el encoder J2 permite obtener la pista de control de una grabacion existente sin transcripcion, util para analisis fonetico o como datos de entrenamiento.
- Generacion de voz con control de identidad sin clonar hablantes: la voz se define por posicion de cuatro diales, sin reproducir la voz de personas concretas del dataset, lo que reduce riesgos eticos de clonacion.
- Prototipado de codecs de voz con decodificador fisico: el proyecto sirve de base experimental para estudiar latentes robustos a errores, ya que un latente parcialmente incorrecto sigue produciendo voz plausible.
- Accesibilidad y lectura de texto en japones e ingles con voces parametrizables para aplicaciones embebidas.

## Benchmarks y rendimiento
El autor publica una evaluacion de inteligibilidad: cada modelo leyó frases de test no vistas, y Whisper (large-v3-turbo) transcribio lo que oyo; se reporta la tasa de error fonematico (PER) con intervalo del 95%, comparada con el mismo reconocedor sobre las grabaciones originales (suelo). Los datos publicados estan incompletos en la model card:

| Modelo | Frases | Grabaciones (suelo) | Voz grave | Voz aguda |
|---|---|---|---|---|
| `ja` | 200 de JVS | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) al tratarse de un modelo de texto a voz; la unica metrica disponible es el PER descrito, cuyos valores numericos no constan en la informacion proporcionada.

## Requisitos de hardware
- El repositorio pesa 0,3 GB; los pesos son muy ligeros (19 M de parametros por modelo TTS), por lo que la inferencia del TTS es viable en CPU.
- No hay datos publicados de VRAM requerida ni de latencia o throughput; al no haber vocoder neuronal pesado, la carga computacional principal esta en la simulacion fisica de CHIMERA.
- Despliegue documentado: servidor Python (`pmvc.serve`) con motor Rust compilado a WebAssembly para reproducir en el navegador; requiere Python 3.13, Rust (con target `wasm32-unknown-unknown`) y `uv`.
- No hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI: se trata de un proyecto de sintesis de voz, no de un LLM.
- No requiere GPU segun la documentacion disponible; no se mencionan GPUs recomendadas.

## Comparativa con modelos similares
| Modelo | Enfoque | Parametros | Salida | Licencia |
|---|---|---|---|---|
| PMVC-TTS (ja/en) | Sintesis articulatoria con modelo fisico (CHIMERA) | 19 M por modelo | Pista de control articulatoria (21 canales, 100 fps), audio via simulacion fisica | CC BY 4.0 |
| VITS / VITS2 | TTS end-to-end con vocoder neuronal | ~80-100 M (tipico) | Forma de onda directa | MIT / Apache-2.0 (segun variante) |
| StyleTTS 2 | TTS con difusion y vocoder | ~100 M (aprox.) | Forma de onda directa | MIT (codigo), pesos con restricciones no comerciales |
| Tacotron 2 + WaveNet | TTS clasico two-stage | ~50 M (Tacotron 2) | Espectrograma + vocoder neuronal | BSD / no comercial (pesos) |

PMVC-TTS se diferencia de todas las alternativas en que no genera audio directamente ni usa vocoder neuronal: su latente es interpretable y fisicamente plausible, y el audio se produce por simulacion. A cambio, su inteligibilidad reportada se evalua solo con un metodo (PER via Whisper) y los valores numericos no estan disponibles en la model card.

## Limitaciones y advertencias
- Los valores numericos de inteligibilidad (PER) no estan completos en la model card; conviene verificar el informe tecnico del repositorio antes de evaluar calidad para produccion.
- La pista de control solo es valida con la configuracion de voz incluida en los JSON y con CHIMERA en el commit exacto `e33221d` usado en el entrenamiento; cualquier cambio del simulador puede invalidar las pistas.
- Solo hay dos voces base (grave y aguda); no hay clonacion de voz ni banco de hablantes, lo que limita la variedad de identidades.
- Idiomas limitados a japones e ingles; no hay soporte para otros idiomas.
- Proyecto experimental (0 descargas en el momento de la ficha, 4 likes); no hay evidencia de uso en produccion ni de madurez del ecosistema.
- Requiere una cadena de construccion poco comun (Python 3.13, Rust, WebAssembly, `uv`), lo que puede complicar la integracion en pipelines estandar de ML.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero hay que respetar tambien las licencias de los datos de entrenamiento (CC BY 4.0, CC0, Simplified BSD) y de los componentes (CHIMERA: MIT; wav2vec 2.0: Apache-2.0).
- Al tratarse de voz sintetizada, aplican las consideraciones habituales sobre uso etico de TTS (suplantacion, deepfakes), aunque el diseño reduce el riesgo al no incluir voces de hablantes reales.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/takuma104/pmvc-tts
- Space de demostracion (ingles): https://huggingface.co/spaces/takuma104/pmvc-tts?en
- Space de demostracion (japones): https://huggingface.co/spaces/takuma104/pmvc-tts?ja
- Repositorio con codigo, experimentos e informe tecnico: https://github.com/takuma104/physical-modeling-voice-codec
- CHIMERA, sintetizador fisico del tracto vocal (Jameson Hodge, MIT): https://github.com/jamesondh/chimera-vocal-synth
- Modelo base del encoder: https://huggingface.co/facebook/wav2vec2-base-960h
- Modelo de referencia para entrenamiento: https://huggingface.co/sarulab-speech/hubert-base-jtube
