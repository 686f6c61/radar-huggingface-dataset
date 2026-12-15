# sulabhkatiyar/indic-tts-mini-train

## Resumen

`sulabhkatiyar/indic-tts-mini-train` es un repositorio de checkpoints de entrenamiento, logs y metricas de la familia Indic Tiny TTS, un conjunto de modelos acusticos multilingues de sintesis de voz (text-to-speech) para lenguas indias e ingles, desarrollados por el usuario de Hugging Face sulabhkatiyar. Los modelos siguen un diseno tipo Matcha-TTS, con alineamiento monotonico (monotonic alignment search) y flow matching OT-CFM, y dos tamanos: aproximadamente 9 millones y 26 millones de parametros. Se acompanan de un vocoder Vocos afinado para reconstruir audio a 24 kHz con 100 bandas mel.

El repositorio no contiene modelos listos para produccion, sino el material de entrenamiento: checkpoints rodantes en formato PyTorch (`.pt`), snapshots de hitos, registros de metricas en JSONL y configuraciones de ejecucion. Su proposito es la inspeccion y la reproducibilidad de los experimentos. Para inferencia directa, el autor remite a la coleccion Indic Tiny TTS Models.

Su relevancia actual radica en que cubre once lenguas (asames, bengali, ingles, guyarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu) con modelos de muy baja huella computacional (menos de 30 millones de parametros), lo que permite sintesis de voz en entornos con recursos limitados y abre la puerta a investigacion reproducible sobre TTS de bajo coste para lenguas con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (acoustic model): monotonic alignment search + OT-CFM flow matching; vocoder Vocos (24 kHz, 100 bandas mel) |
| Parametros totales | Aproximadamente 8,9M (modelos `L-*`) y aproximadamente 26M (modelos indicados en la model card); el vocoder no especifica numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la longitud de audio generado no se especifica) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `float`; no se documentan cuantizaciones) |
| Idiomas soportados | Asames (as), bengali (bn), ingles (en), guyarati (gu), hindi (hi), kannada (kn), malayalam (ml), marati (mr), oriya (or), punyabi (pa), tamil (ta), telugu (te) |
| Licencia | CC-BY-4.0 (repositorio); los datos y codigo derivados tienen licencias propias (ver limitaciones) |
| Formato de pesos | PyTorch `.pt` (checkpoints completos y snapshots de pesos); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Los modelos acusticos derivan de Matcha-TTS (licencia MIT, Shivam Mehta) y emplean un esquema de alineamiento monotonico junto con flow matching con transporte optimo (OT-CFM) para generar representaciones mel a partir de texto. La entrada es por caracteres en las ejecuciones `L-<lang>-chr-scratch-*`, entrenadas desde cero sobre dos voces por lengua (una femenina y una masculina), con aproximadamente 8,9 millones de parametros. Existen tambien ejecuciones previas multi-voz y de hindi (`A-*`, `B-hi-*`, `W-8-*`) con entrada por caracteres y por fonemas. El vocoder es Vocos (licencia MIT, Charactr Inc.), inicializado desde `charactr/vocos-mel-24khz` (entrenado en LibriTTS, CC-BY-4.0) y afinado sobre las voces de Rasa a 24 kHz y 100 bandas mel.

Los datos de entrenamiento provienen principalmente de Rasa (AI4Bharat, CC-BY-4.0), remuestreado de 48 kHz a 24 kHz, con estilos emocionales filtrados y un limite de 8 horas por voz en las ejecuciones de hindi y multi-voz. Las voces inglesas de las ejecuciones `L-en-*` y las voces `kn_lim` y `mr_lim` provienen de LIMMITS/SYSPIN (IISc, CC-BY-4.0). IndicTTS-English (IIT Madras) se uso solo en ejecuciones experimentales previas multi-voz. Las secuencias foneticas inglesas de las ejecuciones con entrada fonemica se generaron con eSpeak NG (GPL-3.0) como herramienta offline. No se documenta el numero total de tokens ni el uso de RLHF o DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue para once lenguas indias e ingles.
- Generacion de audio mel a 24 kHz mediante vocoder Vocos afinado.
- Modelos acusticos de dos tamanos (aproximadamente 9M y 26M parametros) para distintos compromisos de calidad y coste.
- Entrada por caracteres (ejecuciones `L-*`) y por fonemas (ejecuciones experimentales previas).
- Voces femenina y masculina por lengua en las ejecuciones `L-*`.
- Repositorio orientado a inspeccion y reproducibilidad: checkpoints completos con estado de optimizador y scheduler, snapshots de hitos, logs de metricas y registros de utilizacion de GPU.
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento, por no ser un modelo de lenguaje.

