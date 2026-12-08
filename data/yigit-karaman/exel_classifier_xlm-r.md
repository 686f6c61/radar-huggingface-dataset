# Yigit-Karaman/EXEL_Classifier_XLM-R

## Resumen

EXEL_Classifier_XLM-R es un clasificador multilingüe de calidad documental desarrollado por Yigit-Karaman, diseñado específicamente para la curación de datos de preentrenamiento. Se construye sobre el encoder FacebookAI/xlm-roberta-base afinado y añade quince cabezas de predicción sobre una representación compartida, cubriendo desde regresores de valor educativo hasta taxonomías categóricas y calidad superficial del turco. El modelo produce un veredicto de filtrado KEEP / REVIEW / REJECT.

La relevancia del modelo reside en su enfoque multi-tarea y multi-fuente: en lugar de un único score de calidad, expone dimensiones separadas (densidad informativa, profundidad de razonamiento, cuidado epistémico, spam/SEO, boilerplate, toxicidad, tema, formato) que permiten construir pipelines de filtrado más finos. Está entrenado sobre 250.000 documentos (125.000 en inglés y 125.000 en turco) y procesa documentos largos mediante ventanas solapadas con agregación a nivel de documento.

Con 278 millones de parámetros totales y una licencia MIT, el modelo se posiciona como una alternativa ligera y desplegable en hardware modesto para equipos que necesitan filtrar corpus web antes del preentrenamiento. No obstante, el propio autor advierte que reproduce las rúbricas de sus modelos profesor y que debe usarse como señal de ranking y filtrado, no como oráculo de calidad absoluta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa base con 15 cabezas de predicción multi-tarea y attention pooling específico por tarea |
| Parámetros totales | 278.083.621 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 384 tokens de contenido con solapamiento de 96 tokens (stride 288); sin límite de ventanas por documento |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, tr |
| Licencia | MIT |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base (hidden 768) y lo afina con un esquema multi-cabeza. Los documentos largos se dividen en ventanas solapadas de 384 tokens de contenido con 96 tokens de solapamiento (stride 288), se codifican con pesos compartidos y se agregan a una representación única a nivel de documento. Cada cabeza aplica attention pooling específico para ponderar las ventanas de forma distinta, produciendo una predicción por documento y cabeza, nunca por ventana. La cobertura es completa: el generador de ventanas emite todas las posiciones deslizantes hasta alcanzar el final del documento, sin límite máximo de ventanas.

El entrenamiento utilizó el Oguz Training Manifest v1.0.1 con 250.000 documentos (100.000 de FineWeb-Edu Llama-3, 49.999 de TurkWeb-Edu V3, 50.001 de JQL LLM, 25.000 de FineWeb sample-10BT y 25.000 de FineWeb-2 tur_Latn), divididos en 225.133 de entrenamiento, 12.433 de validación y 12.434 de test por grupo de documento. Se entrenaron 3 épocas con AdamW, learning rate de 3e-05 para el encoder y 0.0003 para las cabezas, batch efectivo de 32 documentos, precisión bf16 para cómputo y float32 para parámetros y optimizador, gradient checkpointing y 21.108 pasos totales. La pérdida está balanceada por grupo (educación en 1.0, educación tr 1.0, calidad source1 0.5, calidad superficial tr 0.25, detección especialista 0.0) para que el número de cabezas no determine su influencia. Las etiquetas ausentes producen máscaras falsas, nunca objetivos negativos. La pérdida de validación descendió de 0.3245 en época 1 a 0.2962 en época 3, checkpoint seleccionado.

## Capacidades

- Clasificación de calidad documental con veredicto KEEP / REVIEW / REJECT para curación de datos de preentrenamiento.
- Regresión de valor educativo con cinco cabezas específicas por fuente y profesor: FineWeb-Edu Llama-3 (inglés), TurkWeb-Edu Qwen (turco) y JQL Gemma/Llama/Mistral (turco), todas en escala 0-5.
- Siete dimensiones de calidad en escala 0-5: writing_quality, information_density, reasoning_depth, epistemic_care, spam_seo, boilerplate y toxicity (esta última marcada como no fiable).
- Taxonomía de tema en 15 clases y taxonomía de formato en 9 clases.
- Calidad superficial del turco en escala 0-5, específica para ese idioma.
- Procesamiento de documentos largos sin límite de ventanas, con cobertura completa por solapamiento.
- Capacidades multilingües limitadas a inglés y turco.
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta agentes ni razonamiento multi-paso en el sentido generativo; el multi-paso se limita a la agregación de ventanas por documento.
- Cabezas deshabilitadas y no entrenadas: source1.content_type, contains_code y contains_math, por escasez de positivos.

## Casos de uso

