# ttsfree/mirror-suarify-kuih-tts-yiklung-hokkien-9mb-v0.1

## Resumen

`ttsfree/mirror-suarify-kuih-tts-yiklung-hokkien-9mb-v0.1` es un espejo sin modificaciones del repositorio `Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1`, un modelo de síntesis de voz (TTS) en formato ONNX int8 de 9,27 MB que genera audio en hokkien (minnan) a partir de texto en hanzi. Lo publica el usuario `ttsfree` para que las voces que consume la aplicación TTSFree4U sigan funcionando si el repositorio original se mueve o desaparece; el autor del modelo original es Suarify (cuenta de Kaggle `suarifymalaysia`) y la voz corresponde a "Yiklung", versión masculina derivada de la voz "Yiklun".

El modelo está diseñado con un alcance deliberadamente estrecho: solo habla hokkien con sabor de Singapur y Malasia, no inglés, malayo ni mandarín, y no genera audio a partir de texto libre sin un front-end de conversión grafema-fonema que transforma hanzi en sílabas con tonos. Su interés práctico no está en la calidad de vanguardia, sino en el tamaño (menos de 10 MB en int8) y en ser un caso real de destilación de un modelo docente grande hacia un modelo estudiante desplegable en navegador o en dispositivos de recursos limitados, además de documentar con inusual transparencia las cifras de evaluación y las restricciones de licencia asociadas.

La relevancia actual es doble: por un lado, amplía la cobertura de una lengua minoritaria con pocos recursos (hokkien, variedad minnan) dentro de un ecosistema de TTS abierto; por otro, es un ejemplo de cadena de custodia de licencias, porque aunque la model card declara Apache-2.0, el propio autor advierte de que el modelo estudiante se destiló de un docente no comercial y que el espejo clasifica la voz como "non-commercial / unclear".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de dos etapas: etapa de texto y etapa de sonido, exportado a ONNX; no se detalla el tipo de red) |
| Parametros totales | no disponible (el autor solo indica un "K 96" en la nomenclatura de la voz y un tamaño de fichero de 9,27 MB en int8) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; TTS con segmentación por front-end) |
| Tipos de cuantizacion | int8 (único artefacto publicado: `yiklung_v1_int8.onnx`) |
| Idiomas soportados | hokkien (minnan), variedad de Singapur y Malasia; no habla inglés, malayo ni mandarín |
| Licencia | Apache-2.0 en la model card; el espejo añade que el origen declara Apache-2.0 pero se destiló de un docente no comercial y clasifica la voz como no comercial / poco clara |
| Formato de pesos | ONNX (int8) + ficheros JSON de léxico de lectura (`dict-twblg.json`, `dict-twblg-ext.json`) |
| Frecuencia de salida | 24 kHz mono |
| Entradas del modelo | `input_ids` (int64, [1,T]), `speed` (float32), `pitch` (float32, semitonos, por defecto 0), `range` (float32, movimiento de tono) |

## Arquitectura y entrenamiento

El modelo se describe como un "Kuih TTS" con dos etapas: una etapa de texto y una etapa de sonido. No se especifica el tipo de red neuronal, el número de capas, la dimensión oculta ni el vocoder utilizado; la información disponible solo indica que el artefacto final es un ONNX int8 de 9.271.074 bytes y que la voz se identifica como "yiklung_v1" con la nomenclatura "Yiklun init, K 96".

El procedimiento de entrenamiento sí está detallado. Primero se generó un corpus docente: un modelo docente de hokkien clonó la voz de referencia de Yiklun sobre 2.000 líneas de hokkien. Después se filtró con un ASR de tipo "3-3B-ASR", que transcribió cada clip y conservó 1.351 con error de caracteres ≤ 0,35 (mediana 0,23). Sobre ese subconjunto se ajustaron como estudiante la etapa de texto y la etapa de sonido de Yiklun: la etapa de texto paró pronto (mejor paso 1.750) y la etapa de sonido entrenó durante 60 minutos, con una pérdida `held_spec_loss` que bajó de 3,87 a 2,41.

El front-end es una pieza técnica relevante. `frontend/hokkien_layer.py` convierte hanzi en sílabas de hokkien con tonos usando el diccionario minnan del Ministerio de Educación de Taiwán más vocabulario de Singapur y Malasia (por ejemplo, 巴剎 *pa-sat*, 咖啡 *ko-pi*). Aplica reglas específicas: la -h final es oclusión glotal, las vocales nasales llevan tilde, hay desplazamientos vocálicos de Singapur (ing→eng, ir→u, er→e) y palatalización de ts/s/j ante i. Los tonos se marcan tras cada sílaba: los tonos 1, 2, 3 y 5 reutilizan marcas de tono del mandarín y los tonos 4, 7 y 8 usan tres marcas nuevas (identificadores 26 a 28). El léxico de lectura deriva del diccionario minnan de g0v/moedict-data-twblg (CC BY-SA 4.0) y del fichero kautian.ods del Ministerio de Educación de Taiwán (CC BY-ND 3.0 TW), que se descarga sin modificar y se procesa en el dispositivo del usuario.

