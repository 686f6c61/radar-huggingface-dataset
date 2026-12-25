# NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42

## Resumen

El modelo `NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42` es un ajuste fino completo (full fine-tuning) de `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario NexaNLP en Hugging Face. Su proposito es resolver la tarea CrossRE (Cross-domain Relation Extraction) en el dominio de noticias y politica, entrenado sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics` en su version sin instrucciones y sin el prefijo "Sentence:".

El modelo conserva la arquitectura y el tamano del base: un transformer decoder-only denso de 8.030.261.248 parametros (aproximadamente 8B), con los pesos almacenados en formato safetensors en un repositorio de 16,1 GB. La model card indica que se guardan las diez condiciones de evaluacion en el directorio `evaluation/`, lo que sugiere un uso orientado a investigacion academica sobre extraccion de relaciones en textos periodisticos.

Su relevancia es limitada fuera del ambito de investigacion: no tiene descargas ni likes, no declara licencia ni idiomas, y su proposito es experimental (un seed concreto, seed 42, dentro de una bateria de experimentos). Es util como referencia para quien investigue fine-tuning de Llama 3.1 en tareas de RE o quiera reproducir el setup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), denso |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 8B soporta 128K, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "follow its applicable license" respecto al base, es decir, la Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Dataset de entrenamiento | fahmidiqbal/crossre_without_instructions_news-politics |
| Seed | 42 |

## Arquitectura y entrenamiento

Arquitectura heredada del base: transformer decoder-only denso de Llama 3.1 con 8B de parametros, atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3.1. El ajuste realizado es un full fine-tuning (no LoRA ni adaptadores), segun indica la model card.

El entrenamiento se realizo sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, en la variante "without instructions" y sin el prefijo "Sentence:" en la entrada. La model card menciona "without_instruction_ar" y que la entrada es el dataset sin instrucciones actualizado. Se fijo seed 42. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, hiperparametros, ni si hubo RLHF, DPO o SFT adicional. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste.

## Capacidades

- Generacion de texto autoregresiva, heredada de Llama 3.1 8B Instruct.
- Extraccion de relaciones (CrossRE) en el dominio de noticias y politica, que es la tarea objetivo del fine-tune.
- Razonamiento y comprension de lenguaje natural en el marco de Llama 3.1.
- Soporte de tool calling / function calling: heredado del base Instruct, aunque no se documenta explicitamente para este fine-tune.
- Capacidades multilingues: no documentadas para este modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Extraccion de relaciones en corpus periodisticos: el modelo esta ajustado especificamente para CrossRE en noticias y politica, por lo que puede aplicarse a pipelines de mineria de informacion donde se necesite identificar entidades y relaciones entre ellas en articulos de prensa.
- Investigacion academica en NLP: sirve como punto de partida reproducible (seed 42, dataset concreto) para comparar estrategias de fine-tuning en tareas de Relation Extraction.
- Evaluacion de dominio cruzado: al estar entrenado sobre un dataset "crossre", puede utilizarse para estudiar generalizacion entre dominios dentro de noticias y politica.
- Generacion de anotaciones sinteticas: el modelo puede generar relaciones estructuradas a partir de texto para construir datasets etiquetados de forma semi-automatica.
- Clasificacion y extraccion en analisis de medios: procesar grandes volumenes de noticias para construir grafos de relaciones entre entidades politicas y mediaticas.
- Base para experimentos de ablation: al existir variantes con y sin instrucciones y con o sin prefijo "Sentence:", el modelo facilita comparaciones controladas en estudios de prompting y formato de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluacion se guardan en el directorio `evaluation/` del repositorio, pero no se proporcionan cifras en el texto facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16/BF16 para 8B parametros, mas overhead de contexto y KV cache (no confirmado en la informacion proporcionada).
- En cuantizacion int8 o int4 (no publicada por el autor, pero aplicable con herramientas externas) se podria reducir a ~8-10 GB y ~5-6 GB respectivamente; esta estimacion no procede de la model card.
- GPU recomendadas: A100 40GB o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) es suficiente para FP16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 / RTX 3090 (24 GB) en FP16; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (requiere GGUF) y Transformers. No se publican artefactos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Llama 3.1 8B fine-tune CrossRE) | ~8B | No disponible | No disponible (sujeto a Llama 3.1 Community License) | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | ~8B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.1-8B | ~8B | 128K | Llama 3.1 Community License | Hugging Face |

No se dispone de resultados de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia. El modelo se diferencia del base unicamente por el fine-tuning especifico en CrossRE.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.1 hereda los sesgos del base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 8B; en tareas de extraccion de relaciones puede producir entidades o relaciones inexistentes.
- Limitaciones de contexto o idioma: no se documentan; el contexto efectivo tras el fine-tuning no esta confirmado.
- Restricciones de licencia: la model card no declara licencia propia y remite a la del base (Llama 3.1 Community License), que impone condiciones para uso comercial y requiere cumplir la politica de uso aceptable de Meta.
- Caveat para produccion: el modelo no tiene descargas ni validacion externa, esta atado a un seed concreto (42) y a un dataset especifico; no se recomienda su uso en produccion sin evaluacion propia.
- La model card no documenta hiperparametros, datos de entrenamiento ni metricas, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
