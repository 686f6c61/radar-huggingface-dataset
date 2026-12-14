# sasakiy84/bibform

## Resumen

Bibform v2.2 es un modelo especializado en extracción de información bibliográfica a partir de citas y notas en japones e ingles. Lo desarrolla sasakiy84 y su funcion es identificar titulo, ano de publicacion, medio de publicacion, personas u organizaciones, nombres y apellidos, y el rol de cada contribuyente (autor, editor, traductor) para generar entradas BibLaTeX. No es un modelo generativo de proposito general, sino un extractor de entidades y campos con etiquetado de roles y tipos de recurso.

El modelo parte de `nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large`, un transformer de 12 capas y 384 dimensiones ocultas derivado de XLM-R Large mediante destilacion. Sobre esa base, el autor anade un CNN a nivel de caracter y un LSTM bidireccional para capturar limites de entidades y estructura de las citas, y combina el resultado con un segundo modelo auxiliar de 12 capas que opera sobre bytes UTF-8. La version publicada ocupa 40,71 MB en formato Python y 42,97 MB en ONNX.

La relevancia actual esta en que resuelve una tarea concreta de gestion bibliografica sin depender de la nube: cabe en CPU, se ejecuta en el navegador via ONNX Runtime Web y exporta directamente a `.bib`. La version 2.2 incorpora en el entrenamiento notas con campos ausentes, reordenados, pegadas desde tablas o con saltos de linea, lo que eleva la coincidencia exacta en notas bibliograficas del 22,53% al 95,63% respecto a la 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM (12 capas, 384 dimensiones ocultas) con CNN a nivel de caracter y BiLSTM; modelo auxiliar de 12 capas sobre bytes UTF-8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en PyTorch y ONNX; ONNX Runtime Web para navegador) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 (parte propia); recursos MiniLM/XLM-R, ONNX Runtime Web y Tokenizers bajo sus licencias indicadas en NOTICE |
| Formato de pesos | safetensors (PyTorch), ONNX |

## Arquitectura y entrenamiento

El modelo principal es un MiniLM multilingue de 12 capas y 384 dimensiones ocultas, destilado de XLM-R Large, al que se anaden un CNN a nivel de caracter y un LSTM bidireccional para el etiquetado de rangos de texto y roles. La prediccion final combina las puntuaciones del modelo principal y de un modelo auxiliar de 12 capas entrenado sobre bytes UTF-8 en una proporcion 70/30; el tipo de recurso BibLaTeX se estima solo con el modelo principal. El modelo Lite publicado por separado tiene pesos propios y no comparte esta combinacion.

El entrenamiento usa `bibformDatasetTrial v2.1`, construido a partir de bibliografia de Crossref, DataCite, JaLC, la Biblioteca Nacional de la Dieta de Japon y editoriales y sociedades cientificas. Se generaron citas en 32 formatos y se alinearon los campos bibliograficos originales con sus posiciones de visualizacion para crear etiquetas de rango y rol. Las notas adicionales incluyen campos ausentes, orden alterado, lineas etiquetadas, tabulaciones, multiples separadores y saltos de linea tipicos de copiar y pegar desde PDF. La particion train/dev/test se hizo por grupos de obras (versiones y capitulos relacionados agrupados), evitando fuga de datos entre conjuntos.

## Capacidades

- Extraccion de campos bibliograficos: titulo, ano, medio de publicacion, editorial, personas u organizaciones, nombre y apellido.
- Clasificacion de roles de contribuyente: autor, editor, traductor, entre otros.
- Inferencia del tipo de recurso BibLaTeX entre `article`, `book`, `collection`, `incollection`, `inproceedings`, `misc`, `online`, `proceedings` y `thesis`; si la puntuacion del primer candidato no alcanza 0,90, devuelve `null`.
- Manejo de notas con campos ausentes, reordenados, con etiquetas, tabulaciones, multiples separadores y saltos de linea.
- Salida estructurada en JSON con `fields`, `contributors` y `name_parts`, con offsets en codepoints Unicode compatibles con `text[start:end]` de Python.
- Conversion a BibLaTeX mediante script incluido (`to_biblatex.py`).
- Ejecucion local en CPU (Python u ONNX) y en navegador (ONNX Runtime Web con tokenizador WASM).
- Soporte bilingue japones-ingles, con tratamiento especifico de separadores como el punto medio japones en nombres.
- No dispone de tool calling, razonamiento multi-paso, vision ni modo thinking; es un extractor supervisado, no un LLM generativo.

## Casos de uso