## Capacidades

- Síntesis de voz a partir de texto en hanzi en hokkien (minnan) de Singapur y Malasia, con salida de audio a 24 kHz mono.
- Control de velocidad mediante el parámetro `speed` (1 es normal, valores mayores aceleran la locución).
- Control de tono mediante `pitch` en semitonos (valor por defecto 0) y de la amplitud del movimiento tonal mediante `range` (0,5 más plano, 1 normal, 1,5 más vivo).
- Conversión grafema-fonema específica de hokkien con asignación de tonos, incluidos los tonos 4, 7 y 8 mediante marcas propias.
- Integración ligera en navegador o en dispositivo mediante `onnxruntime` y `soundfile`, con un único fichero ONNX de 9,27 MB.
- No soporta otros idiomas: la model card indica explícitamente que la voz Yiklung solo habla hokkien y que para inglés, malayo o mandarín debe usarse la voz Yiklun.
- No se mencionan tool calling, razonamiento, visión, audio de entrada, agentes ni modo de pensamiento; no aplica a este tipo de modelo.
- El espejo conserva los ficheros de runtime con hashes SHA-256 verificados contra el origen, lo que permite comprobar la integridad de la descarga.

## Casos de uso

- Locución de contenidos en hokkien para medios comunitarios: el modelo permite convertir guiones en hanzi en audio de 24 kHz sin infraestructura de GPU, usando `onnxruntime` en un servidor modesto o incluso en el cliente.
- Aplicaciones educativas de aprendizaje de hokkien: al exponer parámetros de `speed`, `pitch` y `range`, se pueden generar variantes de una misma frase para practicar tonos y entonación, con el control de velocidad ajustado a la comprensión del estudiante.
- Accesibilidad en interfaces web para hablantes de hokkien: un sitio puede sintetizar avisos, instrucciones o mensajes de navegación en la lengua del usuario final mediante el SDK `taigi-tts-web` (MIT) y un modelo de menos de 10 MB que se descarga en el cliente.
- Prototipado de asistentes de voz regionales: el modelo sirve como componente TTS dentro de un prototipo que combine ASR y un LM reducido para consultas cotidianas en hokkien, siempre que se validen las líneas cortas, que son el punto débil del modelo.
- Investigación en TTS de bajos recursos: la model card documenta la cadena docente-estudiante (corpus docente de 2.000 líneas, filtrado por CER, ajuste de dos etapas) y ofrece `samples/bench_qc.json` con resultados por línea, lo que lo convierte en un caso reproducible para estudiar destilación y evaluación en lenguas minoritarias.
- Archivado y verificación de artefactos de voz: los tres ficheros del espejo tienen SHA-256 contra el origen, de modo que un equipo que dependa de esta voz puede implementar una comprobación de integridad en su pipeline de despliegue.

## Benchmarks y rendimiento

La model card incluye una evaluación sobre 125 líneas de hokkien retenidas (nunca vistas en entrenamiento), puntuadas por el ASR docente de tipo 3-3B-ASR con error de caracteres normalizado a chino simplificado. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares), que no aplican a un modelo TTS.

| Metrica | Valor |
|---|---|
| Lineas retenidas evaluadas | 125 |
| Error de caracteres (CER) mediano | 0,25 (clips del docente: 0,23) |
| Lineas con CER ≤ 0,35 | 77 de 125 |
| Lineas de 5 caracteres o menos | debiles, CER mediano 1,2 |
| Lineas interpretadas por el ASR como ingles o malayo | 15 de 125 |
| Fuente de la evaluacion | ASR docente 3-3B-ASR, `samples/bench_qc.json` |
| Revision auditiva humana | pendiente por parte del propietario ("not yet ear-checked by the owner") |

El propio autor advierte de que parte del error proviene de variantes ortograficas del hokkien que el ASR transcribe de forma distinta (por ejemplo, 这/即, 啥物/啥乜), no de una pronunciacion incorrecta. No se han publicado datos de latencia ni de rendimiento en tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con mediciones; el fichero ONNX int8 ocupa 9,27 MB, por lo que la memoria necesaria es del orden de decenas de MB, apta incluso para CPU.
- GPU recomendadas: no se indican; el modelo es ejecutable con `onnxruntime` en CPU y no necesita GPU dedicada. Cualquier GPU, incluida una RTX 4090, A100 o H100, es sobredimensionada para este artefacto.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo y también en CPU, móvil o navegador, dado el tamano del artefacto.
- Opciones de despliegue: `onnxruntime` con Python (`pip install onnxruntime soundfile numpy`) y el SDK de front-end `taigi-tts-web` (MIT) en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput estimados: no disponibles; la model card solo indica una duracion de 60 minutos para el ajuste de la etapa de sonido, que es un dato de entrenamiento y no de inferencia.
- Almacenamiento adicional: los ficheros de diccionario (`dict-twblg-ext.json` de 2,8 MB y `dict-twblg.json` de 7,7 MB) se suman al modelo para construir el lexico de lectura en el dispositivo del usuario.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible comparativas publicadas con otros modelos TTS de hokkien. La propia model card menciona dos modelos del mismo ecosistema que pueden servir de referencia indirecta:

