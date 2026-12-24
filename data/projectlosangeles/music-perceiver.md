# projectlosangeles/music-perceiver

## Resumen
Music Perceiver es un modelo experimental de generacion de musica simbolica (MIDI) desarrollado por Project Los Angeles (Tegridy Code 2026). Se presenta como un transformer musical basado en arquitectura Perceiver que incorpora dos rasgos distintivos: un "take-home artist style" (condicionamiento de estilo a partir de un artista) y una "recurrent song memory" (memoria recurrente para mantener coherencia a lo largo de la pieza). Resuelve el problema de la generacion simbolica de MIDI con coherencia estilistica y tematica, un area donde los transformers estandar suelen perder estructura en piezas largas.

El repositorio tiene un tamano de 0,3 GB, esta etiquetado como experimental y no declara metadatos de arquitectura en la model card. Su relevancia actual es acotada: se trata de una publicacion reciente (diciembre de 2026) con 0 descargas y 2 likes, orientada a la investigacion y experimentacion con generacion MIDI, no a produccion.

La model card es minima y no detalla parametros, longitud de contexto ni datos de entrenamiento, por lo que buena parte de las especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Perceiver (etiquetada como music-transformer); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la notebook asociada menciona un requisito de prefijo de al menos 1024 notas MIDI |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,3 GB; no se especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento
La model card describe el modelo como un "experimental music transformer" con arquitectura Perceiver, apuntando a generacion de musica simbolica a partir de MIDI. El Perceiver emplea atencion cruzada entre un conjunto reducido de latentes y las entradas de notas, lo que permite escalar a secuencias simbolicas largas con coste cuadratico reducido frente a un transformer denso. El modelo incorpora dos mecanismos propietarios declarados: condicionamiento de estilo por artista ("take-home artist style") y memoria recurrente de la cancion ("recurrent song memory"), no documentados tecnicamente en la informacion disponible.

Los datos de entrenamiento referencian el dataset `projectlosangeles/Annotated-MIDI-Songs`. No se dispone de numero de tokens, composicion del dataset, uso de RLHF/DPO ni detalles de preprocesado. La metrica declarada es accuracy. La notebook de Colab asociada indica que un MIDI de entrada debe contener al menos 1024 notas para rellenar el prefijo que exige el Perceiver, lo que sugiere un esquema de condicionamiento por prefijo seguido de generacion.

## Capacidades
- Generacion de musica simbolica en formato MIDI.
- Continuacion de una composicion MIDI existente a partir de un prompt.
- Condicionamiento de estilo por artista ("artist style").
- Memoria recurrente para mantener coherencia tematica a lo largo de la pieza.
- Generacion de nuevas composiciones sin prompt (en la demo Space se indica que el prompt MIDI es opcional).
- Capacidad multilingue: no documentada; el tag de idioma es en.
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento: no disponibles segun la informacion proporcionada.

## Casos de uso
- Composicion asistida de MIDI: el modelo puede generar una pieza simbolica completa o continuar un MIDI existente, util para productores que necesitan ideas base rapidas antes de arreglar en un DAW.
- Estilado por artista: el rasgo "take-home artist style" permite condicionar la generacion para aproximar caracteristicas de un interprete concreto, util en prototipado compositivo y estudios de imitacion estilistica.
- Generacion de fondos musicales para contenido: piezas MIDI exportables a piano roll o a sintetizadores, utiles para prototipos de audio para videojuegos o videos.
- Investigacion en generacion simbolica: el modelo sirve como linea base experimental para comparar estrategias de atencion Perceiver frente a transformers densos en tareas de modelado musical.
- Data augmentation para MIR: generacion de variaciones MIDI controladas para ampliar datasets de music information retrieval (transcripcion, analisis armonico, etc.).
- Exploracion educativa: la notebook de Colab permite estudiar el flujo completo de un modelo Perceiver en dominio musical sin infraestructura propia.
- Continuacion en vivo de ideas: la memoria recurrente del modelo facilitaria mantener tema y armonia cuando se alarga una pieza, reduciendo la deriva estructural tipica de modelos simbolicos cortos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara la metrica accuracy sin valor asociado ni comparativas.

## Requisitos de hardware
- VRAM para inferencia: no disponible; el repositorio pesa 0,3 GB, pero el numero de parametros no se declara y no se puede derivar con fiabilidad.
- GPU recomendadas: no disponibles. Dado el tamano del repositorio (0,3 GB), es plausible que quepa en GPU de consumo, pero no es un dato confirmado.
-back-end de despliegue: existe un Hugging Face Space (https://huggingface.co/spaces/projectlosangeles/Music-Perceiver) y una notebook de Colab ejecutable (github.com/asigalov61/Perceiver-Music-Transformer). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| music-perceiver (este) | no disponible (repo 0,3 GB) | no disponible (prefijo >= 1024 notas) | Perceiver + estilo por artista + memoria recurrente | Apache 2.0 | HF: projectlosangeles/music-perceiver |
| music-perceiver-v2 | no disponible | no disponible | Version posterior del mismo autor | no disponible en la informacion | HF: projectlosangeles/music-perceiver-v2 |
| PerceiverS | no disponible | no disponible | Perceiver multi-escala para musica simbolica (arXiv 2411.08307) | no disponible | Paper academico |

No se dispone de datos de parametros, benchmarks ni contexto para modelos comparables como Music Transformer o MusicGen en la informacion proporcionada, por lo que la comparativa queda limitada a los elementos anteriores.

## Limitaciones y advertencias
- Modelo marcado explicitamente como experimental por el autor; no recomendado para produccion sin validacion propia.
- Sin estadisticas de rendimiento ni benchmarks publicados (solo metrica accuracy sin valor), lo que impide estimar calidad objetiva.
- La model card no documenta arquitectura interna, parametros, contexto, dataset de entrenamiento ni proceso de alineacion.
- Requisito de prefijo de al menos 1024 notas MIDI en la tool asociada: prompts cortos pueden no funcionar o degradar la generacion.
- Idioma declarado: en; no se garantiza soporte multilingue en etiquetas o metadatos del dominio musical.
- Riesgo de reproduccion de material con estetica de artistas reales al condicionar por estilo: evaluar implicaciones legales antes de uso comercial.
- Con 0 descargas y 2 likes, la comunidad no ha validado el modelo; la reproducibilidad no esta probada.
- No se especifica formato de pesos ni opciones de cuantizacion, lo que complica el despliegue con herramientas estandar (vLLM, llama.cpp u Ollama).

## Enlaces
- Hugging Face (modelo): https://huggingface.co/projectlosangeles/music-perceiver
- Hugging Face (v2): https://huggingface.co/projectlosangeles/music-perceiver-v2
- Hugging Face Space (demo): https://huggingface.co/spaces/projectlosangeles/Music-Perceiver
- Notebook de Colab: https://colab.research.google.com/github/asigalov61/Perceiver-Music-Transformer/blob/main/Perceiver_Music_Transformer.ipynb
- Repositorio GitHub: https://github.com/asigalov61/Perceiver-Music-Transformer
- Dataset: https://huggingface.co/datasets/projectlosangeles/Annotated-MIDI-Songs
- Paper relacionado (PerceiverS): https://arxiv.org/html/2411.08307
