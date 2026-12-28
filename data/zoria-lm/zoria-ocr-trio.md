# zoria-lm/Zoria-OCR-Trio

## Resumen

Zoria OCR Trio es un pipeline de reconocimiento óptico de caracteres (OCR) y de texto manuscrito (HTR) para ucraniano, publicado por zoria-lm. No es un único modelo, sino un ensemble de tres modelos derivados de Qwen3.5: Zoria-OCR-Mini (9B), Zoria-OCR-Nano (4B) y Zoria-OCR-Nano-BPE (4B), que combinan sus salidas mediante votación (selección del medoid por CER) para producir la transcripción final de una página.

El sistema resuelve simultáneamente la detección de regiones de texto, su clasificación y la transcripción del contenido, tarea relevante para la digitalización de archivos históricos y documentos manuscritos en ucraniano. Cada modelo lee la página seis veces (decodificación voraz en dos escalas de imagen y cuatro muestras con temperatura) y, además, se relee la página dividida en 2 y 3 bandas horizontales superpuestas a presupuesto completo de 4,19 MP, de modo que el manuscrito se ve ampliado.

Su relevancia inmediata radica en el resultado en el conjunto de test RUKOPYS: 0,951 de Composite, el más alto entre sistemas abiertos, por delante de Karb-4B (0,944) y de la mejor pieza individual del propio pipeline, Zoria-OCR-Mini con bandas (0,943). El resultado fue verificado por los mantenedores del leaderboard, que reejecutaron el código y los pesos y obtuvieron 0,9506.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres modelos basados en Qwen3.5 (dos de 4B y uno de 9B) con pipeline de votación / MBR sobre CER y relectura por bandas; arquitectura base de cada componente: transformer multimodal (image-text-to-text) |
| Parametros totales | Pipeline compuesto por tres modelos: 9B (Mini) + 4B (Nano) + 4B (Nano-BPE) = 17B en total entre los tres componentes |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (la ventana de contexto de los componentes Qwen3.5 subyacentes no figura en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el despliegue de referencia usa BF16 para Mini; el resto de esquemas no se detalla) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repositorio: 0,1 GB, lo que sugiere que el repositorio contiene el pipeline/scripts y no los pesos completos de los tres modelos; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El pipeline se apoya en tres modelos derivados de Qwen3.5: Zoria-OCR-Mini (9B, el más capaz, lee carácter a carácter), Zoria-OCR-Nano (4B, también carácter a carácter) y Zoria-OCR-Nano-BPE (4B, "más rápida", genera fragmentos BPE de palabra). El modelo base declarado en los metadatos incluye zoria-lm/Zoria-OCR-Mini, zoria-lm/Zoria-OCR-Nano y zoria-lm/Zoria-OCR-Nano-BPE.

El procedimiento de ensemble tiene tres fases: (1) cada modelo lee la página seis veces, con decodificación voraz en dos escalas de imagen y cuatro muestras con temperatura, generando 18 candidatos; (2) todos los candidatos votan conjuntamente y se selecciona la respuesta más cercana al resto (medoid según CER del texto de página), refinando además el texto de cada región por votación; (3) cada modelo relee la página cortada en 2 y 3 bandas horizontales solapadas, cada banda a presupuesto completo de 4,19 MP, y para cada línea votan conjuntamente las transcripciones de las bandas que la contienen completas junto con el texto de la fase anterior. La justificación empírica es que los modelos fallan en lugares distintos: se documenta un caso en que Nano entró en bucle repitiendo puntos hasta el límite de tokens en una página de archivo y la votación descartó esa salida.

El ajuste se realizó sobre el dataset UkrainianCatholicUniversity/rukopys. No se utilizaron páginas de test durante el entrenamiento; todas las decisiones se tomaron sobre 48 páginas de dev excluidas del entrenamiento (principalmente 36 sin dictados, porque los textos de dictado de dev se repiten en train). El test se evaluó dos veces, siempre con la variante elegida previamente en dev y con umbrales de mejora fijados antes de ver el test. No se informa en la model card del número de tokens de entrenamiento, la composición completa del dataset ni del uso de RLHF o DPO.

## Capacidades

