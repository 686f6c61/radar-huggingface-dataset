# ThakiCloud/ThakiOCR-KOEN-G2M-R3

## Resumen

ThakiOCR-KOEN-G2M-R3 es un reconocedor de líneas de texto (OCR de línea, no de página completa) para coreano e inglés desarrollado por ThakiCloud. Se trata de la tercera iteración de la familia G2M y constituye un ajuste fino (finetune) de ThakiOCR-KOEN-G2M-R2, entrenado durante 30.000 pasos adicionales con una segunda fuente de imágenes reales de documentos incorporada al conjunto de entrenamiento. El modelo recibe una única línea de texto recortada y devuelve su transcripción; no localiza texto en una página, por lo que debe combinarse con un detector de líneas o un modelo de layout.

Con 8,93 millones de parámetros, es un modelo extremadamente compacto basado en una red CTC (Connectionist Temporal Classification) que opera sobre imágenes de línea. Su relevancia radica en su tamaño reducido, que permite inferencia en CPU y despliegue en entornos con recursos muy limitados, y en su licencia Apache-2.0, que facilita el uso comercial. No obstante, el autor lo clasifica explícitamente como una vista previa de investigación (research preview) y declara el uso en producción como NO-GO (no apto).

La mejora respecto a R2 es marginal: entre 0,08 y 0,22 puntos porcentuales de reducción del CER en los cuatro conjuntos de desarrollo con documentos reales, mientras que en los dos conjuntos sintéticos el rendimiento empeora ligeramente (entre 0,05 y 0,07 puntos). Estas cifras provienen de una única semilla y de conjuntos de desarrollo, no de un test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente con cabeza CTC (thakiocr-line-ctc); detalles internos de capas no disponibles |
| Parametros totales | 8.930.251 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una línea de imagen por inferencia; no hay ventana de tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (fp32, solo `state_dict`, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de línea con decodificación CTC codificado en el tag `thakiocr-line-ctc`. El vocabulario contiene 14.250 caracteres, idéntico al de R2, con el índice CTC 0 reservado para el token en blanco (`chars[i-1]` mapea al índice `i`). El repositorio incluye `inference.py`, un script autocontenido que implementa el preprocesado, la decodificación CTC voraz (greedy) y una interfaz de línea de comandos, dependiente solo de torch, numpy, Pillow y safetensors. El código de inferencia es idéntico al de R2 y fue verificado contra el código de entrenamiento con estos pesos (diferencia máxima de logits inferior a 1e-4 y argmax idéntico).

El entrenamiento parte de los pesos de R2 y añade 30.000 pasos con una segunda fuente de imágenes reales de documentos. El conjunto de datos declarado es `nvidia/OCR-Synthetic-Multilingual-v1`, complementado con datos de AI Hub 71299 (documentos reales coreanos) y líneas sintéticas propias de ThakiCloud (símbolos monetarios, fechas, dígitos enmascarados y circled). El fichero NOTICE atribuye datos bajo CC BY 4.0, fuentes bajo SIL OFL 1.1 y datos de AI Hub. No se documenta el uso de RLHF ni DPO, lo cual es coherente con una tarea de reconocimiento supervisado por CTC. El autor menciona que un candidato hermano entrenado en la misma ronda con aumentación de captura (no publicado) alcanzó un CER inferior, lo que sugiere que R3 no es la mejor variante de su propia ronda.

## Capacidades

- Reconocimiento de texto en una única línea de imagen recortada, devolviendo su transcripción.
- Soporte de coreano e inglés en la misma red y vocabulario.
- Manejo de líneas con símbolos monetarios, fechas y dígitos enmascarados o circled (evaluado en el conjunto sintético a1_dev con CER del 0,25 %).
- Decodificación CTC voraz integrada en el script de inferencia.
- Procesamiento por lotes de varias imágenes de línea (`recognize(["line1.png", "line2.png"])`).
- Ejecución en CPU (`device="cpu"`) y en GPU mediante PyTorch.
- Modo demostración (`--demo`) que renderiza una línea en inglés y la lee de vuelta.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo thinking: es un reconocedor de línea especializado.

## Casos de uso

- Digitalización de documentos coreanos escaneados: tras un detector de líneas o un modelo de layout, el reconocedor transcribe cada línea recortada de facturas, formularios y contratos impresos, aprovechando su vocabulario de 14.250 caracteres para cubrir hangul y latino.
- Procesamiento por lotes en CPU sin GPU: con 8,93 M de parámetros y pesos fp32, el modelo puede ejecutarse en servidores sin acelerador, lo que abarata el reprocesado masivo de archivos históricos.
- Extracción de campos en documentos financieros con revisión humana: el modelo transcribe líneas de importes y fechas (evaluado con CER del 0,25 % en líneas sintéticas de símbolos), pero el autor exige revisión humana de campos críticos en documentos financieros y contractuales.
- Preprocesado para pipelines de búsqueda documental: las transcripciones alimentan índices de texto completo sobre corpus coreanos, donde el rendimiento en documentos reales (CER del 4,09 % en el split oficial de validación) es aceptable para recuperación aproximada.
- Integración en aplicaciones móviles o de borde: el tamaño reducido permite empaquetar el modelo en dispositivos con memoria limitada para lectura de recibos y etiquetas en coreano e inglés.
- Evaluación comparativa de versiones en investigación: al conservarse R2 sin cambios y compartir manifiestos de desarrollo verificados por SHA-256, el modelo sirve como referencia reproducible para medir el efecto de añadir fuentes de datos reales.
- Generación de datos de entrenamiento para otros OCR: las transcripciones de líneas reales pueden etiquetar corpus no anotados y alimentar el entrenamiento de detectores o reconocedores mayores.

## Benchmarks y rendimiento

CER tras normalización Unicode NFC y decodificación CTC voraz, una sola ejecución y una sola semilla. Menor es mejor. Los pesos de R2 se puntuaron al inicio del primer trabajo de entrenamiento de R3 y los de R3 al final del segundo, con manifiestos de desarrollo idénticos verificados por SHA-256 y el mismo código de puntuación.

| Conjunto de desarrollo | Descripción | Filas | G2M-R2 | G2M-R3 | Cambio (pp) |
|---|---|---|---|---|---|
| real_ival_line | AI Hub 71299, líneas de validación interna excluidas del split de entrenamiento | 2.895 | 8,37 % | 8,16 % | −0,21 |
| real_ival_word | AI Hub 71299, palabras de validación interna excluidas del entrenamiento | 5.000 | 8,53 % | 8,31 % | −0,22 |
| gold_dev | AI Hub 71299, split oficial de validación (nunca entrenado) | 5.000 | 4,17 % | 4,09 % | −0,08 |
| hold_line | AI Hub 71299, líneas de volúmenes excluidos del entrenamiento | 4.000 | 4,46 % | 4,38 % | −0,08 |
| ko_val | Líneas sintéticas coreanas de NVIDIA, split de validación | 5.000 | 5,36 % | 5,43 % | +0,07 (peor) |
| en_val | Líneas sintéticas inglesas de NVIDIA, split de validación | 5.000 | 4,59 % | 4,64 % | +0,05 (peor) |
| a1_dev | Líneas sintéticas de símbolos de ThakiCloud | 5.229 | 0,28 % | 0,25 % | −0,03 |

El autor no calculó intervalos de confianza y no reclama significación estadística. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un modelo de OCR de línea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (8,93 M de parámetros × 4 bytes ≈ 36 MB de pesos, más activaciones y buffers de imagen); no se documentan cifras oficiales.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas RTX 4090, A100 y H100; el modelo está sobredimensionado para ellas y no las aprovecha.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con soporte CUDA/ROCm; el autor valida la ejecución en CPU.
- Opciones de despliegue: el script `inference.py` autocontenido con torch, numpy, Pillow y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura CTC.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiOCR-KOEN-G2M-R3 | 8,93 M | ko, en | 4,09 % en gold_dev; 8,16 % en real_ival_line | Apache-2.0 | Hugging Face |
| ThakiOCR-KOEN-G2M-R2 | 8,93 M | ko, en | 4,17 % en gold_dev; 8,37 % en real_ival_line | Apache-2.0 | Hugging Face |
| ThakiOCR-KOEN-G2M-Preview | 8,93 M | ko, en | No disponible en esta ficha (el autor remite a sus conjuntos independientes) | Apache-2.0 | Hugging Face |
| ThakiOCR-KOENJA-G2M-v1 | 10,18 M | ko, ja (según nombre) | No disponible | No disponible | Hugging Face |

No se dispone de datos para comparar con reconocedores de línea externos (por ejemplo, variantes de TrOCR o PaddleOCR) en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa de investigación: el autor declara el uso en producción como NO-GO.
- Las mejoras frente a R2 son de 0,08 a 0,22 puntos porcentuales en conjuntos de desarrollo, con una sola semilla y sin intervalos de confianza; no constituyen un resultado de test independiente.
- Empeora ligeramente en líneas sintéticas coreanas e inglesas (entre 0,05 y 0,07 puntos), por lo que no es mejor en todas las métricas.
- Un candidato hermano de la misma ronda con aumentación de captura, no publicado, alcanzó un CER inferior; R3 no es la mejor variante conocida de su propia ronda.
- Solo reconoce líneas ya recortadas: no detecta texto en una página y requiere un detector de líneas o un modelo de layout previo.
- Cobertura limitada a coreano e inglés; no se documentan otros idiomas.
- Riesgo de error en campos críticos: el autor exige revisión humana en documentos financieros y contractuales.
- No se documentan sesgos específicos ni tasas de alucinación; en un modelo CTC la salida está restringida al vocabulario de 14.250 caracteres, pero puede producir transcripciones incorrectas en imágenes degradadas.
- Licencia Apache-2.0 para código y pesos, sin restricciones comerciales conocidas; el fichero NOTICE atribuye datos de terceros bajo CC BY 4.0, SIL OFL 1.1 y AI Hub, cuyas condiciones deben respetarse.
- El repositorio indica un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar materializados en el snapshot o que el tamaño se redondea; conviene verificar la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-G2M-R3
- Modelo base (R2): https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-G2M-R2
- Versión previa de la familia: https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-G2M-Preview
- Modelo derivado: https://huggingface.co/ThakiCloud/ThakiOCR-KOENJA-G2M-v1
- Otros modelos de la colección: https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-V1-Dense
- Otros modelos de la colección: https://huggingface.co/ThakiCloud/ThakiOCR-KO-v1
- Otros modelos de la colección: https://huggingface.co/ThakiCloud/ThakiOCR-Large-27B-R2B
- Colección completa: https://huggingface.co/collections/ThakiCloud/thakicloud-ocr-models-6aed780631c2d52dd4f262c6
- Dataset declarado: https://huggingface.co/datasets/nvidia/OCR-Synthetic-Multilingual-v1
