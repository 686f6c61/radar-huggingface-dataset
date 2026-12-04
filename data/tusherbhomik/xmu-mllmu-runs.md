# tusherbhomik/xmu-mllmu-runs

## Resumen

`tusherbhomik/xmu-mllmu-runs` es un repositorio de checkpoints de investigación procedentes de un estudio de *machine unlearning* multimodal sobre modelos visión-lenguaje. No se trata de un modelo entrenado para uso general, sino de un archivo de resultados experimentales: múltiples ejecuciones de métodos de desaprendizaje (gradient-ascent, familia NPO y checkpoints de referencia *retain-only*) aplicados sobre LLaVA-1.5-7B, cada una con distintas particiones de olvido (*forget splits*) y varias semillas.

El modelo base es `llava-hf/llava-1.5-7b-hf`, que combina un modelo de lenguaje Vicuna-1.5 (derivado de Llama-2-7B) con un codificador visual CLIP ViT-L/14. El punto de partida "vanilla" se inicializó desde `MLLMMU/LLaVA_Vanilla`, la versión memorizada de LLaVA-1.5-7B empleada en el benchmark MLLMU-Bench, construido sobre identidades sintéticas ficticias.

Su relevancia es estrictamente académica: sirve para reproducir y auditar experimentos de desaprendizaje en modelos multimodales. El propio autor advierte que no es un lanzamiento pulido ni apto para producción, y que los checkpoints previos al desaprendizaje reproducen por diseño el contenido sintético memorizado del benchmark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (LLaVA-1.5): Vicuna-1.5 (Llama-2-7B) + CLIP ViT-L/14 |
| Parámetros totales | 7B en el modelo de lenguaje (aproximado, heredado de LLaVA-1.5-7B); total exacto no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de LLaVA-1.5-7B, no confirmada) |
| Tipos de cuantización | no disponible (checkpoints en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License Agreement), con componentes CLIP y Apache-2.0 para el código LLaVA |
| Formato de pesos | safetensors (`model-*.safetensors` + `config.json`, processor y tokenizer) |

## Arquitectura y entrenamiento

La arquitectura subyacente es LLaVA-1.5-7B: un codificador visual CLIP ViT-L/14 conectado mediante un proyector a un modelo de lenguaje Vicuna-1.5, que a su vez deriva de Llama-2-7B. Los checkpoints del repositorio son instancias completas de `LlavaForConditionalGeneration` organizadas en rutas del tipo `train/<method>_<split>_.../model/model-*.safetensors`, acompañadas de los artefactos de datos y configuración de cada ejecución.

El entrenamiento no es un preentrenamiento al uso, sino un conjunto de ejecuciones de desaprendizaje sobre MLLMU-Bench, un benchmark multimodal de identidades sintéticas ficticias. Los métodos incluidos abarcan baselines de ascenso de gradiente y de la familia NPO, además de checkpoints de referencia *retain-only*, cada uno con una o más semillas. No se especifican en la información disponible el número de tokens, la composición del dataset de desaprendizaje ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto condicionada por imagen, heredada de LLaVA-1.5-7B (descripción visual, respuesta a preguntas sobre imágenes).
- Razonamiento visual básico y conversación multimodal multi-turno, en la medida en que lo soporte el modelo base.
- Reproducción de experimentos de desaprendizaje: los checkpoints permiten comparar métodos, particiones de olvido y semillas.
- Evaluación de retención y olvido sobre identidades sintéticas de MLLMU-Bench.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, audio) más allá de la entrada visual.

## Casos de uso

- Reproducción de experimentos de unlearning: cargar cada checkpoint `train/<method>_<split>_...` para replicar las métricas del estudio y verificar la variabilidad entre semillas.
- Auditoría de métodos de desaprendizaje: comparar gradient-ascent frente a la familia NPO sobre las mismas particiones de olvido para medir la degradación de capacidades retenidas.
- Investigación en privacidad de modelos: analizar hasta qué punto los checkpoints "vanilla" reproducen identidades sintéticas y cómo los métodos de olvido lo mitigan.
- Estudio de olvido multimodal: examinar si el desaprendizaje sobre pares imagen-texto afecta de forma distinta al codificador visual y al modelo de lenguaje.
- Docencia y formación: usar los checkpoints como material didáctico para ilustrar el flujo completo de un experimento de machine unlearning con benchmark reproducible.
- Base para nuevas líneas de investigación: partir de los checkpoints *retain-only* como referencia de control al diseñar métodos de olvido propios.
- Archivado y trazabilidad: conservar las ejecuciones como artefactos citables en publicaciones académicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 226 GB e incluye múltiples checkpoints completos de 7B; el almacenamiento necesario para una sola ejecución es del orden de decenas de GB en precisión completa.
- VRAM estimada para inferencia de un checkpoint de 7B: aproximadamente 14-16 GB en fp16, alrededor de 8-10 GB en cuantización de 8 bits y 5-6 GB en 4 bits (estimaciones genéricas para un modelo de 7B; no confirmadas para estos checkpoints).
- GPU recomendadas: A100 o H100 para evaluación a gran escala de múltiples ejecuciones; RTX 4090 (24 GB) suficiente para cargar un checkpoint en fp16.
- Cabe en GPU de consumo: sí, una RTX 4090 o similar con 24 GB puede alojar un checkpoint en fp16; GPUs con 8-12 GB requerirían cuantización, no publicada en el repositorio.
- Opciones de despliegue: `transformers` con `LlavaForConditionalGeneration`; vLLM, llama.cpp u Ollama no están documentados para estos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xmu-mllmu-runs (este) | 7B (LLM) | no disponible | Checkpoints de investigación de unlearning | llama2 | Hugging Face, 0 descargas |
| llava-hf/llava-1.5-7b-hf | 7B | no disponible | VLM conversacional de propósito general | llama2 | Hugging Face, ampliamente usado |
| MLLMMU/LLaVA_Vanilla | 7B | no disponible | Base memorizada para MLLMU-Bench | no disponible | Hugging Face |

La comparación con alternativas de desaprendizaje multimodal específicas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo para producción: son salidas experimentales sin pulir, publicadas para reproducibilidad y archivado.
- Los checkpoints "vanilla" y previos al desaprendizaje reproducen por diseño contenido de identidades sintéticas del benchmark; esa memorización es precisamente el objeto de estudio.
- Riesgo de alucinación y de generación de contenido no fiable, inherente al modelo base y agravado por el estado experimental.
- Licencia sujeta a todas las licencias upstream: Llama 2 Community License para los pesos del lenguaje, CLIP ViT-L/14 (OpenAI) para el codificador visual, Apache-2.0 para el código LLaVA y los términos propios de MLLMU-Bench para los datos.
- Restricciones de uso comercial derivadas de la Llama 2 Community License; conviene revisar sus cláusulas antes de cualquier uso más allá de la investigación.
- Idiomas y longitud de contexto no documentados en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tusherbhomik/xmu-mllmu-runs
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- MLLMU-Bench: https://huggingface.co/datasets/MLLMMU/MLLMU-Bench
- Inicialización vanilla: https://huggingface.co/MLLMMU/LLaVA_Vanilla
