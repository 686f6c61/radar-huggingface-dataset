# zoria-lm/Zoria-OCR-Trio

## Resumen

Zoria OCR Trio es un pipeline de reconocimiento óptico de caracteres y de escritura manuscrita (OCR/HTR) para ucraniano, desarrollado por zoria-lm. No es un modelo único, sino un conjunto de tres modelos derivados de la familia Qwen3.5 —Zoria-OCR-Mini (9B), Zoria-OCR-Nano (4B) y Zoria-OCR-Nano-BPE (4B)— que leen cada página del documento varias veces y combinan sus salidas mediante votación. El pipeline cubre tres tareas conjuntas: detección de regiones, clasificación del tipo de región y transcripción del texto de la página.

Su relevancia radica en el resultado obtenido en el conjunto de evaluación RUKOPYS test (382 páginas, harness 1.1.0, dataset v3.0): un composite de 0,951, el mejor publicado entre sistemas abiertos, por delante de Karb-4B (0,944) y de la propia Zoria OCR Mini en solitario (0,943). Solo aparecen por encima en la tabla clasificatoria sistemas cerrados (Gemini 4 Neon, Argon y Carbon). El resultado está enviado al leaderboard de RUKOPYS y pendiente de verificación por el mantenedor.

La propuesta técnica se apoya en la diversidad de errores entre modelos y decodificaciones: cada modelo genera seis lecturas por página (dos con decodificación greedy a distinta escala y cuatro muestras con temperatura) y después relee la página dividida en bandas horizontales solapadas, de modo que el manuscrito se presenta con mayor resolución efectiva dentro del presupuesto de imagen de 4,19 MP. El repositorio ocupa 0,0 GB, lo que sugiere que no contiene los pesos de los modelos base sino el código y los artefactos del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); los tres modelos base derivan de Qwen3.5 (9B y 4B) |
| Parametros totales | No disponible para el pipeline agregado; los componentes son de 9B (Mini) y 4B (Nano y Nano-BPE) |
| Parametros activos | No disponible (no se indica que los modelos sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el script de referencia usa BF16 para Mini) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio pesa 0,0 GB; los pesos residen en los repositorios de los modelos base) |

## Arquitectura y entrenamiento

El pipeline integra tres modelos de la familia Qwen3.5 con perfiles distintos. Zoria-OCR-Mini parte de Qwen3.5-9B y es el componente más capaz, con lectura a nivel de letra. Zoria-OCR-Nano y Zoria-OCR-Nano-BPE parten de Qwen3.5-4B; el primero transcribe letra a letra y el segundo opera con unidades BPE (fragmentos de palabra), lo que lo convierte en el más rápido de los tres. Los tres se ajustaron sobre el dataset UkrainianCatholicUniversity/rukopys, orientado a reconocimiento de escritura manuscrita ucraniana, y en el repositorio aparecen como modelos base de este artefacto.

El procedimiento de inferencia consta de tres fases. Primero, cada modelo lee la página seis veces: dos decodificaciones greedy a dos escalas de imagen distintas y cuatro muestras con temperatura, lo que produce 18 candidatos por página. Segundo, todos los candidatos votan conjuntamente: se selecciona la respuesta más próxima al resto según la distancia de edición a nivel de carácter (CER) del texto de página, y el texto de cada región se refina mediante votación. Tercero, cada modelo relee la página cortada en dos y en tres bandas horizontales solapadas; cada banda se somete al presupuesto completo de 4,19 MP, de forma que el trazo manuscrito aparece ampliado. Para cada línea, los textos procedentes de las bandas que la contienen por completo votan junto con el texto de la fase anterior. La motivación es que los errores de los modelos son poco correlacionados: en una página de archivo, Nano entró en bucle y repitió puntos hasta agotar el límite de tokens, y la votación descartó esa salida.

