# Saystroke/whisper-large-v2-gguf

## Resumen

Saystroke/whisper-large-v2-gguf es una redistribucion en formato GGUF del modelo de reconocimiento automatico del habla openai/whisper-large-v2, cuantizado en Q8_0 y preparado para ejecutarse con el runtime transcribe.cpp dentro de la aplicacion Saystroke. El modelo original lo desarrollo OpenAI y esta orientado a transcripcion de audio y traduccion de voz a texto, con soporte para 99 codigos de idioma y deteccion automatica de idioma.

La variante publicada por Saystroke pesa 1,67 GB en disco con cuantizacion Q8_0 y declara 1.543.321.440 parametros completos segun los metadatos del Hub. Su relevancia practica radica en que permite inferencia local de un modelo Whisper Large v2 sin depender de servicios en la nube, usando un formato de pesos compacto y un runtime especifico para transcripcion.

Esta ficha describe la version GGUF redistribuida, no el checkpoint original de OpenAI. La model card indica que la conversion GGUF procede de una conversion de Handy y se redistribuye sin cambios, y que Saystroke no ha reproducido de forma independiente las metricas de calidad reportadas por la fuente upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento automatico del habla) |
| Parametros totales | 1.543.321.440 (1,5B segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | 99 codigos de idioma, incluidos af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo whisper-large-v2-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo base es openai/whisper-large-v2, un modelo de reconocimiento automatico del habla basado en una arquitectura transformer encoder-decoder disenada para transcribir audio y traducir voz a texto. La variante publicada por Saystroke no modifica la arquitectura: es una conversion a GGUF con cuantizacion Q8_0, redistribuida a partir de la conversion de Handy con el archivo whisper-large-v2-Q8_0.gguf y el hash SHA-256 704603cff0f82ddd7f7f51045e12e5c8f85a37a9edec72ab10fd8ede32220702.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card si confirma que el modelo original soporta deteccion automatica de idioma, traduccion y marcas temporales, y que la inferencia local se ejecuta mediante transcribe.cpp.

## Capacidades

- Transcripcion de voz a texto en 99 codigos de idioma.
- Deteccion automatica de idioma en el audio de entrada.
- Traduccion de voz a texto.
- Generacion de marcas temporales durante la transcripcion.
- Ejecucion local mediante el runtime transcribe.cpp y el formato GGUF.
- Integracion en la aplicacion Saystroke: descarga del modelo, seleccion y transcripcion tras detener la grabacion.
- No se documentan capacidades de vision, generacion de codigo, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo puede procesar grabaciones de audio multilingues en el equipo del usuario mediante transcribe.cpp, evitando el envio de audio a servicios externos.
- Generacion de subtitulos con marcas temporales: las marcas temporales permitidas por Whisper Large v2 facilitan la creacion de subtitulos sincronizados para videos y grabaciones.
- Traduccion de voz a texto para contenido multilingue: el soporte de traduccion permite convertir audio en otro idioma a texto en el idioma de destino declarado por el modelo.
- Deteccion automatica de idioma en flujos de atencion al cliente: el modelo puede identificar el idioma de una llamada o grabacion antes de enrutarla al proceso o equipo adecuado.
- Archivado y busqueda de audio en aplicaciones de escritorio: la transcripcion local de 1,67 GB de pesos Q8_0 permite indexar grabaciones sin infraestructura de servidor dedicada.
- Prototipado de funciones de dictado y transcripcion en herramientas internas: la licencia Apache 2.0 del modelo base y el formato GGUF facilitan pruebas locales con el runtime transcribe.cpp.

## Benchmarks y rendimiento

La model card incluye una medicion upstream para esta cuantizacion. Saystroke indica que no ha reproducido estas puntuaciones de forma independiente y que deben compararse en el mismo idioma y conjunto de prueba.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,65% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el archivo Q8_0 ocupa 1,67 GB en disco y la model card indica que debe reservarse memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no disponible; la informacion proporcionada no especifica modelos de GPU compatibles.
- Cabe en consumer GPU: no disponible; no se documentan requisitos minimos de VRAM ni pruebas en GPUs de consumo.
- Opciones de despliegue: transcribe.cpp en la aplicacion Saystroke; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Saystroke/whisper-large-v2-gguf | 1.543.321.440 | no disponible | WER 2,65% en LibriSpeech test-clean (medicion upstream citada) | apache-2.0 | GGUF Q8_0, 1,67 GB, runtime transcribe.cpp |
| openai/whisper-large-v2 | 1,5B | no disponible | modelo base de referencia; metricas de esta cuantizacion no disponibles | apache-2.0 | checkpoint original de OpenAI en Hugging Face |
| handy-computer/whisper-large-v2-gguf | no disponible | no disponible | fuente upstream de la medicion WER 2,65% para esta cuantizacion | no disponible | conversion GGUF citada en la model card |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de reconocimiento automatico del habla.

## Limitaciones y advertencias

- La model card indica que Saystroke no ha reproducido de forma independiente las metricas de reconocimiento reportadas por la fuente upstream.
- La cuantizacion Q8_0 puede introducir diferencias respecto al checkpoint openai/whisper-large-v2 original; no se documenta una comparacion cuantitativa en la informacion disponible.
- El modelo se distribuye como conversion GGUF para transcribe.cpp; no se documenta compatibilidad con otros runtimes.
- La longitud de contexto, los sesgos conocidos y el riesgo de alucinacion no estan documentados en la informacion proporcionada.
- La licencia del modelo es Apache 2.0 y es independiente de la licencia MIT de la aplicacion Saystroke; deben revisarse ambas por separado antes de su uso.
- El tamano de descarga indicado, 1,67 GB, es el tamano en disco del archivo GGUF; hay que anadir memoria para el motor y los buffers de audio.
- No se documentan requisitos de hardware ni rendimiento en produccion; deben validarse en el entorno de despliegue previsto.
- El repositorio muestra 0 descargas y 0 likes en los metadatos proporcionados, por lo que no hay evidencia de adopcion publica en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/whisper-large-v2-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/whisper-large-v2-gguf/resolve/main/whisper-large-v2-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-large-v2-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/whisper-large-v2-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Conversion GGUF upstream citada: https://huggingface.co/handy-computer/whisper-large-v2-gguf/blob/b64d145562182428ef04ca992b182aec8c61e578/README.md