- Gestion bibliografica personal: procesar lotes de citas pegadas desde PDF o webs y generar un `.bib` listo para BibTeX/BibLaTeX, con ejecucion en CPU y sin enviar datos a terceros.
- Integracion en gestores de referencias: usar la salida JSON (`fields`, `contributors`, `name_parts`) para poblar formularios de entrada con rangos de texto resaltados sobre el original.
- Normalizacion de bibliografias heredadas: detectar y completar campos ausentes o reordenados en listas de referencias antiguas en japones e ingles.
- Clasificacion automatica de tipos de recurso: asignar `article`, `book`, `thesis`, etc. en repositorios institucionales antes de la revision humana, con umbral de confianza de 0,90.
- Extraccion en navegador con privacidad: desplegar la version ONNX/WASM en una web para que el analisis de citas ocurra en el dispositivo del usuario, sin subir manuscritos.
- Preprocesado para pipelines de publicacion cientifica: convertir notas de autores y traductores en metadatos estructurados antes de la composicion tipografica o la deposicion en repositorios.
- Enriquecimiento de catalogos: procesar citas de la Biblioteca Nacional de la Dieta, JaLC, Crossref o DataCite y mapear a BibLaTeX para sistemas de gestion documental.

## Benchmarks y rendimiento

Evaluacion en CPU sobre el conjunto final, con 2.920 grupos de obras separados del entrenamiento:

| Metrica (conjunto final) | v2.1 | v2.2 |
|---|---:|---:|
| Coincidencia exacta de extraccion, 32 formatos de cita | 96,40% | 97,03% (40.508 / 41.749) |
| Acierto de tipo de recurso, 32 formatos | 98,65% | 98,53% (41.136 / 41.749) |
| Coincidencia exacta incluyendo tipo de recurso | 95,43% | 95,87% (40.024 / 41.749) |
| Coincidencia exacta de extraccion en notas bibliograficas | 22,53% | 95,63% (10.808 / 11.302) |

En un conjunto de verificacion independiente, los nombres con punto medio japones coincidieron en 51 de 51 casos. La concordancia entre la version Python y la version ONNX (ONNX Runtime en CPU y WASM en Node.js) fue total en 185 casos para rangos de extraccion, nombre y apellido, roles y orden de candidatos de tipo de recurso.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU sin GPU; el paquete Python ocupa 40,71 MB y el ONNX 42,97 MB (39,61 MB el conjunto ONNX comprimido con gzip y tokenizador WASM).
- VRAM: no requiere GPU; en caso de usarse GPU, el consumo es minimo (por debajo de 1 GB), aunque no es el escenario previsto.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Despliegue: Python 3.14 con `requirements.txt` incluido, ONNX Runtime y ONNX Runtime Web (navegador) con tokenizador WASM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo procesa una cita por linea de JSONL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bibform v2.2 | no disponible (MiniLM 12 capas + auxiliar) | no disponible | Extraccion de campos bibliograficos y roles, salida BibLaTeX | Apache 2.0 | Hugging Face, demo web, ONNX |
| Bibform Lite | no disponible | no disponible | Misma tarea, modelo mas pequeno (9,97 MB Python / 9,92 MB ONNX) | Apache 2.0 | Hugging Face |
| nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large | no disponible | no disponible | Modelo base multilingue de proposito general | no disponible en la informacion | Hugging Face |
| Otros extractores bibliograficos (p. ej. GROBID) | no disponible | no disponible | Extraccion de metadatos de PDF | no disponible en la informacion | Codigo abierto |

No se dispone de datos de benchmarks comparativos con GROBID u otras herramientas de extraccion bibliografica en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de notas bibliograficas usa ejemplos derivados de bibliografia original; la precision en formatos desconocidos, errores OCR o notas reales de usuarios queda fuera del alcance de la tabla.
- Con pocas pistas en los campos, puede equivocarse en el tipo de recurso o en el rol de un contribuyente.
- El tipo de recurso se devuelve como `null` si el primer candidato no alcanza 0,90 de puntuacion; requiere seleccion manual o un valor por defecto en el pipeline.
- Solo cubre japones e ingles; otras lenguas no estan soportadas.
- Riesgo de alucinacion limitado por ser un modelo extractivo, pero puede asignar rangos incorrectos cuando la estructura de la cita es ambigua.
- La licencia Apache 2.0 cubre la parte propia; los recursos MiniLM/XLM-R, ONNX Runtime Web y Tokenizers tienen condiciones propias recogidas en NOTICE, que deben revisarse antes de redistribuir.
- No es un LLM generativo: no admite conversacion, tool calling ni razonamiento multi-paso; su uso esta acotado a extraccion y conversion a BibLaTeX.
- El modelo base es una destilacion de XLM-R Large; los sesgos del corpus original pueden trasladarse a la deteccion de nombres y roles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sasakiy84/bibform
- Modelo Lite: https://huggingface.co/sasakiy84/bibform-lite
- Demo publica: https://sasakiy84-bibform-demo.static.hf.space/
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
- Licencia: https://huggingface.co/sasakiy84/bibform/blob/main/LICENSE
- NOTICE: https://huggingface.co/sasakiy84/bibform/blob/main/NOTICE.md
