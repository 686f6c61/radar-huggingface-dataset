# ununununununununununununununununununun/vit-base-breast-cancer-phi-lattice

## Resumen

`vit-base-breast-cancer-phi-lattice` es una compilación experimental del Vision Transformer médico `Falah/vit-base-breast-cancer` (85,8 millones de parámetros), sometido a un proceso de optimización post-entrenamiento denominado `phi-lattice` que combina cuantización de pesos y poda estructurada. El modelo resultante se distribuye en dos formatos: un checkpoint estándar en `float16` para su carga directa con `transformers` y un artefacto empaquetado en 4 bits (`uint8` bit-packed) de 43,3 MB, un 7,57x más pequeño que el checkpoint original en FP32 (327,4 MB). El autor del repositorio es el usuario `ununununununununununununununununununun`, y la licencia declarada es Apache 2.0.

La relevancia de esta ficha reside en su carácter de referencia técnica para evaluar técnicas de compresión agresiva sobre modelos de clasificación de imágenes en el dominio médico. El modelo card reporta métricas de fidelidad frente al modelo FP32 (SQNR, divergencia KL, similitud coseno de logits) y una concordancia Top-1 del 100 % en las configuraciones evaluadas, lo que permite valorar el coste real de la cuantización a 3 y 4 bits. Se trata de un artefacto de investigación, no de un producto listo para uso clínico.

