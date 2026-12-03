# Soulfate24/Unlimited-OCR-2-Paretrix-GGUF

## Resumen

Unlimited-OCR-2-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal baidu/Unlimited-OCR-2, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un vision-language model de Baidu orientado a tareas de reconocimiento óptico de caracteres (OCR) y comprensión de documentos, con pipeline image-text-to-text y soporte multilingüe. La versión cuantizada mantiene la licencia MIT del original y está pensada para su despliegue con llama.cpp.

El interés de esta publicación no reside en un nuevo modelo, sino en el método de cuantización: Paretrix aplica una planificación no uniforme por clase de tensor, midiendo la sensibilidad de cada capa frente a los logits BF16 y resolviendo la asignación de bits como un problema de mochila (knapsack). El resultado son varios "escalones" (rungs) que, según la model card, dominan en régimen de veredicto (contexto 4096, 8 muestras) a las cuantizaciones estándar de llama.cpp con tamaño comparable.

El modelo base ronda los 2.938 millones de parámetros (2,94 B) y el repositorio ocupa 31,9 GB en total, repartidos entre los distintos ficheros GGUF. Es relevante para quienes necesitan ejecutar OCR multimodal en hardware modesto sin renunciar a la fidelidad de las cuantizaciones de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text); detalles internos del base no disponibles |
| Parametros totales | 2.938.670.848 (2,94 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el régimen de veredicto de las evaluaciones usa 4096 tokens) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ3_M de referencia, más rungs Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc |
| Idiomas soportados | multilingüe (sin listado explícito de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el base original en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-OCR-2 es un vision-language model de Baidu con pipeline image-text-to-text, etiquetado como OCR y vision. La información disponible no detalla la arquitectura interna (número de capas, tipo de encoder visual, mecanismo de atención) ni los datos de entrenamiento: no se especifican tokens de preentrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica del base en la información proporcionada.

La aportación técnica de esta publicación es el esquema de cuantización Paretrix. Parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve de forma aislada a cada tipo de cuantización midiendo la desviación frente a los logits BF16. Con esas celdas de sensibilidad, un knapsack exacto planifica cada escalón, y un duelo en el régimen de veredicto (contexto 4096 × 8) decide si el plan sustituye al campeón previo. Las métricas reportadas son perplejidad (PPL), divergencia KL (KLD), RMS de la diferencia de probabilidades y top-p.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, según la etiqueta del modelo base.
- Comprensión de documentos e imágenes en formato image-text-to-text.
- Generación de texto conversacional derivada del pipeline conversational.
- Soporte multilingüe declarado en la model card.
- Integración con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión avanzada o audio: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos escaneados: el modelo recibe la imagen de una página y devuelve el texto reconocido; las cuantizaciones de 1,4 a 2,0 GB permiten desplegarlo en servidores sin GPU dedicada.
- Extracción de datos de facturas y formularios: al ser image-text-to-text, puede transcribir campos estructurados de una imagen y devolverlos en texto para su posterior parseo.
- Procesamiento por lotes en CPU: con llama.cpp y los rungs Compact-33pc o Mini-30pc se puede ejecutar OCR masivo en clústeres de CPU, priorizando throughput sobre fidelidad máxima.
- OCR en el borde (edge): el escalón Femto-21pc (1250 MiB) o Pico-24pc (1413 MiB) caben en dispositivos con memoria limitada para tareas de lectura de texto en tiempo real.
- Indexación de archivos históricos multilingües: el soporte multilingüe declarado permite transcribir corpus en varios idiomas antes de pasarlos a un motor de búsqueda.
- Evaluación de pipelines de cuantización: los datos de PPL/KLD por escalón sirven para comparar el impacto de la cuantización en una tarea concreta de OCR antes de fijar el tamaño de despliegue en producción.

## Benchmarks y rendimiento

La model card publica métricas de cuantización (no benchmarks de tarea como MMLU o HumanEval). Se reproducen a continuación:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2989 | 101,0398† | −0,1541 | 0,0071 | 1,53 % | 94,6 % |
| Fidelity-48pc | 2684 | 101,1117† | −0,0822 | 0,0074 | 1,54 % | 94,5 % |
| Q6_K-imx (stock) | 2500 | 102,2643 | +1,0704 | 0,0191 | 2,38 % | 90,7 % |
| Precision-42pc | 2339 | 101,2183 | +0,0244 | 0,0097 | 1,77 % | 93,7 % |
| Q5_K_M-imx (stock) | 2124 | 103,3608 | +2,1669 | 0,0392 | 3,51 % | 86,9 % |
| Quality-36pc | 2052 | 101,2923 | +0,0984 | 0,0167 | 2,38 % | 91,8 % |
| Compact-33pc | 1893 | 101,8315 | +0,6376 | 0,0218 | 2,52 % | 90,5 % |
| Mini-30pc | 1733 | 103,5399 | +2,3460 | 0,0291 | 3,03 % | 88,9 % |
| IQ4_XS-imx (stock) | 1572 | 104,3518 | +3,1579 | 0,1234 | 6,01 % | 77,9 % |
| Nano-27pc | 1568 | 102,1511 | +0,9573 | 0,0426 | 3,53 % | 86,1 % |
| Pico-24pc | 1413 | 105,1644 | +3,9705 | 0,0726 | 4,79 % | 82,5 % |
| IQ3_M-imx (stock) | 1389 | 111,4107 | +10,2168 | 0,2382 | 8,99 % | 69,7 % |
| Femto-21pc | 1250 | 112,2088 | +11,0149 | 0,1375 | 6,49 % | 76,2 % |

† El autor marca estos valores con una daga; la model card no aclara el motivo en el texto disponible. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada según el fichero GGUF elegido: entre 1250 MiB (Femto-21pc) y 2989 MiB (Q8_0), más el overhead de contexto y del encoder visual.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con 4-8 GB de VRAM debería alojar los escalones pequeños.
- Cabe en GPU consumer: sí, los escalones de 1,2 a 2,1 GB caben en tarjetas de 4 GB o más; los de 2,5 a 3 GB requieren 4-6 GB.
- Opciones de despliegue: llama.cpp (motor de referencia de la cuantización), gguf-py para manipulación de ficheros y endpoints compatibles con la API de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Unlimited-OCR-2-Paretrix-GGUF | 2,94 B | no disponible | MIT | GGUF | Cuantización no uniforme con 8 escalones; métricas PPL/KLD publicadas |
| baidu/Unlimited-OCR-2 (base) | 2,94 B | no disponible | MIT | safetensors (transformers) | Modelo original sin cuantizar; referencia de fidelidad |
| Cuantizaciones estándar de llama.cpp (Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ3_M) | 2,94 B | no disponible | MIT | GGUF | Línea base incluida en la propia tabla del autor; Paretrix reporta dominarlas en el régimen de veredicto |

No se dispone de información sobre otros modelos OCR de tamaño comparable para una comparación cruzada.

## Limitaciones y advertencias

- Los benchmarks publicados son de cuantización (PPL, KLD), no de precisión de OCR; no hay evidencia en la información disponible sobre la tasa de error de reconocimiento por escalón.
- El escalón Femto-21pc presenta un ΔPPL de +11,01 y un top-p de 76,2 %, lo que indica una degradación notable; no es adecuado para tareas que exijan fidelidad alta.
- El modelo base no documenta sesgos conocidos ni riesgos de alucinación en la información proporcionada; en tareas OCR, la alucinación de texto ausente en la imagen es un riesgo genérico no cuantificado aquí.
- No se especifica la longitud de contexto real del modelo; el régimen de evaluación de 4096 tokens no debe interpretarse como el máximo soportado.
- El listado de idiomas es genérico ("multilingual"); no hay garantía documentada de cobertura para idiomas concretos.
- La licencia MIT del base permite uso comercial, pero conviene verificar los términos del modelo original y de los pesos derivados antes de producción.
- La publicación tiene 0 likes y fue creada en noviembre de 2026; la madurez y el soporte de la comunidad son limitados.
- El repositorio requiere custom_code en transformers para el modelo base; la carga en llama.cpp puede necesitar una build reciente (la model card cita la build 12420).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Unlimited-OCR-2-Paretrix-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
