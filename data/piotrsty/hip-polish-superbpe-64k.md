# PiotrSty/HIP-polish-superbpe-64k

## Resumen

HIP-polish-superbpe-64k es un tokenizador byte-level basado en SuperBPE, entrenado para polaco e ingles con un vocabulario de 63 964 tokens. Lo publica el usuario PiotrSty (Piotr Styla) en Hugging Face y forma parte de la familia HIP-polish-superbpe-*, que cubre versiones de 32k, 64k, 128k y 256k; anteriormente el proyecto se denominaba slayer-tokenizer-superbpe-*. No es un modelo generativo con pesos neuronales, sino el componente de tokenizacion que se empareja con un modelo de lenguaje y que condiciona la eficiencia de codificacion y la fidelidad de la reconstruccion del texto.

El problema que aborda es doble: por un lado, reducir la fertilidad (tokens por palabra) en polaco, un idioma con morfologia rica que suele penalizar los tokenizadores entrenados predominantemente en ingles; por otro, garantizar una tokenizacion sin perdidas (round-trip del 100 %) incluso con saltos de linea, formas Unicode NFD y caracteres NUL. En la particion de evaluacion (1341 textos en polaco y 635 en ingles) reporta una fertilidad de 1,28 en polaco y 1,06 en ingles.

Su relevancia actual es practica para quien entrene o ajuste modelos pequenos o medianos en polaco: un tokenizador con mejor fertilidad reduce el coste de contexto y la longitud de las secuencias, y el requisito de round-trip completo evita corrupcion silenciosa de datos en pipelines de preprocesado de codigo, JSON y texto con normalizacion Unicode. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la etiqueta de pipeline es token-classification aunque el artefacto es un tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (BPE en dos etapas, sin normalizacion) |
| Parametros totales | No aplica (tokenizador; 63 964 entradas de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo al que se empareje) |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefacto de tokenizador de Hugging Face (ficheros de vocabulario y merges); no disponible el detalle de ficheros exactos |

Datos adicionales de la model card: vocabulario de 63 964 tokens, fertilidad 1,28 en polaco y 1,06 en ingles, round-trip del 100 % sin perdidas. DOI del recurso: 10.57967/hf/12883.

## Arquitectura y entrenamiento

El tokenizador sigue un esquema SuperBPE en dos fases. La etapa 1 aplica BPE byte-level con las 256 unidades de byte completas (lo que garantiza cobertura total de cualquier secuencia binaria), sin normalizacion previa del texto, de modo que la transformacion es reversible byte a byte. El pre-tokenizador usa una regex de tipo cl100k-r2l. La etapa 2 aplica SuperBPE con maxlen=32 y max_sym=8, es decir, aprendizaje de tokens que abarcan varios subwords hasta 32 caracteres, lo que persigue reducir la longitud de las secuencias sin abandonar la reversibilidad.

El corpus de entrenamiento se compone, en proporcion declarada, de un 40 % polaco, un 35 % ingles, un 15 % codigo y un 10 % JSON de agente. No se documenta el numero total de tokens del corpus, ni detalles de filtrado, deduplicacion o de la herramienta de entrenamiento empleada. Tampoco se reportan datos sobre RLHF, DPO ni otras fases de alineacion, que no aplican a un tokenizador. La innovacion tecnica destacable es la combinacion de SuperBPE con ausencia de normalizacion y round-trip completo, lo que exige que la tokenizacion preserve saltos de linea, Unicode NFD y NUL.

## Capacidades

- Codificacion y decodificacion lossless byte-level: round-trip del 100 % sobre el conjunto de evaluacion, incluidos saltos de linea, NFD y NUL.
- Compresion eficiente en polaco e ingles: fertilidad 1,28 y 1,06 tokens por palabra, respectivamente.
- Cobertura completa de bytes (256 tokens de byte) al no aplicar normalizacion, lo que permite codificar texto arbitrario sin token de reemplazo por desconocidos.
- Robustez en dos tipos de carga del corpus: codigo (15 %) y JSON estructurado de agente (10 %), ademas de texto natural.
- Vocabulario de 63 964 tokens, escalable en el mismo proyecto a 32k, 128k y 256k.
- No dispone de tool calling, agentes, razonamiento, vision, audio ni modo de pensamiento: es un tokenizador, no un modelo generativo.

## Casos de uso

