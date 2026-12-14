# PJlabs/vellum-de-local

## Resumen

Vellum Deutsch Lokal es un paquete de modelos ONNX publicado por PJ Labs para su aplicación de dictado Vellum en macOS. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de dos componentes: un sistema de reconocimiento automático del habla (ASR) en alemán y un corrector ortográfico y de forma opcional, ambos ejecutados íntegramente en local tras la descarga y verificación de hashes. El paquete está pensado para uso offline en el Mac del usuario, sin envío de audio ni transcripciones a servidores externos.

El componente de corrección deriva de `oliverguhr/spelling-correction-german-base`, un modelo T5 encoder-decoder de licencia Apache-2.0, que PJ Labs ha ajustado y post-entrenado localmente. La intervención más destacable es la extensión del vocabulario con once piezas que contenían diéresis mayúsculas ausentes en el tokenizador heredado, elevando el vocabulario de 32.100 a 32.111 entradas sin alterar los identificadores existentes. Según la model card, esto eleva el exact match en un conjunto de evaluación de 200 frases alemanas de 0,357 a 0,930.

El paquete se publica como experimental, orientado a pruebas de integración con Vellum y uso offline temprano. La licencia es "other", con textos CC-BY-4.0 para la línea ASR y Apache-2.0 para la línea de corrección. El repositorio ocupa 4,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR no especificada (ONNX) + corrector T5 encoder-decoder (ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se detallan variantes) |
| Idiomas soportados | aleman (de, con variante de-AT) |
| Licencia | other (CC-BY-4.0 para ASR, Apache-2.0 para correccion) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 4,1 GB |
| Modelo base (corrector) | oliverguhr/spelling-correction-german-base |
| Vocabulario (corrector) | 32.111 entradas (ampliado desde 32.100) |
| Prompt del corrector | prefijo `correct: ` seguido del texto |

## Arquitectura y entrenamiento

El paquete contiene dos componentes. El de reconocimiento del habla convierte audio en texto alemán en local y se distribuye en ONNX; la model card no detalla su arquitectura interna ni el volumen de datos de entrenamiento. El componente de corrección mantiene la arquitectura T5 encoder-decoder original, el diseño ONNX y el formato de prompt de la aplicación (`correct: ` más el texto a corregir).

Sobre el corrector, PJ Labs continuó el entrenamiento desde una adaptación previamente publicada usando pares de corrección alemanes publicables, con el objetivo de preservar el vocabulario de dominio ya adquirido. A continuación amplió el vocabulario con once piezas (`Ä`, `Ö`, `Än`, `Äu`, `Ös`, `Öl`, `Öff`, `Änd`, `Üb`, `Übe`, `Über`) para resolver la imposibilidad de reproducir diéresis mayúsculas, que el tokenizador heredado fragmentaba en token desconocido más un resto. Después ejecutó una ronda de post-entrenamiento con pares de frases alemanas en las que cada objetivo contiene una palabra que empieza por diéresis mayúscula, con entradas de estilo dictado: diéresis omitidas o intercambiadas, comas y puntuación final ausentes, inicio en minúscula, artículo incorrecto y caso erróneo. Los objetivos siempre son alemán correcto. Además, se corrigió la segmentación del tokenizador en el encoder de la aplicación, sustituyendo el emparejamiento greedy por el de mayor puntuación (Viterbi), de modo que la inferencia segmenta igual que el entrenamiento. Los datos son material sintético alemán publicable y pares previamente publicados; no se usaron memorandos de voz, transcripciones ni diccionarios privados de usuarios.

## Capacidades

