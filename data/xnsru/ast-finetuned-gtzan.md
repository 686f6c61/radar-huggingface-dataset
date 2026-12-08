# xnsru/ast-finetuned-gtzan

## Resumen

ast-finetuned-gtzan es un modelo de clasificacion de audio basado en la arquitectura Audio Spectrogram Transformer (AST), afinado para la tarea de clasificacion de generos musicales sobre el conjunto de datos GTZAN. Lo publica el usuario xnsru como parte del ejercicio practico de la unidad 4 del Hugging Face Audio Course, partiendo del modelo MIT/ast-finetuned-audioset-10-10-0.4593, que a su vez fue preentrenado sobre AudioSet.

El modelo resuelve un problema acotado y bien definido: dada una muestra de audio musical, asignarla a una de las diez categorias de genero de GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock). No es un modelo generativo ni conversacional; es un clasificador discriminativo de 86,2 millones de parametros que emite una distribucion de probabilidad sobre las clases de genero.

Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo canonico de fine-tuning de AST para clasificacion de audio con la libreria transformers, y como punto de partida reproducible para experimentos de clasificacion musical. El repositorio ocupa 0,3 GB en formato safetensors y declara una precision del 93 % sobre el split de test de GTZAN, aunque con las cautelas habituales de este conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada por la ventana de espectrograma de AST, no documentada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card; en la practica el modelo clasifica audio, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | audio-classification |
| Modelo base | MIT/ast-finetuned-audioset-10-10-0.4593 |
| Dataset de ajuste | marsyas/gtzan |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Audio Spectrogram Transformer, un transformer puro sin convoluciones que opera sobre parches de un espectrograma mel. El espectrograma de entrada se divide en parches solapados que se proyectan a embeddings, se les anade codificacion posicional y se procesan mediante capas de atencion estandar para producir una representacion global del audio, que se usa para la clasificacion. Esta aproximacion traslada el paradigma de Vision Transformer al dominio acustico.

El entrenamiento se realizo en dos fases: un preentrenamiento del modelo base sobre AudioSet (etiquetado debil, miles de clases de eventos sonoros) y un ajuste fino supervisado sobre GTZAN para las diez clases de genero musical. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset de ajuste, hiperparametros de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea discriminativa). Tampoco documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de audio musical en diez generos de GTZAN: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock.
- Extraccion de representaciones acusticas globales a partir de espectrogramas mel mediante atencion.
- Salida de distribucion de probabilidad sobre las clases, apta para umbrales y analisis de confianza.
- Ajuste fino adicional sobre otros conjuntos de etiquetas de audio, dado que hereda el preentrenamiento de AudioSet.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, codigo ni matematicas.
- No dispone de modo de razonamiento explicito ni capacidades de vision, audio generativo o habla.

## Casos de uso

- Clasificacion automatica de genero musical en bibliotecas y catalogos: el modelo recibe un fragmento de audio y devuelve la etiqueta de genero con su probabilidad, util para etiquetado masivo de colecciones musicales.
- Organizacion y enriquecimiento de metadatos en plataformas de streaming o archivos personales: asignar genero a pistas sin metadatos para mejorar busquedas y recomendaciones basicas.
- Filtrado previo en pipelines de recomendacion musical: usar la salida probabilistica como caracteristica adicional en un sistema de ranking o similitud.
- Docencia y formacion en audio con transformers: ejemplo reproducible de fine-tuning de AST que ilustra el flujo completo de preprocesado de espectrogramas, ajuste y evaluacion.
- Prototipado rapido de clasificadores de audio: servir de punto de partida para ajustar el modelo a taxonomias propias (por ejemplo, subgeneros o estados de animo) mediante fine-tuning adicional.
- Investigacion en MIR (Music Information Retrieval): linea base para comparar tecnicas de clasificacion de genero o para estudiar el comportamiento de AST frente a CNN sobre GTZAN.
- Moderacion o curaduria de contenido musical en entornos controlados: detectar generos concretos para aplicar reglas de negocio, siempre con supervision humana dada la precision limitada del conjunto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Tarea | Split | Metrica | Valor |
|---|---|---|---|---|
| GTZAN | Audio Classification | test | Accuracy | 0,93 |
| GTZAN | Audio Classification | evaluacion | Loss | 0,4696 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,35 GB solo para pesos, mas activaciones y buffers de espectrograma; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16 el peso del modelo ronda los 0,17 GB, lo que reduce aun mas los requisitos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer y en entornos sin GPU dedicada; es un modelo ligero de 86 millones de parametros.
- Opciones de despliegue: transformers con PyTorch, pipeline de audio-classification, exportacion a ONNX, y servidores de inferencia compatibles con transformers (por ejemplo, endpoints compatibles indicados en las etiquetas del repositorio). No se documenta soporte GGUF ni llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano del lote de espectrogramas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ast-finetuned-gtzan (este) | AST | 86,2 M | espectrograma mel (ventana no documentada) | apache-2.0 | Hugging Face, 0 descargas |
| MIT/ast-finetuned-audioset-10-10-0.4593 | AST | no disponible en la informacion | espectrograma mel | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas CNN para GTZAN (por ejemplo, variantes tipo Musicnn o CNN mel) | CNN | no disponible | espectrograma mel | variable | Hugging Face / repositorios academicos |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a otras alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- GTZAN es un conjunto de datos pequeno y con problemas conocidos de duplicados, fugas entre splits y etiquetas ruidosas; la precision del 93 % debe interpretarse con cautela y no como rendimiento en produccion.
- El modelo solo reconoce las diez clases de GTZAN; cualquier audio fuera de esa taxonomia se forzara a una de ellas, generando predicciones erroneas con alta confianza.
- Riesgo de sobreajuste al dominio de GTZAN: fragmentos de 30 segundos de grabaciones antiguas y estilos homogeneos; el rendimiento puede degradarse en musica moderna, produccion electronica o grabaciones de baja calidad.
- Sesgo de genero y epoca: la definicion de generos de GTZAN es limitada y occidental; el modelo no representa subgeneros, fusiones ni tradiciones musicales no incluidas.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de texto, codigo o dialogo.
- La etiqueta de idioma "en" de la model card no implica capacidades linguisticas; el modelo procesa audio, no texto.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones del dataset GTZAN para usos derivados.
- Sin descargas ni validacion comunitaria (0 descargas, 0 likes en el momento de la consulta); no hay evidencia externa de robustez.
- No se documentan cuantizaciones oficiales ni optimizaciones de despliegue; el rendimiento en entornos de produccion debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xnsru/ast-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
- Hugging Face Audio Course (unidad 4): https://huggingface.co/learn/audio-course
- Paper original de AST (referencia de la arquitectura): no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
