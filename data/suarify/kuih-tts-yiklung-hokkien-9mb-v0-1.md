# Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1

## Resumen

kuih-tts-yiklung-hokkien-9mb-v0.1 es un modelo de sintesis de voz (TTS) en tailandes hokkien (minnan) desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de una voz masculina concreta, Yiklung, derivada de la voz de Yiklun y entrenada exclusivamente para hablar hokkien de Singapur y Malasia con entrada en caracteres hanzi, sin soporte para ingles, malayo ni mandarin.

El modelo ocupa 9,27 MB en formato ONNX int8 y esta pensado para inferencia local con `onnxruntime`, lo que lo hace desplegable en CPU y dispositivos con recursos muy limitados. Incluye un front end fonetico propio (`frontend/hokkien_layer.py`) que convierte hanzi en silabas hokkien con tonos usando el diccionario minnan del Ministerio de Educacion de Taiwan, junto con reglas y lexico especificos de Singapur y Malasia.

Su relevancia radica en ser una de las pocas alternativas abiertas y ligeras para TTS en hokkien, una lengua con muy poca cobertura en sistemas de sintesis. El modelo se entreno destilando a partir de MERaLiON-OmniVoice-Hokkien-TTS y verificando la calidad con MERaLiON-3-3B-ASR, con un CER mediano de 0,25 sobre 125 lineas de evaluacion nunca vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en dos etapas (etapa de texto + etapa de sonido), formato ONNX |
| Parametros totales | no disponible (repo de 0,0 GB segun metadatos; fichero int8 ONNX de 9,27 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | hokkien (minnan), variante Singapur/Malasia |
| Licencia | Apache-2.0 (con componentes derivados de terceros bajo CC BY-SA 4.0) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de TTS en dos etapas: una etapa de texto que procesa los `input_ids` del vocabulario Kokoro v1.1 generados por `frontend/hokkien_layer.py`, y una etapa de sonido que produce el audio final a 24 kHz mono. La salida se controla mediante tres parametros de inferencia: `speed` (velocidad), `pitch` (semitones arriba o abajo, por defecto 0) y `range` (amplitud del movimiento melodico, con 1 como valor normal).

El entrenamiento se realizo en tres pasos. Primero se clono la voz de referencia de Yiklun con MERaLiON-OmniVoice-Hokkien-TTS sobre 2.000 lineas hokkien del corpus Paradee Hokkien. Despues se validaron con MERaLiON-3-3B-ASR, conservando 1.351 clips con CER menor o igual a 0,35 y mediana de 0,23. Finalmente se ajustaron la etapa de texto (con early stopping en el paso 1.750) y la etapa de sonido (60 minutos, con `held_spec_loss` pasando de 3,87 a 2,41) usando esos clips filtrados.

El front end de hokkien convierte hanzi en silabas con tonos aplicando reglas especificas: la -h final es oclusion glotal, las vocales nasales llevan tilde, se aplican desplazamientos vocalicos locales (ing→eng, ir→u, er→e) y se palatalizan ts/s/j antes de i. Los tonos hokkien 1, 2, 3 y 5 reutilizan las marcas tonales del chino mandarin; los tonos 4, 7 y 8 usan tres marcas nuevas (ids 26-28). El lexico se apoya en el diccionario minnan taiwanes y en voces locales como 巴剎 (pa-sat) y 咖啡 (ko-pi).

## Capacidades

- Sintesis de voz en hokkien a partir de texto en hanzi.
- Voz masculina concreta (Yiklung), derivada de la voz de Yiklun.
- Control de velocidad, tono (en semitonos) y rango melodico.
- Front end G2P especifico para hokkien con reglas tonales y lexico de Singapur y Malasia.
- Inferencia en CPU y dispositivos con recursos muy limitados gracias al formato ONNX int8 de 9,27 MB.
- Salida de audio a 24 kHz mono.
- No soporta tool calling, agentes, vision, audio de entrada ni otras modalidades.
- No habla ingles, malayo ni mandarin; el autor recomienda usar Yiklun para esos idiomas.

## Casos de uso

- Sintesis de voz para aplicaciones comunitarias en hokkien: el modelo permite generar locuciones de anuncios, menus de voz o mensajes en hokkien para la comunidad sino-malaya y de Singapur, con un consumo minimo de recursos y sin dependencias de nube.
- Audiolibros y narracion de textos cortos en hokkien: dada la entrada directa en hanzi y la salida a 24 kHz, puede integrarse en pipelines de lectura automatica de noticias, cuentos o avisos locales.
- Sistemas de megafonia y avisos publicos en comercios y espacios publicos de Singapur y Malasia: el despliegue en CPU con `onnxruntime` facilita ejecutarlo en dispositivos embebidos o Raspberry Pi sin GPU.
- Generacion de dialogo para contenidos audiovisuales y educativos en hokkien: el control de tono y velocidad permite ajustar la entonacion a personajes o contextos docentes, y la voz permite doblar material didactico de lengua minnan.
- Investigacion en lengua hokkien y preservacion linguistica: el modelo, abierto bajo Apache-2.0, puede usarse para crear corpus sinteticos de hokkien, generar variantes para evaluar ASR o estudiar fenomenos tonales.
- Pruebas de prototipado de asistentes de voz para comunidades hokkien parlanes: permite construir prototipos rapidos de interfaces orales en hokkien sin necesidad de infraestructura de inferencia mayor.
- Integracion en aplicaciones ligeras de alta portabilidad: al caber en 9,27 MB en ONNX int8, es adecuado para apps moviles o de escritorio con requisitos estrictos de tamano y funcionamiento offline.

## Benchmarks y rendimiento

Evaluacion cualitativa sobre 125 lineas hokkien nunca vistas, puntuadas por MERaLiON-3-3B-ASR con normalizacion en chino simplificado:

| Metrica | Resultado |
|---|---|
| CER mediano (modelo) | 0,25 |
| CER mediano (clips del profesor) | 0,23 |
| Lineas con CER ≤ 0,35 | 77 / 125 |
| CER mediano en lineas de ≤ 5 caracteres | 1,2 (lineas debiles) |
| Lineas que el ASR confunde con ingles o malayo | 15 / 125 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre corpus publicos) en la informacion disponible. Los resultados por linea se encuentran en `samples/bench_qc.json`. El autor indica que el modelo aun no ha sido revisado auditivamente por el propietario y que parte del error se debe a variantes ortograficas del hokkien (这/即, 啥物/啥乜) en lugar de mala pronunciacion.

