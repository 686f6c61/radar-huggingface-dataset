# SoundOfAILabs/MuSymJEPA

## Resumen

MuSymJEPA es un modelo de representacion auto-supervisada para musica simbolica desarrollado por SoundOfAILabs (Sound of AI Lab Open Science). Aplica el paradigma JEPA (Joint Embedding Predictive Architecture) a piano-rolls binarios extraidos de ficheros MusicXML/MXL, con el objetivo de aprender representaciones latentes de partituras sin necesidad de etiquetas. Se publican dos checkpoints que comparten arquitectura y solo difieren en la forma de agrupar los tokens de patch en una jerarquia musical de tres niveles.

El modelo no genera texto ni audio: es un codificador que produce embeddings por patch (hasta 176 tokens de 384 dimensiones por ventana de 256 pasos de semicorchea) y un embedding global por pieza. Es relevante para tareas de MIR (Music Information Retrieval) simbolico como clasificacion de emocion, tonalidad, acordes o estilo, donde el preentrenamiento auto-supervisado evita depender de datasets etiquetados de gran tamano.

Cada checkpoint ocupa unos 410 MB en disco y contiene el codificador de contexto, el predictor y el codificador objetivo EMA, ademas del estado del optimizador. Solo el codificador objetivo (29,4 M de parametros en total, 14,3 M de codificador) es necesario en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA jerarquico sobre transformer (dos variantes: register_first y phrase_first) |
| Parametros totales | 29,4 M (codificador 14,3 M + predictor 15,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 256 pasos de semicorchea sobre piano-roll de 88 pitches (A0-C8) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no disponible (entrada simbolica, no textual) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch Lightning (.ckpt) |

## Arquitectura y entrenamiento

MuSymJEPA se basa en el marco JEPA: un codificador de contexto y un codificador objetivo (EMA, media exponencial de pesos) procesan vistas enmascaradas de la misma entrada, y un predictor intenta predecir las representaciones latentes del objetivo en las regiones enmascaradas. La entrada es un tensor binario de forma (B, 1, 88, 256), donde 88 corresponde a las notas del piano y 256 a pasos de semicorchea.

La innovacion principal es la jerarquia de agrupacion de patches, que se aplica tras dividir la entrada en patches de 8x16 (88 pitches x 256 pasos). En `register_first`, las barras dentro de una banda de pitch se agrupan en frases y despues cada banda colapsa en un token resumen de registro, manteniendo las bandas separadas en todos los niveles. En `phrase_first`, primero se agrupa la ventana de barra en un token de frase entre registros y despues se coarsena solo en el tiempo. El resultado son 176 tokens de 384 dimensiones por ventana.

Los checkpoints incluyen el estado completo de entrenamiento (optimizador y scheduler de learning rate), lo que permite reanudar el entrenamiento. Los detalles de datos de entrenamiento, numero de tokens vistos o uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Extraccion de representaciones latentes de musica simbolica: embeddings por patch (176 x 384) y embedding global por pieza (media de tokens, 384 dimensiones).
- Clasificacion de tareas MIR simbolicas: emocion (EMOPIA), genero/estilo (TopMAGD), tonalidad (Key), acordes (Chord) y fundamental (Root).
- Analisis armonico: el checkpoint `register_first` destaca en tareas de armonia (chord, root, key).
- Analisis de estructura y clasificacion: el checkpoint `phrase_first` destaca en tareas de clasificacion (CIPI, EMOPIA, TopMAGD, Humdrum).
- Entrada basada en piano-roll binario derivado de MusicXML/MXL; no procesa audio ni texto.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM; es un modelo de representacion.
- Capacidades multilingues no aplicables (entrada simbolica musical, no textual).
- No dispone de modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Clasificacion de emocion musical: usar el embedding global (media de los 176 tokens) como caracteristica de entrada a un clasificador lineal o MLP entrenado sobre EMOPIA; el modelo obtuvo 0,625 de accuracy y 0,616 de F1 en esta tarea con `phrase_first`, frente a 0,250 de azar.
- Analisis armonico y deteccion de acordes: extraer embeddings por patch y aplicar una cabeza de clasificacion para Chord (0,508 de accuracy con `register_first`) y Root (0,610), util en herramientas de analisis de partituras y educacion musical.
- Estimacion de tonalidad: usar el embedding global para predecir la tonalidad de una pieza (0,779 de accuracy y 0,832 ponderado con `register_first`), aplicable en sistemas de recomendacion musical y organizacion de bibliotecas.
- Clasificacion de estilo o genero simbolico: emplear los embeddings para TopMAGD (0,394 de accuracy con `phrase_first`, frente a 0,077 de azar) en catalogacion automatica de corpus de partituras.
- Recuperacion de musica simbolica por similitud: indexar los embeddings globales de 384 dimensiones de un corpus MusicXML para busqueda por vecino mas cercano en sistemas de recomendacion o descubrimiento de repertorio.
- Investigacion en MIR simbolico: servir como backbone congelado para fine-tuning en tareas downstream con pocos datos etiquetados, aprovechando el preentrenamiento auto-supervisado y la licencia MIT.
- Analisis de estructura musical: usar las representaciones jerarquicas (frases y registros) para segmentacion o deteccion de secciones en partituras, aprovechando la agrupacion en tres niveles del codificador.

## Benchmarks y rendimiento

Evaluados con BenchMIR (frame-mode para POP909, song-mode con embeddings mean-pooled para el resto). Azar = linea base de adivinacion aleatoria segun el numero de clases de cada tarea.

| Modelo | Params (M) | CIPI (acc/bal-w1) | EMOPIA (acc/F1) | TopMAGD (acc/bal) | Humdrum (acc/macro-F1) | Chord (acc/mirex) | Root (acc) | Key (acc/wtd) |
|---|---|---|---|---|---|---|---|---|
| Uniform chance | -- | .111/-- | .250/-- | .077/-- | .050/-- | .009/-- | .077 | .038/-- |
| register_first | 29.4 | .270/.620 | .591/.590 | .343/.223 | .583/.570 | .508/.582 | .610 | .779/.832 |
| phrase_first | 29.4 | .281/.667 | .625/.616 | .394/.217 | .603/.589 | .486/.551 | .581 | .740/.803 |

`register_first` lidera en tareas de armonia (chord, root, key); `phrase_first` lidera en tareas de clasificacion (CIPI, EMOPIA, TopMAGD, Humdrum).

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador objetivo tiene 14,3 M de parametros; en fp32 ocupa unos 57 MB de pesos, y con un batch pequeno la inferencia cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU consumer de gama media ejecuta el modelo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo se carga con PyTorch y PyTorch Lightning mediante el script `load_pretrained.py` del repositorio de codigo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un codificador de representaciones).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas con modelos alternativos en la informacion proporcionada. Los benchmarks publicados solo comparan las dos variantes internas (`register_first` y `phrase_first`) frente a una linea base de azar uniforme. No se indican modelos comparables de la misma categoria (codificadores auto-supervisados de musica simbolica) ni sus metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus de musica simbolica, heredara los sesgos de estilo y repertorio de dichos datos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el modelo produce embeddings, no contenido generativo. El riesgo reside en clasificaciones erroneas en tareas downstream.
- Limitaciones de contexto: la ventana de entrada es de 256 pasos de semicorchea (88 pitches); piezas mas largas deben trocearse en ventanas o rellenarse con ceros, lo que puede perder contexto global.
- Limitaciones de idioma: no aplica (entrada simbolica musical, no textual).
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales documentadas.
- Caveats para produccion: los checkpoints son completos de entrenamiento (incluyen optimizador y scheduler), por lo que hay que extraer solo las claves con prefijo `target_encoder.` para inferencia; cada checkpoint requiere su gin config correspondiente del repositorio de codigo; el modelo es un codificador, no un sistema de generacion musical; no se documentan datos de entrenamiento ni evaluaciones fuera de BenchMIR.

## Enlaces

- Hugging Face: https://huggingface.co/SoundOfAILabs/MuSymJEPA
- Repositorio de codigo: https://github.com/Sound-of-AI-Lab-Open-Science/MuSymJEPA
- Licencia MIT: https://huggingface.co/SoundOfAILabs/MuSymJEPA/blob/main/LICENSE