La validación se hizo sin usar páginas de test en entrenamiento y decidiendo todos los ajustes sobre 48 páginas de dev, principalmente 36 sin dictados (los textos de dictado de dev se repiten en train). Se realizaron dos evaluaciones sobre test, cada una con un umbral fijado a priori en dev: la votación de tres modelos sin bandas (dev 0,926; test 0,948) y la votación de los 18 candidatos con relectura por bandas (dev 0,936 frente al umbral de 0,9328; test 0,951). No se detalla el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- OCR de documentos impresos y manuscritos en ucraniano, con salida de texto de página.
- Detección de regiones (DetF1 de 0,942 en RUKOPYS test) y clasificación del tipo de región (ClassAcc de 0,989).
- Reconocimiento de escritura manuscrita (HTR) con transcripción a nivel de carácter y a nivel de BPE.
- Relectura por bandas solapadas para mejorar la transcripción de líneas con trazo pequeño.
- Votación de consenso entre modelos y decodificaciones mediante distancia de edición a nivel de carácter.
- Decodificación greedy y muestreo con temperatura como parte del esquema de generación de candidatos.
- Procesamiento de imagen dentro de un presupuesto de 4,19 MP.
- No se documenta soporte de tool calling, uso como agente, capacidades de audio ni etiquetas think.

## Casos de uso

- Digitalización de archivos históricos: el pipeline está evaluado específicamente sobre la fuente "Archivo" del split RUKOPYS, donde obtiene 0,959, el mejor resultado entre los sistemas comparados. Se aplicaría a lotes de páginas escaneadas para producir transcripciones con localización de regiones.
- Procesamiento de dictados escolares: en la fuente "Dictantes" alcanza 0,969, lo que lo hace adecuado para transcribir cuadernos y ejercicios manuscritos en entornos educativos.
- Digitalización de documentación escolar: la fuente "Escuela" obtiene 0,935 y la fuente "Universidad" 0,930, por lo que el pipeline puede usarse en proyectos de archivo académico con manuscritos de distinta caligrafía y calidad de escaneo.
- Extracción estructurada de documentos con layout: las métricas de detección (0,942) y clasificación de regiones (0,989) permiten segmentar una página en bloques tipificados antes de alimentar un sistema de indexación o búsqueda.
- Análisis de corpus lingüísticos en ucraniano: el CER de región de 0,041 y el CER de página de 0,056 son suficientemente bajos para construir corpus de investigación a partir de fuentes manuscritas, aunque conviene prever revisión humana.
- Control de calidad por consenso: la arquitectura de votación detecta fallos catastróficos de un componente concreto (como el bucle de Nano en una página de archivo), por lo que puede emplearse en pipelines donde se necesite una señal de fiabilidad sin verdad de referencia.
- Líneas base para investigación en HTR: el repositorio publica resultados por fuente y umbrales de dev, lo que sirve como referencia reproducible con el scorer rukopys-eval y el harness 1.1.0.

## Benchmarks y rendimiento

Resultados en RUKOPYS test (382 páginas, harness 1.1.0, dataset v3.0, imágenes escaladas a un presupuesto de 4,19 MP):

| Sistema | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR Trio (3 modelos) | 0,951 | 0,942 | 0,989 | 0,041 | 0,056 |
| Karb-4B (native) | 0,944 | 0,949 | 0,987 | 0,048 | 0,067 |
| Zoria OCR Mini (una modelo, con bandas) | 0,943 | 0,943 | 0,985 | 0,053 | 0,064 |
| Zoria OCR Nano BPE (una modelo) | 0,933 | 0,939 | 0,983 | 0,068 | 0,074 |
| Zoria OCR Nano (una modelo) | 0,858 | 0,938 | 0,986 | 0,056 | 0,231 |

La métrica composite se define como 0,15·DetF1 + 0,05·ClassAcc + 0,30·(1 − RegionCER) + 0,50·(1 − PageCER). Las cifras de Karb-4B proceden del leaderboard; Nano y Nano-BPE se calcularon sin bandas, solo con votación MBR. El resultado bajo de Nano (PageCER de 0,231) se atribuye a una única página de archivo en la que el modelo entró en bucle; en la fuente de archivo su composite cae a 0,472, mientras que en el resto de fuentes está al nivel de Nano-BPE.

Resultados desglosados por fuente:

