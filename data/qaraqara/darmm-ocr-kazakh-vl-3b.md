# qaraqara/darmm-ocr-kazakh-vl-3b

## Resumen

darmm-ocr-kazakh-vl-3b es un modelo de OCR especializado en texto impreso en kazajo con alfabeto cirílico, desarrollado por Darmm (publicado en el espacio de Hugging Face del usuario qaraqara). Resuelve el problema del reconocimiento de texto kazajo en condiciones reales: escaneos, fotografías, impresión degradada, sombras, distorsión de perspectiva y artefactos de compresión JPEG. A diferencia de los modelos OCR basados en recortes, es capaz de leer páginas de documento completas directamente, sin necesidad de un detector de texto externo ni de segmentación por líneas.

Técnicamente es un fine-tune LoRA de Qwen2.5-VL-3B-Instruct con los pesos del adaptador fusionados en los pesos base, por lo que el repositorio es utilizable tal cual. Cuenta con 3.754.622.976 parámetros totales y un tamaño de repositorio de 7,5 GB. Soporta de forma explícita las letras específicas del kazajo: Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, Һ, І.

Es relevante para pipelines de digitalización de documentos en kazajo, un idioma con escasa cobertura en modelos OCR generalistas, y demuestra que un fine-tune LoRA de bajo coste (59,9M de parámetros entrenables, unas 18 horas de GPU en una A100) sobre un VLM de 3B puede llevar el CER de páginas completas del 67% en zero-shot al 0,85%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2.5-VL), fine-tune LoRA fusionado |
| Parámetros totales | 3.754.622.976 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantización | no disponible (pesos en bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | kazajo (kk); conserva capacidades generales del modelo base, no evaluadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct en bf16, un VLM con torre de visión y modelo de lenguaje transformer. El fine-tune se realizó con LoRA de rango r=32, α=64 y dropout 0,05, aplicado a todas las proyecciones de atención y MLP del modelo de lenguaje (59,9M de parámetros entrenables, un 1,6% del total), manteniendo congelada la torre de visión. Los pesos del adaptador se fusionaron posteriormente en los pesos base.

El entrenamiento utilizó 157.000 muestras del split de train de Darmm/darmm-ocr-kazakh-v2: los 66.000 recortes difíciles, las 11.000 páginas y 80.000 de los 190.000 recortes limpios. Se realizó una época con batch efectivo de 32 (2 × 16 de acumulación), learning rate 1e-4 con schedule coseno, 3% de warmup y gradient checkpointing, en una única A100 de 80 GB compartida durante unas 18 horas de GPU. La pérdida final de evaluación fue 0,039. Los datos son completamente sintéticos, renderizados con 17 fuentes sobre texturas de papel procedurales.

## Capacidades

- Reconocimiento de texto impreso en kazajo cirílico: palabras, líneas y páginas de documento completas.
- Soporte completo de las letras kazajas Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, Һ, І.
- Lectura de página completa sin detector de texto ni segmentación de líneas externos.
- Reproducción de los saltos de línea (`\n`) tal como aparecen maquetados en la página.
- Robustez ante escaneos, fotografías, fondos de papel envejecido, sombras, iluminación desigual, distorsión de perspectiva, desenfoque, baja resolución y artefactos JPEG.
- Inferencia por lotes (requiere `padding_side = "left"` en el tokenizer).
- Conserva las capacidades generales del modelo base Qwen2.5-VL-3B-Instruct, aunque no se han evaluado.

## Casos de uso

- Digitalización de archivos y documentos administrativos en kazajo: el modelo lee páginas completas directamente y reproduce los saltos de línea, lo que permite convertir escaneos en texto estructurado sin un pipeline de detección y segmentación previo.
- Procesamiento de fotografías de documentos tomadas con móvil: su robustez ante perspectiva, sombras e iluminación desigual lo hace adecuado para capturas no controladas en aplicaciones de campo.
- Extracción de texto en flujos de digitalización masiva: con 3B parámetros y pesos en bf16, se puede servir en una GPU de 80 GB con margen amplio y procesar lotes de imágenes con `transformers` o Text Generation Inference.
- Recuperación de documentos históricos o mal conservados: el entrenamiento con recortes "hard" (papel envejecido, artefactos de compresión, desenfoque) cubre casos de material degradado.
- Integración en sistemas de búsqueda documental: el texto extraído de páginas completas alimenta índices de búsqueda sobre corpus en kazajo, un idioma con poca cobertura en OCR generalista.
- Preprocesado para pipelines de NLP en kazajo: la salida del OCR sirve como entrada para tareas posteriores (traducción, resumen, análisis) conservando la maquetación por líneas.
- Ajuste fino adicional: el adaptador LoRA original (~120 MB) está disponible por separado para aplicar sobre el modelo base en escenarios con datos propios.

## Benchmarks y rendimiento

CER / WER sobre el split de test reservado de `darmm-ocr-kazakh-v2` (no visto en entrenamiento), decodificación greedy, calculado con `jiwer` tras normalización NFC.

| Nivel de test | n | Este modelo CER / WER | Qwen2.5-VL-3B zero-shot | v1 (0.3B TrOCR) |
|---|---|---|---|---|
| Recortes de palabra limpios | 1000 | 1,5% / 9,2% | 1156% / 2015% | — |
| Recortes de línea limpios | 1000 | 0,65% / 2,7% | 316% / 470% | — |
| Recortes de palabra difíciles | 1019 | 0,68% / 4,0% | 1072% / 1893% | — |
| Recortes de línea difíciles | 981 | 0,54% / 3,3% | 285% / 424% | — |
| Páginas completas | 500 | 0,85% / 4,8% | 67% / 124% | no soportado |

El CER del modelo base en zero-shot supera el 100% porque alucina y repite texto mucho más allá de la referencia. La columna de v1 (0.3B TrOCR) está pendiente de finalizar; v1 solo lee recortes de palabra y línea y su repositorio no incluye tokenizer.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,5 GB para los pesos, más memoria para activaciones y procesamiento de imagen (el repositorio ocupa 7,5 GB en safetensors).
- GPU recomendadas: A100 80GB (la usada en entrenamiento) o H100 para producción con lotes grandes; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080, RTX 3090); en 12 GB podría requerir cuantización.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText`, Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`), y cuantización estándar para reducir VRAM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Páginas completas | CER páginas (test) | Licencia |
|---|---|---|---|---|---|
| darmm-ocr-kazakh-vl-3b | 3,75B | no disponible | Sí | 0,85% | Apache 2.0 |
| Qwen2.5-VL-3B-Instruct (zero-shot) | 3,75B | no disponible | Sí | 67% | Apache 2.0 |
| darmm-ocr-kazakh-cyrillic-model (v1, TrOCR) | 0,3B | no disponible | No | no soportado | no disponible |

