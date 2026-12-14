# XXXXRT/GPT-SoVITS-frontend

## Resumen

GPT-SoVITS-frontend es un repositorio de recursos de preprocesamiento de texto (frontend) para la familia de modelos de síntesis de voz GPT-SoVITS, publicado por el usuario XXXXRT. No contiene un modelo de lenguaje generativo, sino las tablas y ficheros auxiliares (JSON, texto y safetensors) necesarios para convertir texto en chino, inglés y mixto en representaciones fonéticas que alimentan las etapas posteriores del pipeline de TTS.

El repositorio está diseñado como componente compartido del pipeline GPT-SoVITS integrado en SGLang-Omni: el cargador lee el commit fijado por el repositorio de entrada y mapea estos ficheros al directorio `frontend/` del checkpoint local. Es relevante porque desacopla los recursos lingüísticos (diccionarios, etiquetador morfológico, predictor de palabras fuera de vocabulario) de los pesos del modelo acústico, facilitando su versionado y su reutilización entre las variantes v2Pro, v2ProPlus, v5turbo y v5dev.

El repositorio tiene un tamaño de 0,0 GB, sin descargas ni likes registrados, y su licencia es mixta, heredada de las fuentes originales de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de recursos de frontend de texto para TTS (tablas JSON, ficheros de texto y un predictor en safetensors) |
| Parametros totales | No disponible (no es un modelo neuronal único; incluye `english_phoneme_predictor.safetensors` de tamano no especificado) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino, ingles y texto mixto chino-ingles |
| Licencia | Mixta (`mixed-frontend-resources`): MIT, CMUdict BSD-style, Apache-2.0 y MIT segun el fichero |
| Formato de pesos | JSON, texto plano y safetensors |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado de extremo a extremo, sino de un paquete de recursos lingüísticos que implementa la fase de frontend (G2P, segmentacion y etiquetado) del pipeline GPT-SoVITS. Los ficheros `chinese_*.json` y `english_names.json` provienen de los recursos de texto de GPT-SoVITS (MIT); `english_cmudict.json` deriva de CMUdict (BSD-style); `english_homographs.json` y `english_phoneme_predictor.safetensors` provienen de g2p_en (Apache-2.0); `english_word_*.txt` de WordSegment (Apache-2.0); y `english_part_of_speech_tagger.json` del etiquetador perceptron promediado de NLTK (MIT).

La conversion sigue el diseño de inferencia de SGLang-Omni (PR 5263). El repositorio incluye un fichero `SHA256SUMS` con los digests de los ficheros distribuidos y conserva las licencias originales de cada fuente. No se documenta ningún proceso de entrenamiento, dataset ni técnica de optimización asociada a estos recursos.

## Capacidades

- Normalizacion y conversion de texto a fonemas (G2P) para chino, ingles y texto mixto.
- Prediccion de pronunciacion de palabras inglesas fuera de vocabulario mediante el predictor en safetensors.
- Resolucion de homografos en ingles (`english_homographs.json`).
- Segmentacion de palabras en ingles (`english_word_*.txt`).
- Etiquetado de categoria gramatical en ingles (perceptron promediado de NLTK).
- Integracion como componente `frontend/` en el pipeline de SGLang-Omni GPT-SoVITS (`sgl-omni serve --model-path`).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Sintesis de voz en chino e ingles con GPT-SoVITS: el componente convierte el texto de entrada en fonemas y etiquetas que alimentan el modelo acustico de las variantes v2Pro, v2ProPlus, v5turbo o v5dev.
- Despliegue de TTS en produccion con SGLang-Omni: se pasa un repositorio de entrada completo a `sgl-omni serve --model-path` y el cargador mapea estos ficheros a `frontend/` del checkpoint local, evitando duplicar recursos linguisticos por variante.
- Procesamiento de texto mixto chino-ingles: util en asistentes y locuciones donde una misma frase combina caracteres chinos y palabras inglesas, gracias a las tablas y al predictor OOV.
- Verificacion de integridad en pipelines de CI: el fichero `SHA256SUMS` permite comprobar los digests de los recursos distribuidos antes de empaquetar un checkpoint.
- Reutilizacion de recursos G2P en otros proyectos: los ficheros derivados de g2p_en, CMUdict y WordSegment pueden emplearse en tareas de normalizacion fonetica inglesa fuera de GPT-SoVITS, respetando sus licencias.
- Auditoria de licencias: la tabla de origen y licencia del repositorio facilita el cumplimiento legal al distribuir checkpoints que incorporan estos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,0 GB y no contiene pesos de un modelo acustico.
- GPU recomendadas: no aplica al frontend; las requiere el modelo GPT-SoVITS completo que consuma estos recursos.
- Cabe en GPU consumer: si, el componente en si no requiere GPU; el modelo acustico asociado depende de la variante elegida.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path`); no se documentan otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Componente | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-SoVITS-frontend | Recursos de frontend G2P para TTS | Chino, ingles, mixto | Mixta (MIT, BSD-style, Apache-2.0) | Hugging Face, 0 descargas |
| Recursos de texto de GPT-SoVITS | Tablas de texto originales | Chino, ingles | MIT | GitHub (RVC-Boss/GPT-SoVITS) |
| g2p_en | G2P ingles | Ingles | Apache-2.0 | GitHub (Kyubyong/g2p) |
| CMUdict | Diccionario de pronunciacion | Ingles | BSD-style | GitHub (cmusphinx/cmudict) |

No se dispone de modelos comparables de la misma categoria con datos de rendimiento publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo recursos de preprocesamiento linguistico.
- Cobertura limitada a chino e ingles; no se declaran otros idiomas.
- La licencia es mixta y cada fichero hereda terminos distintos (MIT, BSD-style, Apache-2.0); es obligatorio revisar la tabla de origen antes de uso comercial.
- El predictor de palabras fuera de vocabulario y las tablas solo cubren ingles; el chino depende de los ficheros `chinese_*.json`.
- Repositorio sin descargas ni likes y con fecha de creacion posterior a la actualidad declarada (2026-12-14), lo que impide validar su adopcion o mantenimiento.
- Depende de la version concreta del pipeline SGLang-Omni (PR 5263) para el mapeo de ficheros a `frontend/`; cambios en ese pipeline pueden romper la carga.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad del G2P.

## Enlaces

- Hugging Face: https://huggingface.co/XXXXRT/GPT-SoVITS-frontend
- Licencia y fuentes: https://huggingface.co/XXXXRT/GPT-SoVITS-frontend#source-and-license
- SGLang-Omni PR 5263: https://github.com/sgl-project/sglang-omni/pull/5263
- GPT-SoVITS (recursos de texto): https://github.com/RVC-Boss/GPT-SoVITS/tree/6d51ffceafbf240145619af4c92408a6e54b7924/GPT_SoVITS/text
- CMUdict: https://github.com/cmusphinx/cmudict
- g2p_en: https://github.com/Kyubyong/g2p
- WordSegment: https://github.com/grantjenks/python-wordsegment
- NLTK averaged perceptron tagger: https://github.com/nltk/nltk_data/blob/gh-pages/packages/taggers/averaged_perceptron_tagger_eng.xml
- Variantes relacionadas: https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro · https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus · https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo · https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev
