# ramin-mahmoodi/Chatterbox-Persian-Expressive

## Resumen

Chatterbox Persian Expressive (V2.5) es un checkpoint de texto a voz (TTS) en persa (farsi) construido sobre la arquitectura Chatterbox T3 Multilingual de Resemble AI. Lo publica el desarrollador independiente ramin-mahmoodi como un ajuste fino del modelo base ResembleAI/chatterbox, con un backbone tipo Llama de aproximadamente 536 millones de parametros. Resuelve el problema de la sintesis de voz natural en persa, un idioma con escasa cobertura en sistemas TTS de calidad, incorporando clonacion de voz zero-shot y control de expresividad.

El checkpoint se distribuye como un fichero safetensors de 292 claves que sustituye directamente el modulo `t3` del modelo multilingue original, lo que permite integrarlo sin reentrenar el resto del pipeline. Se ha entrenado con unas 465 horas de voz persa filtrada mediante DNSMOS P.835, combinando narracion de estudio, dialogo conversacional multi-hablante, doblaje de cine y YouTube y un corpus emocional de seis clases.

Su relevancia actual radica en tres factores: cobertura nativa de diacriticos persas (vocales y ezafe), clonacion de voz zero-shot a partir de 5-10 segundos de audio y una velocidad de inferencia de aproximadamente 3 veces tiempo real (RTF aproximadamente 0,35) en GPU modernas, todo bajo licencia MIT, lo que lo hace apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox T3 Multilingual (backbone Llama, aproximadamente 536M) |
| Parametros totales | aproximadamente 536 millones (backbone T3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en safetensors; soporte de cuantizacion no documentado) |
| Idiomas soportados | persa (farsi) |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero `t3_fa_expressive.safetensors`, 292 claves) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Chatterbox T3 Multilingual de Resemble AI, cuyo modulo T3 emplea un backbone tipo Llama de aproximadamente 536 millones de parametros para la generacion de tokens acusticos. El ajuste se entrega como un reemplazo directo del checkpoint `t3` del modelo multilingue, manteniendo el resto del pipeline (decoder y vocoder) del modelo base. No se documenta en la informacion disponible el numero exacto de tokens de texto utilizados ni detalles del regimen de entrenamiento (RLHF, DPO u otros).

El corpus de entrenamiento declarado suma aproximadamente 465 horas de voz persa, filtradas con Microsoft DNSMOS P.835 en GPU. Incluye narracion de estudio (Mana-TTS), voz conversacional multi-hablante, dialogos de YouTube y cine filtrados y un conjunto de habla emocional persa en seis clases (angry, surprised, happy, sad, fearful, neutral). El checkpoint final es un model soup compuesto por un 75 % de la version V2.5 y un 25 % de la V2, combinando prosodia expresiva conversacional y cinematografica con diccion diccion de estudio. Entre las innovaciones destacables figuran el control dinamico de `exaggeration` (rango 0,35 a 0,70), el respeto de diacriticos persas opcionales y un motor auxiliar (`persian_tts_engine.py`) con etiquetado automatico de ezafe y troceado multiparrafo.

## Capacidades