Frente al modelo base sin ajustar, el fine-tune reduce el CER de páginas del 67% al 0,85% y el de líneas limpias del 316% al 0,65%. La versión v1, basada en TrOCR de 0,3B, solo procesa recortes y no soporta páginas completas.

## Limitaciones y advertencias

- Solo texto impreso: no está entrenado para escritura manuscrita.
- Los datos de entrenamiento son completamente sintéticos (17 fuentes renderizadas sobre texturas procedurales); fuentes muy estilizadas, maquetaciones multicolumna complejas o tablas pueden degradar la precisión.
- Ajustado para cirílico kazajo; conserva capacidades generales del modelo base pero otros idiomas y escrituras no están evaluados.
- Lee lo escrito: no corrige errores ortográficos del texto de origen.
- Debe usarse exactamente el prompt de entrenamiento ("Read the Kazakh text in this image.") para obtener el comportamiento esperado.
- Riesgo de alucinación y repetición fuera de distribución, como demuestra el comportamiento del modelo base en zero-shot.
- Licencia Apache 2.0: permite uso comercial, pero no se han publicado evaluaciones en dominios distintos al sintético.
- Para inferencia por lotes es necesario configurar `padding_side = "left"` en el tokenizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qaraqara/darmm-ocr-kazakh-vl-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Darmm/darmm-ocr-kazakh-v2
- Adaptador LoRA original: https://huggingface.co/Darmm/darmm-ocr-kazakh-vl-3b-lora
- Organización Darmm: https://huggingface.co/Darmm
