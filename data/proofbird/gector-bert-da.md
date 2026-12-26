# proofbird/gector-bert-da

## Resumen

`gector-bert-da` es un modelo de corrección gramatical del danés basado en la arquitectura GECToR (GECToR-style sequence tagger), publicado por el proyecto Proofbird como componente "on-device" de su asistente de escritura. El modelo se construye sobre el encoder `NbAiLab/nb-bert-base` (NB-BERT, de la National Library of Norway) y se exporta a ONNX en precisión fp32 para ejecutarse íntegramente en CPU, sin GPU ni clave de API.

El modelo resuelve el problema de la corrección gramatical local en danés: género (`en`/`et`), concordancia de adjetivos, formas verbales, pronombres (`de`/`dem`), confusiones entre palabras funcionales (`at`/`og`, `end`/`som`, `mange`/`meget`, `ligger`/`lægger`) y errores ortográficos típicos como diacríticos ausentes o compuestos separados. A diferencia de un generador de texto, GECToR no reescribe: predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación) y aplica esas ediciones de forma iterativa hasta cinco pasadas.

Su relevancia radica en que se publica abiertamente (CC BY 4.0) con el objetivo declarado de que cualquiera pueda inspeccionar el modelo que se ejecuta en su máquina. La versión actual es la 2.2.2, con el run `2026-12-21-1925` disponible bajo la etiqueta de revisión `v2.2.2`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GECToR (etiquetado de secuencia sobre encoder BERT) con cabeza de etiquetado de 249 etiquetas de edición y cabeza de detección de errores |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (exportación en ONNX fp32) |
| Idiomas soportados | danés (`da`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo es un tagger de secuencia estilo GECToR construido sobre `NbAiLab/nb-bert-base`. La elección del encoder base se realizó de forma empírica: sobre 1 200 pares de frases danesas (una correcta y una con error), el encoder prefirió la correcta el 99,0 % de las veces, el mejor resultado entre los encoders evaluados. Sobre esa representación se añade una cabeza de etiquetado con 249 etiquetas de edición y una cabeza de detección de errores.

El mecanismo de inferencia sigue el esquema GECToR clásico: para cada token se predice una sola etiqueta de edición (keep, delete, replace, append, cambio de mayúscula, cambio de final de palabra o de forma verbal, restitución de diacríticos). Las ediciones se aplican y la frase se vuelve a etiquetar hasta un máximo de cinco iteraciones. El tagger únicamente propone ediciones locales; nunca parafrasea. Un detalle de diseño relevante es que la forma verbal se trata como una sola edición por tabla de conjugación, por lo que el modelo no queda limitado a los verbos vistos con más frecuencia durante el entrenamiento. El autor indica que el modelo se entrenó con el conjunto `wikimedia/wikipedia` y una receta de entrenamiento propia, aunque no se detallan en la información disponible el número de tokens, la composición del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Corrección gramatical en danés: género `en`/`et`, incluso cuando hay un adjetivo intermedio (`en stort hus` → `et stort hus`).
- Concordancia de palabras funcionales con el nombre: `den`/`det`, `denne`/`dette`, `nogen`/`noget`, `ingen`/`intet`, `hvilken`/`hvilket`, `anden`/`andet`, `min`/`mit`, `sin`/`sit`.
- Forma del adjetivo tras `en`/`et`, tras palabra definida, y en género y número tras `er`, `var` o `bliver`; adverbios en `-t` tras verbo (`Han løber hurtig` → `hurtigt`).
- Forma del nombre: base tras palabra definida y adjetivo, plural tras número.
- Formas verbales: presente tras sujeto, infinitivo tras `at` o verbo auxiliar, participio pasado tras `har`, infinitivo tras modal.
- Confusiones léxicas: `de`/`dem`, `at`/`og` ante infinitivo, `end`/`som` en comparaciones, `mange`/`meget`, `ligger`/`lægger`, `ad` en locuciones fijas.
- Ortografía: compuestos separados (`jern banen` → `jernbanen`), `-ene`/`-ende`, diacríticos ausentes `æ`/`ø`/`å`, meses, días, idiomas y nacionalidades, mayúsculas en países, palabras duplicadas y mayúscula inicial.
- Funciona sobre texto sin punto final.
- Salida con sugerencias de edición por posición de carácter (`start`, `length`, `original`, `replacement`.), apta para subrayado y aplicación directa en interfaz.
- No dispone de tool calling, function calling, modo de razonamiento explícito ni capacidades de agentes.

## Casos de uso

- Asistente de escritura integrado en el navegador o en un editor: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, permitiendo subrayar el error y ofrecer la corrección sin salir del cliente.
- Corrección de textos administrativos y periodísticos en danés: detecta concordancias de género y número y errores de palabras funcionales sobre texto plano sin requerir punto final.
- Revisión ortográfica en CMS y herramientas de publicación: corrige compuestos separados, diacríticos ausentes y mayúsculas en meses, días y nacionalidades antes de publicar.
- Preprocesado de corpus para entrenamiento: aplicar las correcciones como paso de normalización sobre texto de entrada en danés antes de alimentar otros modelos.
- Soporte a estudiantes de danés como segunda lengua: las sugerencias token a token explican localmente qué cambiar (`rolig` → `rolige`), lo que resulta útil en herramientas de aprendizaje.
- Integración en extensiones de escritorio con requisitos de privacidad: al ejecutarse on-device, el texto no sale del equipo, lo que encaja en entornos con restricciones de datos.
- Filtro de calidad en pipelines de datos: usar la cabeza de detección de errores para señalar frases sospechosas en grandes volúmenes de texto danés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta la métrica interna de selección del encoder: preferencia por la frase correcta en el 99,0 % de 1 200 pares daneses.

## Requisitos de hardware

- Inferencia en CPU: la exportación es ONNX fp32 y está pensada para ejecutarse en CPU con ONNX Runtime, sin GPU.
- VRAM estimada: no disponible; el tamaño del repositorio es de 2,7 GB, pero no se especifica el peso de inferencia en memoria.
- GPU recomendadas: no disponibles; el diseño es explícitamente on-device en CPU.
- Gabinete consumer: no aplica, el modelo no requiere GPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` del repositorio); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información disponible. El modelo es un tagger GECToR específico para danés; no se ofrecen alternativas equiparables en la ficha.

| Modelo | Tarea | Idiomas | Licencia | Disponibilidad | Parámetros | Contexto |
|---|---|---|---|---|---|---|
| `proofbird/gector-bert-da` | Corrección gramatical (tagger) | da | CC BY 4.0 | Hugging Face, ONNX | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma único: solo danés; no cubre otros idiomas.
- El modelo no parafrasea ni reescribe oraciones completas; solo propone ediciones locales limitadas a las 249 etiquetas de su cabeza.
- Riesgo de correcciones indebidas en construcciones danesas válidas; el autor documenta casos que deja intactos (`Lav en til til mig`, `Det er mere en teknisk sag`, `Som sådan er det rigtigt`, `Mary strikkede et sjal`), lo que indica que otras construcciones ambiguas pueden sufrir falsos positivos.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento sobre `wikimedia/wikipedia` puede reflejar la distribución de ese corpus.
- Alucinación: al ser un tagger de edición local, el riesgo de generar contenido nuevo es bajo, pero las sustituciones pueden producir palabras incorrectas si el contexto es ambiguo.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar la autoría y la licencia.
- En producción conviene fijar la revisión (`revision="v2.2.2"`) para garantizar reproducibilidad, ya que el autor publica nuevas versiones con cambios en la receta o el diseño del modelo.
- No se especifican límites de longitud de contexto; el comportamiento con documentos muy largos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-da
- Aplicación Proofbird: https://proofbird.app
- Quickstart (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.ipynb
- Repositorio de archivos por versión: https://huggingface.co/proofbird/gector-bert-da/tree/v2.2.2
- Modelo base: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset: `wikimedia/wikipedia`
