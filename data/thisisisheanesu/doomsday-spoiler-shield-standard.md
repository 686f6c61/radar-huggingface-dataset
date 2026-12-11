# thisisisheanesu/doomsday-spoiler-shield-standard

## Resumen

Doomsday Spoiler Shield Standard es un clasificador de texto de 22,7 millones de parámetros que estima si un comentario de redes sociales revela contenido de una película (spoiler) frente a especulación, hype o conversación ordinaria. Lo desarrolla el usuario independiente thisisisheanesu como herramienta no oficial, sin vinculación con Marvel ni Disney, y se distribuye bajo licencia Apache 2.0. El modelo parte de sentence-transformers/all-MiniLM-L6-v2, al que se le aplica un ajuste fino completo (todos los pesos, mean pooling y una cabeza lineal) sobre comentarios de Reddit etiquetados por profesores LLM.

La relevancia del modelo es práctica: ofrece un filtro de spoilers ligero, exportado a ONNX, que puede ejecutarse íntegramente en el navegador con onnxruntime-web. El archivo int8 ocupa 22,9 MB, lo que permite desplegarlo en el cliente sin backend y con latencia mínima. Está entrenado y evaluado únicamente en inglés y sobre un corpus cerrado de 22 películas de Marvel, con 13 empleadas para entrenamiento, 4 para ajuste y selección, y 5 reservadas para evaluación.

El modelo produce una puntuación (logit 0) que debe compararse con umbrales calibrados a una tasa de falsos positivos del 1 % ("careful") y del 5 % ("balanced"). El proyecto publica umbrales distintos para el archivo int8 y el fp32, porque las puntuaciones del int8 se sitúan aproximadamente 0,2 logits por encima de las del fp32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT MiniLM-L6) con mean pooling y cabeza lineal de clasificación |
| Parámetros totales | 22,7 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens como máximo en la entrada del modelo ONNX |
| Tipos de cuantización | int8 dinámica (MatMul y Gather) y fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17): `onnx/model_int8.onnx` (22,9 MB) y `onnx/model_fp32.onnx` (90,4 MB); tokenizador BERT WordPiece en JSON |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer MiniLM-L6 de 22,7 M de parámetros, derivado de sentence-transformers/all-MiniLM-L6-v2. Sobre las representaciones del encoder se aplica mean pooling y una cabeza lineal que emite dos logits: el logit 0 indica "revela algo menor o mayor" (la puntuación principal) y el logit 1 indica "revela algo mayor" (auxiliar, con peso 0,5 en la función de pérdida). Positivos y negativos llevan el mismo peso total. La tasa de aprendizaje (5e-5, sobre una rejilla de 5e-5 y 1e-4) y el paso de parada (1.724 de 2.586) se eligieron exclusivamente sobre las 4 películas de ajuste. El entrenamiento se ejecutó con lote 32, semilla 20261210 y una única GPU A10G durante unos 2 minutos.

Los datos proceden de comentarios de Reddit sobre 22 películas de Marvel, leídos de un archivo público: 36.040 comentarios de desarrollo (27.560 de entrenamiento y 8.480 de ajuste) y 7.000 comentarios reservados, estratificados por película, tipo de hilo y longitud, con sobremuestreo de comentarios cortos. Las etiquetas las generó un profesor LLM de pesos abiertos, Qwen/Qwen3.6-35B-A3B-FP8 (Apache 2.0), con decodificación greedy y salida JSON validada por esquema; respondía si el comentario revela algo (nada, menor o mayor), si trata de la película y si es especulación. Un segundo profesor, microsoft/phi-4 (MIT), con un prompt distinto, etiquetó un subconjunto de 5.000 comentarios para medir el acuerdo. Antes del entrenamiento se enmascararon los nombres de una lista del proyecto y el título de la película, sustituyéndolos por la palabra `ENTITY`, de modo que el modelo aprende qué dice el comentario y no qué nombres contiene. El preprocesado exige normalización Unicode NFC, eliminación de URL, colapso de espacios y el mismo enmascaramiento. El texto de entrenamiento y evaluación no se publica.

## Capacidades

- Clasificación binaria de spoilers: puntúa si un comentario revela contenido de una película frente a hype, especulación o charla ordinaria.
- Salida auxiliar de spoiler mayor: el logit 1 distingue revelaciones mayores, aunque con peso reducido en el entrenamiento.
- Clasificación de una sola entrada por inferencia (batch 1, sin padding), con entradas `input_ids` y `attention_mask` int64 de hasta 256 tokens y salida `logits` float32 de forma [batch, 2].
- Ejecución en navegador mediante onnxruntime-web, además de Python con onnxruntime y numpy.
- Umbrales calibrados a dos niveles de falsos positivos (1 % y 5 %) para ajustar el equilibrio entre ocultar spoilers y ocultar conversación inocua.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado solo en inglés.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible (el modelo es un clasificador, no un generador).

## Casos de uso

