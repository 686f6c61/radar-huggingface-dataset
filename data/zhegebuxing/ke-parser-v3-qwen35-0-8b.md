# zhegebuxing/ke-parser-v3-qwen35-0.8b

## Resumen

KE-Parser v3 es un modelo de 0,8 mil millones de parámetros derivado de Qwen/Qwen3.5-0.8B, desarrollado por el usuario zhegebuxing como parte de un trabajo de fin de grado sobre un sistema de recomendación de ejercicios basado en el dominio de puntos de conocimiento (Knowledge Engine). Su función concreta es convertir texto de exámenes y materiales de estudio —procedente de PDF digital o de OCR (RapidOCR + XY-Cut++)— en un array JSON estrictamente válido con 7 tipos de pregunta, y devolver un array vacío ante textos que no son exámenes (libros de texto, apuntes técnicos, temarios, hojas de respuesta en blanco).

El modelo se entrenó con una ruta de tres fases: SFT a parámetros completos (v2), SFT incremental con aumento de posiciones genéricas (v2.1) y 80 pasos de RLVR/GRPO con recompensas verificables por reglas (v3). Es relevante para despliegues locales de bajo coste en el ámbito educativo: con la cuantización Q8_0 (774,24 MB) alcanza F1 de 97,3-98,4 % en conjuntos no vistos y OCR real, con 0 % de falsos positivos en negativos, sobre un portátil con RTX 4060 Laptop.

La arquitectura hereda la de Qwen3.5-0.8B (condicional generativa con soporte de imagen y texto, etiqueta `image-text-to-text` en HF), aunque el uso principal documentado es la generación de texto estructurado en chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-0.8B (transformador condicional; clase `Qwen3_5ForConditionalGeneration`) |
| Parámetros totales | 0,8 B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de servicio de `llama.cpp` documentada; máximo nativo no disponible |
| Tipos de cuantización | bf16 (safetensors), GGUF Q8_0 y GGUF Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se entrena en tres fases secuenciales: primero SFT a parámetros completos (v2), después un SFT incremental orientado a la generalización de posiciones con cuatro marcadores de respuesta retrocompatibles (`（答：A）`, `[Ans:A]`, `<答:A>`, `★A★`) que no se solapan con la plantilla `【A】` del conjunto `test_unseen` (v2.1), y finalmente 80 pasos de RLVR/GRPO con recompensas verificables por reglas (v3).

No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información disponible. La innovación destacada es doble: el aumento de posiciones genéricas, que eleva la precisión de respuesta en la plantilla `prefix_bracket` de 20,7 % a 77,2 %, y el posterior refinamiento con GRPO hasta 81,9 % (conjunto `test_unseen`: 72,6 % → 91,2 %, +18,64 pp). El modelo también maneja el modo de razonamiento nativo de Qwen (etiquetas think), que se desactiva mediante `think: false` o `--reasoning-budget 0` en despliegue.

## Capacidades

- Generación de texto y salida JSON estricta: devuelve un array JSON con 7 categorías de pregunta y rechaza negativos con `[]`.
- Extracción de campos de examen: enunciado, tipo de pregunta, opciones y respuesta correcta.
- Razonamiento moderado por RLVR/GRPO, con las etiquetas think desactivables en inferencia.
- Capacidades multilingües limitadas a chino e inglés.
- Formato conversacional, compatible con endpoints de texto.
- Entrada opcional multmodal (etiqueta `image-text-to-text` heredada del modelo base; uso documentado solo con texto procedente de OCR).
- Despliegue en Transformers, vLLM, llama.cpp y Ollama; compatibilidad con GGUF Q8_0 y Q4_K_M.

## Casos de uso

