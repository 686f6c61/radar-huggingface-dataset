# trijalsinghbabbar/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

El modelo `ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan`, publicado por el usuario trijalsinghbabbar, es un clasificador de audio basado en Audio Spectrogram Transformer (AST) obtenido mediante ajuste fino de `MIT/ast-finetuned-audioset-10-10-0.4593` sobre el conjunto de datos GTZAN. Resuelve la tarea de clasificacion de generos musicales a partir de fragmentos de audio, un problema clasico de MIR (Music Information Retrieval) con aplicaciones en recomendacion musical, etiquetado automatico de catalogos y analisis de contenido.

El modelo cuenta con 86.196.490 parametros y se distribuye en formato safetensors dentro de un repositorio de 3,4 GB. Esta etiquetado con la libreria transformers, la licencia BSD-3-Clause y el pipeline `audio-classification`. El autor declara una accuracy de 0,88 sobre GTZAN en su model card (metrica no verificada), lo que lo situa como un punto de partida razonable para prototipos de clasificacion musical, aunque con un entrenamiento muy limitado (10 epocas, batch de 4) y sin documentacion adicional.

Su relevancia es acotada: se trata de un artefacto experimental derivado de un modelo base reconocido (AST de MIT), util como referencia o base para experimentos de clasificacion de audio, pero sin garantias de calidad en produccion ni informacion sobre evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por ventanas de espectrograma; el AST base usa ventanas de 10,24 s con solapamiento de 10,10 en AudioSet) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplicable / no disponibles (clasificacion de audio, no texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Audio Spectrogram Transformer del modelo base `MIT/ast-finetuned-audioset-10-10-0.4593`: un transformer de vision aplicado a espectrogramas Mel de audio, que divide la entrada en parches y los procesa como una secuencia de tokens. El nombre del base (`10-10-0.4593`) indica la configuracion de ventanas empleada en el preentrenamiento sobre AudioSet (ventana de 10,24 s y solapamiento de 10,10 s) y el mAP obtenido en AudioSet.

El ajuste fino se realiza sobre el dataset `marsyas/gtzan` (clasificacion de generos musicales, 10 clases) con los siguientes hiperparametros: learning rate 5e-05, train y eval batch size de 4, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con warmup ratio 0,1, 10 epocas, semilla 42 y precision mixta nativa (AMP). No se documenta el numero de tokens de audio, la composicion exacta del dataset, ni si se aplico RLHF/DPO (no aplicable a este tipo de modelo). Tampoco se describen innovaciones tecnicas adicionales mas alla del ajuste fino estandar.

## Capacidades

- Clasificacion de audio en 10 generos musicales de GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock).
- Procesamiento de espectrogramas Mel mediante backbone transformer preentrenado en AudioSet.
- Uso directo con el pipeline `audio-classification` de transformers.
- Compatibilidad con los endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Etiquetado automatico de catalogos musicales en plataformas de streaming o bibliotecas privadas: el modelo puede asignar un genero a cada pista a partir de fragmentos de audio, acelerando la organizacion de colecciones grandes.
- Sistemas de recomendacion musical: servir como componente de extraccion de features o etiquetas para filtrar y agrupar pistas por genero antes de aplicar algoritmos de recomendacion.
- Clasificacion de archivos de audio en pipelines de ingesta: al integrarse en un flujo con transformers, permite enrutar automaticamente pistas hacia carpetas o colecciones segun el genero detectado.
- Analisis de contenido para radio o podcasts musicales: permite generar resumenes estadisticos de generos emitidos a partir de grabaciones.
- Prototipos de investigacion en MIR: base rapida para experimentar con tecnicas de fine-tuning, aumento de datos o comparacion con otros clasificadores sobre GTZAN.
- Deteccion de genero en fragmentos cortos para aplicaciones moviles: el modelo es pequeno (86 M parametros) y puede ejecutarse en CPU o GPU modesta para clasificar clips breves.
- Filtrado de contenido para moderacion musical: por ejemplo, identificar generos asociados a categorias concretas en catalogos de uso interno.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Audio Classification | GTZAN (config: all, split: train) | Accuracy | 0,88 | No |