- Filtrado de spoilers en comunidades de cine: el modelo puntúa cada comentario y, aplicando el umbral "balanced" (5 % de falsos positivos), oculta automáticamente las publicaciones que revelan contenido antes de que el usuario vea la película.
- Moderación en cliente sin backend: al ejecutarse con onnxruntime-web sobre un archivo int8 de 22,9 MB, puede integrarse en una extensión de navegador o en una web que oculte comentarios localmente, sin enviar el texto a un servidor.
- Protección previa al estreno: en hilos de discusión de una película recién estrenada, el umbral "careful" (1 % de falsos positivos) minimiza que se escapen spoilers, a costa de ocultar más conversación legítima.
- Etiquetado y curación de datasets: el score puede usarse para prefiltrar grandes volúmenes de comentarios y separar candidatos a spoiler antes de una revisión humana, reduciendo el coste de anotación.
- Investigación sobre dinámica de comunidades: permite medir la proporción de comentarios con contenido revelador en distintos momentos (antes y después del estreno) y tipos de hilo, ya que el corpus de entrenamiento cubre ambos periodos.
- Sistemas de recomendación y avisos: un lector de reseñas o un agregador puede marcar entradas con riesgo de spoiler y mostrar una advertencia antes de que el usuario abra el contenido.
- Filtros en pipelines de texto en producción: la inferencia batch 1 sin padding y el formato ONNX facilitan integrarlo en servicios ligeros con onnxruntime o en flujos de procesamiento en Node.js.

## Benchmarks y rendimiento

Todas las cifras se calculan sobre 5 películas de Marvel reservadas, nunca usadas para entrenamiento, ajuste ni umbrales, frente a las etiquetas del profesor y con media macro sobre películas.

| Modelo | AUC ("revela algo" frente a todo lo demás) |
|---|---|
| Standard (fine-tune de MiniLM-L6) | 0,901 |
| Standard, archivo ONNX int8 | 0,8996 |
| Lite (destilado, 5,1 M) | 0,866 |
| Fine-tune de SmolLM2-360M | 0,922 |

En el caso difícil (spoilers frente a conversación inofensiva sobre la película), el AUC del modelo Standard es 0,877. Con los umbrales int8 sobre las películas reservadas, se ocultó el 0,9 % de comentarios de fondo con el umbral "careful" y el 4,6 % con el "balanced". No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB tanto en int8 como en fp32; el modelo es un encoder de 22,7 M de parámetros.
- GPU recomendadas: no requiere GPU; el entrenamiento se hizo en una A10G, pero la inferencia es viable en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y también en CPU y en el navegador.
- Opciones de despliegue: onnxruntime (Python) y onnxruntime-web (navegador o Node.js), que son los soportados oficialmente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica mediciones, aunque el tamaño del archivo int8 (22,9 MB) y la ejecución en cliente sugieren latencias bajas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doomsday Spoiler Shield Standard | 22,7 M | 256 tokens | 0,901 | Apache 2.0 | Hugging Face, ONNX int8 y fp32 |
| Doomsday Spoiler Shield Lite | 5,1 M | no disponible | 0,866 | no disponible | mismo proyecto (destilado) |
| Fine-tune de SmolLM2-360M | 360 M | no disponible | 0,922 | no disponible | mismo proyecto |

La comparativa se limita a los tres modelos del propio proyecto; no se dispone de datos de alternativas externas de detección de spoilers en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con comentarios de Reddit sobre películas de Marvel; el rendimiento en otras franquicias, idiomas o plataformas no está medido.
- Solo inglés: no hay soporte ni evaluación en castellano ni en otros idiomas.
- Dependencia del enmascaramiento: el modelo fue entrenado y medido con nombres enmascarados como `ENTITY`; sin ese preprocesado sigue funcionando, pero fuera de las condiciones de entrenamiento.
- Umbrales específicos por archivo: usar los umbrales fp32 con el archivo int8 ocultaría más de lo previsto, porque las puntuaciones int8 van unos 0,2 logits por encima.
- Etiquetas generadas por LLM: las etiquetas provienen de profesores automáticos, no de anotación humana, con el sesgo que ello implica; el acuerdo entre profesores solo se midió en un subconjunto de 5.000 comentarios.
- Riesgo de falsos positivos: incluso en el umbral "careful" se ocultó el 0,9 % de comentarios de fondo en las películas reservadas, y con "balanced" el 4,6 %.
- Corpus cerrado: el texto de entrenamiento y evaluación no se publica, lo que limita la reproducibilidad completa.
- Herramienta no oficial: no está afiliada a Marvel ni Disney; su uso comercial debe atenerse a la licencia Apache 2.0 y a las condiciones de las fuentes de datos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thisisisheanesu/doomsday-spoiler-shield-standard
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio del proyecto: https://github.com/thisisisheanesu/doomsday-spoiler-shield
- Profesor principal (Qwen3.6-35B-A3B-FP8): no disponible como enlace en la información proporcionada
- Profesor secundario (microsoft/phi-4): no disponible como enlace en la información proporcionada
