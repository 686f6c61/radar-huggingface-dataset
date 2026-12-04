# Qriuc/AIAA3102_SuperAgent_task_2

## Resumen

AIAA3102_SuperAgent_task_2 es un ensemble de modelos cross-encoder de tipo pairwise clasificación, publicado por el usuario Qriuc como solución final para la tarea 2 del proyecto de la asignatura AIAA 3102. El problema que resuelve es concreto: dado un par de titulares de noticias procedentes de un test A/B, predecir cuál de los dos obtuvo un mayor click-through rate (CTR). No es un modelo generativo ni un asistente conversacional, sino un clasificador discriminativo que puntúa pares de textos.

Técnicamente es un ensemble de pesos iguales compuesto por tres experimentos independientes, cada uno de ellos un cross-encoder afinado a partir de backbones públicos de la familia RoBERTa (roberta-large, roberta-base y distilroberta-base). Los miembros se reentrenaron sobre la unión de train y validación, y el conjunto alcanza una accuracy de 0,7822 sobre el conjunto de test liberado (0,8181 en validación).

Su relevancia es limitada y acotada: la propia model card declara que los pesos se publican únicamente para evaluación del proyecto y reproducción de resultados, no para uso general. Resulta útil como referencia de metodología (ensembles de cross-encoders, selección automática de experimentos mediante un agente basado en LLM) más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cross-encoders basados en transformers (RoBERTa / DistilRoBERTa) para clasificación por pares |
| Parametros totales | No disponible (depende de los tres miembros; incluye roberta-large, roberta-base y distilroberta-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de los backbones RoBERTa, típicamente 512 tokens; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres cross-encoders. Cada miembro procesa el par de titulares de forma conjunta (entrada tipo sentence pair) y produce una probabilidad de que el primer titular supere al segundo en CTR. Los backbones son roberta-large (en dos de los miembros, uno de ellos con un ensemble de profundidad de dos componentes) y una combinación de roberta-base y distilroberta-base en el tercer miembro. La agregación final es una media con pesos iguales entre los tres experimentos, según el fichero ensemble.json del repositorio.

El entrenamiento consistió en un fine-tuning supervisado sobre los datos de la tarea (pares de titulares con etiqueta de ganador en el test A/B), y cada miembro se reajustó posteriormente sobre train+validación. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un clasificador de este tipo). La innovación metodológica destacable no está en la arquitectura, sino en el proceso: un agente basado en LLM construyó y seleccionó automáticamente los experimentos que componen la solución final.

## Capacidades

- Clasificación pairwise: dado un par de titulares, estima cuál tiene mayor CTR.
- Puntuación de probabilidad (predict_proba) por par, agregable en un ranking.
- Procesamiento de texto en inglés exclusivamente.
- Inferencia standalone mediante el script predict.py incluido en el repositorio.
- Reproducción del pipeline completo: prepare_data.py transforma los ficheros crudos en DataFrames estandarizados.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Reproducción académica: ejecutar prepare_data.py y predict.py sobre el conjunto de test para verificar la accuracy reportada de 0,7822, tal como indica la model card.
- Evaluación de metodología de ensembles: estudiar cómo se combinan tres cross-encoders con backbones de distinto tamaño y cómo afecta el reentrenamiento sobre train+validación.
- Baseline para tareas de comparación de titulares: servir como punto de partida para experimentos propios de predicción de CTR en pares de textos, sustituyendo o ampliando los backbones.
- Investigación sobre selección automática de modelos: analizar el proceso por el que un agente LLM construyó y eligió los experimentos que forman la solución final.
- Docencia en NLP aplicado: ejemplo completo de pipeline de clasificación por pares con scripts de preparación de datos, entrenamiento e inferencia incluidos.
- Comparación de backbones ligeros frente a grandes: el ensemble mezcla roberta-large con roberta-base y distilroberta-base, lo que permite estudiar el equilibrio entre coste y precisión en tareas de clasificación de pares.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Accuracy en test (conjunto liberado) | 0,7822 |
| Accuracy en validación | 0,8181 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo y solo se evalúa en la tarea específica de pares de titulares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 4,0 GB, lo que incluye pesos de tres miembros (uno de ellos roberta-large duplicado en dos experimentos). La inferencia requiere cargar los tres miembros simultáneamente o secuencialmente según la implementación.
- GPU recomendadas: una GPU con al menos 8-16 GB de VRAM para cargar roberta-large en fp16 o fp32 junto con los miembros pequeños; tarjetas como RTX 3090, RTX 4090, A100 o H100 son holgadas para este tamaño.
- GPU de consumo: sí, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores, siempre que se gestione la carga de los tres miembros; también es viable en CPU para volúmenes pequeños.
- Opciones de despliegue: transformers con PyTorch (script predict.py incluido); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no aplican directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIAA3102_SuperAgent_task_2 | Ensemble (roberta-large + roberta-base + distilroberta-base) | No disponible | Clasificación pairwise de titulares (CTR) | MIT | Hugging Face |
| FacebookAI/roberta-large | ~355 M | 512 tokens | Clasificación y NLU general | MIT | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Clasificación y NLU general | MIT | Hugging Face |
| distilbert/distilroberta-base | ~82 M | 512 tokens | Clasificación y NLU general | Apache-2.0 | Hugging Face |

La comparación directa con los backbones no es del todo equivalente: este modelo es un ensemble especializado en una tarea concreta, mientras que los RoBERTa originales son modelos base sin fine-tuning para esa tarea. No se dispone de datos de benchmarks comparativos con otros ensembles de la misma categoría.

## Limitaciones y advertencias

- Uso restringido: la model card indica explícitamente que los pesos se publican solo para evaluación del curso y reproducción de resultados, no para otros usos.
- Dominio muy estrecho: solo predice qué titular de un par tiene mayor CTR; no genera texto ni responde preguntas.
- Idioma: únicamente inglés.
- Sesgos: no documentados, pero al entrenarse sobre datos de un test A/B concreto puede heredar sesgos de ese conjunto (temas, estilo editorial, distribución temporal).
- Riesgo de alucinación: no aplica en sentido generativo, pero las probabilidades pueden ser poco calibradas fuera de la distribución de entrenamiento.
- Sin benchmarks estándar publicados: la única métrica disponible es la accuracy en el test del curso.
- Dependencia del pipeline: el uso previsto requiere los scripts prepare_data.py y predict.py y el formato de datos original; no es un modelo plug-and-play.
- Restricciones de licencia: MIT permite uso comercial de los pesos, pero los backbones subyacentes tienen sus propias licencias (MIT para RoBERTa, Apache-2.0 para DistilRoBERTa) que deben respetarse.
- Fecha de creación futura (2026-12-01): conviene verificar la integridad y procedencia del repositorio antes de usarlo en cualquier contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Qriuc/AIAA3102_SuperAgent_task_2
- Modelo base roberta-large: https://huggingface.co/FacebookAI/roberta-large
- Modelo base roberta-base: https://huggingface.co/FacebookAI/roberta-base
- Modelo base distilroberta-base: https://huggingface.co/distilbert/distilroberta-base
