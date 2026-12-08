# Stavion-Colquitt/MIDI-GPT-LM2

## Resumen

MIDI-GPT-LM2 es un modelo GPT entrenado desde cero por Stavion-Colquitt para generar musica simbolica en formato MIDI multi-instrumento. Con 17,7 millones de parametros, es un modelo deliberadamente pequeno que representa todas las pistas de una cancion como un unico flujo de tokens (MidiTok REMI con tokenizacion BPE de 8.192 tokens), donde tokens de instrumento indican que pista interpreta cada evento. Esto le permite generar arreglos completos y no solo lineas melodicas aisladas.

El modelo se entrena sobre el Lakh MIDI Dataset (1.240 millones de tokens) en una unica RTX 2060 durante aproximadamente 24 horas, lo que lo convierte en un ejemplo de entrenamiento de bajo coste y reproducible. Su relevancia actual es doble: por un lado, demuestra que la generacion de musica simbolica multi-pista es viable con recursos de consumo; por otro, el autor lo emplea explicitamente como linea base nula (null control) frente a sus modelos posteriores LM 3 y LM 4, que si aceptan peticiones condicionadas.

La arquitectura es un transformer decoder-only de 8 capas, 6 cabezas de atencion, dimension de modelo 384 y contexto de 1.024 tokens, con embeddings atados. La licencia es MIT tanto para codigo como para pesos, lo que facilita su reutilizacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas, 6 cabezas, d_model 384, embeddings atados) |
| Parametros totales | 17.735.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de musica simbolica, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32), con config.json y tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con 6 cabezas de atencion, dimension de modelo 384 y embeddings atados entre entrada y salida. El contexto maximo es de 1.024 tokens. La tokenizacion se realiza con MidiTok en representacion REMI seguida de BPE, con un vocabulario de 8.192 tokens; el token de fin de cancion tiene el id 2. La innovacion principal es la representacion unificada: todas las pistas de una cancion se serializan en un unico flujo de tokens, y tokens de instrumento especifican que pista toca cada evento, lo que permite al modelo generar arreglos multi-instrumento de forma nativa.

El entrenamiento se realizo desde cero sobre el Lakh MIDI Dataset, con 1.240 millones de tokens, en una unica RTX 2060 durante unas 24 horas. El checkpoint publicado corresponde a la mejor extension del entrenamiento (paso 112.000), con una perdida de validacion de 1,3055 y perplejidad de 3,69 sobre los 19,8 millones de tokens de validacion (archivos de Lakh nunca vistos en entrenamiento). La model card no menciona RLHF, DPO ni ajuste por preferencias; se trata de un modelo puramente preentrenado en modelado de lenguaje sobre musica simbolica.

## Capacidades

