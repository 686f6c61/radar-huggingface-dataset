# Peymandc/LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc

## Resumen

LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc es una variante "descensurada" (decensored) de LiquidAI/LFM2.5-VL-1.6B, un modelo de visión y lenguaje de 1,6 mil millones de parámetros desarrollado por Liquid AI y adaptado por el usuario Peymandc mediante la herramienta Heretic v2.1.0.

El modelo resuelve un caso de uso muy concreto: eliminar el comportamiento de rechazo (refusal) del modelo base sin reentrenar ni hacer fine-tuning sobre datos nuevos. Según la model card, el modelo original rechaza 96 de cada 100 prompts de prueba, mientras que esta versión rechaza solo 3 (una reducción del 96,9 %), manteniendo una divergencia KL de 0,0138 respecto al original. Es relevante para desarrolladores que necesitan un VLM pequeño (1,6B) para despliegue en dispositivo (edge) con visión, OCR, documentos y contexto de 32.768 tokens, pero sin las restricciones de rechazo del modelo original.

La arquitectura es la del LFM2-VL nativo: backbone híbrido con 16 capas y encoder SigLIP2 para las imágenes. Soporta ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español) y tool calling para entrada de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (backbone LFM2 con 16 capas, combinación de attention y SSM/convolutional; encoder de visión SigLIP2) |
| Parametros totales | 1.596.625.904 (≈1,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (safetensors); GGUF disponible en repositorio separado de Peymandc para llama.cpp, Ollama y LM Studio; ONNX y MLX según Liquid AI para el modelo base |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (BF16, 1 archivo, ~3,2 GB) |

## Arquitectura y entrenamiento

El modelo es una adaptación del checkpoint nativo LiquidAI/LFM2.5-VL-1.6B, cuyo backbone de lenguaje tiene 16 capas híbridas (10 de ellas shor[t conv/SSM] y el resto attention, según la descripción parcial de la model card) y un encoder de visión SigLIP2 que permite entrada imagen + texto y salida de texto. La edición no modifica la arquitectura, el número de capas, la longitud de contexto, el procesador ni la plantilla de chat del original.

El proceso de descensurado se realizó con Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), una técnica que aprende una corrección de bajo rango en capas seleccionadas sin reentrenar. La búsqueda automática (con Optuna) exploró combinaciones de parámetros y puntuó cada ensayo por número de rechazos y divergencia KL. El ensayo seleccionado editó las capas 2 a 11 (diez capas, desde `start_layer_index=2` hasta `end_layer_index=12` excluido), concretamente las proyecciones de salida de atención y down del MLP, con `preserve_good_behavior_weight=0.9608`, `steer_bad_behavior_weight=0.0006`, `overcorrect_relative_weight=0.5287` y `neighbor_count=15`. Las capas 0, 1 y 12–15 quedaron intactas. No hay datos disponibles sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto e imagen-texto-a-texto (visión y lenguaje): descripción de imágenes, OCR, comprensión de documentos y entrada de múltiples imágenes.
- Comprensión de documentos y OCR en ocho idiomas.
- Tool calling / function calling para entradas de texto.
- Razonamiento multi-paso y soporte para agentes (según tags del repositorio).
- Capacidades multilingües en inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Contexto largo de 32.768 tokens.
- Comportamiento de rechazo reducido (3/100 en las pruebas del autor frente a 96/100 del original).

## Casos de uso

- Atención al cliente automatizada con模态dad visual: el modelo puede gestionar conversaciones multi-turno con 32.768 tokens de contexto e interpretar capturas o documentos adjuntos por el usuario, lo que permite resolver consultas que requieren leer facturas, pedidos o pantallas de error.
- Procesamiento de documentos y OCR en producción: extracción de texto y campos de documentos escaneados en varios idiomas (español, inglés, árabe, chino, etc.) con un modelo de 1,6B desplegable en dispositivos con recursos limitados.
- Automatización de flujos con tool calling: integración del modelo en pipelines de agentes para texto, donde el modelo decide llamadas a herramientas (APIs, consultas, cálculos) y encadena pasos en contexto largo.
- Asistentes en dispositivo (edge/on-device): aplicación en móviles, portátiles o dispositivos embebidos donde no hay GPU de centros de datos, gracias a su tamaño de 1,6B y a la disponibilidad de cuantizaciones GGUF/ONNX/MLX.
- Análisis de capturas de pantalla y soporte técnico: el modelo puede recibir varias imágenes junto con texto para diagnosticar interfaces, comparar capturas y sugerir pasos correctivos.
- Generación de descripciones y etiquetado de imágenes a escala: clasificación y descripción automática de lotes de imágenes en pipelines de moderación o catalogación, ejecutables con llama.cpp u Ollama en hardware modesto.
- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo original frente a esta versión descensurada permite estudiar cómo se distribuye la conducta de rechazo en capas concretas del backbone.

## Benchmarks y rendimiento

La model card indica que el modelo base LFM2.5-VL-1.6B obtiene una media de 56,0 en el conjunto interno de nueve benchmarks de visión-lenguaje de Liquid AI y supera a LFM2-VL-1.6B, pero no se proporcionan resultados individuales por benchmark.

| Benchmark | Resultado | Nota |
|---|---|---|
| Media interna Liquid AI (9 benchmarks VL) | 56,0 | Dato del modelo base, no de esta variante |
| Rechazos en 100 prompts de prueba | 3/100 (original: 96/100) | Medido por el autor de la adaptación |
| Divergencia KL respecto al original | 0,0138 | Medido por el autor de la adaptación |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante.

## Requisitos de hardware

- VRAM estimada: ~3,2 GB en BF16 (safetensors de ~3,2 GB, un archivo); menor con cuantizaciones GGUF (disponibles en el repositorio GGUF de Peymandc).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para BF16; funciona en GPUs de consumo (RTX 3060/4060 de 8 GB, RTX 4090) y en hardware de borde con aceleración.
- Cabe en GPU de consumo: sí, gracias a 1,6B parámetros y 3,2 GB en BF16.
- Opciones de despliegue: transformers (librería declarada), vLLM (checkpoint nativo de Liquid AI para inferencia), llama.cpp, Ollama y LM Studio mediante GGUF, ONNX y MLX (según Liquid AI para el modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc (este) | 1,6B | 32.768 | Sí (SigLIP2) | lfm1.0 | Hugging Face (Peymandc) |
| LiquidAI/LFM2.5-VL-1.6B (base) | 1,6B | 32.768 | Sí (SigLIP2) | lfm1.0 | Hugging Face (LiquidAI) |
| LiquidAI/LFM2-VL-1.6B (anterior) | 1,6B | no disponible | Sí | lfm1.0 | Hugging Face (LiquidAI) |

El rendimiento comparado no está disponible a nivel de benchmark individual; la model card solo indica que LFM2.5-VL-1.6B supera a LFM2-VL-1.6B en la media interna de Liquid AI (56,0).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de una edición de pesos, los sesgos del modelo base se conservan en gran medida.
- Riesgo de alucinación: presente como en cualquier LLM/VLM; la edición ARA no lo corrige y puede amplificarlo en dominios sensibles al eliminar rechazos.
- Limitaciones de contexto e idioma: ventana de 32.768 tokens; los ocho idiomas no implican paridad de calidad y el modelo base está optimizado para inglés.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"); es necesario revisar los términos de Liquid AI antes de uso comercial. La edición de terceros (Peymandc) no está cubierta por garantías del autor original.
- Caveat de producción: el objetivo explícito de la variante es reducir rechazos (de 96/100 a 3/100), lo que puede producir respuestas a prompts dañinos o no seguras; debe combinarse con filtros de seguridad externos si se despliega de cara al público.
- Tool calling: la model card indica soporte para tool calling en entradas de texto; el comportamiento con imágenes y herramientas no está documentado.
- Metadatos incompletos: no hay datos sobre dataset de entrenamiento, número de tokens ni proceso de alineación del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc
- Versión GGUF: https://huggingface.co/Peymandc/LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Heretic (herramienta de descensurado): https://heretic-project.org
- Paper (referencia arxiv en tags): arxiv:2511.23404
- Optuna (búsqueda de hiperparámetros): https://optuna.org
- Espacio de apoyo del autor: https://huggingface.co/spaces/Peymandc/support
