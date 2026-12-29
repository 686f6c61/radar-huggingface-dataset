# reza-ramezani/bert-agnews-full-vs-lora

## Resumen

`reza-ramezani/bert-agnews-full-vs-lora` es un repositorio de experimentos que compara el ajuste fino completo (*full fine-tuning*) frente al ajuste con LoRA sobre `google-bert/bert-base-uncased`, aplicado a la tarea de clasificacion de noticias en cuatro categorias del conjunto de datos AG News (`fancyzhx/ag_news`, de Hugging Face). El autor, reza-ramezani, lo publica como material reproducible de investigacion y evaluacion, no como un modelo listo para produccion.

El repositorio no contiene un unico modelo entrenado, sino una estructura de directorios `<suite>/<experiment>/seed_<seed>/` donde cada carpeta aloja los pesos (modelo completo o adaptador LoRA con cabeza de clasificacion), el tokenizador y un fichero `result.json` con los hiperparametros y las metricas obtenidas. El tamaÃ±o del repositorio es de 4,9 GB, coherente con la acumulacion de multiples pesos completos de BERT-base (~440 MB por copia en safetensors) y de los adaptadores LoRA.

Es relevante ahora porque LoRA y el ajuste parametrizado de bajo rango se han convertido en la tecnica por defecto para adaptar modelos de lenguaje y clasificadores a tareas especificas, y este repositorio ofrece un archivo reproducible (semillas incluidas) para comparar empíricamente coste, rendimiento y estabilidad de ambos enfoques. La arquitectura subyacente es un transformer encoder (BERT-base), con 110 millones de parametros y una longitud de contexto maxima de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base-uncased) |
| Parametros totales | 110 millones (modelo base); adaptadores LoRA segun configuracion no disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (limite de BERT-base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo base entrenado principalmente en ingles, sin especificar en la ficha) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas, 768 de dimension oculta y 12 cabezas de atencion. Sobre ese backbone se anade una cabeza de clasificacion para las cuatro clases de AG News (World, Sports, Business, Sci/Tech). El repositorio documenta dos regimenes de entrenamiento: ajuste fino completo, donde se actualizan todos los pesos del backbone y la cabeza, y adaptacion LoRA, donde solo se entrenan matrices de bajo rango inyectadas en las capas lineales junto con la cabeza de clasificacion.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, los hiperparametros de LoRA (rango, alfa, dropout) ni si se aplicaron tecnicas de regularizacion especificas. Si se indica que los experimentos se ejecutan con multiples semillas (`seed_<seed>`) y que los `result.json` convierten cada ejecucion en una fuente de datos reproducible. El codigo esta publico en GitHub, con un commit fijado (`ab1537bd...`), lo que permite reproducir los experimentos si se dispone del entorno correspondiente.

## Capacidades

- Clasificacion de texto en cuatro categorias de noticias (World, Sports, Business, Sci/Tech) con una sola etiqueta por documento.
- Encoder contextual bidireccional, adecuado para representaciones de frases y clasificacion supervisada.
- Comparacion directa entre ajuste completo y LoRA, con metricas por semilla en `result.json`.
- Reproducibilidad mediante semillas y codigo versionado en GitHub.
- No soporta tool calling, generacion de texto libre, agentes ni capacidades multimodales.
- Capacidad multilingue restringida: no hay informacion sobre idiomas entrenados en la ficha; el backbone es ingles `uncased`.

## Casos de uso

