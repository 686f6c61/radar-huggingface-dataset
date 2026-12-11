# YukiHSun/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

El modelo `ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan`, publicado por el usuario YukiHSun, es un ajuste fino del Audio Spectrogram Transformer (AST) de MIT sobre el conjunto de datos GTZAN para clasificacion de generos musicales. El modelo base, `MIT/ast-finetuned-audioset-10-10-0.4593`, es un transformer de vision adaptado al dominio del audio que procesa espectrogramas como si fueran imagenes, y fue originalmente preentrenado en AudioSet. Este ajuste concreto especializa el modelo en la tarea de etiquetar fragmentos de audio con uno de los diez generos musicales clasicos de GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock).

Se trata de un modelo pequeno, con 86.196.490 parametros (unos 86 millones), lo que lo situa en la gama ligera y lo hace apto para inferencia en CPU o en GPUs de consumo. El repositorio ocupa aproximadamente 0,3 GB en formato safetensors. La licencia declarada es BSD-3-Clause, heredada del modelo base, lo que permite uso comercial con atribucion.

La relevancia de este modelo es practica y acotada: ofrece un punto de partida ya entrenado para clasificacion de generos musicales, con una exactitud declarada de 0,88 sobre el conjunto de evaluacion. No obstante, la model card esta generada automaticamente por el `Trainer` de Hugging Face y carece de documentacion sustantiva sobre datos, limitaciones o procedencia del ajuste, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer de vision aplicado a espectrogramas de audio |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de audio, no depende del idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Modelo base | MIT/ast-finetuned-audioset-10-10-0.4593 |
| Dataset de ajuste | marsyas/gtzan |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers 4.57.6 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AST (Audio Spectrogram Transformer), introducida por Gong et al. (2021), que aplica un transformer de vision puro sobre espectrogramas Mel de audio tratados como imagenes. El modelo base `MIT/ast-finetuned-audioset-10-10-0.4593` fue preentrenado en AudioSet y posteriormente ajustado para tareas de clasificacion de audio. Sobre esa base, YukiHSun realizo un segundo ajuste fino supervisado sobre el dataset GTZAN.

Los hiperparametros de entrenamiento declarados en la model card son: learning rate de 0,001, batch size de 8 (tanto en entrenamiento como en evaluacion), semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 60 epocas. El framework utilizado fue Transformers 4.57.6 con PyTorch 2.15.0+cpu y Datasets 3.6.0. No se documenta el numero de tokens de audio procesados, la composicion exacta del dataset ni si hubo tecnicas de regularizacion adicionales. Tampoco se especifica si se aplico data augmentation o si se congelaron capas durante el ajuste.

Cabe destacar que un learning rate de 0,001 es relativamente alto para ajuste fino de transformers, y que 60 epocas sobre GTZAN (que contiene 1.000 pistas de 30 segundos, 100 por genero) puede inducir sobreajuste. La exactitud reportada de 0,88 en evaluacion es plausible pero debe interpretarse con cautela dado que no se detalla la particion train/validation/test utilizada ni si se respeto la particion estandar de GTZAN (que tiene problemas conocidos de fuga de datos por repeticiones y artistas compartidos entre splits).

## Capacidades

- Clasificacion de audio en 10 generos musicales: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock.
- Procesamiento de espectrogramas Mel como entrada (formato propio de AST).
- Inferencia sobre fragmentos de audio de duracion compatible con el modelo base (tipicamente ventanas de 10 segundos).
- Compatible con el pipeline `audio-classification` de Transformers.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Etiquetado automatico de bibliotecas musicales: el modelo puede clasificar pistas en los diez generos de GTZAN para organizar catalogos, siempre que el genero objetivo encaje en esa taxonomia cerrada y el audio se asemeje a la distribucion de GTZAN.

- Prototipado de sistemas de recomendacion musical: sirve como extractor de etiquetas de genero en una primera fase de un recomendador, combinado con otras senales (embeddings, metadatos) para producir recomendaciones.

