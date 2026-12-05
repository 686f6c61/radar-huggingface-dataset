# priyalaxmi/ingredient-detection

## Resumen

El modelo `priyalaxmi/ingredient-detection` es un sistema de reconocimiento de entidades nombradas (NER) especializado en la extraccion de listas de ingredientes a partir de textos de etiquetas de productos alimentarios. Lo desarrolla el usuario priyalaxmi y esta vinculado al ecosistema de Open Food Facts, ya que se entrena sobre el dataset `openfoodfacts/ingredient-detection` version 1.1 y utiliza el codigo de entrenamiento publicado en el repositorio `openfoodfacts-ai`. El problema que resuelve es concreto: dado un texto libre de etiqueta (potencialmente ruidoso, multilingue y con abreviaturas), identificar y delimitar la secuencia de ingredientes.

El modelo cuenta con 558.843.907 parametros totales segun los pesos en safetensors, lo que lo situa en la franja de los modelos tipo BERT-base/large o transformers encoder de tamano medio. El repositorio ocupa 6,3 GB e incluye tanto los pesos serializados en formato Hugging Face como una exportacion a ONNX (`onnx.tar.gz`), lo que facilita su despliegue en entornos de inferencia sin dependencia del framework de entrenamiento original.

La relevancia actual del modelo es practica: la extraccion estructurada de ingredientes es un paso previo imprescindible para analisis nutricional automatizado, deteccion de alergegenos, clasificacion de dietas (vegano, vegetariano, sin gluten) y enriquecimiento de bases de datos de productos. No obstante, se trata de un modelo de autor individual, sin pipeline declarado, sin descargas ni likes, y con informacion publica muy limitada sobre arquitectura, datos de entrenamiento y metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer encoder para NER, inferido del caso de uso; no confirmado en la model card) |
| Parametros totales | 558.843.907 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (raiz del repo) y ONNX (`onnx.tar.gz`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de que se trata de un modelo de deteccion de ingredientes entrenado con el codigo de `openfoodfacts-ai` (directorio `ingredient_extraction/train`). Por el tipo de tarea (NER sobre secuencias de texto) y el numero de parametros (558,8 M), es plausible que se trate de un transformer encoder con cabeza de clasificacion token a token, pero este dato no se confirma en la informacion disponible. El entrenamiento se realizo sobre el dataset `openfoodfacts/ingredient-detection` en su version 1.1, que segun la model card incorpora como parte de la lista de ingredientes los sufijos "organic" e "issu de l'agriculture biologique".

El seguimiento del entrenamiento se realizo en Wandb (run `dwbdbjek` del proyecto `ingredient-detection-ner`). No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado mas alla del propio entrenamiento supervisado de NER. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de entidades de tipo ingrediente a partir de texto libre de etiquetas alimentarias.
- Delimitacion de la lista de ingredientes dentro de un texto mas amplio (por ejemplo, separandola de la informacion nutricional o de marketing).
- Tratamiento de sufijos organicos ("organic", "issu de l'agriculture biologique") como parte de la lista de ingredientes en la version 1.1.
- Generacion de predicciones en formato HTML y JSONL (crudo y agregado tras postprocesado), segun los assets del repositorio.
- Exportacion a ONNX para inferencia agnostica del framework.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Enriquecimiento de bases de datos de productos alimentarios: procesar etiquetas en texto de Open Food Facts u otras fuentes para extraer y estructurar la lista de ingredientes, alimentando campos estructurados de la base de datos.
- Deteccion de alergegenos a escala: una vez extraida la lista de ingredientes, aplicar reglas o un segundo modelo para identificar alergegenos declarados y no declarados, con el modelo NER como primer eslabon del pipeline.
- Clasificacion de dietas: determinar si un producto es vegano, vegetariano o sin gluten a partir de los ingredientes extraidos, util para filtros de busqueda y recomendadores.
- Analisis nutricional automatizado: extraer ingredientes para cruzarlos con tablas de composicion de alimentos y estimar perfiles nutricionales.
- Control de calidad de etiquetado: comparar la lista de ingredientes declarada con la esperada segun la receta del fabricante para detectar discrepancias.
- Investigacion en consumo alimentario: procesar corpus de etiquetas para estudios epidemiologicos o de mercado, aprovechando la exportacion ONNX para ejecucion por lotes en infraestructura propia.
- Moderacion y validacion de contenido generado por usuarios: en plataformas de recetas o comercio, validar que las listas de ingredientes introducidas por usuarios son coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia el run de Wandb del entrenamiento, sin incluir metricas (F1, precision, recall) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 558,8 M de parametros, en fp32 se requieren aproximadamente 2,2 GB solo para pesos; en fp16 unos 1,1 GB; en int8 unos 0,6 GB. El repositorio de 6,3 GB incluye pesos, exportacion ONNX y predicciones, no solo el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior es adecuada. Para procesamiento por lotes a gran escala, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3050 en adelante) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: ONNX Runtime (via `onnx.tar.gz`), transformers de Hugging Face con los pesos safetensors, y potencialmente servidores de inferencia compatibles con ONNX (Triton, ONNX Runtime Server). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (NER de ingredientes) ni metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion publica muy escasa: no se declaran arquitectura, contexto, idiomas ni metricas, lo que dificulta evaluar su idoneidad sin pruebas propias.
- Sesgos conocidos: no documentados; al entrenarse sobre datos de Open Food Facts, podria heredar sesgos de cobertura geografica y linguistica de esa base de datos.
- Riesgo de alucinacion: en tareas de extraccion NER el riesgo se traduce en falsos positivos (marcar como ingrediente texto que no lo es) y falsos negativos; no hay metricas publicadas para cuantificarlo.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la longitud maxima de secuencia y los idiomas cubiertos.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; el uso comercial es posible, pero si se ofrece el modelo como servicio en red, la AGPL puede obligar a liberar el codigo del servicio. Conviene revisar con asesoria legal antes de integrarlo en productos propietarios.
- Caveat para produccion: al ser un modelo de autor individual con 0 descargas y sin pipeline declarado, no hay evidencia de validacion externa; se recomienda evaluarlo sobre un conjunto propio antes de desplegarlo.
- La fecha de creacion indicada (2026-12-05) es futura respecto a la fecha habitual de consulta, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/priyalaxmi/ingredient-detection
- Dataset de entrenamiento: https://huggingface.co/datasets/openfoodfacts/ingredient-detection/tree/v1.1
- Codigo de entrenamiento: https://github.com/openfoodfacts/openfoodfacts-ai/tree/a9b4ad6a854fa6f8330b0ff3e6a67ad963c9b96b/ingredient_extraction/train
- Seguimiento en Wandb: https://wandb.ai/raphaeloff/ingredient-detection-ner/runs/dwbdbjek/overview