- **Clasificacion de titulares de noticias en produccion ligera**: al ser un BERT-base con 110 millones de parametros y contexto de 512 tokens, puede desplegarse en una CPU o GPU modesta para etiquetar titulares o parrafos en cuatro categorias a gran volumen.
- **Investigacion comparativa sobre LoRA**: el repositorio permite reproducir la comparativa entre ajuste completo y LoRA con varias semillas, util para estudiar la varianza de metodos de adaptacion parametrizada.
- **Docencia y formacion**: sirve como ejemplo didactico de finetuning de un transformer clasificador con dos estrategias distintas y con un unico fichero de resultados por experimento.
- **Seleccion de metodo de adaptacion en proyectos internos**: un equipo con pocos recursos de GPU puede entrenar LoRA sobre BERT-base y comparar coste de memoria frente al ajuste completo usando las cifras de este repositorio como referencia.
- **Construccion de un pipeline de clasificacion de noticias**: combinando el mejor checkpoint con un tokenizador fijo y un umbral de confianza, se puede integrar en un backend que procese feeds RSS.
- **Benchmarking de infraestructura**: al incluir checkpoints completos en safetensors, se puede medir throughput de inferencia en distintos entornos (CPU, GPU consumer, servidores) y validar configurabilidad de despliegue.
- **Base inicial para finetuning en dominios especificos**: el clasificador con cabeza de 4 clases puede reutilizarse como punto de partida para clasificacion documental en otras taxonomias solo si se reentrena la cabeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los `result.json` de cada experimento contienen las metricas del autor, pero no se han extraido ni proporcionado sus valores numericos en la model card.

## Requisitos de hardware

- VRAM estimada: BERT-base completo en fp32 ocupa aproximadamente 440 MB de pesos; en fp16 alrededor de 220 MB. El pico de memoria durante el entrenamiento con batch moderado puede alcanzar varios GB, especialmente en ajuste completo.
- Adaptadores LoRA: los pesos adicionales son del orden de megabytes, y la inferencia puede hacerse fusionando adaptadores o manteniendolos separados.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento se moderado se recomienda 8 GB o mas en fp16 (RTX 3060/4060, RTX 4090); A100 o H100 solo tienen sentido en ejecuciones a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos para inferencia y en GPUs con 8 GB o mas para ajuste completo con batch pequeno.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime, vLLM (si bien BERT es menos habitual en vLLM que en modelos generativos), TGI con soporte de clasificacion, y despliegue en CPU mediante cuantizacion no especificada.
- Latencia y throughput: no disponibles. Dependen del hardware, el batch y la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `reza-ramezani/bert-agnews-full-vs-lora` | 110 M (base) | 512 | Clasificacion de noticias (AG News) | MIT | Hugging Face y GitHub |
| `google-bert/bert-base-uncased` | 110 M | 512 | Encoder generalista (preentrenamiento) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 | Encoder generalista (destilado) | Apache 2.0 | Hugging Face |
| `roberta-base` | 125 M | 512 | Encoder generalista | MIT | Hugging Face |

No se han proporcionado resultados de benchmarfs comparativos con estos modelos. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El repositorio es un artefacto experimental con multiples experimentos y semillas, no un modelo unico: el usuario debe elegir la carpeta concreta que desee usar.
- No hay metricas numericas en la ficha: el rendimiento real no se puede evaluar sin abrir los `result.json`.
- El clasificador solo cubre cuatro categorias de AG News; no es un modelo generativo ni un clasificador general.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si puede haber sobreajuste a la distribucion de AG News y perdida de generalizacion en otros dominios.
- Sesgos: no se documentan analisis de sesgo ni de fairness del modelo base ni de los checkpoints derivados.
- Contexto limitado a 512 tokens, lo que puede ser insuficiente para articulos largos.
- Idiomas: la ficha no especifica los idiomas del ajuste; el backbone es en ingles `uncased`.
- Licencia MIT: permite uso comercial y modificacion con atribucion y reproduccion de laliteral de licencia.
- En produccion conviene fijar un checkpoint concreto, documentar la semilla elegida y validar con datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/reza-ramezani/bert-agnews-full-vs-lora
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Repositorio de codigo: https://github.com/reza-ramezani/Fine-Tuning-BERT-with-LoRA-for-classification-of-AGNewsHF-Dataset
- Commit fijado: https://github.com/reza-ramezani/Fine-Tuning-BERT-with-LoRA-for-classification-of-AGNewsHF-Dataset/commit/ab1537bd9f51dc7df81a0090e015842e97db7125
