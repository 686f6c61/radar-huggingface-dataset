# proofbird/gector-bert-pt-pt

## Resumen

`gector-bert-pt-pt` es un modelo de corrección gramatical para portugués europeo desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo hace apto para inferencia en dispositivo sin GPU.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar la forma verbal, restaurar un acento) y aplica las ediciones de forma iterativa hasta cinco pasadas. Esta aproximación conservadora evita la paráfrasis y produce sugerencias localizadas con posición de carácter, longitud, texto original y reemplazo, lo que facilita integrarlo en interfaces de corrección subrayada.

Su relevancia radica en la especialización: está entrenado exclusivamente con datos sintéticos de portugués europeo (Wikipedia lusófona, Europarl y Tatoeba, 2,7 millones de frases) y respeta convenciones lusitanas como `estar a` + infinitivo, enclisis (`Dá-me`), `facto`, `equipa` o las formas de `tu`, sin alterar el portugués de Brasil. La versión 2.2.1 está etiquetada y fijada para la app de Proofbird, y el modelo se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau base) con cabeza de etiquetado GECToR (890 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible (base BERTimbau base, ~110 M en el encoder; el total con cabezas no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | ONNX fp32 (única exportación publicada) |
| Idiomas soportados | portugués europeo (pt-PT); acepta también ortografía anterior y posterior al Acuerdo Ortográfico de 1990 |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue la receta GECToR: un encoder BERT que produce representaciones por token y dos cabezas, una de detección de errores y otra de etiquetado de ediciones con 890 etiquetas posibles. En inferencia, el texto se etiqueta, se aplican las ediciones propuestas y la frase resultante se vuelve a etiquetar hasta un máximo de cinco iteraciones. El encoder base es BERTimbau (`neuralmind/bert-base-portuguese-cased`, MIT), preentrenado sobre texto brasileño; la señal europea proviene íntegramente del ajuste fino.

El entrenamiento es exclusivamente sintético, con 2.708.380 frases de tres fuentes: 1.261.510 de Wikipedia en portugués (solo artículos marcados como europeos), 1.200.000 de los procedimientos del Parlamento Europeo (Europarl v10, sesiones de 1996 a mayo de 2011) y 250.000 de Tatoeba (europeas o sin marca). La corrupción se generó con reglas escritas a mano para errores típicos del portugués, en su mayoría un error por frase y con cerca del 10% de frases dejadas limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se comprobó la consistencia del corpus para evitar contradicciones; además se añadieron frases reales que contienen los patrones que el modelo debe reconocer.

## Capacidades

- Corrección de concordancia de género y número en artículos, adjetivos, participios y nombres tras determinantes.
- Concordancia sujeto-verbo en presente y pasado (`Os meus filhos está a brincar` → `estão`, `Eles tem` → `têm`, `A equipa ganharam` → `ganhou`).
- Corrección del género del artículo (`um casa` → `uma casa`).
- Resolución de contracciones (`de o` → `do`, `em a` → `na`) y preposiciones duplicadas.
- Uso de la crase (`Vou a praia` → `à praia`).
- Restauración de acentos y diacríticos (`esta cansada` → `está cansada`, `politica` → `política`).
- Formación del plural de nombres en `-ão` (`informaçãos` → `informações`).
- Detección de palabras repetidas y mayúscula inicial de frase.
- Corrección de errores de registro coloquial en preguntas, imperativos y primera y segunda persona.
- Salida estructurada con posición de carácter, longitud, original y reemplazo, apta para subrayado e interfaz de usuario.
- No soporta tool calling, agentes ni multimodalidad: es un etiquetador de tokens especializado.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el sistema operativo: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, por lo que puede subrayar errores en un editor de texto sin enviar datos a un servidor.
- Corrección de textos administrativos y periodísticos en portugués europeo: la concordancia sujeto-verbo y las contracciones son los errores más frecuentes en este registro, y el modelo los cubre con reglas validadas sobre Europarl.
- Revisión de correos y comunicaciones profesionales: detecta acentos ausentes, mayúsculas iniciales y palabras duplicadas, que son los fallos más habituales en escritura rápida.
- Pretratamiento de corpus para PLN: al no parafrasear y aplicar solo ediciones locales, es adecuado para normalizar texto antes de alimentar pipelines de análisis o traducción sin alterar el contenido semántico.
- Herramientas de aprendizaje de portugués europeo: las sugerencias explican el cambio (original frente a reemplazo), lo que permite mostrar al estudiante la forma correcta de concordancia o de contracción.
- Edición en dispositivos con recursos limitados: el formato ONNX fp32 y la ausencia de dependencia de GPU permiten desplegarlo en portátiles, entornos de escritorio o aplicaciones web del lado del cliente.
- Filtrado de calidad en plataformas de contenido generado por usuarios: puede marcar errores gramaticales frecuentes en portugués europeo antes de la publicación, con bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX fp32 y está diseñado para ejecutarse sin GPU con ONNX Runtime.
- VRAM estimada: no aplica en el caso de uso previsto (CPU); en GPU, el encoder BERT base en fp32 ocupa aproximadamente 0,4-0,5 GB, aunque no se documenta un despliegue en GPU.
- GPU recomendadas: no disponibles; el modelo no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de memoria si se quisiera ejecutar en GPU, aunque el diseño es para CPU.
- Opciones de despliegue: ONNX Runtime (documentado en la model card con `quickstart.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-pt-pt` | no disponible (~110 M encoder) | no disponible | GEC pt-PT, ONNX CPU | Apache 2.0 | Hugging Face |
| `proofbird/gector-bert-pt-br` | no disponible | no disponible | GEC pt-BR | no disponible en la información | Hugging Face |
| Modelos GECToR originales (inglés) | ~110 M (BERT base) | 512 tokens | GEC en inglés | MIT (repo original) | GitHub / Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Solo propone ediciones locales: no reescribe ni parafrasea, por lo que no corrige errores que requieran reestructurar la frase.
- Entrenado exclusivamente con datos sintéticos: la distribución de errores cubierta depende de las reglas escritas a mano y puede no reflejar errores reales poco frecuentes.
- El encoder base se preentrenó con texto brasileño; la señal europea proviene solo del ajuste fino, lo que puede dejar lagunas en usos muy marcados del portugués de Portugal.
- No modifica el portugués de Brasil (`fato`, `ônibus`, `está estudando`): si se usa sobre texto brasileño, no corrige sus convenciones.
- Riesgo de falsos positivos en construcciones ambiguas, aunque el entrenamiento incluyó comprobaciones de consistencia y un 10% de frases limpias.
- No soporta tool calling, agentes, visión ni audio; su ámbito es la corrección gramatical de token.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como instantánea de la app de Proofbird y las versiones se gestionan por etiquetas (`v2.2.1`); conviene fijar la revisión en producción.
- No se documentan límites de longitud de contexto ni comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-pt
- Versión fijada v2.2.1: https://huggingface.co/proofbird/gector-bert-pt-pt/tree/v2.2.1
- Modelo hermano para portugués de Brasil: https://huggingface.co/proofbird/gector-bert-pt-br
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Cuaderno de inicio rápido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.ipynb