- OCR y HTR de documentos manuscritos en ucraniano, con salida de texto de página.
- Detección de regiones de texto en la página (métrica DetF1 de 0,942 en el ensemble).
- Clasificación del tipo de región (ClassAcc de 0,989 en el ensemble).
- Transcripción a nivel de región (RegionCER de 0,041) y de página completa (PageCER de 0,056).
- Votación multi-modelo / multi-muestra que mitiga errores de repetición en bucle de los componentes individuales.
- Relectura por bandas horizontales solapadas para mejorar la legibilidad de manuscritos con el presupuesto de imagen de 4,19 MP.
- Salida multimodo de los componentes: los dos 4B y el 9B cubren la tarea con dos estilos de decodificación distintos (carácter a carácter y BPE), lo que añade diversidad al ensemble.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingües: limitadas al ucraniano (tag `language: uk`).
- Capacidades especiales adicionales (visión general, audio, modo de razonamiento): no disponible.

## Casos de uso

- Digitalización de archivos históricos: el pipeline procesa páginas manuscritas escaneadas y produce detección de regiones, clasificación y transcripción. El PageCER de 0,056 en RUKOPYS y la relectura por bandas a 4,19 MP lo hacen adecuado para manuscritos donde el detalle de trazo es crítico, como el subconjunto "Архів" (Composite 0,959).
- Procesamiento de dictados escolares: con Composite 0,969 en el subconjunto de dictados, es directamente aplicable a la corrección automática de ejercicios manuscritos y a la construcción de corpus escolares anotados.
- Anotación de material universitario manuscrito: el subconjunto "Університет" obtiene 0,930, de modo que sirve para transcribir apuntes y exámenes de archivos universitarios ucranianos con reutilización de la clasificación de regiones.
- Evaluación reproducible de sistemas OCR: el pipeline incluye scripts para ejecutar el split RUKOPYS con el scorer oficial rukopys-eval (harness 1.1.0, dataset v3.0, 382 páginas), por lo que puede usarse como referencia de comparación frente a modelos abiertos como Karb-4B.
- Transcripción asistida en entornos con una sola GPU grande: el despliegue de referencia requiere vLLM 0.33.0 y GPU con ≥ 40 GB (Mini en BF16), por lo que la integración es viable como servicio batch de digitalización en un único nodo.
- Mitigación de fallos de generación en producción: el mecanismo de votación descarta salidas degeneradas (repeticiones hasta el límite de tokens) de los componentes individuales, algo útil en pipelines automatizados sin revisión humana previa.
- Generación de metadatos de layout para búsqueda documental: la clasificación de regiones (ClassAcc 0,989) permite etiquetar bloques de página antes de enviar el texto a un índice o a un motor de búsqueda.

## Benchmarks y rendimiento

RUKOPYS test, scorer oficial rukopys-eval, harness 1.1.0, dataset v3.0, 382 páginas, imagen escalada a 4,19 MP:

| Sistema | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR Trio (3 modelos) | 0,951 | 0,942 | 0,989 | 0,041 | 0,056 |
| Karb-4B (native) | 0,944 | 0,949 | 0,987 | 0,048 | 0,067 |
| Zoria OCR Mini (una modelo, con bandas) | 0,943 | 0,943 | 0,985 | 0,053 | 0,064 |
| Zoria OCR Nano BPE (una modelo) | 0,933 | 0,939 | 0,983 | 0,068 | 0,074 |
| Zoria OCR Nano (una modelo) | 0,858 | 0,938 | 0,986 | 0,056 | 0,231 |

Composite = 0,15·DetF1 + 0,05·ClassAcc + 0,30·(1 − RegionCER) + 0,50·(1 − PageCER). Las cifras de Karb-4B proceden del leaderboard. Nano y Nano BPE se calcularon sin bandas, solo con MBR; el bajo resultado de Nano se debe a una página de archivo en la que entró en bucle (subconjunto archivo 0,472) y, en el resto de fuentes, está al nivel de Nano BPE.

Desglose por fuente:

| Sistema | Archivo | Dictados | Escuela | Universidad |
|---|---|---|---|---|
| Zoria OCR Trio (3 modelos) | 0,959 | 0,969 | 0,935 | 0,930 |
| Karb-4B (native) | 0,949 | 0,965 | 0,924 | 0,924 |
| Zoria OCR Mini (con bandas) | 0,954 | 0,964 | 0,927 | 0,913 |