- Generacion de musica simbolica multi-instrumento en formato MIDI, con todas las pistas de una cancion generadas de forma conjunta.
- Produccion de arreglos tipo banda a temperatura 0,85 (bateria, bajo, guitarras, teclados o cuerdas), segun la model card.
- Generacion de archivos MIDI validos: 8 de 8 archivos validos en la evaluacion del autor.
- Modelado de tempo y estructura de cancion a nivel de tokens (aunque sin control condicionado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de lenguaje natural.
- No dispone de modo thinking, vision ni audio.
- No acepta condicionamiento por genero, tonalidad, tempo ni instrumentacion.

## Casos de uso

- Generacion de bocetos musicales: el modelo produce arreglos MIDI completos que un compositor puede importar en un DAW y editar, gracias a que serializa todas las pistas en un unico flujo y genera archivos MIDI validos.
- Linea base nula en investigacion: el autor lo emplea como control sin condicionamiento frente a LM 3 y LM 4, lo que permite medir cuanto de una metrica de control se debe realmente a la capacidad de seguir peticiones y cuanto al azar.
- Experimentacion educativa en musica simbolica: con 17,7 millones de parametros y entrenamiento en una RTX 2060, sirve para estudiar pipelines de tokenizacion REMI + BPE y modelado autorregresivo de MIDI sin grandes recursos.
- Generacion de datos sinteticos de MIDI: util para aumentar datasets de musica simbolica con material diverso, siempre que se revise la originalidad de las salidas.
- Prototipado de herramientas de acompanamiento: permite generar pistas de acompanamiento (bajo, bateria, teclados) que luego se filtran o se combinan manualmente en produccion musical.
- Investigacion sobre representacion multi-pista: su enfoque de flujo unico con tokens de instrumento es un punto de partida para estudiar alternativas de serializacion de musica polifonica.
- Pruebas de infraestructura de inferencia: su tamano reducido permite validar pipelines de generacion, conversion MIDI y evaluacion en entornos con GPU de consumo.

## Benchmarks y rendimiento

| Metrica | Run 1 best (paso 57.000) | Este modelo (paso 112.000) |
|---|---|---|
| Perdida de validacion | 1,3420 | 1,3055 |
| Perplejidad | 3,83 | 3,69 |

Evaluacion sobre 19,8 millones de tokens de validacion del Lakh MIDI Dataset (archivos nunca vistos en entrenamiento). Comparacion de canciones generadas frente a canciones reales de Lakh (3.072 tokens cada una, medianas):

| Metrica | Generado | Real (Lakh) |
|---|---|---|
| Pistas de instrumento | 1,5 | 7 |
| Notas por segundo | 4,8 | 21,7 |
| Canciones con bateria | 6/8 | 28/30 |
| MIDI valido | 8/8 | no disponible |

Resultados de la linea base nula (protocolo de 60 peticiones sembradas, 1.536 tokens, temperatura 0,9, top_k 50):

| Metrica | Este modelo | Azar (peticiones barajadas) | LM 3 | LM 4 |
|---|---|---|---|---|
| Tempo dentro del 10% | 17,5% | 19,0% | 55,9% | 52,5% |
| Tonalidad exacta | 1,8% | 4,4% | 37,3% | 64,4% |
| Instrumentos solicitados | 5,3% | 6,7% | 42,4% | 50,8% |

La correlacion de tempo con la peticion no vista es de Spearman 0,082, es decir, practicamente nula. No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,7 millones de parametros, unos 71 MB de pesos), mas el coste del contexto y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una RTX 2060.
- Cabe holgadamente en GPU de consumo: RTX 2060, RTX 3060, RTX 4090, GTX 1650 y similares.
- Opciones de despliegue: PyTorch nativo con el script `generate.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Dependencias de inferencia: `torch`, `miditok`, `symusic` y `safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIDI-GPT-LM2 | 17,7 M | 1.024 tokens | No | MIT | Hugging Face |
| MIDI-GPT LM 3 | no disponible | no disponible | Si (tempo, tonalidad, instrumentos) | no disponible | Referenciado por el autor, sin ficha propia en la informacion |
| MIDI-GPT LM 4 | no disponible | no disponible | Si (tempo, tonalidad, instrumentos) | no disponible | Referenciado por el autor, sin ficha propia en la informacion |

No se dispone de datos tecnicos de LM 3 y LM 4 mas alla de sus resultados en el protocolo de control (55,9% / 37,3% / 42,4% y 52,5% / 64,4% / 50,8% en tempo, tonalidad e instrumentos). No se han identificado en la informacion proporcionada otros modelos comparables de musica simbolica con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo pequeno con contexto corto: cubre aproximadamente medio minuto de una cancion tipica, lo que limita la coherencia a largo plazo.
- Sin condicionamiento: no acepta genero, tonalidad, tempo ni instrumentacion como entrada; la linea base nula confirma que no correlaciona con peticiones no vistas.
- Arreglos mas dispersos que las canciones reales: 1,5 pistas frente a 7 y 4,8 notas por segundo frente a 21,7.
- A temperatura 1,0 las canciones suelen terminar antes de tiempo; el autor recomienda 0,85.
- Riesgo de eco de patrones familiares: el Lakh MIDI Dataset es una coleccion colaborativa de transcripciones de canciones reales, por lo que las salidas pueden reproducir fragmentos reconocibles; conviene revisar cualquier material antes de publicarlo.
- No es un modelo de lenguaje natural: no procesa texto, no responde a instrucciones y no tiene capacidades de razonamiento, codigo ni matematicas.
- No se documentan sesgos especificos mas alla del sesgo de composicion del dataset de entrenamiento.
- Licencia MIT para codigo y pesos, lo que permite uso comercial; los datos de entrenamiento son CC BY 4.0 (Lakh MIDI Dataset), con atribucion a Colin Raffel.
- El proyecto se construyo con asistencia de IA (Claude, de Anthropic) para codigo y documentacion, segun declara el autor; las decisiones tecnicas y creativas son suyas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/MIDI-GPT-LM2
- Repositorio de codigo y entrenamiento: https://github.com/Stavion-Colquitt/MIDI-GPT
- Documentacion de la linea base nula y tempo: https://github.com/Stavion-Colquitt/MIDI-GPT/blob/main/docs/NULL_BASELINE_AND_TEMPO.md
- Lakh MIDI Dataset (referencia de datos): Colin Raffel, *Learning-Based Methods for Comparing Sequences, with Applications to Audio-to-MIDI Alignment and Matching*, tesis doctoral, Columbia University, 2016.