Evolucion durante el entrenamiento declarada por el autor:

| Epoca | Training Loss | Validation Loss | Accuracy |
|---|---|---|---|
| 1 | 1,1747 | 0,7116 | 0,76 |
| 2 | 0,4762 | 0,7915 | 0,78 |
| 3 | 0,2282 | 0,9482 | 0,79 |
| 4 | 0,0996 | 0,6604 | 0,86 |
| 5 | 0,0334 | 0,5284 | 0,86 |
| 6 | 0,036 | 0,5698 | 0,87 |
| 7 | 0,0566 | 0,5494 | 0,87 |
| 8 | 0,0001 | 0,6131 | 0,87 |
| 9 | 0,0001 | 0,5929 | 0,88 |
| 10 | 0,0001 | 0,5896 | 0,88 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB solo para pesos (86 M parametros), mas activaciones y buffers del espectrograma; en la practica se recomienda al menos 1-2 GB de VRAM.
- En FP16/BF16 el modelo ocupa alrededor de 0,17 GB de pesos, con margen suficiente para cualquier GPU moderna.
- GPU recomendadas: modelos de gama media o alta (RTX 3060, RTX 4090, A10, A100, H100); incluso GPU integradas o CPU pueden ejecutar inferencia con latencia aceptable para clips de 10 segundos.
- Cabe en GPU de consumo sin problema: RTX 3050, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers con pipeline `audio-classification`, TGI (con soporte de audio), vLLM no aplica (no es un LLM), llama.cpp no aplica; exportacion a ONNX o TorchScript posible para despliegue en produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Dataset | Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `trijalsinghbabbar/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` | 86,2 M | Clasificacion de genero | GTZAN | 0,88 (declarado) | BSD-3-Clause | Hugging Face |
| `MIT/ast-finetuned-audioset-10-10-0.4593` | 86,2 M | Clasificacion de audio general | AudioSet | mAP 0,459 (AudioSet, segun nombre) | BSD-3-Clause | Hugging Face |
| Clasificadores basados en CNN (p. ej. VGGish, PANNs) | Variable | Clasificacion de audio | AudioSet / GTZAN | No disponible | Variable | Hugging Face / repos academicos |
| Otros fine-tunes de AST en GTZAN | ~86 M | Clasificacion de genero | GTZAN | Variable (no disponible en esta informacion) | BSD-3-Clause o similar | Hugging Face |

No se han podido comparar resultados concretos con alternativas mas alla del modelo base AST, que se entrena para clasificacion general y no especificamente para genero musical.

## Limitaciones y advertencias

- La model card esta autogenerada y carece de descripcion, informacion de uso previsto, datos de entrenamiento y de evaluacion (secciones marcadas como "More information needed").
- El accuracy de 0,88 se declara sobre el split `train` de GTZAN segun el model-index, no sobre una evaluacion independiente; ademas, la metrica figura como no verificada.
- El entrenamiento usa batch size de 4, 10 epocas y semilla 42, lo que reduce la robustez estadistica de los resultados.
- Riesgo de sobreajuste al dominio musical de GTZAN (10 generos, fragmentos de 30 segundos) y baja generalizacion a otros generos o a audio real no musical.
- No se documentan sesgos concretos, pero al derivar de AudioSet y GTZAN puede heredar sesgos de representacion de generos y estilos.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endorsement; aun asi, conviene verificar la licencia del modelo base y del dataset GTZAN antes de produccion.
- No soporta texto, vision ni interacciones conversacionales; cualquier caso de uso debe limitarse a clasificacion de audio.
- No se documentan tecnicas de calibracion de confianza, por lo que el riesgo de predicciones erroneas con alta seguridad es relevante en produccion.
- El repositorio ocupa 3,4 GB, probablemente por artefactos de entrenamiento o versiones adicionales de pesos; conviene revisar los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/trijalsinghbabbar/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