Resultados de dev sin dictados (48 páginas de dev, 36 sin dictados): votación de tres modelos sin bandas 0,926 frente a 0,920 de la mejor model individual; umbrales fijados antes de ver el test: 0,9328 para el trio con bandas (obtuvo 0,936) y 0,9215 para Mini con bandas (obtuvo 0,923 frente a 0,919 sin bandas). Respuestas previas publicadas: 0,948 y 0,941 (directorio `rukopys/`). No se han publicado resultados de benchmarks de otros tipos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Requisito mínimo declarado por el autor: vLLM 0.33.0 y GPU con ≥ 40 GB de VRAM, con Mini en BF16.
- Los pesos de componentes son de 9B (Mini) y 4B (Nano y Nano-BPE); en BF16 el 9B ocupa aproximadamente 18 GB y cada 4B aproximadamente 8 GB, suma coherente con el umbral de 40 GB si los tres modelos se sirven simultáneamente.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB. No se especifican combinaciones de GPU consumer en la información disponible.
- Uso en GPU consumer: no está soportado por el despliegue de referencia (vLLM + ≥ 40 GB). No hay información sobre opciones en llama.cpp u Ollama.
- Opciones de despliegue documentadas: vLLM 0.33.0, huggingface_hub y rapidfuzz (para la votación). El repositorio incluye un script que descarga los tres modelos, reconoce el split RUKOPYS (cada model: 6 variantes y 5 bandas) y ejecuta la votación.
- Latencia y rendimiento (throughput): no disponible. Por el procedimiento descrito, cada página exige 18 lecturas completas más 5 bandas por model (2 y 3 bandas), más un coste de OCR sustancialmente mayor que el de una sola lectura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composite RUKOPYS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria OCR Trio | 9B + 4B + 4B (17B en el pipeline) | No disponible | 0,951 | Apache 2.0 | Hugging Face (zoria-lm/Zoria-OCR-Trio) |
| Zoria OCR Mini | 9B | No disponible | 0,943 (con bandas) | Apache 2.0 | Hugging Face (zoria-lm/Zoria-OCR-Mini) |
| Karb-4B (native) | 4B | No disponible | 0,944 | No disponible en la información proporcionada | Hugging Face (Deelle/Karb-4B) |
| Zoria OCR Nano / Nano-BPE | 4B | No disponible | 0,933 / 0,858 (sin bandas) | Apache 2.0 | Hugging Face (zoria-lm/Zoria-OCR-Nano, Zoria-OCR-Nano-BPE) |

Como referencia cerrada del leaderboard, por delante de Zoria OCR Trio solo aparecen Gemini 4 Neon, Argon y Carbon (no abiertos). No hay datos disponibles sobre otras alternativas abiertas de OCR ucraniano fuera de las citadas.

## Limitaciones y advertencias

- El pipeline está limitado al ucraniano (tag `language: uk`); no está documentado su rendimiento en otros idiomas o alfabetos.
- Los componentes individuales pueden fallar por degeneración: se documenta un bucle de repetición de puntos de Nano hasta el límite de tokens, que reduce su Composite a 0,858 por una sola página de archivo. En el ensemble el efecto se corrige por votación, pero el fallo subyacente sigue existiendo en las piezas.
- Coste de cómputo elevado: 18 lecturas de página más 5 bandas por model implican una latencia muy alta por página y requieren GPU de ≥ 40 GB. No se han publicado medidas de latencia.
- Requisitos de infraestructura estrictos: vLLM 0.33.0 y BF16; no hay información sobre cuantización a 8 o 4 bits, GGUF ni despliegue en GPU consumer.
- Riesgo de alucinación durante la transcripción de manuscritos no cuantificado en la model card; la métrica PageCER de 0,056 indica que alrededor de un 5,6 % del texto de página puede quedar incorrecto en el conjunto de test.
- Tamaño del repositorio de 0,1 GB: el repositorio no incluye los pesos de los tres modelos, que deben descargarse de sus respectivas páginas; el script de ejecución requiere descargar esos pesos por separado.
- Las respuestas previas publicadas (0,948 y 0,941) y los resultados de test se evaluaron con umbrales de dev fijados de antemano; no se dispone de evaluación independiente por terceros más allá de la reproducida por los mantenedores del leaderboard.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base Qwen3.5 y de los pesos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Zoria-OCR-Mini: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Zoria-OCR-Nano: https://huggingface.co/zoria-lm/Zoria-OCR-Nano
- Zoria-OCR-Nano-BPE: https://huggingface.co/zoria-lm/Zoria-OCR-Nano-BPE
- Karb-4B: https://huggingface.co/Deelle/Karb-4B
- Leaderboard RUKOPYS: https://huggingface.co/spaces/UkrainianCatholicUniversity/rukopys-leaderboard
- Scorer rukopys-eval: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Canal de Telegram: https://t.me/zoria_lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