## Casos de uso

- Investigacion reproducible en TTS de bajo coste: el repositorio permite reanudar entrenamientos desde checkpoints completos (`ckpt_*.pt` con estado de modelo, EMA, optimizador y scheduler) y reproducir las curvas de validacion a partir de `train_log.jsonl`, util para estudiar tecnicas de flow matching en lenguas con pocos recursos.
- Generacion de voz para lenguas indias en dispositivos con recursos limitados: los modelos de aproximadamente 9M parametros son adecuados para sintetizar avisos, menus o respuestas cortas en asames, bengali, guyarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu en entornos embebidos o CPU.
- Locucion de contenidos educativos y accesibilidad: con dos voces por lengua, se puede generar audio para lectura de textos, materiales de aprendizaje o interfaces de accesibilidad en comunidades linguisticas indias.
- Evaluacion de vocoders: las ejecuciones `VOC-*` permiten comparar el afinado de Vocos a 24 kHz y 100 bandas mel sobre las voces de Rasa frente al modelo base `charactr/vocos-mel-24khz`.
- Estudio de estrategias de entrenamiento y reanudacion: las ejecuciones cortas `*-drill-*` y `probe-resume-*` sirven para validar procedimientos de parada y reanudacion en pipelines de entrenamiento distribuido.
- Base para modelos listos para produccion: los checkpoints y configuraciones sirven como punto de partida para afinar y exportar los modelos de la coleccion Indic Tiny TTS Models a formatos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los modelos (aproximadamente 9M y 26M parametros) y el vocoder Vocos, la huella deberia ser muy reducida, pero no se documentan cifras.
- GPU recomendadas: no disponible. El repositorio menciona sesiones de entrenamiento con dos modelos en paralelo, uno por GPU, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el bajo numero de parametros, aunque no se confirma en la informacion.
- Opciones de despliegue: los checkpoints son archivos PyTorch (`.pt`) y se cargan con `torch.load(..., map_location="cpu", weights_only=False)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indic Tiny TTS (este repositorio) | aproximadamente 9M y 26M (acustico) + Vocos | 11 lenguas indias e ingles | CC-BY-4.0 | Checkpoints de entrenamiento en Hugging Face |
| Matcha-TTS | No disponible en la informacion | Ingles principalmente | MIT (codigo) | Codigo en GitHub; modelos comunitarios |
| Vocos (`charactr/vocos-mel-24khz`) | No disponible en la informacion | No especificado | MIT | Pesos preentrenados en Hugging Face |
| Modelos de la coleccion Indic Tiny TTS Models | Mismos tamanos | 11 lenguas indias e ingles | No especificado | Modelos listos para uso en Hugging Face |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos de rendimiento de alternativas para contrastar.

## Limitaciones y advertencias

- El repositorio contiene checkpoints de entrenamiento, no modelos listos para inferencia; para uso directo hay que acudir a la coleccion Indic Tiny TTS Models.
- Los archivos `.pt` contienen metadatos Python junto a los tensores; la model card advierte de cargarlos solo si se confia en su origen (`weights_only=False`).
- Los datos de IndicTTS-English (IIT Madras) tienen una licencia propia de la TTS Consortium, TDIL, Meity; la redistribucion de material derivado bajo sus terminos no esta confirmada.
- eSpeak NG (GPL-3.0) se uso como herramienta offline para generar secuencias foneticas; conviene revisar implicaciones si se redistribuyen datos derivados.
- El vocoder se inicializo desde pesos entrenados en LibriTTS (CC-BY-4.0) y se afinó sobre Rasa; las obligaciones de atribucion de ambas fuentes aplican.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad subjetiva (MOS) en la informacion disponible.
- No se especifican limitaciones de longitud de audio generado ni de cobertura dialectal dentro de cada lengua.
- La licencia CC-BY-4.0 del repositorio exige atribucion; para uso comercial deben revisarse ademas las licencias de los datos y codigo derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tts-mini-train
- Coleccion Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset derivado indic-tts-mini-24k: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset indic-tts-multilingual-prepared: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Codigo Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- Codigo Vocos: https://github.com/gemelo-ai/vocos
- Pesos base del vocoder: https://huggingface.co/charactr/vocos-mel-24khz
