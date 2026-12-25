# NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42

## Resumen

El modelo `NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42` es un ajuste fino completo del modelo instructivo `mistralai/Ministral-8B-Instruct-2410` de Mistral AI, publicado por el usuario NexaNLP en Hugging Face. El objetivo declarado en la model card es la clasificación de relaciones entre entidades en el dominio de noticias y política, entrenado sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics` sin prefijo de instrucción explícita y con semilla 42.

El repositorio tiene un tamaño de 15,0 GB y 7.482.957.824 parámetros en sus pesos, lo que corresponde a un transformer denso de aproximadamente 7,5 mil millones de parámetros. Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados en la información disponible.

Su relevancia es acotada: se trata de un experimento de fine-tuning sobre una tarea concreta de extracción de relaciones (CrossRE) y sirve como referencia reproducible de un ajuste completo con semilla fija, útil para comparar condiciones de evaluación en el mismo dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral-8B-Instruct-2410) |
| Parametros totales | 7.482.957.824 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precision completa) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en el repositorio; la model card remite a la licencia aplicable del modelo base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-8B-Instruct-2410`, un transformer denso de Mistral AI con 7,48 mil millones de parámetros. Sobre esa base se ha aplicado un ajuste fino completo (full fine-tuning), no un ajuste con adaptadores, según indica la model card. La tarea de entrenamiento corresponde a la clasificación de relaciones (classification head) sobre el dataset CrossRE en la variante de noticias y política, sin el prefijo `Sentence:` y sin instrucciones en la entrada.

La model card indica la semilla 42 para la ejecución y que las condiciones de evaluación resultantes se guardan en el directorio `evaluation/` del repositorio. No se especifican hiperparámetros, número de épocas, tamaño del dataset, composición ni si hubo fases adicionales de preferencias (RLHF/DPO). Tampoco se documenta ninguna innovación técnica propia más allá del ajuste sobre la base de Mistral.

## Capacidades

- Clasificación de relaciones entre entidades en textos del dominio de noticias y política, según el dataset de entrenamiento declarado.
- Generación de texto heredada del modelo base `Ministral-8B-Instruct-2410`.
- No se documentan capacidades de tool calling, agentes, visión o audio en la información proporcionada.
- Capacidades multilingües: no disponibles en el repositorio.
- Modo de razonamiento extenso y etiquetas think: no documento su presencia.

## Casos de uso

- Extracción de relaciones en noticias: clasificar pares de entidades (personas, partidos, organizaciones) en textos periodísticos de política, aprovechando el ajuste específico sobre CrossRE.
- Construcción de grafos de conocimiento informativos: procesar artículos y generar aristas tipadas entre entidades para un grafo temático.
- Investigación sobre transferencia de fine-tuning: comparar este checkpoint (semilla 42, sin instrucciones) frente a otras condiciones del mismo dataset dentro del directorio `evaluation/`.
- Replicación reproducible de experimentos: usar el checkpoint como referencia para validar pipelines de entrenamiento con semilla fija.
- Punto de partida para un ajuste adicional: partir de este modelo y reentrenar con dominio objetivo propio o con instrucciones explícitas.
- Evaluación de sesgo en clasificación de relaciones políticas: analizar las salidas del modelo en distintos pares de entidades para estudiar sesgos del corpus base.
- Como componente en un sistema de análisis de prensa: integrarlo como clasificador de relaciones en un pipeline de análisis offline, siempre que se disponga de una GPU de 16-24 GB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que existen diez condiciones de evaluación guardadas en el directorio `evaluation/`, pero no transcribe métricas numéricas.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 15-16 GB para pesos más overhead de activaciones; en int8 unos 8-9 GB; en int4 (GGUF) alrededor de 5-6 GB.
- GPU recomendadas para FP16: NVIDIA A100 40/80 GB, H100, L40S, RTX 6000 Ada (48 GB) o RTX 4090 (24 GB con margen justo).
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en FP16 con cuantización int8 de activaciones; en RTX 4080, 4070 Ti o 4060 Ti solo con cuantización int4.
- Opciones de despliegue: vLLM, TGI o llama.cpp si se generan pesos GGUF; el checkpoint está en safetensors y puede cargarse con transformers o vLLM.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral8b-crossre-news-politics... | 7,48 B | No disponible | Clasificación de relaciones (CrossRE noticias-política) | No disponible (remite a la del base) | Hugging Face |
| mistralai/Ministral-8B-Instruct-2410 | ~8 B | No disponible en esta ficha | Instrucciones generales | Licencia de Mistral AI | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7,2 B | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación: al tratarse de un modelo derivado de una base instructiva, las salidas pueden incluir contenido inventado si se usa fuera del dominio de clasificación.
- Sesgos: el dataset CrossRE de noticias y política refleja los sesgos del corpus de origen; no se ha documentado ningún análisis de sesgo.
- Idioma: el repositorio no declara idiomas; el dataset base parece de contenido en inglés, pero no está confirmado en la información disponible.
- Licencia: no declarada en el repositorio. La model card advierte de que se debe seguir la licencia aplicable del modelo base; conviene verificar las condiciones de `mistralai/Ministral-8B-Instruct-2410` antes de uso comercial.
- Estado experimental: 0 descargas y 0 likes, sin benchmarks numéricos publicados y sin licencia explícita; no se recomienda para producción sin validación propia.
- Reproducibilidad: la ficha no detalla hiperparámetros ni configuración de entrenamiento, más allá de la semilla 42 y la indicación de full fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
