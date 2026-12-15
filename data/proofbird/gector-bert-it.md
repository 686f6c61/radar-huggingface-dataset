# proofbird/gector-bert-it

## Resumen

`gector-bert-it` es un modelo de correccion gramatical del italiano desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `dbmdz/bert-base-italian-xxl-cased` (BERT base en italiano, 110 millones de parametros), exportado a ONNX en fp32 para ejecutarse en CPU. El modelo no reescribe texto: predice una etiqueta de edicion por token (mantener, borrar, reemplazar, anadir, cambiar mayusculas o forma verbal) y aplica las ediciones de forma iterativa hasta cinco veces.

El modelo resuelve errores gramaticales locales del italiano: concordancia sujeto-verbo, genero y numero de articulos, demostrativos, posesivos y adjetivos, preposiciones articuladas, elision, homofonos (`ha`/`a`, `e`/`è`), acentos y palabras duplicadas. Su relevancia radica en que esta disenado para inferencia en dispositivo (on-device) sin GPU ni API, y se publica para que cualquiera pueda inspeccionar que se ejecuta en su maquina. La version actual es la 2.4.0 (run `2026-12-13-1430`), con licencia Apache 2.0 y un unico idioma soportado: italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer) con cabeza de etiquetado de secuencias GECToR (2 100 etiquetas de edicion) y cabeza de deteccion de errores |
| Parametros totales | No disponible de forma explicita; el encoder base `dbmdz/bert-base-italian-xxl-cased` es un BERT base (aproximadamente 110 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportado en ONNX fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base en italiano (`dbmdz/bert-base-italian-xxl-cased`, licencia MIT) sobre el que se montan dos cabezas, una de etiquetado con 2 100 etiquetas de edicion y otra de deteccion de errores. En inferencia, el modelo predice una etiqueta por token, aplica las ediciones y vuelve a etiquetar la frase resultante hasta un maximo de cinco iteraciones. Al proponer solo ediciones locales, nunca parafrasea ni reescribe el texto completo.

El entrenamiento es exclusivamente sintetico, con 3 250 000 frases de tres fuentes: 1 500 000 frases de Wikipedia en italiano (`wikimedia/wikipedia`, snapshot `20231101.it`), 1 500 000 frases de los procedimientos del Parlamento Europeo (Europarl v8, sesiones anteriores a mayo de 2011), que aportan registro oral, primera y segunda persona, preguntas y frases largas, y 250 000 frases de una tercera fuente (el nombre aparece truncado en la informacion disponible). La receta de noviembre de 2026 (version mayor 2) incorpora un segundo corpus oral junto a Wikipedia, pares de entrenamiento dirigidos y, en su mayoria, un error por frase. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Correccion de concordancia sujeto-verbo en presente y pasado (`Gli infermieri controlla` → `controllano`, `La legge vietano` → `vieta`).
- Correccion de la persona verbal tras pronombre sujeto en presente, imperfecto, futuro y condicional (`Noi è stanchi` → `siamo`, `Tu potrebbe aiutarmi?` → `potresti`).
- Concordancia de genero y numero en articulos, demostrativos, posesivos y cuantificadores (`un casa` → `una casa`, `Mio madre` → `Mia`, `molti ragazze` → `molte`).
- Correccion de preposiciones articuladas (`nella centro` → `nel`, `alla mercato` → `al`, `di il` → `del`), de `un`/`uno`, `il`/`lo`, `i`/`gli` y de elision (`lo amico` → `l'amico`, `una analisi` → `un'analisi`).
- Concordancia de adjetivos y participios (`La ragazza è molto stanco` → `stanca`, `La casa è stato venduta` → `stata`) y sustitucion de `avere` por `essere` cuando corresponde (`Maria ha arrivata` → `è arrivata`).
- Distincion de homofonos (`ha`/`a`, `ho`/`o`, `hanno`/`anno`, `e`/`è`) y correccion de acentos ausentes, incorrectos o sobrantes (`perche` → `perché`, `Non sì sa mai` → `si`).
- Eliminacion de palabras duplicadas, tambien al inicio de frase (`Apri la la porta` → `la porta`), y correccion de mayusculas al inicio de frase.
- Deteccion de errores de registro coloquial en preguntas, imperativos y primera y segunda persona.
- Devuelve sugerencias con posicion de caracter (`start`, `length`), texto original y reemplazo, aptas para subrayar en un editor.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un corrector gramatical especializado.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el escritorio: el modelo se ejecuta en CPU via ONNX Runtime sin GPU ni API, y devuelve sugerencias con posiciones de caracter que la interfaz puede subrayar directamente en el texto del usuario.
- Correccion de textos academicos y periodisticos en italiano: detecta concordancias y acentos en frases largas con casi la misma tasa que en frases cortas, lo que lo hace adecuado para parrafos extensos de registro enciclopedico.
- Revision de correos y mensajes profesionales: corrige homofonos (`ha`/`a`, `e`/`è`) y errores de articulo y preposicion articulada que son frecuentes en escritura rapida.
- Integracion en editores de codigo o documentacion con texto en italiano: al ser un modelo ONNX de un solo archivo, puede empaquetarse en extensiones de editor sin dependencias de servidor.
- Procesamiento por lotes de corpus italianos: permite limpiar errores gramaticales locales en conjuntos de datos antes de su publicacion o analisis, sin reescribir el contenido.
- Aplicaciones educativas de aprendizaje de italiano: las sugerencias con `original` y `replacement` permiten mostrar al estudiante exactamente que palabra cambia y por cual, util para ejercicios de concordancia.
- Filtrado de calidad en pipelines de datos: la cabeza de deteccion de errores puede usarse para marcar frases sospechosas en corpus generados o transcritos antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta exportado a ONNX fp32 para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de portatil o escritorio.
- Cabe en consumer GPU: si, aunque no es necesario; el repo ocupa 1,8 GB y el modelo es un BERT base.
- Opciones de despliegue: ONNX Runtime (documentado en el quickstart), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor indica que el modelo se ejecuta en CPU y que el quickstart no necesita GPU ni clave de API.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `dbmdz/bert-base-italian-xxl-cased` (BERT base italiano, licencia MIT), pero no se han encontrado en la informacion disponible otros correctores gramaticales GECToR para italiano con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo corrige errores locales: no parafrasea ni reescribe, por lo que no arregla problemas de estilo, coherencia o estructura global del texto.
- Entrenado exclusivamente con datos sinteticos; el rendimiento en errores reales de usuarios puede diferir del observado en los pares sinteticos.
- Unico idioma soportado: italiano. No se debe usar con texto en otros idiomas.
- Puede dejar sin corregir errores cuando el sujeto no esta a la vista (`Di solito spariscono.`), por diseno conservador.
- Riesgo de falsos positivos en repeticiones legitimas; el autor documenta que deja intactas expresiones como `Quasi quasi resto a casa` o `Lang Lang ha suonato a Milano`, pero no se detalla la tasa de error.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base (MIT) y de los datasets empleados (Wikipedia y Europarl v8) si se redistribuye.
- El repo pesa 1,8 GB, lo que puede ser relevante para despliegues con almacenamiento limitado.
- No dispone de contexto documentado ni de soporte para tool calling, agentes o razonamiento multi-paso; no es un modelo generativo de proposito general.
- La version debe fijarse con `revision="v2.4.0"` para reproducir exactamente los archivos que descarga la aplicacion Proofbird.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-it
- Version fijada v2.4.0: https://huggingface.co/proofbird/gector-bert-it/tree/v2.4.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-it/blob/main/quickstart.ipynb
- Aplicacion Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/dbmdz/bert-base-italian-xxl-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
