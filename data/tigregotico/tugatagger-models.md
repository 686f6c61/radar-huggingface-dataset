# TigreGotico/tugatagger-models

## Resumen

TigreGotico/tugatagger-models es un repositorio de modelos de etiquetado morfosintactico (part-of-speech, etiquetas UPOS) para portugues, empaquetados en formato ONNX para el motor `onnx` de la libreria tugatagger. Lo desarrolla TigreGotico y agrupa en un unico repositorio de 7,3 GB mas de treinta carpetas-modelo de cuatro familias distintas: BERTimbau (fine-tuning de `neuralmind/bert-base-portuguese-cased`), BiLSTM sobre caracteres y morfologia, clasificadores lineales LinearSVC y modelos nupyml (perceptron, MEMM, HMM y linear hashed).

El problema que resuelve es el etiquetado UPOS de alta precision en portugues con coste de inferencia muy variable: desde un LinearSVC de 2,1 MB hasta un BERTimbau de 413,5 MB, todos con la misma interfaz de carga y evaluados sobre los mismos conjuntos de test. La relevancia practica esta en que permite elegir el compromiso precision/tamano de forma explicita: los modelos BERTimbau alcanzan entre 97,99 y 98,58 de exactitud macro UPOS en dev y entre 93,63 y 95,72 fuera de dominio, mientras que los LinearSVC de 2,1 MB se quedan en 95,53 en dev y 93,47 fuera de dominio.

El repositorio se actualiza activamente (creado en diciembre de 2026, ultima revision en la misma fecha) y la model card advierte de que fue generada automaticamente por un asistente de IA sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: BERTimbau (transformer encoder), BiLSTM sobre caracteres, LinearSVC, nupyml (perceptron, MEMM, HMM, linear hashed) |
| Parametros totales | No disponible (varia por carpeta; el fichero `model.onnx` oscila entre 2,1 MB y 413,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de etiquetado por token, no generativos) |
| Tipos de cuantizacion | int8 e int16 (sufijos `-int8` e `-int16` en los nombres de carpeta) |
| Idiomas soportados | Portugues (pt) |
| Licencia | `other` / `per-folder-data-terms`: la licencia de cada carpeta es la de sus datos de entrenamiento; la del modelo base de los fine-tuned es MIT |
| Formato de pesos | ONNX (`model.onnx`), mas `tagger.json` por carpeta y ficheros de tokenizer para los modelos BERTimbau |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo unico sino una coleccion de familias. La familia BERTimbau parte de `neuralmind/bert-base-portuguese-cased` (licencia MIT) y se fine-tunea para clasificacion de tokens con etiquetas UPOS; usa el esquema de features `wordpiece-v1` y no requiere la libreria tugamorph. La familia BiLSTM opera sobre features de caracteres y morfologia (`chars-morph-v1`) y si requiere tugamorph. Las familias LinearSVC y nupyml trabajan sobre features lexicas, morfologicas o de ventana (`lex-v1`, `morph-v1`, `window-v1`), con variantes hashed, perceptron, MEMM y HMM.

Las carpetas se diferencian por el corpus de entrenamiento (bosque, full, pt-br, pt-pt, ud, ud-bosque, ud-equal, clean, ud-wd) y por la cuantizacion. Cada carpeta registra en su `tagger.json` los terminos de licencia de los datos usados. Los corpus citados incluyen bosque, alienista, cintil, cordial-sin, dantestocks, gsd, macmorpho, petrogold, portjur, porttinari y tycho. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplica a modelos discriminativos de etiquetado).

## Capacidades

- Etiquetado morfosintactico UPOS de tokens en portugues (token classification).
- Cuatro familias de modelo con distintos compromisos de precision y tamano: BERTimbau, BiLSTM, LinearSVC y nupyml.
- Variantes cuantizadas int8 e int16 para despliegue con menor huella de memoria.
- Carga mediante la API `TugaTagger(engine="onnx", model=..., revision=...)`, con soporte de carpeta local, carpeta del repo o `<owner>/<repo>/<folder>`.
- Fijado de version por commit sha (`revision`) para reproducibilidad.
- Seleccion automatica de modelo (`auto`) entre los de `tugatagger.DEFAULT_MODELS`.
- No es un modelo generativo: no hay tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Analisis linguistico de corpus en portugues: etiquetar automaticamente grandes volumenes de texto con UPOS usando la variante BERTimbau (`bertimbau-base-ud-equal`, 98,39 dev / 95,72 fuera de dominio) cuando la precision es prioritaria.
- Procesamiento en entornos con memoria limitada: desplegar `linearsvc-window-v1-clean-2e16-int16` (2,1 MB) o `linearsvc-morph-v1-clean-2e16-int16` (2,1 MB) en servicios con restricciones de RAM donde 95,5-95,7 de exactitud dev es suficiente.
- Preprocesado para pipelines NLP aguas abajo: el etiquetado UPOS sirve como feature de entrada para lematizacion, analisis de dependencias o extraccion de informacion en portugues.
- Clasificacion de texto y busqueda: usar las etiquetas POS como senal adicional en indexacion o en modelos de recuperacion.
- Investigacion linguistica comparativa: el repositorio ofrece la misma metrica sobre los mismos conjuntos de test para todas las familias, lo que permite comparar arquitecturas (transformer frente a BiLSTM frente a lineal) con rigor.
- Despliegue en produccion con ONNX Runtime: todos los modelos son ONNX, por lo que se integran en servidores de inferencia sin dependencias de frameworks de deep learning pesados.
- Evaluacion de robustez fuera de dominio: las metricas sobre `pprincipe` y `pud` permiten seleccionar el modelo que mejor generaliza a corpus no vistos.

## Benchmarks y rendimiento

