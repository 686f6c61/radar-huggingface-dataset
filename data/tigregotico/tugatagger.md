# TigreGotico/tugatagger

## Resumen

Tugatagger es un repositorio de modelos de etiquetado gramatical (part-of-speech tagging, UPOS) para portugues, desarrollado por TigreGotico y distribuido en formato ONNX para el motor `onnx` de la libreria tugatagger. No es un unico modelo, sino una coleccion de 34 carpetas que agrupa cuatro familias de tecnicas distintas: modelos BERTimbau fine-tuneados (derivados de `neuralmind/bert-base-portuguese-cased`), BiLSTM con rasgos morfologicos, clasificadores lineales LinearSVC y modelos nupyml (perceptron, HMM, MEMM y linear hashed).

El problema que resuelve es el analisis morfosintactico en portugues (asignar a cada token su categoria UPOS: sustantivo, verbo, adjetivo, etc.) con alta precision y bajo coste computacional. Su relevancia radica en la combinacion de dos factores: por un lado, los modelos BERTimbau alcanzan un 95,7 % de exactitud macro UPOS fuera de dominio (media sobre los conjuntos `pprincipe` y `pud`), y por otro, las variantes LinearSVC y nupyml comprimidas en int8 ocupan entre 2,1 MB y 8,8 MB, lo que permite ejecutar etiquetado gramatical en entornos con recursos muy limitados.