- Indexación de exámenes previos: procesar PDFs digitales con `llama.exe serve -c 8192 --reasoning-budget 0` para obtener JSON válido de las preguntas y alimentar la base de datos del sistema recomendador; en pruebas, `digital.pdf` tarda 3,37 s y `true-double-digital.pdf` 1,58 s con Q8_0.
- Extracción desde fotos o escaneos: al encadenar RapidOCR + XY-Cut++ y KE-Parser v3, el conjunto `test_real_ocr` alcanza F1 98,4 %, 87,2 % de opciones completas y 96,5 % de respuestas correctas, cubriendo material fotografiado con ruido de OCR.
- Detección de negativos en pipelines de captación masiva: libros de texto, temarios y hojas de respuesta en blanco se descartan con 0 % de falsos positivos en `test_negative`, evitando contaminar el repositorio de preguntas.
- Recomendación de ejercicios por tema: las 7 categorías y respuestas extraídas alimentan directamente el motor de dominio de puntos de conocimiento para calcular aciertos por materia.
- Análisis en dispositivo de bajo consumo: GGUF Q4_K_M ocupa 509,94 MB y corre en CPU a 66,8-70,4 tok/s con 8 hilos, útil para procesar material en portátiles sin GPU.
- Asistencia a profesorado para bancos de preguntas: carga de un lote de exámenes en Ollama con un Modelfile Q8_0 y temperatura 0 para preclasificar preguntas en categorías estandarizadas antes de revisión humana.
- Integración en pipelines de evaluación educativa: la salida JSON estricto (96,0-97,0 % estricto, 98,0 % tolerante en `test_real_ocr`) permite validar automáticamente, sin post-procesado heurístico, si un documento ha sido importado correctamente.

## Benchmarks y rendimiento

Resultados publicados por el autor. La evaluación se realizó con `eval_v2.py` sobre 4 conjuntos: `test_seen` (150 exámenes, 1232 preguntas), `test_unseen` (150 exámenes, 1209), `test_real_ocr` (100, 808) y `test_negative` (100 negativos difíciles).

| Test | Modelo | F1 | Precisión | Recall | Exactitud de opciones | Respuesta correcta | JSON estricto |
|---|---|---:|---:|---:|---:|---:|---:|
| test_seen | v2 (SFT) | 98,8 % | 99,7 % | 98,0 % | 96,1 % | 96,7 % | 98,0 % |
| test_seen | v3 (SFT+GRPO) | 98,1 % | 99,8 % | 96,4 % | 94,1 % | 95,9 % | 96,0 % |
| test_unseen | v2 (SFT) | 97,2 % | 99,1 % | 95,3 % | 95,0 % | 72,6 % | 96,7 % |
| test_unseen | v3 (SFT+GRPO) | 97,3 % | 99,1 % | 95,5 % | 93,7 % | 91,2 % | 96,0 % |
| test_real_ocr | v2 (SFT) | 97,3 % | 99,7 % | 94,9 % | 83,4 % | 93,2 % | 95,0 % |
| test_real_ocr | v3 (SFT+GRPO) | 98,4 % | 99,6 % | 97,3 % | 87,2 % | 96,5 % | 97,0 % |
| test_negative | v2/v2.1/v3 | — | — | — | — | — | FPR 0,0 % |

Comparación con modelos y pipelines:
- Reglas heurísticas: F1 65,8 % (`test_seen`), 27,7 % (`test_unseen`), 67,3 % (`test_real_ocr`), FPR 15,0 % en negativos. KE-Parser v3 supera a la regla con claridad en no vistos y OCR.
- Qwen3-0.6B v1 (solo preguntas de opción única, sin la misma arquitectura): F1 95,9 % (`test_seen`), 91,7 % (`test_unseen`), respuesta 85,6 % en no vistos, JSON estricto 85,3 %-93,3 %.
- Rendimiento end-to-end con GGUF (`llama.cpp b13741`, Q8_0, RTX 4060 Laptop): `unseen_0000` → recall 100 % y respuesta 100 % en 7,98 s; `real_ocr_0000` → recall 100 % y respuesta 100 % en 7,20 s. Con Q4_K_M en GPU: `true-double-digital.pdf` se rechaza indebidamente (0 preguntas), y la exactitud cae a 54,5 % en `unseen_0000` y 80,0 % en `real_ocr_0000`.
- Velocidad de generación: Q8_0 en GPU 229,6-230,9 tok/s (tg128/tg512); Q4_K_M en GPU 310,1-312,7 tok/s; Q8_0 en CPU-8T 49,7 tok/s; Q4_K_M en CPU-8T 70,4 tok/s.

