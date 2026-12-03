# raihanpratama/ast-finetuned-gtzan

## Resumen

AST-finetuned-GTZAN es un modelo de clasificación de audio basado en la arquitectura Audio Spectrogram Transformer (AST), un transformer puro de vision aplicado a espectrogramas de audio. Lo desarrolla el usuario raihanpratama como un fine-tuning del modelo MIT/ast-finetuned-audioset-10-10-0.4593 sobre el conjunto de datos GTZAN, un corpus de referencia para clasificación de géneros musicales compuesto por 1.000 fragmentos de audio de 30 segundos distribuidos en 10 géneros.

El modelo resuelve la tarea de clasificación de género musical a partir de audio en bruto, transformando la señal en espectrogramas Mel y procesándolos como imágenes mediante un transformer con atención global. Con 86,2 millones de parámetros y un tamaño de repositorio de 2,1 GB, es un modelo compacto orientado a inferencia en producción o investigación.

Su relevancia actual reside en que demuestra cómo la arquitectura AST, originalmente entrenada en AudioSet (527 clases de eventos sonoros), puede adaptarse con un coste computacional moderado a dominios musicales específicos. El autor reporta una precisión del 92,98 % sobre el conjunto de evaluación de GTZAN tras 6 épocas de entrenamiento, un resultado notable para un modelo de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer de vision sobre espectrogramas Mel |
| Parametros totales | 86.196.490 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de espectrograma; el modelo base AST usa parches de 16x16 sobre espectrogramas de 1024x128) |
| Tipos de cuantizacion | No disponible (pesos en safetensors en fp32; admite cuantizacion estandar de transformers como int8) |
| Idiomas soportados | en (la etiqueta de idioma se refiere al contexto del dataset; la tarea es de audio, no de texto) |
| Licencia | bsd-3-clause |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Dataset de entrenamiento | marsyas/gtzan |
| Modelo base | MIT/ast-finetuned-audioset-10-10-0.4593 |
| Tamano del repo | 2,1 GB |
| Descargas | 58 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Audio Spectrogram Transformer, que trata el audio como una imagen: la señal se convierte en un espectrograma Mel y se divide en parches solapados que se proyectan linealmente y se procesan con un transformer estándar con atención global. A diferencia de los enfoques convolucionales (CNN) tradicionales en audio, AST captura dependencias de largo alcance en el tiempo y la frecuencia, lo que resulta útil para discriminar patrones musicales globales como el ritmo o la instrumentación característica de un género.

El fine-tuning se realizó sobre el dataset GTZAN (marsyas/gtzan) partiendo de los pesos de MIT/ast-finetuned-audioset-10-10-0.4593. Los hiperparámetros reportados son: learning rate de 1e-05, batch size de 32 (entrenamiento y evaluación), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup, 6 épocas, semilla 42 y precisión mixta nativa (AMP). El entrenamiento se ejecutó con Transformers 5.20.2 y PyTorch 2.11.0+cu130. No se documenta en la model card el número de tokens de audio procesados, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en clasificación).

## Capacidades

- Clasificación de género musical en 10 categorías (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock) a partir de audio.
- Procesamiento de espectrogramas Mel mediante transformer con atención global.
- Inferencia sobre fragmentos de audio de 30 segundos (formato estándar de GTZAN).
- Integración con la librería transformers y el pipeline de audio-classification.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, texto generativo ni audio generativo; es exclusivamente un clasificador.
- Capacidad multilingüe no aplicable: la tarea es audio y la etiqueta de idioma es solo contextual.

## Casos de uso

