# ragav777vijay/pesu-translator-models

## Resumen

`ragav777vijay/pesu-translator-models` es un repositorio de modelos de traduccion automatica derivados de IndicTrans2 (AI4Bharat), convertidos a formato ONNX con cuantizacion dinamica int8 para su uso sin conexion en la aplicacion movil Android *Pesu Translator*. El repositorio agrupa tres paquetes de traduccion: indio-a-indio, indio-a-ingles e ingles-a-indio, cubriendo doce idiomas (once lenguas programadas de la India mas el ingles). No es un modelo entrenado desde cero, sino una conversion y empaquetado de los checkpoints destilados de IndicTrans2 publicados por AI4Bharat.

La relevancia practica reside en el formato: los modelos originales de IndicTrans2 estan pensados para inferencia en servidor con PyTorch/Hugging Face, mientras que esta version ofrece grafos ONNX separados de encoder y decoder, con cache de atencion, cuantizados a int8 y acompanados de los vocabularios en TSV, lo que permite ejecutar traduccion neuronal de calidad en dispositivos Android de gama media sin red. El tamano total del repositorio es de 0,8 GB.

El proyecto esta publicado bajo licencia MIT, heredada de los modelos originales, y su pipeline declarado en Hugging Face es `translation`. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2 destilado) |
| Parametros totales | ~320 M (indic-indic dist-320M) y ~200 M (indic-en / en-indic dist-200M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamica (onnxruntime) |
| Idiomas soportados | ta, hi, en, bn, gu, kn, ml, mr, or, pa, te, ur |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) + vocabularios TSV |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de IndicTrans2, un transformer encoder-decoder con tokenizacion BPE y preprocesado especifico para lenguas indicas: transliteracion de escrituras indicas a devanagari y prefijado de etiquetas de idioma `src tgt` en la entrada. Las conversiones incluidas corresponden a las variantes destiladas de AI4Bharat: `indictrans2-indic-indic-dist-320M` (traduccion entre lenguas indicas) e `indictrans2-indic-en-dist-200M` / `indictrans2-en-indic-dist-200M` (traduccion bidireccional con ingles).

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el empaquetado: cada carpeta contiene un `encoder.onnx` que incluye la atencion cruzada y las claves/valores asociados, un `decoder.onnx` de un solo paso con cache de autoatencion, y los vocabularios en TSV (`src_vocab.tsv` con pieza BPE, puntuacion e id; `tgt_vocab.tsv` con id y pieza). La cuantizacion int8 dinamica aplicada con onnxruntime reduce el peso y acelera la inferencia en CPU movil. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en los modelos originales.

## Capacidades

- Traduccion automatica neuronal entre lenguas indicas (indic-a-indic) con el paquete de 320 M.
- Traduccion indic-a-ingles y ingles-a-indic con los paquetes de 200 M.
- Cobertura de once lenguas programadas de la India: tamil, hindi, bengali, gujarati, kannada, malayo, marati, oriya, punyabi, telugu y urdu, mas ingles.
- Ejecucion completamente offline en Android mediante ONNX Runtime.
- Inferencia con cache de atencion (decoder de un paso), adecuada para generacion autoregresiva en dispositivo.
- Preprocesado integrado mediante vocabularios BPE en TSV y etiquetas de idioma `src tgt`.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de voz en tiempo real sin conexion: la aplicacion *Pesu Translator* usa estos grafos ONNX para traducir conversaciones habladas entre usuarios de distintas lenguas indicas o con angloparlantes, aprovechando que la cuantizacion int8 permite ejecucion en CPU movil sin servidor.
- Atencion al ciudadano en administraciones locales: un punto de informacion puede traducir consultas en tamil, hindi, bengali o urdu a ingles y viceversa en entornos con conectividad limitada, usando los paquetes indic-en y en-indic.
- Carteleria y documentos multilingues: generacion de versiones en varias lenguas indicas de avisos, formularios o prospectos mediante el paquete indic-indic, con el preprocesado de transliteracion a devanagari.
- Integracion en aplicaciones Android nativas: los archivos `encoder.onnx` y `decoder.onnx` se cargan con ONNX Runtime Mobile y los TSV se usan para tokenizar y detokenizar, lo que facilita el despliegue sin dependencias de Python.
- Traduccion de subtitulos o transcripciones en dispositivos de borde: el decoder de un paso con cache de autoatencion permite generar traducciones incrementalmente en equipos con poca memoria.
- Evaluacion y prototipado de MT indico en entornos sin GPU: los modelos destilados de 200-320 M en int8 caben en memoria de un portatil y sirven para comparar calidades entre pares de idiomas antes de pasar a modelos mayores.
- Traduccion de mensajes de usuario en plataformas de mensajeria con requisitos de privacidad: al ejecutarse en dispositivo, el texto no sale del terminal, lo que resulta adecuado para contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints (200-320 M en int8) se situa en el orden de cientos de MB, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible; el proyecto esta orientado a CPU movil con ONNX Runtime.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Mobile para Android); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pesu-translator-models (esta ficha) | ~200-320 M (destilado) | No disponible | 12 (11 indicos + en) | MIT | ONNX int8 |
| ai4bharat/indictrans2-indic-indic-dist-320M | 320 M | No disponible | Lenguas indicas | MIT | PyTorch/safetensors |
| ai4bharat/indictrans2-indic-en-dist-200M | 200 M | No disponible | Indico -> en | MIT | PyTorch/safetensors |
| ai4bharat/indictrans2-en-indic-dist-200M | 200 M | No disponible | en -> indico | MIT | PyTorch/safetensors |

La diferencia principal frente a los modelos originales de AI4Bharat es el formato (ONNX int8 con encoder y decoder separados y cache de atencion) y el enfoque offline para Android; en parametros y cobertura linguistica son equivalentes a los checkpoints destilados de origen.

## Limitaciones y advertencias

- Al ser conversiones de modelos destilados, la calidad es inferior a la de las variantes completas de IndicTrans2.
- El preprocesado es obligatorio: hay que transliterar a devanagari y anteponer las etiquetas `src tgt`; omitirlo degrada la traduccion.
- La cuantizacion int8 dinamica puede introducir perdida de calidad frente a los pesos originales en precision completa.
- La cobertura se limita a once lenguas indicas mas ingles; no se declara soporte para otras lenguas.
- No se han publicado benchmarks propios que validen la calidad tras la conversion y cuantizacion.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia publica de uso o validacion por terceros.
- La licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright de AI4Bharat incluido en cada carpeta.
- No se especifica la longitud maxima de secuencia soportada, lo que supone un riesgo para entradas largas en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ragav777vijay/pesu-translator-models
- Modelo original indic-indic: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M
- Modelo original indic-en: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Modelo original en-indic: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Paper de IndicTrans2: Gala et al., *IndicTrans2: Towards High-Quality and Accessible Machine Translation Models for all 22 Scheduled Languages of India*, TMLR 2023 (referenciado en la model card; sin URL directa en la informacion disponible).