El repositorio tiene un tamano total de 7,3 GB y la licencia es `per-folder-data-terms`: no existe una licencia unica, sino que cada carpeta hereda los terminos de sus datos de entrenamiento, con restricciones relevantes (varias fuentes son CC BY-NC-ND o de uso academico sin redistribucion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples familias: BERTimbau (transformer encoder), BiLSTM, LinearSVC, nupyml (perceptron, HMM, MEMM, linear hashed) |
| Parametros totales | No disponible de forma agregada; el repo contiene 34 carpetas. Los BERTimbau se basan en `bert-base` (110 M parametros aproximados, no confirmado en la card); el resto son modelos clasicos de tamano mucho menor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 e int16 (sufijos `-int8` e `-int16` en los nombres de carpeta) |
| Idiomas soportados | Portugues (`pt`) |
| Licencia | `other` / `per-folder-data-terms` (los terminos dependen de las fuentes de entrenamiento de cada carpeta) |
| Formato de pesos | ONNX (`model.onnx`), acompanado de `tagger.json` y, en los BERTimbau, ficheros de tokenizador |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias tecnicas. La familia BERTimbau parte de `neuralmind/bert-base-portuguese-cased` (licencia MIT) y se fine-tunea para token classification con rasgos `wordpiece-v1`; incluye variantes entrenadas sobre distintos corpus (`bosque`, `full`, `pt-br`, `pt-pt`, `ud`, `ud-bosque`, `ud-equal`) y versiones cuantizadas a int8. La familia BiLSTM usa rasgos `chars-morph-v1` y requiere la libreria `tugamorph`; tiene variantes `clean`, `ud` y `ud-wd`. La familia LinearSVC emplea rasgos `lex-v1`, `morph-v1` o `window-v1`, con modelos de entre 2,1 MB y 17 MB. La familia nupyml cubre perceptron, HMM, MEMM y un linear hashed, todos con rasgos `morph-v1`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplico RLHF o DPO (no aplica en un problema de token classification). La evaluacion se hace con exactitud macro UPOS sobre particiones de desarrollo y sobre dos conjuntos fuera de dominio (`pprincipe` y `pud`) que ninguna carpeta vio durante el entrenamiento, lo que permite comparar familias de forma homogenea. La card indica que fue generada automaticamente por Claude Sonnet 5.5 mediante Claude Code y no ha sido revisada por humanos.

## Capacidades

- Etiquetado gramatical UPOS en portugues (asignacion de categoria morfosintactica por token).
- Token classification con granularidad de palabra y, segun la familia, con rasgos morfologicos (`chars-morph-v1`, `morph-v1`) o de contexto de ventana (`window-v1`).
- Ejecucion via ONNX Runtime a traves de la libreria `tugatagger` (motor `onnx`).
- Seleccion de modelo por nombre de carpeta, por `<owner>/<repo>/<folder>` o por directorio local, con fijado de revision por commit SHA.
- Carga automatica mediante `auto` (primer modelo de `tugatagger.DEFAULT_MODELS` que carga correctamente).
- Variantes cuantizadas int8 e int16 para despliegue con huella minima.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es un modelo discriminativo de etiquetado.

## Casos de uso

- Preprocesado linguistico para pipelines de PLN en portugues: el modelo etiqueta cada token con su categoria UPOS y sirve como paso previo a analisis sintactico, extraccion de entidades o lematizacion, con exactitud fuera de dominio de hasta 95,72 % en la variante `bertimbau-base-ud-equal`.
- Etiquetado en produccion con recursos limitados: las variantes `linearsvc-morph-v1-clean-2e16-int16` (2,1 MB) o `linearsvc-window-v1-clean-2e16-int16` (2,1 MB) permiten ejecutar POS tagging en contenedores pequenos o dispositivos embebidos con un coste de memoria minimo.
- Normalizacion y enriquecimiento de corpus: procesar grandes volumenes de texto portugues (noticias, transcripciones, foros) para anadir anotacion UPOS antes de indexar o entrenar otros modelos, usando las variantes int8 de BERTimbau (104,5 MB) o los modelos nupyml (4,3 MB).
- Analisis de variacion dialectal portugues de Brasil frente a Portugal: las carpetas `bertimbau-base-pt-br` y `bertimbau-base-pt-pt` permiten comparar el comportamiento del etiquetador sobre cada variedad, con exactitudes de desarrollo de 98,13 y 98,58 respectivamente.
- Evaluacion y benchmarking de modelos linguisticos: el repositorio incluye una tabla homogenea de exactitud macro UPOS en desarrollo y fuera de dominio para 34 configuraciones, util para comparar familias (transformer frente a BiLSTM frente a modelos lineales) en un mismo conjunto de test.
- Filtrado y control de calidad de textos: detectar secuencias con categorias gramaticales improbables (por ejemplo, ausencia de verbos en una oracion declarativa) para marcar documentos sospechosos o mal transcritos.
- Sistemas de busqueda y recuperacion con consultas sensibles a la categoria gramatical: usar la etiqueta UPOS para desambiguar terminos polisemicos o para construir indices por categoria.
- Investigacion academica en morfosintaxis del portugues: las variantes con rasgos morfologicos (`bilstm-morph-v1-*`, `nupyml-*-morph-v1-*`) permiten estudiar la contribucion de la morfologia frente a los rasgos de ventana o lexicos.

## Benchmarks y rendimiento

Los datos de la card son exactitud macro UPOS en desarrollo y exactitud UPOS fuera de dominio (media sobre `pprincipe` y `pud`). Se muestran las mejores variantes de cada familia y las marcadas como `auto`:

| Carpeta | Familia | Dev macro UPOS | Out-of-domain UPOS | Auto |
|---|---|---:|---:|---:|
| `bertimbau-base-ud-equal` | BERTimbau | 98,39 | 95,72 | no |
| `bertimbau-base-ud-equal-int8` | BERTimbau | 98,39 | 95,72 | no |
| `bertimbau-base-ud` | BERTimbau | 98,33 | 95,63 | no |
| `bertimbau-base-ud-int8` | BERTimbau | 98,33 | 95,63 | no |
| `bertimbau-base-ud-bosque-int8` | BERTimbau | 98,00 | 95,03 | si |
| `bilstm-morph-v1-clean` | BiLSTM | 96,81 | 94,76 | no |
| `bilstm-morph-v1-clean-int8` | BiLSTM | 96,81 | 94,76 | no |
| `linearsvc-window-v1-full-int16` | LinearSVC | 95,95 | 93,62 | no |
| `linearsvc-morph-v1-clean` | LinearSVC | 95,94 | 93,78 | si |
| `linearsvc-morph-v1-clean-int8` | LinearSVC | 95,94 | 93,78 | no |
| `linearsvc-morph-v1-clean-2e16-int16` | LinearSVC | 95,71 | 93,56 | no |
| `linearsvc-window-v1-clean-2e16-int16` | LinearSVC | 95,53 | 93,47 | si |
| `nupyml-perceptron-morph-v1-clean` | nupyml | 96,16 | 93,94 | no |
| `nupyml-perceptron-morph-v1-clean-int8` | nupyml | 96,16 | 93,94 | no |
| `nupyml-memm-morph-v1-clean` | nupyml | 94,66 | 93,23 | no |
| `nupyml-hashed-linear-morph-v1-clean` | nupyml | 94,62 | 93,00 | no |
| `nupyml-hmm-morph-v1-clean` | nupyml | 92,11 | 92,21 | no |

Tamanos de `model.onnx` por familia (segun la tabla de la card): BERTimbau entre 104,5 MB y 413,5 MB; BiLSTM 139,3 MB (34,9 MB en int8); LinearSVC entre 2,1 MB y 17,0 MB; nupyml entre 4,3 MB y 34,3 MB. La revision de referencia de las cifras es `0f311a979872e01dc2256b3c29adec212789ccc3`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por tamano de fichero, los BERTimbau en fp32 (413,5 MB) caben con holgura en cualquier GPU consumer; las variantes int8 (104,5 MB) y los modelos lineales y nupyml (2,1 MB a 17 MB) pueden ejecutarse en CPU.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con al menos 1 GB de VRAM es suficiente para las variantes BERTimbau; los modelos lineales y nupyml no requieren GPU.
- Cabe en GPU consumer: si, en todas las gamas actuales, incluso en modelos de entrada, dado que el mayor artefacto ONNX ocupa 413,5 MB.
- Opciones de despliegue: ONNX Runtime a traves de la libreria `tugatagger` con `engine="onnx"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo discriminativo ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento UPOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tugatagger (BERTimbau, `bertimbau-base-ud-equal`) | Transformer encoder fine-tuneado | 413,5 MB ONNX | No disponible | 95,72 % out-of-domain, 98,39 % dev | per-folder-data-terms | Hugging Face (TigreGotico/tugatagger) |
| Tugatagger (LinearSVC int16) | Clasificador lineal | 2,1 MB ONNX | No disponible | 93,47-93,56 % out-of-domain | per-folder-data-terms | Hugging Face (TigreGotico/tugatagger) |
| `neuralmind/bert-base-portuguese-cased` | BERT base (modelo base, sin fine-tune para UPOS) | ~440 MB | 512 tokens (BERT estandar, no confirmado en la card) | No aplica sin fine-tune | MIT | Hugging Face |
| Modelos UPOS de Universal Dependencies para portugues | Varios (no especificados) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros etiquetadores UPOS para portugues no esta disponible en la informacion proporcionada; la card solo compara internamente las familias del propio repositorio.

## Limitaciones y advertencias

- La licencia no es unica: cada carpeta hereda los terminos de sus datos de entrenamiento. Varias fuentes son CC BY-NC-ND 4.0 (`cintil`, `cordial-sin`), de uso academico sin redistribucion (`tycho`) o con terminos comerciales no verificados (`macmorpho`), lo que impide asumir uso comercial libre en todas las variantes.
- `cordial-sin` solo debe usarse para evaluacion y nunca redistribuirse, segun la propia card.
- La card ha sido generada automaticamente por Claude Sonnet 5.5 y no ha sido revisada por humanos; conviene verificar las cifras y los terminos antes de usarla en produccion.
- El modelo solo cubre portugues (`pt`); no hay soporte para otros idiomas.
- Es un modelo discriminativo de etiquetado UPOS: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene modo de pensamiento ni capacidades multimodales.
- Algunas carpetas requieren la libreria `tugamorph` (columna `Needs tugamorph` = yes), lo que anade una dependencia externa para su uso.
- No se documentan sesgos especificos, riesgos de alucinacion (no aplica a un clasificador) ni limitaciones de longitud de contexto en la informacion disponible.
- El repositorio tiene 7,3 GB en total; descargar el conjunto completo es costoso y conviene fijar una revision por commit SHA y una sola carpeta para produccion.
- La exactitud fuera de dominio baja respecto a desarrollo (por ejemplo, 98,39 frente a 95,72 en `bertimbau-base-ud-equal`), lo que indica una degradacion apreciable al cambiar de dominio o de conjunto de evaluacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TigreGotico/tugatagger
- Repositorio de la libreria tugatagger: https://github.com/TigreGotico/tugatagger
- Modelo base BERTimbau (referenciado en la card): https://huggingface.co/neuralmind/bert-base-portuguese-cased