El repositorio conserva esta versión `v1` como línea base histórica; el propio autor remite a una `v2` con mejores métricas (19,51 dB de SQNR a 4 bits frente a 18,60 dB en `v1`) y cargadores autónomos de bajo consumo de VRAM (46,3 MiB). La tarea declarada es `image-classification` y el pipeline es de clasificación binaria o multiclase orientada a cáncer de mama, aunque la model card no detalla el esquema exacto de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-base), parcheo de imagen y atención multi-cabeza estándar |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada en la model card) |
| Tipos de cuantizacion | 4 bits bit-packed (`uint8`), 3 bits (evaluado en benchmark), `float16` (checkpoint estándar) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | `safetensors` (float16, 163,7 MB) y `vit_phi_packed_4bit.pt` (PyTorch, 43,3 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer de tipo ViT-base con 85,8 millones de parámetros, derivado por fine-tuning de `Falah/vit-base-breast-cancer`. La model card no aporta detalles sobre el dataset de entrenamiento original, el número de imágenes, la resolución de entrada ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se documenta el proceso de fine-tuning (épocas, learning rate, función de pérdida) ni si hubo ajuste con datos externos al conjunto original.

La innovación técnica de este repositorio no está en el entrenamiento sino en el post-procesamiento: el pase `phi-lattice` aplica cuantización de las proyecciones lineales combinada con poda de pesos, generando un artefacto empaquetado a 4 bits. Según el benchmark incluido, a 4 bits se alcanza un 8,07 % de pesos podados a cero y una SQNR de 18,60 dB, mientras que a 3 bits la poda sube al 17,77 % con una SQNR de 12,07 dB. En ambos casos la concordancia Top-1 con el modelo FP32 es del 100 % y la similitud coseno de logits se mantiene por encima de 0,9998. No se documenta el algoritmo exacto de `phi-lattice` ni los criterios de selección de pesos a podar.

## Capacidades

- Clasificación de imágenes médicas en el dominio de cáncer de mama (tarea `image-classification`).
- Inferencia con pesos cuantizados a 4 bits mediante el artefacto `vit_phi_packed_4bit.pt`.
- Carga directa con `transformers` mediante `AutoModelForImageClassification` y `AutoImageProcessor` usando el checkpoint `float16`.
- Compatibilidad con `endpoints_compatible` (según los tags del repositorio), lo que permite su despliegue en Inference Endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de visión puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- **Investigación en compresión de modelos médicos**: servir como línea base reproducible para comparar técnicas de cuantización (uniforme frente a `phi-lattice`) sobre un ViT médico, usando las métricas de SQNR, KL y similitud coseno ya publicadas.
- **Prototipado de clasificación de imágenes mamográficas**: cargar el checkpoint `float16` con `transformers` para experimentar con un clasificador binario o multiclase sobre imágenes de mama en entornos de laboratorio, sin pretensión de uso clínico.
- **Despliegue en dispositivos con VRAM limitada**: emplear el artefacto de 4 bits (43,3 MB) para pruebas de inferencia en GPUs de gama baja o entornos embebidos, aprovechando la reducción de 7,57x frente al FP32.
- **Evaluación de pipelines de cuantización en producción**: medir el impacto real de la cuantización a 3 y 4 bits sobre la precisión de clasificación en un dominio sensible, usando la concordancia Top-1 del 100 % como referencia de fidelidad.
- **Docencia y formación en optimización de modelos**: ilustrar con un caso real las diferencias entre cuantización uniforme y esquemas con poda, comparando las tablas de SQNR y divergencia KL incluidas en la model card.
- **Reproducibilidad de experimentos**: conservar esta versión `v1` como referencia histórica frente a la `v2` publicada por el mismo autor, permitiendo comparar ambas generaciones del pase `phi-lattice`.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (comparación de cuantización uniforme frente a `phi-lattice` sobre `vit-base-breast-cancer`):

| Metodo de cuantizacion | SQNR de pesos (dB) | Pesos podados a cero | Concordancia Top-1 con FP32 | Divergencia KL (menor es mejor) | Similitud coseno de logits |
|---|---|---|---|---|---|
| Uniforme 4 bits | 18,87 | 0,00 % | 100,0 % | 0,00007 | 0,99999 |
| `phi-lattice` 4 bits (este repo) | 18,60 | 8,07 % | 100,0 % | 0,00009 | 0,99999 |
| Uniforme 3 bits | 11,80 | 0,00 % | 100,0 % | 0,00156 | 0,99996 |
| `phi-lattice` 3 bits | 12,07 | 17,77 % | 100,0 % | 0,00069 | 0,99982 |

No se han publicado en la información disponible resultados de benchmarks estándar de clasificación (exactitud, F1, AUC-ROC) sobre el conjunto de datos original, ni comparaciones con otros clasificadores médicos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint `float16` de 163,7 MB requiere en torno a 0,2-0,5 GB de VRAM en función del tamaño de lote y de la resolución de entrada; el artefacto de 4 bits (43,3 MB) reduce el peso de los pesos a aproximadamente 0,05 GB, aunque el autor de la `v2` reporta 46,3 MiB de VRAM para sus cargadores autónomos, cifra no confirmada para esta `v1`.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente para el checkpoint `float16`; para el artefacto de 4 bits basta con GPUs integradas o de gama de entrada.
- **Cabe en GPU de consumo**: sí, en cualquier GPU de consumo moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en muchas GPUs integradas para el formato de 4 bits.
- **Opciones de despliegue**: `transformers` con `AutoModelForImageClassification` (formato `float16`); el artefacto `vit_phi_packed_4bit.pt` requiere el cargador específico del autor, no documentado en esta model card. Compatible con Inference Endpoints según los tags. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vit-base-breast-cancer-phi-lattice` (este repo) | 85,8 M | no disponible | safetensors + PyTorch 4 bits | apache-2.0 | Hugging Face |
| `Falah/vit-base-breast-cancer` (modelo base) | 85,8 M | no disponible | safetensors | no disponible | Hugging Face |
| `vit-base-breast-cancer-phi-lattice-v2` (misma familia) | no disponible | no disponible | safetensors + cargadores 4 bits | apache-2.0 (presumible) | Hugging Face |

No se dispone de información sobre otros clasificadores médicos comparables (por ejemplo, variantes de ViT o CNN entrenadas en datasets públicos de mamografía) en la documentación proporcionada, por lo que la comparativa se limita a la propia familia del modelo.

## Limitaciones y advertencias

- **Uso clínico no validado**: la model card describe el artefacto como "experimental build" para "testing and evaluation"; no hay evidencia de validación clínica, aprobación regulatoria ni evaluación sobre cohortes externas.
- **Sesgos desconocidos**: no se documenta la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos, de adquisición de imagen o de prevalencia de la enfermedad.
- **Riesgo de alucinación**: en un clasificador de imágenes, el riesgo equivalente es la falsa confianza en predicciones erróneas; la model card no reporta calibración ni matrices de confusión.
- **Métricas limitadas**: los benchmarks publicados miden fidelidad frente al modelo FP32 (SQNR, KL, similitud coseno), no exactitud diagnóstica; una concordancia Top-1 del 100 % con el FP32 no implica que el FP32 sea clínicamente correcto.
- **Licencia Apache 2.0**: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el uso en contextos regulados (dispositivos médicos, diagnóstico asistido).
- **Formato de 4 bits no estándar**: el artefacto `vit_phi_packed_4bit.pt` requiere un cargador específico no documentado en detalle; el checkpoint `float16` es el único directamente compatible con `transformers`.
- **Idiomas y contexto**: al ser un modelo de visión, no aplican limitaciones lingüísticas, pero tampoco ofrece capacidades de texto.
- **Versión obsoleta**: el propio autor remite a la `v2` con mejores métricas; esta `v1` se conserva solo por reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ununununununununununununununununununun/vit-base-breast-cancer-phi-lattice
- Versión v2: https://huggingface.co/ununununununununununununununununununun/vit-base-breast-cancer-phi-lattice-v2
- Modelo base: https://huggingface.co/Falah/vit-base-breast-cancer