## Requisitos de hardware

- VRAM estimada con Q8_0: pico de 1.583 MB en GPU (por debajo de 2 GB); con Q4_K_M, pico de 1.319 MB.
- Memoria RAM para ejecución en CPU: peak RSS de 1.311 MB (Q8_0) o 1.054 MB (Q4_K_M).
- GPU recomendadas: RTX 4060 Laptop 8 GB como referencia documentada; cualquier GPU con ≥2 GB para Q8_0 o ≥4 GB de RAM libre.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más, y también en un portátil de 8 GB de VRAM. En CPU de 8 hilos logra 50-70 tok/s.
- Despliegue: Transformers/vLLM con safetensors bf16 (1.627 MB); llama.cpp desde el build b13741; Ollama con `ollama create ke-parser-v3 -f Modelfile.Q8_0`; el Modelfile desactiva el pensamiento por defecto.
- Latencia medida en RTX 4060 Laptop: 3,37 s (`digital.pdf`), 1,58 s (`true-double-digital.pdf`), 7,98 s (`unseen_0000`), 7,20 s (`real_ocr_0000`) con `-c 8192 --reasoning-budget 0`.
- Preprocesado opcional: RapidOCR + XY-Cut++ para PDFs escaneados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en no vistos/OCR | Respuesta correcta (no vistos) | Licencia | Despliegue |
|---|---|---:|---:|---:|---|---|
| **KE-Parser v3** (Qwen3.5-0.8B) | 0,8 B (recuento no verificado) | 8.192 en servicio | 97,3 % / 98,4 % | 91,2 % | Apache-2.0 | Transformers, GGUF, llama.cpp, Ollama |
| KE-Parser v2 (Qwen3.5-0.8B) | 0,8 B | 8.192 (servicio) | 97,2 % / 97,3 % | 72,6 % | Apache-2.0 | ídem |
| Qwen3-0.6B v1 (solo opción única) | 0,6 B | No disponible | 91,7 % / no medido | 85,6 % | No disponible | GGUF |
| Reglas heurísticas v2 | No aplica | No aplica | 27,7 % / 67,3 % | 2,6 % | No disponible | Pipeline determinista |

No se dispone de comparativas con otros modelos de extracción documental de 0,8 B en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos adicionales; el dominio de entrenamiento se limita a exámenes en chino e inglés, por lo que el comportamiento fuera de ese ámbito está sin evaluar.
- Alucinación: el conjunto `test_unseen` registra un 0,25 % de alucinaciones en v3 (0 % en v2 y en `test_seen`/`test_real_ocr`); el modo pensamiento nativo debe desactivarse para tareas de extracción para no degradar la salida JSON.
- Degradación con cuantización baja: con Q4_K_M en GPU, `true-double-digital.pdf` se clasifica erróneamente como negativo (`[]`) y la respuesta correcta en `unseen_0000` cae al 54,5 %; se recomienda Q8_0 (774,24 MB) o bf16 para producción.
- Ligera regresión frente a v2 en `test_seen` (F1 98,8 % → 98,1 %, respuesta 96,7 % → 95,9 %), compensada por la ganancia en no vistos y OCR (respuesta en `test_unseen`: 72,6 % → 91,2 %).
- Efecto de plantilla: v2.1 y v3 se entrenaron sin exposición a `【A】`; variantes de formato de respuesta diferentes a las 4 plantillas del entrenamiento podrían bajar la precisión de extracción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-0.8B y de los datos del dataset de entrenamiento, no disponibles en la card.
- Advertencias para producción: el recuento de parámetros no está verificado; los datos de rendimiento provienen de un único entorno (RTX 4060 Laptop 8 GB / CPU 8 hilos, llama.cpp b13741) y no hay medición vLLM en la información disponible.
- Idiomas soportados limitados a chino e inglés; textos en castellano no están evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/zhegebuxing/ke-parser-v3-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Archivos GGUF (Q8_0 y Q4_K_M) y `Modelfile.Q8_0`: disponibles en el repositorio del modelo de la HF.
- No se han encontrado paper, blog, demo ni repositorio adicionales en la información proporcionada.