- Clasificación automática de catálogos musicales: el modelo puede etiquetar por género miles de pistas en una biblioteca musical, usando fragmentos de 30 segundos para reducir coste de inferencia. Su tamaño compacto (86 M de parámetros) permite procesar lotes grandes en una sola GPU.
- Sistemas de recomendación musical: como componente de extracción de features de género para alimentar un motor de recomendación, aprovechando la precisión del 92,98 % reportada sobre GTZAN para segmentar audiencias por preferencias estilísticas.
- Moderación y organización de contenido en plataformas de streaming: clasificación previa de subidas de usuarios para enrutar a revisión humana o a listas de reproducción temáticas según el género detectado.
- Investigación en music information retrieval (MIR): uso como baseline reproducible para comparar nuevas arquitecturas de clasificación de género, dado que parte de un modelo base público y un dataset estándar.
- Análisis de radio y monitorización de emisiones: clasificación en tiempo casi real de fragmentos musicales emitidos para informes de cuotas de género o análisis de programación.
- Educación musical y etiquetado asistido: herramienta de apoyo para docentes o estudiantes que necesiten clasificar ejemplos musicales por género de forma automática.
- Preprocesamiento en pipelines de datos de audio: generación de etiquetas de género para enriquecer datasets antes de entrenar otros modelos (por ejemplo, modelos de generación musical condicionados por género).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| GTZAN (split train, config default) | Accuracy | 0,9298 (92,98 %) |
| Conjunto de evaluacion (model card) | Loss | 0,2565 |
| Conjunto de evaluacion (model card) | Accuracy | 0,9298 |

Evolución del entrenamiento reportada en la model card:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 0,9115 | 0,6517 | 0,8094 |
| 2 | 0,3232 | 0,3713 | 0,8896 |
| 3 | 0,1429 | 0,2755 | 0,8963 |
| 4 | 0,0585 | 0,3555 | 0,8829 |
| 5 | 0,0322 | 0,2779 | 0,9197 |
| 6 | 0,0153 | 0,2565 | 0,9298 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 350 MB para los pesos (86,2 M de parámetros x 4 bytes) más memoria para activaciones y espectrogramas; en la práctica, menos de 1 GB en total para lotes pequeños.
- VRAM estimada en int8: alrededor de 90 MB para pesos, más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y también en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de audio-classification), endpoints de Hugging Face (tag endpoints_compatible), exportación a ONNX para inferencia optimizada. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera un throughput alto en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raihanpratama/ast-finetuned-gtzan | 86,2 M | Espectrograma Mel (parches 16x16) | Clasificacion de genero musical (GTZAN) | bsd-3-clause | Hugging Face, 58 descargas |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~87 M | Espectrograma Mel | Clasificacion de eventos sonoros (AudioSet, 527 clases) | bsd-3-clause | Hugging Face (modelo base) |
| Modelos CNN clasicos para GTZAN (p. ej. basados en VGG o ResNet sobre mel-spectrogramas) | Variable (decenas de millones) | Espectrograma Mel | Clasificacion de genero musical | Variable | Multiples repositorios academicos |

No se dispone en la información proporcionada de datos comparativos de rendimiento entre este modelo y alternativas sobre el mismo split de GTZAN, por lo que la comparación cuantitativa de precisión queda como no disponible.

## Limitaciones y advertencias

- El resultado de precisión (92,98 %) está declarado por el autor y marcado como no verificado (`verified: false`); no debe tomarse como cifra auditada.
- El split reportado en el model-index es `train`, lo que puede indicar una evaluación sobre el mismo conjunto usado en entrenamiento o una configuración ambigua; conviene validar con un split de test independiente antes de usar la cifra en producción.
- GTZAN es un dataset con problemas conocidos de duplicados y etiquetas ruidosas; el rendimiento real en audio fuera de distribución puede ser inferior al reportado.
- El modelo solo clasifica 10 géneros musicales; no generaliza a otros géneros, idiomas musicales o tareas de audio distintas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en fragmentos ambiguos o con mezcla de géneros.
- Sesgos potenciales derivados del dataset GTZAN: sobrerrepresentación de música occidental y de grabaciones de ciertas décadas.
- La licencia bsd-3-clause permite uso comercial con atribución, pero el modelo base y el dataset pueden tener condiciones adicionales que conviene revisar.
- La model card está generada automáticamente y carece de secciones de usos previstos y limitaciones redactadas por el autor; la documentación es mínima.
- No es un modelo generativo: no produce texto, código ni audio, por lo que no debe evaluarse con benchmarks de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raihanpratama/ast-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN en Hugging Face: https://huggingface.co/datasets/marsyas/gtzan
