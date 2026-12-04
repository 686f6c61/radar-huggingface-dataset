# PhongTuThe/roberta-financial-sentiment

## Resumen

`PhongTuThe/roberta-financial-sentiment` es un modelo de clasificación de texto en inglés especializado en análisis de sentimiento financiero, publicado por el usuario PhongTuThe en Hugging Face. Se trata de un ajuste fino (fine-tuning) de `FacebookAI/roberta-base`, un transformer encoder de 124,6 millones de parámetros, sobre la partición en inglés del dataset `PhongTuThe/bilingual-financial-sentiment`. El modelo resuelve la tarea de clasificar fragmentos de texto financiero en tres categorías: negativo, neutro y positivo.

El modelo es relevante por su enfoque metodológico riguroso en el control de fuga de datos (leakage control): el autor documenta explícitamente las particiones de entrenamiento (3842 ejemplos), validación (479 ejemplos) y test (reservado y nunca cargado durante el entrenamiento ni la selección del checkpoint), junto con hashes SHA-256 de las particiones y un manifiesto de entrenamiento completo. Esta trazabilidad es poco habitual en modelos de este tamaño y facilita la reproducibilidad y la auditoría.

Con 124,6 millones de parámetros y un repositorio de 0,5 GB, el modelo es ligero y desplegable en hardware modesto, lo que lo hace adecuado para tareas de clasificación de sentimiento en pipelines de procesamiento de noticias financieras, informes o redes sociales. Su licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base soporta hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en RoBERTa-base, un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, inicializado desde `FacebookAI/roberta-base` y ajustado para clasificación de secuencias con tres etiquetas (0: negativo, 1: neutro, 2: positivo). El ajuste fino se realizó exclusivamente sobre la partición `train` del dataset `PhongTuThe/bilingual-financial-sentiment` (revisión `e83c3315ce0053491e4a1e35d989cc0505828f32`), con 3842 ejemplos. La selección del mejor checkpoint se hizo por macro-F1 sobre la partición de validación (479 ejemplos), y la partición de test se mantuvo reservada sin cargarse en ningún momento.

El autor documenta un control de fuga de datos explícito mediante hashes SHA-256 de las particiones y un archivo `training_manifest.json` con los hiperparámetros exactos. No se especifica en la información disponible si hubo técnicas de aumento de datos, balanceo de clases, RLHF o DPO; al tratarse de un modelo de clasificación, no aplican técnicas de alineación generativa. La segmentación de palabras se indica como `None`.

## Capacidades

- Clasificación de sentimiento financiero en tres clases: negativo, neutro y positivo.
- Procesamiento de texto en inglés exclusivamente.
- Aplicable a fragmentos de texto financiero: noticias, titulares, informes, comunicados y publicaciones en redes sociales.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No dispone de capacidades multimodales (visión, audio) ni modo thinking.
- Capacidad multilingüe limitada al inglés (el dataset es bilingüe pero el modelo se entrenó solo con la partición inglesa).

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: el modelo clasifica titulares y cuerpos de noticias en negativo, neutro o positivo, permitiendo alimentar paneles de sentimiento de mercado o alertas automatizadas. Su tamaño reducido permite procesar grandes volúmenes con baja latencia.
- Monitorización de redes sociales y foros de inversión: clasificación de publicaciones en plataformas como Twitter o Reddit para detectar cambios en el sentimiento de los inversores hacia una acción o sector, con la posibilidad de agregar señales por ventanas temporales.
- Filtrado y enrutamiento de comunicados de prensa: en un pipeline de gestión documental, el modelo etiqueta comunicados corporativos por tono, permitiendo priorizar la revisión humana de aquellos clasificados como negativos.
- Análisis de informes trimestrales y actas de resultados: clasificación de fragmentos de transcripciones de llamadas de resultados para medir el tono de la dirección, útil en herramientas de análisis fundamental.
- Enriquecimiento de datasets para investigación: etiquetado automático de grandes corpus financieros no anotados, generando datos de entrenamiento adicionales para modelos de mayor tamaño o para estudios académicos sobre sesgo y sentimiento.
- Integración en sistemas de alerta temprana de riesgo: detección de sentimiento negativo persistente en fuentes financieras como señal preliminar de deterioro reputacional o de mercado, con revisión humana posterior.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de validación del mejor checkpoint:

| Metrica | Valor |
|---|---:|
| Macro-F1 de validación | 0.8987 |
| Exactitud de validación | 0.9144 |
| Pérdida de validación | 0.5383 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni métricas sobre la partición de test en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión completa (fp32), menos de 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. También es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), vLLM (soporte limitado para modelos encoder de clasificación), TGI, ONNX Runtime, llama.cpp no aplica (no es un modelo generativo). Para producción ligera, se recomienda Transformers con `torch.no_grad()` o exportación a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU (miles de secuencias por segundo en lote) y latencia de milisegundos, pero no se confirman cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhongTuThe/roberta-financial-sentiment | 124,6 M | no disponible | MIT | Hugging Face |
| ProsusAI/finbert | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |
| yiyanghkust/finbert-tone | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |
| ahmedrachid/FinancialBERT | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |

Los tres modelos alternativos son también ajustes finos de BERT/RoBERTa sobre corpus financieros en inglés. No se dispone de datos de benchmarks comparativos directos en la información proporcionada para establecer una comparación cuantitativa de rendimiento. La principal diferencia de este modelo es su licencia MIT (frente a Apache 2.0) y la documentación explícita de control de fuga de datos.

## Limitaciones y advertencias

- El modelo solo procesa inglés; no debe usarse con texto en otros idiomas aunque el dataset de origen sea bilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en textos ambiguos, sarcásticos o con jerga financiera no representada en el conjunto de entrenamiento.
- El conjunto de entrenamiento es pequeño (3842 ejemplos), lo que puede limitar la generalización a dominios financieros muy específicos o a registros lingüísticos distintos.
- No se han publicado métricas sobre la partición de test, por lo que el rendimiento real en datos no vistos no está confirmado más allá de la validación.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un dataset financiero, puede heredar sesgos de las fuentes originales.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo no es generativo: no puede usarse para tareas de resumen, pregunta-respuesta o generación de informes.
- La fecha de creación indicada (2026-12-02) es futura respecto a la fecha actual; verificar la vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PhongTuThe/roberta-financial-sentiment
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset: https://huggingface.co/datasets/PhongTuThe/bilingual-financial-sentiment
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