Resultados publicados en la model card (exactitud macro UPOS en dev y media fuera de dominio sobre `pprincipe` y `pud`):

| Carpeta | Familia | Tamano model.onnx | Dev macro UPOS | Fuera de dominio |
|---|---|---:|---:|---:|
| `bertimbau-base-pt-pt` | BERTimbau | 413,5 MB | 98,58 | 93,63 |
| `bertimbau-base-ud-equal` | BERTimbau | 413,5 MB | 98,39 | 95,72 |
| `bertimbau-base-ud` | BERTimbau | 413,5 MB | 98,33 | 95,63 |
| `bertimbau-base-bosque` | BERTimbau | 413,5 MB | 98,17 | 93,99 |
| `bertimbau-base-pt-br` | BERTimbau | 413,5 MB | 98,13 | 94,69 |
| `bertimbau-base-ud-bosque` | BERTimbau | 413,5 MB | 98,00 | 95,03 |
| `bertimbau-base-full` | BERTimbau | 413,5 MB | 97,99 | 94,76 |
| `bilstm-morph-v1-ud-wd` | BiLSTM | 139,3 MB | 97,24 | 94,35 |
| `bilstm-morph-v1-ud` | BiLSTM | 139,3 MB | 97,16 | 94,06 |
| `bilstm-morph-v1-clean` | BiLSTM | 139,3 MB | 96,81 | 94,76 |
| `nupyml-perceptron-morph-v1-clean` | nupyml | 17,0 MB | 96,16 | 93,94 |
| `linearsvc-lex-v1-full-int16` | LinearSVC | 8,5 MB | 96,12 | 93,85 |
| `linearsvc-morph-v1-clean` | LinearSVC | 17,0 MB | 95,94 | 93,78 |
| `linearsvc-window-v1-full-int16` | LinearSVC | 8,5 MB | 95,95 | 93,62 |
| `linearsvc-morph-v1-clean-2e16-int16` | LinearSVC | 2,1 MB | 95,71 | 93,56 |
| `linearsvc-window-v1-clean-2e16-int16` | LinearSVC | 2,1 MB | 95,53 | 93,47 |
| `nupyml-memm-morph-v1-clean` | nupyml | 17,0 MB | 94,66 | 93,23 |
| `nupyml-hashed-linear-morph-v1-clean` | nupyml | 17,0 MB | 94,62 | 93,00 |
| `nupyml-hmm-morph-v1-clean` | nupyml | 34,3 MB | 92,11 | 92,21 |

Las variantes `-int8` mantienen exactamente las mismas cifras de exactitud que sus equivalentes sin cuantizar, con reduccion de tamano de `model.onnx` (por ejemplo, `bertimbau-base-ud-equal-int8` pasa de 413,5 MB a 104,5 MB; `bilstm-morph-v1-clean-int8` de 139,3 MB a 34,9 MB).

## Requisitos de hardware

- VRAM/RAM de inferencia: proporcional al tamano del `model.onnx`; desde 2,1 MB (LinearSVC int16) hasta 413,5 MB (BERTimbau sin cuantizar).
- Los modelos BERTimbau en int8 (104,5 MB) o int16 (171,1 MB) caben en cualquier GPU consumer y en CPU.
- Los modelos BiLSTM int8 (34,9 MB) y LinearSVC (2,1-8,5 MB) se ejecutan en CPU sin problema.
- GPU recomendadas: no se especifican; al ser modelos ONNX de menos de 500 MB, cualquier GPU (RTX 3060 en adelante) o incluso CPU es suficiente.
- Opciones de despliegue: motor `onnx` de tugatagger y, en general, ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos discriminativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Familia | Tamano | Dev UPOS | Fuera de dominio | Licencia |
|---|---|---:|---:|---:|---|
| `bertimbau-base-ud-equal` | BERTimbau | 413,5 MB | 98,39 | 95,72 | MIT (base) + terminos de datos |
| `bilstm-morph-v1-ud-wd` | BiLSTM | 139,3 MB | 97,24 | 94,35 | terminos de datos |
| `linearsvc-window-v1-clean-2e16-int16` | LinearSVC | 2,1 MB | 95,53 | 93,47 | terminos de datos |
| `nupyml-perceptron-morph-v1-clean` | nupyml | 17,0 MB | 96,16 | 93,94 | terminos de datos |

No se dispone de comparativas con modelos externos de etiquetado UPOS en portugues en la informacion proporcionada.

## Limitaciones y advertencias

- Model card generada automaticamente por un asistente de IA sin revision humana; conviene verificar los datos antes de usarlos en produccion.
- Licencia heterogenea por carpeta: la licencia es la de los datos de entrenamiento. Algunos corpus tienen restricciones relevantes: `cordial-sin` y `cintil` son CC BY-NC-ND 4.0 (evaluacion solo, sin redistribucion), `tycho` es solo para uso academico y pedagogico sin uso comercial ni redistribucion, y `macmorpho` tiene terminos comerciales no verificados.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de errores de etiquetado en dominios distintos a los de entrenamiento (exactitud fuera de dominio entre 92,21 y 95,72).
- Cobertura limitada al portugues; no hay soporte multilingue.
- Algunas carpetas requieren la libreria tugamorph (`Needs tugamorph: yes`), lo que anade una dependencia adicional.
- No se documenta la longitud de contexto ni el comportamiento con secuencias largas.
- La exactitud macro UPOS puede ocultar bajo rendimiento en clases minoritarias; no se publican metricas por clase.
- No se publican datos de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TigreGotico/tugatagger-models
- Repositorio de la libreria tugatagger: https://github.com/TigreGotico/tugatagger
- Modelo base BERTimbau: `neuralmind/bert-base-portuguese-cased` (no se proporciona URL directa en la informacion disponible)