- Curación de corpus de preentrenamiento en inglés: el modelo puntúa cada documento con las cabezas de valor educativo de FineWeb-Edu y las dimensiones de calidad, permitiendo filtrar por umbral antes de incluir documentos en un dataset de entrenamiento. Es adecuado porque reproduce las rúbricas de los profesores usados en la industria para este fin.
- Curación de corpus en turco: las cabezas TurkWeb-Edu y JQL, junto con la calidad superficial del turco, permiten construir pipelines de filtrado específicos para turco, un idioma con menos herramientas de curación disponibles que el inglés.
- Detección de spam y contenido SEO: la cabeza spam_seo en escala 0-5 permite descartar páginas generadas para posicionamiento antes de que contaminen un corpus, combinada con la cabeza boilerplate para eliminar texto repetitivo de plantilla.
- Filtrado de toxicidad preliminar: la cabeza toxicity, aunque el autor la marca como no fiable, puede usarse como primera pasada de descarte en combinación con un clasificador específico de toxicidad para las decisiones finales.
- Etiquetado temático y de formato para enriquecer metadatos: las taxonomías de 15 temas y 9 formatos permiten organizar corpus por dominio y tipo de documento, útil para construir mezclas de datos balanceadas por tema.
- Evaluación de la profundidad de razonamiento en corpus científicos y técnicos: la cabeza reasoning_depth permite priorizar documentos con argumentación compleja para datasets orientados a razonamiento, aunque el autor advierte que la concordancia con jueces independientes es menor que la concordancia relativa al profesor.
- Construcción de pipelines de anotación asistida: dado que el modelo produce 15 predicciones por documento con pooling específico por tarea, puede usarse para preetiquetar grandes volúmenes y que anotadores humanos revisen solo los casos en zona REVIEW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente pérdidas de entrenamiento y validación: época 1 con 0.5433 de train y 0.3245 de validación, época 2 con 0.2899 y 0.3234, y época 3 con 0.2250 y 0.2962. El autor indica que la generalización relativa al profesor está confirmada sobre 12.434 documentos no vistos, pero que la concordancia con jueces independientes es materialmente menor en varias dimensiones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278 millones de parámetros × 4 bytes), más activaciones y buffers de ventanas.
- VRAM estimada en bf16/fp16: aproximadamente 0,56 GB para pesos, más activaciones.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,28 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para procesar lotes grandes de documentos con muchas ventanas, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: PyTorch con transformers y código personalizado (el repo requiere custom_code), exportación a ONNX, o conversión a GGUF para llama.cpp si se resuelve la compatibilidad del pooling multi-cabeza. vLLM y TGI no son adecuados de forma nativa para este modelo de clasificación multi-cabeza.
- Latencia y throughput: no disponibles en la información proporcionada. El coste por documento escala con el número de ventanas (4,20 ventanas por documento de media en el split de test), sin límite máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXEL_Classifier_XLM-R | 278 M | Ventanas de 384 tokens sin límite de ventanas | Clasificación multi-tarea de calidad documental (en, tr) | MIT | Hugging Face |
| FineWeb-Edu classifier (HuggingFaceFW) | ~1.500 M (basado en Snowflake Arctic Embed) | 512 tokens | Score educativo único en inglés | Apache 2.0 / ODC-BY según variante | Hugging Face |
| ff112/web_quality_classifier | no disponible | no disponible | Calidad superficial del turco | no disponible | Hugging Face |
| Source-1 v1.0.0 (profesor del modelo) | no disponible | no disponible | Dimensiones de calidad y valor educativo | no disponible | no disponible |

La comparación directa con los profesores no es posible porque el autor no publica sus especificaciones completas. Frente a FineWeb-Edu, EXEL_Classifier ofrece más dimensiones y cobertura de turco, pero menor tamaño de encoder y ventanas más cortas (384 frente a 512 tokens).

## Limitaciones y advertencias

- El modelo reproduce las rúbricas de sus profesores; no mide calidad absoluta. La concordancia con jueces independientes es materialmente menor que la concordancia relativa al profesor en varias dimensiones.
- La cabeza toxicity está marcada explícitamente como no fiable por el autor.
- Las cabezas educativas no son intercambiables ni promediables: usan rúbricas y distribuciones de puntuación distintas según el profesor y el idioma.
- Solo cubre inglés y turco; no hay soporte para otros idiomas.
- Las cabezas source1.content_type, contains_code y contains_math están deshabilitadas y no entrenadas por escasez de positivos, por lo que no deben usarse.
- El campo reliability de Source-1 se aliasa a epistemic_care y no constituye verificación factual.
- La cobertura de ventanas es completa y sin límite máximo, lo que puede encarecer la inferencia en documentos muy largos.
- El modelo requiere custom_code para cargarse correctamente; no es un checkpoint estándar de transformers sin código adicional.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los del entrenamiento.
- Riesgo de sesgo de selección de fuente educativa, mitigado parcialmente con 50.000 documentos de web general sin etiqueta educativa, pero no eliminado.
- No es un modelo generativo: no puede usarse para tool calling, agentes ni generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yigit-Karaman/EXEL_Classifier_XLM-R
- Dataset de benchmark: https://huggingface.co/datasets/Yigit-Karaman/oguz-judge-benchmark
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Profesor de calidad superficial del turco: https://huggingface.co/ff112/web_quality_classifier
