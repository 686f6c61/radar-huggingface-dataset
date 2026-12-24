# NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026

## Resumen

NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026 es un ajuste fino completo de Qwen/Qwen2.5-3B-Instruct para una tarea concreta de clasificación de relaciones (cross-relation extraction, CrossRE) en el domino de noticias y política. El autor es NexaNLP y el modelo se publica en el Hub de Hugging Face con 3.085.948.928 parámetros en el checkpoint (3,09 B) y un repositorio de 6,2 GB.

El entrenamiento se realizó sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, siguiendo la denominada condición `without_instruction_cls` y con semilla 2026. La model card indica que las diez condiciones de evaluación están guardadas en el directorio `evaluation/` del repositorio, pero no detalla resultados numéricos ni describe el proceso de entrenamiento.

Su relevancia es acotada: no es un modelo generalista, sino un checkpoint especializado y de propósito evaluativo, publicado el 24 de diciembre de 2026 con cero descargas y cero likes. Resulta útil únicamente como referencia para reproducir experimentos de CrossRE con Qwen2.5-3B-Instruct como base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste fino completo de Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.948.928 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados en la model card) |
| Licencia | no disponible en la model card; el autor indica que se sigue la licencia aplicable del modelo base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, cargado desde el checkpoint instructivo Qwen/Qwen2.5-3B-Instruct. El proceso aplicado es un ajuste fino completo (sin adaptadores) sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, en la variante descrita como `without_instruction_cls`, con semilla 2026 y prefijo de frase "no Sentence:" en los datos de entrada.

La model card no documenta hiperparámetros, número de épocas o pasos, composición del dataset, ni si hubo técnicas de alineación adicionales (RLHF, DPO) durante el ajuste. Tampoco se describe la estructura exacta de la cabeza de clasificación, pese a que el nombre del repositorio menciona `classification-head`. Los checkpoints de las diez condiciones de evaluación se almacenan en el directorio `evaluation/` del repositorio.

## Capacidades

- Clasificación de relaciones entre entidades en el dominio de noticias y política, tarea para la que fue ajustado.
- Procesamiento de entradas textuales sin prefijo de instrucción (condición `without_instruction_cls`) y sin el prefijo de frase `Sentence:`.
- Capacidades heredadas de Qwen2.5-3B-Instruct: generación de texto, razonamiento básico, código y matemáticas, no verificadas ni documentadas para este checkpoint.
- Soporte de tool calling y function calling: no documentado para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas en la model card.
- Capacidad especial de modo pensamiento (etiquetas think): no documentada.

## Casos de uso

- Investigación en extracción de relaciones: usar el checkpoint como referencia reproducible para evaluar la condición `without_instruction_cls` en CrossRE sobre noticias y política, comparando con las otras nueve condiciones guardadas en `evaluation/`.
- Evaluación académica comparativa: emplear el ajuste como una de las ejecuciones de la cuadrícula de experimentos con base Qwen2.5-3B-Instruct y semilla 2026, para medir la variabilidad entre semillas.
- Construcción de bases de conocimiento periodísticas: clasificar relaciones entre entidades (personas, organizaciones, localizaciones) en titulares y cuerpo de noticias políticas, siempre que se valide la calidad de las predicciones.
- Análisis de medios y seguimiento político: etiquetar automáticamente menciones cruzadas de actores políticos en corpus de noticias para estudios de cobertura o sesgo.
- Pipeline de anotación asistida: proponer relaciones candidatas a anotadores humanos en proyectos de corpus políticos etiquetados, con revisión posterior.
- Banco de pruebas para ajuste fino: usar este checkpoint como ejemplo de fine-tuning completo de 3 B con cabeza de clasificación para reproducir la metodología en otros dominios o datasets CrossRE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las diez condiciones de evaluación se guardan en `evaluation/`, pero no incluye métricas numéricas (precisión, F1, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en fp16/bf16 para el checkpoint completo (3,09 B parámetros), más memoria para activaciones y contexto; en cuantización de 8 bits rondaría 3-4 GB y en 4 bits por debajo de 2,5 GB, estimaciones no verificadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para fp16 con contexto amplio; RTX 4090 24 GB suficiente para fp16 con contexto moderado.
- GPU de consumo: sí cabe en RTX 4090, RTX 3090 y, con cuantización 4/8 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: `transformers` (carga estándar del checkpoint safetensors); vLLM y Text Generation Inference son compatibles con arquitectura Qwen2, aunque no existe configuración específica publicada para este ajuste; no hay versión GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026 | 3,09 B | no disponible | no disponible | no disponible (hereda del base) | Hugging Face, safetensors |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3,09 B | 32.768 tokens (según doc oficial) | no es específico de CrossRE | Qwen Research / Apache-2.0 según versión | Hugging Face, ampliamente disponible |
| Otros ajustes de la misma familia CrossRE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado en una única tarea (clasificación de relaciones CrossRE en noticias y política); no debe esperarse comportamiento generalista.
- La model card no publica métricas ni resultados de evaluación legibles en el texto; el rendimiento real no es verificable sin revisar `evaluation/`.
- No se especifica la licencia del ajuste; el autor remite a la "licencia aplicable del modelo base", lo que obliga a verificar los términos de Qwen2.5-3B-Instruct antes de uso comercial.
- No hay información sobre sesgos del dominio de noticias políticas ni sobre la calidad del dataset `fahmidiqbal/crossre_without_instructions_news-politics`.
- Riesgo de alucinación presente en cualquier modelo generativo de la familia Qwen2; la condición "sin instrucciones" elimina la guía conversacional que reduce derivas.
- Idiomas soportados no declarados; el uso fuera de inglés (idioma inferido del nombre del dataset) no está garantizado.
- Checkpoint con cero descargas y cero likes: sin validación comunitaria ni mantenimiento documentado.
- No existen cuantizaciones oficiales ni integración con llama.cpp u Ollama, lo que limita su despliegue en entornos sin `transformers` o GPU.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026)
- [Dataset: fahmidiqbal/crossre_without_instructions_news-politics](https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics)
- [Modelo base: Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