- Preentrenamiento de modelos de lenguaje orientados a polaco: cambiar un tokenizador ingles por este en un modelo pequeño reduce la longitud media de las secuencias en polaco al bajar la fertilidad a 1,28, lo que abarata cada epoch y aumenta el texto efectivo por ventana de contexto.
- Pipeline de codigo en produccion: el 15 % de codigo en el corpus y la regex cl100k-r2l lo hacen adecuado para tokenizar repositorios antes de tareas de completado o clasificacion, manteniendo exacta la reconstruccion al decodificar.
- Procesado de JSON de agentes: el 10 % de JSON de agente en el corpus favorece la compresion de mensajes estructurados en sistemas de function calling, donde la salida debe ser parseable sin alteraciones.
- Herramientas de busqueda y anonimizacion: el round-trip del 100 % permite tokenizar texto con NFD o caracteres NUL para indexar o redactar y reconstruir despues el original sin corrupcion, cosa que tokenizadores con normalizacion no garantizan.
- Evaluacion comparativa de tokenizadores: sirve como referencia reproducible (corpus 40/35/15/10, 1341 textos PL y 635 EN) para medir fertilidad frente a otros vocabularios en estudios de eficiencia.
- Ajuste fino con presupuesto de contexto ajustado: en tareas de resumen o clasificacion de textos polacos cortos, la menor fertilidad deja mas espacio util dentro de la ventana del modelo base.
- Tokenizacion de datos binarios incrustados en texto: al conservar los 256 tokens de byte sin normalizacion, puede procesar cadenas con control de saltos de linea para logueado o analizadores de ficheros de texto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del tokenizador; no se presentan benchmarks de modelos (MMLU, HumanEval, GSM8K), que no aplican a un tokenizador.

| Metrica | HIP-polish-superbpe-64k | Conjunto de evaluacion |
|---|---|---|
| Fertilidad PL | 1,28 | 1341 textos PL |
| Fertilidad EN | 1,06 | 635 textos EN |
| Round-trip | 100 % (lossless) | Incluye saltos de linea, NFD y NUL |
| Tamano de vocabulario | 63 964 | - |

## Requisitos de hardware

- No requiere GPU: es un tokenizador, el coste de computo es de CPU y de memoria principal.
- Huella en disco y memoria del vocabulario: al orden de millones de bytes para 63 964 entradas; el dato exacto del tamano del fichero no esta disponible.
- Compatibilidad de despliegue: se carga como tokenizador de Hugging Face con las librerias `transformers` o `tokenizers`; es utilizable como paso previo en pipelines con vLLM, TGI, llama.cpp u Ollama cuando se convierta al tokenizador que cada motor espera.
- Latencia y throughput: no disponibles en la informacion proporcionada; en tokenizadores BPE de este tamano las tasas tipicas se miden en millones de bytes por segundo en CPU, pero el autor no publica cifras.
- Adecuado para entornos sin GPU, contenedores de CPU y servicios de preprocesado en streaming.

## Comparativa con modelos similares

No se han publicado resultados comparativos directos con otros tokenizadores en la informacion disponible. La tabla recoge los datos del propio tokenizador y los campos que el autor no documenta frente a alternativas del mismo proyecto o de uso comun, marcados como no disponibles cuando corresponde.

| Tokenizador | Vocabulario | Idiomas | Round-trip | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| HIP-polish-superbpe-64k | 63 964 | pl, en | 100 % | Apache-2.0 | Fertilidad 1,28 PL / 1,06 EN |
| HIP-polish-superbpe-32k/128k/256k | No disponible | pl, en | No disponible | Apache-2.0 | Mencionados como familia, sin metricas en la informacion |
| slayer-tokenizer-superbpe-* | No disponible | pl, en | No disponible | No disponible | Nombre anterior del mismo proyecto |
| Tokenizadores tipo cl100k (regex referenciada) | No disponible | Multilingue | No disponible | No disponible | Solo se cita la regex de pre-tokenizacion, no metricas |

## Limitaciones y advertencias

- Cobertura linguistica limitada a polaco e ingles; el rendimiento en otros idiomas no esta medido y las proporciones del corpus solo incluyen estas dos lenguas mas codigo y JSON.
- La fertilidad reportada se calcula sobre 1341 textos PL y 635 EN; el conjunto es pequeno y no se describe su dominio ni su metodo de muestreo, por lo que la cifra puede no extrapolar a otros corpus.
- No se documenta el tamano total del corpus de entrenamiento ni el procedimiento de filtrado, lo que dificulta reproducir el entrenamiento.
- La etiqueta de pipeline `token-classification` es incoherente con el contenido (un tokenizador); herramientas que filtren por esa etiqueta pueden clasificarlo de forma inesperada.
- La ausencia de normalizacion es una ventaja para el round-trip, pero implica que el texto no se unifica: versiones NFD y NFC del mismo termino producen secuencias de tokens distintas y consumen presupuesto de vocabulario de forma separada.
- Con 0 descargas y 0 likes y una fecha de creacion de diciembre de 2026, no existe evidencia publica de uso en produccion ni auditoria de terceros.
- La licencia Apache-2.0 exige conservar el fichero `NOTICE` y la atribucion al redistribuir; el uso comercial esta permitido con esa condicion.
- Al ser un tokenizador no genera texto: no puede evaluarse en alucinacion, sesgos o razonamiento, y su calidad final depende del modelo al que se empareje.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-superbpe-64k
- DOI: https://doi.org/10.57967/hf/12883
- Fabryka AI (agradecimiento en la model card): https://fabryka.ai/
- Repositorio o paper de SuperBPE: no disponible en la informacion proporcionada.
- Demo o espacio asociado: no disponible.
