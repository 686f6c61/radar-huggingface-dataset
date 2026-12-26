# tysirai/Midnight-12k-NCT-CRC

## Resumen

Midnight-12k-NCT-CRC v3 es un modelo de clasificación multiclase de imágenes histopatológicas publicado por TysirAI sobre el codificador visionario Midnight-12k de Kaiko AI. Se trata de un modelo de tipo *rebuild*: reutiliza el codificador preentrenado sin modificarlo y le añade una cabeza lineal entrenada para clasificar parches de tejido en las nueve clases de NCT-CRC-HE (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM).

El modelo resuelve una tarea concreta del ámbito de la patología computacional: asignar cada parche de imagen a una de las nueve categorías de tejido, un paso habitual en pipelines de análisis de cáncer colorrectal. Su relevancia práctica radica en que combina un codificador de fundación de patología entrenado con pocos datos (según el paper de Karasikov et al., arXiv:2504.05186) con una cabeza de regresión logística sencilla, reproducible y con resultados medidos sobre CRC-VAL-HE-7K.

La ficha corresponde a la versión v3, publicada el 18 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. El modelo declara uso exclusivo en investigación y no está destinado a diagnóstico clínico. El tamaño del repositorio es de 4,5 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes de fundación en patología (Midnight-12k, Kaiko AI) congelado más cabeza lineal multiclase implementada como regresión logística de scikit-learn con estandarización plegada |
| Parametros totales | no disponible (la model card no desglosa el recuento; el repo ocupa 4,5 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen; no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen, salida de clase) |
| Licencia | MIT para los pesos (código Apache-2.0, datos de entrenamiento CC-BY-4.0) |
| Formato de pesos | safetensors (model.safetensors y head.safetensors) |

## Arquitectura y entrenamiento

La arquitectura se compone de dos piezas. Por un lado, el codificador Midnight-12k de Kaiko AI, utilizado tal cual y congelado durante el ajuste. Por otro, una cabeza de clasificación de nueve clases implementada como regresión logística de scikit-learn sobre características estandarizadas (la estandarización queda incorporada a la cabeza), con C = 1,0.

El entrenamiento de la cabeza se realizó sobre los 100.000 parches de NCT-CRC-HE-100K; el hiperparámetro C se eligió con un 10 % de retención mediante balanced accuracy. El codificador evalúa sobre CRC-VAL-HE-7K siguiendo el protocolo histo/crc@v1. No consta entrenamiento con RLHF ni DPO: se trata de clasificación supervisada mediante una sonda lineal sobre un codificador preentrenado.

Según las notas del autor, la versión v3 es idéntica a v2 salvo que elimina la copia de los pesos: la primera carga descarga el archivo original desde Hugging Face y genera el mismo model.safetensors (con el mismo SHA-256), mientras que head.safetensors contiene los tensores que no están en el archivo original. Requiere una versión de TysirAI posterior a v0.1.6; las versiones anteriores cargan la v2.

## Capacidades