- Filtrado y moderacion de contenido en plataformas de audio: permite detectar generos concretos para aplicar politicas (por ejemplo, separar contenido infantil o identificar musica explicita por genero) en pipelines de ingest.

- Investigacion academica en MIR (Music Information Retrieval): util como baseline reproducible para comparar con otros clasificadores de genero, dado que parte de un modelo publico y un dataset estandar.

- Analisis de catalogos para sellos discograficos y agregadores: clasificacion masiva de envios de artistas para enrutamiento editorial o verificacion de metadatos declarados.

- Educacion y demos: ejemplo didactico de ajuste fino de un transformer de audio, util en cursos de deep learning aplicado a audio, por su tamano reducido y su licencia permisiva.

- Integracion en aplicaciones de DJ o curacion musical: clasificacion en tiempo casi real de fragmentos para agrupar por genero en sesiones o playlists automaticas, siempre que se asuma la latencia de un modelo de 86M de parametros.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion (datos proporcionados por el autor, sin particion detallada):

| Metrica | Valor |
|---|---|
| eval_loss | 0,4601 |
| eval_accuracy | 0,88 |
| eval_runtime (s) | 30,6294 |
| eval_samples_per_second | 3,265 |
| eval_steps_per_second | 0,424 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican; para audio no se aportan comparaciones con otros clasificadores de genero). El model-index del autor esta vacio (`results: []`), por lo que no hay benchmarks adicionales verificables.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB solo para pesos (86M parametros x 4 bytes), mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- VRAM estimada en FP16/BF16: aproximadamente 0,17 GB para pesos, mas activaciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas GPU y se desaprovecharan.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1650, RTX 3050, etc.).
- Tambien es viable en CPU: el autor entreno y evaluo con PyTorch 2.15.0+cpu, lo que confirma que la inferencia en CPU es factible.
- Opciones de despliegue: pipeline `audio-classification` de Transformers, TorchServe, o exportacion a ONNX para optimizacion. No hay variantes GGUF publicadas para llama.cpp/Ollama (no aplica a este tipo de modelo).
- Throughput declarado en evaluacion: 3,265 muestras por segundo en el entorno del autor (CPU), lo que da una latencia aproximada de 0,3 s por muestra en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YukiHSun/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan | 86,2 M | Clasificacion de genero musical (10 clases) | no disponible | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 (base) | ~86 M | Clasificacion de audio general (AudioSet, 527 clases) | no disponible | BSD-3-Clause | Hugging Face |
| Modelos tipo CNN sobre GTZAN (referencias academicas) | variable (1-10 M) | Clasificacion de genero musical | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La comparacion con el modelo base es cualitativa: el ajuste especializa el modelo en 10 clases de genero a costa de perder la cobertura de 527 clases de AudioSet.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta la procedencia del ajuste, la particion de datos ni posibles fugas de informacion. La exactitud de 0,88 debe tomarse como dato no verificado independientemente.
- GTZAN tiene problemas conocidos de fuga de datos (repeticiones, artistas compartidos entre splits) que pueden inflar la exactitud reportada.
- El modelo solo clasifica 10 generos; no cubre subgeneros, generos contemporaneos ni musicas no occidentales.
- Riesgo de sobreajuste por 60 epocas con learning rate 0,001 sobre un dataset de solo 1.000 pistas.
- No hay informacion sobre sesgos: el dataset GTZAN esta sesgado hacia musica occidental de las decadas de 1990-2000.
- No se documentan limitaciones de contexto ni de idioma porque la tarea no es textual.
- Licencia BSD-3-Clause: permite uso comercial con atribucion, pero conviene verificar la licencia del modelo base y del dataset GTZAN (que tiene sus propios terminos de uso).
- El modelo no es adecuado para tareas generativas, de razonamiento ni de texto.
- No se han publicado variantes cuantizadas ni optimizadas, lo que limita opciones de despliegue en entornos muy restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
- Paper original de AST (Gong et al., 2021): https://arxiv.org/abs/2104.01778