- Sintesis de voz (texto a voz) en persa con prosodia natural y control de expresividad.
- Clonacion de voz zero-shot a partir de una referencia de 5-10 segundos de hablantes no vistos.
- Control de emocion y exageracion mediante el parametro `exaggeration` (0,35 a 0,70 en los ejemplos publicados).
- Soporte nativo de diacriticos persas (vocales cortas y marcas de ezafe), con ejemplos como `باوَرِت` frente a `باوَرَت`.
- Etiquetado automatico de ezafe y troceado de texto largo multiparrafo mediante `persian_tts_engine.py`.
- Manejo de numeros en persa (conversion mediante `num2fawords`) y de texto conversacional con signos de interrogacion.
- Generacion de audio de hasta al menos 29,81 segundos en un solo ejemplo publicado (clon de voz multiparrafo).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Doblaje y localizacion de contenido audiovisual al persa: el modelo clona voces de dobladores a partir de 5-10 segundos de referencia, como demuestran los ejemplos con voces de Tahami, Medghalchi, Yakideh y Shokoofandeh, lo que permite generar pistas de doblaje sinteticas para cine y series.
- Audiolibros y narracion de estudio: la combinacion de diccion de estudio (componente Mana-TTS) y control de `exaggeration` en torno a 0,4 permite narrar textos largos con prosodia estable y sin fatiga vocal.
- Asistentes de voz para atencion al cliente en persa: la sintesis conversacional con numeros y preguntas (ejemplo de reserva de billetes de tren) encaja en flujos de IVR y respuesta automatizada donde se requiere naturalidad y pronunciacion correcta de cifras.
- Accesibilidad y lectura de contenido para personas con discapacidad visual: el motor incluye troceado multiparrafo y etiquetado de ezafe, lo que facilita convertir articulos y documentos largos en audio inteligible.
- Produccion de contenido para redes y podcast: el RTF de aproximadamente 0,35 en GPU modernas permite generar audio mas rapido que tiempo real, adecuado para pipelines de publicacion automatizada.
- Prototipado de videojuegos y experiencias interactivas: la clonacion zero-shot permite dar voz a multiples personajes sin grabar locuciones dedicadas, con control emocional por linea de dialogo.
- Investigacion en TTS persa: al ser un checkpoint MIT sobre una arquitectura abierta, sirve como base para experimentos de prosodia, diacritizacion y evaluacion de calidad en farsi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento objetivo es el RTF (factor de tiempo real) de aproximadamente 0,35 en GPU modernas, es decir, unas 3 veces mas rapido que tiempo real, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de aproximadamente 536M de parametros en safetensors (repo de 2,2 GB), la inferencia en precision nativa requiere del orden de pocos GB de VRAM, aunque la cifra exacta no esta documentada.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona "GPU modernas" para el RTF de aproximadamente 0,35.
- Compatibilidad con GPU de consumo: probable por el tamano del modelo, pero no confirmada en la informacion disponible.
- Opciones de despliegue: la libreria `chatterbox-tts` junto con `safetensors`, `soundfile`, `transformers`, `sentencepiece`, `num2fawords` y `huggingface_hub`, mas el motor `persian_tts_engine.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de aproximadamente 0,35 en GPU modernas (aproximadamente 3 veces tiempo real); no se publican cifras de latencia absoluta ni de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Chatterbox Persian Expressive (V2.5) | aproximadamente 536M | no disponible | persa | MIT | Clonacion zero-shot, diacriticos persas, RTF aproximadamente 0,35 |
| ResembleAI/chatterbox (modelo base) | aproximadamente 536M | no disponible | multilingue | MIT | Modelo original sin ajuste especifico de persa; sin ezafe ni corpus persa dedicado |
| Alternativas TTS persa open source | no disponible | no disponible | persa | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros sistemas TTS persa de forma rigurosa; las cifras de rendimiento comparativo no estan publicadas.

## Limitaciones y advertencias

- El modelo solo soporta persa (farsi); no se documenta comportamiento en otros idiomas.
- Riesgo de alucinacion acustica y artefactos en textos muy largos o con diacritizacion ambigua; el propio autor incluye un motor auxiliar de ezafe para mitigar errores de pronunciacion.
- La clonacion de voz zero-shot plantea riesgos de suplantacion de identidad y uso indebido; la licencia MIT no impone restricciones de uso etico, por lo que la responsabilidad recae en el integrador.
- No se documentan sesgos especificos de genero, acento o registro; el corpus incluye voces de estudio, doblaje y conversacional, lo que puede sesgar el estilo hacia registros formales o de doblaje.
- El checkpoint es un reemplazo parcial del modelo base: requiere el pipeline Chatterbox completo y puede no funcionar de forma aislada.
- No se publican benchmarks objetivos de calidad (MOS, WER) ni evaluaciones independientes; las muestras de audio son la unica evidencia de calidad.
- El modelo tiene 0 descargas y 5 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.
- No se documentan requisitos exactos de VRAM ni soporte de cuantizacion, lo que dificulta planificar despliegues en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Muestras de audio: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive/resolve/main/samples/01_mana_cinema.wav (y el resto de ficheros en la carpeta `samples/`)
- Manifiesto de muestras: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive/blob/main/samples/samples_manifest.json
- Checkpoint: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive/blob/main/t3_fa_expressive.safetensors
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos fuera de Hugging Face.