- Clasificación multiclase de imágenes de parches histopatológicos en nueve categorías de tejido: ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM.
- Salidas por batch de logits (Tensor de forma B x C), probabilidades opcionales y etiqueta predicha opcional (int64).
- Uso como extractor con encoder congelado combinado con una sonda lineal; el bloque de ajuste es ligero y reproducible.
- Integración mediante la librería `tysirai` con carga directa desde Hugging Face (esquema `hf://tysirai/Midnight-12k-NCT-CRC@v3`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad más allá de la imagen de entrada.
- No dispone de capacidad multilingüe por no procesar texto.

## Casos de uso

- Clasificación de parches en investigación oncológica colorrectal: procesar parches de biopsias o resecciones y obtener la etiqueta de tejido para caracterizar la composición del tumor y su entorno; encaja con la tarea para la que fue afinado (NCT-CRC-HE).
- Preprocesamiento para modelos de segmentación o detección: usar las etiquetas por parche como capa previa para filtrar regiones de tejido normal frente a tejido tumoral antes de pasar a modelos de mayor nivel.
- Análisis de composición tisular en grandes cohortes: aplicar el codificador congelado y la sonda lineal de forma batched sobre miles de parches para calcular proporciones de cada clase por paciente.
- Reproducción de resultados de investigación: emplear el protocolo histo/crc@v1 y las métricas publicadas (balanced accuracy 0,952; accuracy 0,963; macro F1 0,949) como referencia para comparar pipelines propios.
- Evaluación comparativa de codificadores de patología: dado que la cabeza es una regresión logística simple y transparente, sirve como baseline controlado para medir diferencias entre codificadores (Midnight-12k frente a alternativas) sin reentrenar el backbone.
- Integración como componente en pipelines de investigación reproducibles: cargar el modelo con la librería `tysirai` en notebooks o scripts y versionar la inferencia por el identificador `@v3`, útil para estudios con requisitos de trazabilidad y reproducibilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre CRC-VAL-HE-7K (protocolo histo/crc@v1):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,952 (intervalo del 95 %: 0,946-0,958) |
| Accuracy | 0,963 |
| Macro F1 | 0,949 |

Referencia cruzada aportada por el autor: el README original de Midnight reporta 0,967 en CRC, sin especificar métrica ni sonda. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 4,5 GB y la model card no detalla la memoria de inferencia. La ejecución típica en tareas de imagen implica procesar lotes de parches, por lo que la memoria depende del tamaño de batch y de las dimensiones de entrada.
- GPU recomendadas: no disponibles en la información facilitada; por el tipo de modelo (codificador de imagen) son aplicables GPU con memoria suficiente para el codificador y el lote de parches, como A100, H100 o RTX 4090, aunque el autor no las especifica.
- ¿Cabe en GPU de consumo? No se indica. El tamaño del repositorio (4,5 GB) es compatible con varias GPU de consumo actuales si se ejecuta en fp16 o bf16, pero no hay datos explícitos para afirmarlo.
- Opciones de despliegue: carga mediante la librería `tysirai` (versión posterior a v0.1.6 para v3); no consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Midnight-12k-NCT-CRC v3 | Codificador bien(frozen) + sonda lineal (9 clases) | no disponible | no aplica | Balanced accuracy 0,952 en CRC-VAL-HE-7K | Pesos MIT | Hugging Face |
| kaiko-ai/midnight | Codificador de patología base (sin sonda de 9 clases) | no disponible | no aplica | 0,967 en CRC según su README (métrica y sonda no especificadas) | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es la establecida por el propio autor con el modelo base Midnight y su encabezado original, que reporta 0,967 sin detallar metodología.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe usarse para diagnóstico clínico.
- Sesgos: no hay información publicada sobre sesgos; los datos de entrenamiento provienen de TCGA y de NCT-CRC-HE, con la composición demográfica y de centros que esos conjuntos tengan.
- Riesgo de alucinación: aplicable a la clasificación en el sentido de errores de asignación de clase; no hay evaluación sistemática de errores por clase en la información disponible.
- Limitación de dominio: el modelo está especializado en parches de tejido colorrectal según NCT-CRC-HE; su comportamiento fuera de ese dominio no está documentado.
- Restricciones de licencia: pesos bajo MIT, código Apache-2.0 y datos de entrenamiento CC-BY-4.0; aun así, el autor declara uso exclusivamente en investigación, restricción adicional a las licencias formales.
- Advertencia de versión: la v3 descarga los pesos originales de Hugging Face en la primera carga y requiere una versión de TysirAI posterior a v0.1.6; con versiones anteriores hay que usar la v2.
- El modelo no es un LLM: no permite prompting en lenguaje natural, tool calling ni razonamiento multi-paso; no debe evaluarse con las métricas y expectativas de los modelos de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Midnight-12k-NCT-CRC
- Paper de referencia: Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data", https://arxiv.org/abs/2504.05186
- Código original del modelo base: https://huggingface.co/kaiko-ai/midnight
- Pesos originales: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Dataset de evaluación/entrenamiento auxiliar: https://huggingface.co/tysirai/NCT-CRC-HE-Cls (versión @v1)
- Dataset base: TCGA (no se proporciona URL directa en la información disponible)
- Receta de entrenamiento del probe: https://github.com/tysirai/tysirai/blob/6698ad6/src/tysirai/packs/histo/recipes/midnight-crc-v1.yaml
- Repositorio de la librería TysirAI: https://github.com/tysirai/tysirai