| Sistema | Archivo | Dictantes | Escuela | Universidad |
|---|---|---|---|---|
| Zoria OCR Trio (3 modelos) | 0,959 | 0,969 | 0,935 | 0,930 |
| Karb-4B (native) | 0,949 | 0,965 | 0,924 | 0,924 |
| Zoria OCR Mini (con bandas) | 0,954 | 0,964 | 0,927 | 0,913 |

Resultados previos publicados en `rukopys/`: 0,948 para la tríada sin bandas y 0,941 para Mini sin bandas.

## Requisitos de hardware

- Inferencia del pipeline completo: se requiere vLLM 0.33.0 y una GPU con al menos 40 GB de VRAM, con Mini en BF16.
- La memoria debe cubrir además Nano y Nano-BPE (4B cada uno), aunque el autor no detalla el desglose de VRAM por componente.
- No se indica si el pipeline cabe en GPU de consumo (RTX 4090, por ejemplo); con 24 GB de VRAM no hay confirmación de que la configuración de referencia funcione.
- Despliegue documentado: vLLM 0.33.0 junto con huggingface_hub y rapidfuzz, mediante el script `run_ensemble.sh`.
- No se documentan alternativas como llama.cpp, Ollama o TGI para este pipeline.
- Latencia y throughput no disponibles; el coste por página es elevado (cada modelo realiza 6 lecturas de página completa y 5 recortes por banda, y se ejecutan tres modelos).

## Comparativa con modelos similares

| Modelo | Parámetros | Composite RUKOPYS test | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zoria OCR Trio | 9B + 4B + 4B (pipeline) | 0,951 | Apache 2.0 | Abierto en Hugging Face |
| Karb-4B (native) | 4B | 0,944 | No disponible | Abierto en Hugging Face (Deelle/Karb-4B) |
| Zoria OCR Mini (con bandas) | 9B | 0,943 | Apache 2.0 | Abierto en Hugging Face |
| Zoria OCR Nano BPE | 4B | 0,933 | No disponible en la información | Abierto en Hugging Face |
| Gemini 4 Neon, Argon, Carbon | No disponible | Por encima de 0,951 | Cerrado | No disponible |

Los tres sistemas cerrados mencionados superan a Zoria OCR Trio en el leaderboard, pero no se ofrecen sus cifras concretas en la información disponible.

## Limitaciones y advertencias

- El resultado de 0,951 está pendiente de verificación por el mantenedor del leaderboard RUKOPYS; debe tratarse como preliminar.
- El alcance lingüístico es exclusivamente ucraniano (uk); no hay evidencia de funcionamiento en otros idiomas.
- Riesgo documentado de bucles degenerativos en modelos pequeños: Nano repitió puntos hasta el límite de tokens en una página de archivo. En solitario, su PageCER sube a 0,231.
- El coste computacional es alto: tres modelos, 6 lecturas por modelo y 5 bandas, con un requisito mínimo de 40 GB de VRAM. No es apto para despliegue en entornos con recursos limitados sin una evaluación previa.
- Riesgo de alucinación y de transcripciones plausibles pero incorrectas inherente a los modelos generativos; no se han publicado tasas de alucinación específicas.
- Los datos de validación en dev están sesgados: los textos de dictado de dev se repiten en train, por lo que las decisiones se tomaron sobre 36 páginas sin dictados.
- No se especifican cuantizaciones soportadas ni formatos de pesos en el repositorio del pipeline (0,0 GB), lo que complica su integración en stack distintos de vLLM.
- La licencia Apache 2.0 del pipeline no cubre necesariamente los pesos de los modelos base; deben verificarse las licencias de Zoria-OCR-Mini, Zoria-OCR-Nano y Zoria-OCR-Nano-BPE antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Modelo base Zoria-OCR-Mini: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Modelo base Zoria-OCR-Nano: https://huggingface.co/zoria-lm/Zoria-OCR-Nano
- Modelo base Zoria-OCR-Nano-BPE: https://huggingface.co/zoria-lm/Zoria-OCR-Nano-BPE
- Modelo comparable Karb-4B: https://huggingface.co/Deelle/Karb-4B
- Leaderboard RUKOPYS: https://huggingface.co/spaces/UkrainianCatholicUniversity/rukopys-leaderboard
- Scorer rukopys-eval: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Canal de Telegram: https://t.me/zoria_lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