| Modelo | Idioma | Tamano / formato | Licencia | Notas |
|---|---|---|---|---|
| kuih-tts-yiklung-hokkien-9mb-v0.1 (este) | Hokkien (SG/MY) | 9,27 MB, ONNX int8 | Apache-2.0 en card, con advertendia de destilacion no comercial | Voz masculina Yiklung; CER mediano 0,25 en 125 lineas |
| kuiht-tts Yiklun | Hokkien, ingles, malayo, mandarin | no disponible | no disponible | Energia recomendada para idiomas distintos del hokkien |
| Guā-hâng Taigi TTS (Ryanjelly, conversion ONNX de wcamon) | Taiwane | no disponible | CC BY-SA 4.0 (pesos) | Atribucion y compartir igual; voz de Ông Siù-iông 王秀容 (Suí-siann) |
| TTSFree / TTSFree.com / TTSFree.net | Multilingue (ingles, japones, vietnamita y otros) | servicio en la nube | no disponible | Productos comerciales; no son modelos descargables de la misma categoria |

## Limitaciones y advertencias

- Restriccion de licencia: la model card declara Apache-2.0, pero el espejo indica que el modelo se destilo de un docente no comercial y clasifica la voz como "non-commercial / unclear"; TTSFree4U elimina las voces no comerciales antes de cualquier uso comercial del sitio. Para uso comercial hay que depurar la cadena de derechos con el autor original.
- Atribucion obligatoria de datos de terceros: el lexico de lectura procede de g0v/moedict-data-twblg (CC BY-SA 4.0) y de kautian.ods del Ministerio de Educacion de Taiwan (CC BY-ND 3.0 TW); los datos de contexto y segmentador se ajustaron en parte con transcripciones de Suí-siann licenciadas solo para sintesis de voz.
- Prohibicion de suplantacion: la model card pide no usar la voz para hacerse pasar por la persona cuya voz de referencia se uso (Yiklun).
- Alcance linguistico muy limitado: el modelo solo habla hokkien de Singapur y Malasia y no genera ingles, malayo ni mandarin; no puede usarse como TTS multilingue.
- Debilidad en frases cortas: las lineas de 5 caracteres o menos tienen CER mediano 1,2 y el ASR las interpreta a menudo como ingles o malayo (15 de 125 lineas).
- Evaluacion incompleta: la revision auditiva humana por parte del propietario estaba pendiente en el momento de publicar la model card, y parte del CER reflects variantes ortograficas del hokkien, no errores de pronunciacion.
- Entrada restringida: requiere un front-end de conversion grafema-fonema y un lexico de lectura; no se documenta su comportamiento con hanzi fuera del vocabulario o con texto mezclado de otros idiomas.
- Riesgo de alucinacion en el sentido habitual de los LM: no aplica; el riesgo equivalente es la asignacion incorrecta de tonos o de lecturas por el diccionario, especialmente en vocabulario no cubierto.
- Calidad y entorno: el modelo procede de un espejo de terceros con descargas y likes en cero en la fecha de consulta; conviene verificar los SHA-256 publicados y depender del repositorio original siempre que sea posible.
- Sesgos: no se documentan estudios de sesgo, pero al derivarse de una unica voz de referencia (un varon) la variabilidad de hablante es nula.

## Enlaces

- [Modelo en Hugging Face (espejo)](https://huggingface.co/ttsfree/mirror-suarify-kuih-tts-yiklung-hokkien-9mb-v0.1)
- [Modelo original en Hugging Face](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1)
- Revision fijada del origen: `269eccd5ad2302dae3248f5ded7cd67fcb3e44cc`
- [TTSFree4U](https://ttsfree4u.vercel.app)
- [Muestra de audio 01](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1/resolve/main/samples/01_HK.wav)
- Lexico de lectura: g0v/moedict-data-twblg (CC BY-SA 4.0) y kautian.ods del Ministerio de Educacion de Taiwan (CC BY-ND 3.0 TW)
- Guā-hâng Taigi TTS (Ryanjelly), conversion ONNX de wcamon: referenciado en la model card, sin URL directa en la informacion disponible
- SDK de front-end taigi-tts-web (MIT, wcAmon / Ryan Jelinek): referenciado en la model card, sin URL directa en la informacion disponible
- [TTSFree](https://ttsfree.com/), [TTSFree.net](https://ttsfree.net/en), [TTSFree.in](https://ttsfree.in/): resultados de busqueda web, servicios de TTS sin relacion tecnica documentada con este modelo