## Requisitos de hardware

- Inferencia solo con `onnxruntime`; el fichero int8 ocupa 9,27 MB y funciona en CPU sin GPU.
- Al no requerir GPU, cabe en cualquier portatil, Raspberry Pi o dispositivo movil con `onnxruntime`.
- GPU recomendadas: no aplicable; no se publican requisitos de GPU ni se recomienda ninguna en concreto. Cualquier GPU moderna puede ejecutarlo sobradamente si se usa un backend compatible con ONNX.
- Opciones de despliegue: `onnxruntime` como backend principal; el autor no menciona soporte en vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.
- Instalacion declarada por el autor: `pip install onnxruntime soundfile numpy opencc-python-reimplemented`, con sintesis via `python synth.py "汝今仔日欲去佗位食飯？" out.wav`.
- Salida de audio a 24 kHz mono.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kuih-tts-yiklung-hokkien-9mb-v0.1 | TTS hokkien, onnx int8 | 9,27 MB | no disponible | Apache-2.0 | Voz masculina unica, hokkien Singapur/Malasia, CER mediano 0,25 |
| MERaLiON-OmniVoice-Hokkien-TTS | TTS hokkien, base | no disponible | no disponible | no confirmada en esta ficha | Modelo profesor usado para destilar; el autor declara confirmacion de licencia por parte del propietario |
| Xiklun / Yiklun (voces base de Suarify) | TTS multilingue (ingles, malayo, mandarin) | no disponible | no disponible | Apache-2.0 segun el repositorio kuih-tts | Recomendado por el autor para idiomas distintos del hokkien |
| MERaLiON-3-3B-ASR | ASR (verificador) | ~3B | no disponible | no confirmada en esta ficha | No es TTS; se uso para filtrar y evaluar el corpus hokkien |

No se han encontrado en la informacion disponible otros modelos TTS abiertos especificos de hokkien comparables en tamano y licencia.

## Limitaciones y advertencias

- El modelo habla unicamente hokkien; no soporta ingles, malayo ni mandarin. Para esos idiomas el autor remite a Yiklun.
- Las lineas de 5 caracteres o menos son debiles: el CER mediano en ese subconjunto es 1,2 y el ASR confunde 15 de las 125 lineas con ingles o malayo.
- Parte del error se atribuye a variantes ortograficas del hokkien (这/即, 啥物/啥乜) que el ASR transcribe de forma diferente, no necesariamente a mala pronunciacion.
- El autor indica que la salida aun no ha sido revisada auditivamente por el propietario, por lo que la calidad perceptiva no esta validada formalmente.
- El front end depende de reglas especificas de Singapur y Malasia; otros dialectos hokkien (Taiwan, Fujian, etc.) pueden pronunciarse de forma incorrecta.
- Requiere el diccionario minnan taiwanes y la pieza `hokkien_g2p.py` de Paradee bajo licencia Apache-2.0; el lexico proviene de g0v/moedict-data-twblg bajo CC BY-SA 4.0, por lo que los terminos derivados quedan sujetos a esa licencia.
- Los metadatos del repositorio indican tamano 0,0 GB y el autor aun no ha actualizado la model card con datos de parametros totales, licencias completas de todos los componentes ni revision auditiva.
- No se declaran sesgos especificos, pero, al entrenarse sobre un corpus de habla hokkien de Singapur y Malasia con una sola voz de referencia, la diversidad de hablantes y acentos es limitada.
- Uso comercial permitido por Apache-2.0 en los pesos y el codigo, siempre que se respeten las atribuciones de los componentes de terceros (CC BY-SA 4.0 del lexico minnan).

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Repositorio GitHub (kuih-tts): https://github.com/suarify/kuih-tts
- Samples de audio (ruta base): https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1/resolve/main/samples/
- Resultados de benchmark (ruta): https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1/resolve/main/samples/bench_qc.json
- Front end hokkien y aviso de licencias: frontend/vendor/paradee_hokkien/NOTICE y frontend/vendor/paradee_hokkien/hokkien_g2p.py dentro del repositorio
- Fuente del lexico minnan: https://github.com/g0v/moedict-data-twblg
- Modelo profesor citado: MERaLiON-OmniVoice-Hokkien-TTS
- Verificador citado: MERaLiON-3-3B-ASR
