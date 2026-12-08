# proofbird/gector-bert-pt-pt

## Resumen

`gector-bert-pt-pt` es un modelo de corrección gramatical para portugués europeo desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo hace apto para inferencia en dispositivo (on-device) sin GPU ni claves de API.

A diferencia de los modelos generativos de corrección, GECToR no reescribe el texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar la forma verbal, restaurar un acento) y aplica esas ediciones de forma iterativa hasta cinco pasadas. El resultado son sugerencias locales con posición de carácter, longitud, texto original y reemplazo, pensadas para subrayar el error en la interfaz del usuario.

El modelo está especializado en portugués de Portugal: acepta construcciones como `estar a` + infinitivo, enclisis (`Dá-me`), `facto`, `equipa` o las formas de `tu`, y respeta tanto la ortografía anterior al Acuerdo Ortográfico de 1990 como la posterior. El modelo hermano `gector-bert-pt-br` cubre el portugués de Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau base) con cabeza de etiquetado GECToR (890 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible (repo de 0,9 GB en ONNX fp32; el encoder base BERTimbau base tiene ~110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación oficial en fp32; el formato ONNX permite cuantización posterior, no documentada por el autor) |
| Idiomas soportados | portugués (variante europea, `pt-PT`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32); incluye `quickstart.py` e `quickstart.ipynb` para ejecución con ONNX Runtime |

## Arquitectura y entrenamiento

El modelo sigue la receta GECToR: un encoder BERTimbau (`bert-base-portuguese-cased`, preentrenado sobre texto brasileño) con dos cabezas superpuestas, una de etiquetado con 890 etiquetas de edición y otra de detección de errores. En inferencia, el texto se tokeniza, se predice una etiqueta por token, se aplican las ediciones y la frase resultante se vuelve a etiquetar hasta cinco veces. No hay generación libre ni parafraseo: solo ediciones locales.

El entrenamiento es exclusivamente sintético, con 2 708 380 frases de tres fuentes: 1 261 510 frases de Wikipedia en portugués (filtradas para conservar solo artículos con ortografía y uso europeos), 1 200 000 frases de los plenos del Parlamento Europeo (Europarl v10, sesiones de 1996 a mayo de 2011) y 250 000 frases de Tatoeba europeas o sin marca. La corrupción se generó con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, dejando cerca del 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y los datos se revisaron para evitar contradicciones (la misma palabra marcada como error en una frase y como correcta en otra). Además se añadieron frases reales que contienen los patrones que el modelo debe reconocer.

## Capacidades

- Corrección de concordancia de género y número en artículos, adjetivos, participios y sustantivos tras determinantes.
- Corrección de concordancia sujeto-verbo en presente y pasado (`Os meus filhos está a brincar` → `estão`, `Eles tem` → `têm`).
- Corrección de género de artículos (`um casa` → `uma casa`).
- Resolución de contracciones (`de o` → `do`, `em a` → `na`) y de preposiciones duplicadas.
- Corrección de crase (`Vou a praia` → `à praia`).
- Restauración de acentos y diacríticos (`esta cansada` → `está cansada`, `politica` → `política`).
- Corrección del plural de sustantivos en `-ão` (`informaçãos` → `informações`).
- Detección de palabras duplicadas y de mayúscula inicial de frase.
- Corrección de errores de registro cotidiano en preguntas, imperativos y primera y segunda persona.
- Salida estructurada con posición de carácter, longitud, original y reemplazo, apta para interfaces de subrayado.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de escritura integrado en el navegador: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error directamente en un editor web sin enviar el texto a un servidor.
- Corrección en procesadores de textos y aplicaciones de notas: al ser un etiquetador local, puede integrarse como plugin de escritorio que revise cada frase mientras el usuario escribe, con latencia de milisegundos y sin conexión.
- Revisión de textos administrativos y jurídicos en portugués europeo: la corrección de concordancia, contracciones y crase es especialmente útil en documentos formales donde los errores de registro son frecuentes.
- Pretratamiento de corpus para NLP: limpiar concordancias y acentos antes de alimentar pipelines de traducción automática, análisis de sentimiento o indexación de documentos en portugués de Portugal.
- Herramienta de aprendizaje de portugués europeo: las sugerencias con `original` y `replacement` permiten mostrar al estudiante qué cambió y por qué, útil en plataformas de aprendizaje de lenguas.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y corregir automáticamente errores de concordancia y acentuación en comentarios o reseñas antes de publicarlos.
- Corrección de subtítulos y transcripciones: al respetar las formas de `tu` y las construcciones europeas, es adecuado para transcribir audio de Portugal sin introducir americanismos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y está diseñado para ejecutarse con ONNX Runtime sin GPU.
- VRAM: no requiere GPU; el consumo es de RAM del sistema (repo de 0,9 GB en disco, huella en memoria del orden del encoder base más las cabezas).
- GPU recomendadas: no aplica; el autor no documenta uso en GPU.
- Cabe en cualquier ordenador de consumo: portátiles, equipos de escritorio y entornos de navegador.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` o `quickstart.ipynb`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño on-device sugiere latencias bajas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-pt-pt` | no disponible (BERTimbau base, ~110 M) | no disponible | Corrección gramatical pt-PT (GECToR, ONNX) | Apache 2.0 | Hugging Face, on-device |
| `proofbird/gector-bert-pt-br` | no disponible (mismo esquema) | no disponible | Corrección gramatical pt-BR (GECToR) | no disponible en la información | Hugging Face |
| `neuralmind/bert-base-portuguese-cased` | ~110 M | 512 tokens (BERT base estándar) | Encoder de propósito general | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo propone ediciones locales: no reescribe frases ni corrige problemas de estilo, coherencia o estructura que requieran parafraseo.
- Entrenamiento exclusivamente sintético: los errores cubiertos son los que las reglas escritas a mano generan; errores fuera de ese repertorio pueden pasar desapercibidos.
- Especializado en portugués europeo: deja intactos los usos brasileños (`fato`, `ônibus`, `está estudando`) en lugar de corregirlos, por lo que no sirve como corrector de pt-BR.
- Riesgo de falsos positivos en contextos ambiguos (por ejemplo, `a` como artículo frente a preposición), aunque el autor documenta guardas para evitarlo.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de las comprobaciones internas del corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Wikipedia, Europarl, Tatoeba) si se redistribuye el modelo.
- Al ser un modelo de corrección, no debe usarse como generador de texto ni como sustituto de un LLM en tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-pt
- Versión etiquetada v2.2.0: https://huggingface.co/proofbird/gector-bert-pt-pt/tree/v2.2.0
- Modelo hermano pt-BR: https://huggingface.co/proofbird/gector-bert-pt-br
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Cuaderno de inicio rápido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.ipynb