- Reconocimiento automático del habla en alemán ejecutado en local sobre macOS.
- Corrección de texto alemán reconocido: diéresis omitidas o intercambiadas, comas y puntuación final, mayúscula inicial, artículos y casos.
- Generación text2text mediante el corrector T5 con el prefijo de prompt de la aplicación.
- Funcionamiento completamente offline tras la descarga y verificación de integridad.
- Verificación de integridad mediante `manifest.json` con tamaño en bytes, SHA-256 y URL de origen de cada artefacto.
- Validación del corrector contra la lista de archivos de su directorio, de forma que una adaptación local no es rechazada por los hashes publicados.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Dictado en alemán en macOS: la aplicación captura voz, el componente ASR la transcribe en local y, si el usuario lo activa, el corrector aplica puntuación y mayúsculas sin salir del equipo.
- Corrección de transcripciones con diéresis problemáticas: palabras como `Änderung` u `Öl` que antes se fragmentaban en token desconocido se reconstruyen correctamente gracias a la ampliación del vocabulario.
- Normalización de puntuación en notas dictadas: entradas sin comas ni punto final, como `wir brauchen milch eier brot und kaffee`, se convierten en `Wir brauchen Milch, Eier, Brot und Kaffee.`
- Corrección de artículos y casos en frases dictadas: `ich habe gestern ein brief geschrieben` pasa a `Ich habe gestern einen Brief geschrieben.`
- Pruebas de integración del paquete Vellum: el repositorio está pensado para tests de integración local y uso offline temprano, con verificación de hashes antes de usar cada componente.
- Escenarios con requisitos de privacidad: al no enviar audio ni transcripciones a servidores, encaja en entornos donde el contenido dictado no puede salir del dispositivo.
- Ajuste de vocabulario de dominio: el entrenamiento continuado desde la adaptación previa preserva vocabulario específico y permite añadir pares de corrección propios sin reentrenar desde cero.

## Benchmarks y rendimiento

Evaluación del componente de corrección sobre un conjunto retenido de 200 frases alemanas (ponderado hacia diéresis, mezcla de material publicable y sintético), decodificación greedy con el prefijo de prompt de la aplicación:

| Metrica | Antes de la adaptacion | Despues de la adaptacion |
|---|---|---|
| Exact match | 0,357 | 0,930 |
| Precision media de caracteres | 0,718 | 0,959 |
| Salida con token desconocido | 0,191 | 0,000 |
| Salida con palabra inventada | 0,452 | 0,045 |
| Palabra con dieresis conservada | 0,589 | 0,979 |
| Concordancia de comas con el objetivo | 0,930 | 0,958 |
| Salida con perdida de letras respecto al objetivo | 0,246 | 0,030 |

No se han publicado resultados de benchmarks del componente ASR ni comparaciones con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete está orientado a ejecución local en macOS, presumiblemente sobre CPU y/o GPU integrada, pero la model card no detalla requisitos.
- GPU recomendadas: no disponible. No se especifican modelos de GPU ni requisitos de memoria.
- Cabe en GPU de consumo: no disponible como dato explícito; el diseño para app de escritorio en Mac sugiere ejecución sin GPU dedicada, pero no se confirma.
- Opciones de despliegue: ejecución mediante ONNX Runtime dentro de la aplicación Vellum; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 4,1 GB, más el espacio de la aplicación.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Vellum Deutsch Lokal (PJlabs) | ASR + corrector T5 | de | no disponible | other (CC-BY-4.0 + Apache-2.0) | ONNX | Paquete para app macOS, offline, experimental |
| oliverguhr/spelling-correction-german-base | Corrector T5 | de | no disponible | Apache-2.0 | safetensors/transformers | Modelo base del corrector, sin la extension de vocabulario |
| Whisper (OpenAI) | ASR | multilingue | no disponible | MIT | varios | Alternativa ASR multilingue; no incluida en este paquete |
| No disponible | — | — | — | — | — | No se aportan mas comparaciones en la informacion disponible |

## Limitaciones y advertencias

- Estado experimental: no es un sistema clínico, legal ni de transcripción garantizada.
- Pueden perderse letras sueltas en palabras largas con diéresis; la aplicación rechaza esa corrección y deja el texto del usuario intacto, lo que se manifiesta como "sin cambio".
- La capitalización de sustantivos dentro de la frase queda a criterio del modelo y no siempre se corrige.
- Las correcciones de caso y artículo mejoran pero no son completas.
- El corrector es una ayuda ortográfica y de forma, no una autoridad gramatical.
- Licencia "other": el uso comercial requiere revisar `NOTICE.md` y los textos de licencia incluidos (CC-BY-4.0 y Apache-2.0) para cada componente.
- Solo alemán; no hay soporte multilingüe documentado.
- No se documentan sesgos específicos, pero al entrenarse con material sintético y pares publicables, la cobertura de dominios y registros es limitada.
- Riesgo de alucinación en el corrector: la model card reporta un 4,5 % de salidas con palabra inventada tras la adaptación, frente al 45,2 % anterior; no es cero.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues fuera de la app Vellum.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PJlabs/vellum-de-local
- Modelo base del corrector: https://huggingface.co/oliverguhr/spelling-correction-german-base
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
