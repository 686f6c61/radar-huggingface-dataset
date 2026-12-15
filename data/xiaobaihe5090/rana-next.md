# Xiaobaihe5090/rana-next

## Resumen

Rana-Next Preview 1 es un modelo de deteccion de onsets (inicios de nota) orientado a la generacion de mapas para juegos de ritmo, desarrollado por el usuario Xiaobaihe5090. El modelo recibe caracteristicas de audio precalculadas y devuelve una probabilidad por cada posicion candidata de la rejilla de 48 ticks, condicionada a un parametro de dificultad normalizado. Su proposito es acelerar la creacion de borradores de charts (MIDI o JSON) que despues se refinan manualmente.

La version publicada corresponde a R20, paso 14.000, con aproximadamente 42,9 millones de parametros y pesos en safetensors bajo licencia Apache 2.0. El repositorio incluye ademas un paquete de escritorio multiplataforma (Windows x64, macOS Apple Silicon y Linux) con preprocesado de audio, separacion de fuentes, BPM automatico e inferencia local. Segun la model card, el modelo mejora de forma sustancial respecto a su predecesor v2 D0 75K en la metrica Exact F1 sobre el conjunto de regresion Current40.

El interes practico reside en la combinacion de un modelo pequeno (apto para GPU de consumo de 8 GB) con un pipeline de audio completo que funciona en local, sin servicios en la nube, y con una mejora declarada de 32,60 puntos porcentuales en Exact F1 frente a la version anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada) |
| Parametros totales | 42.905.403 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio: hasta 1378 frames a 44100/512 Hz en features nativas v2; 2T frames a 44100/256 Hz en features fast) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | Apache 2.0 (componentes de terceros con condiciones propias; SW6 y Mega53 pendientes de verificacion) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion, etc.). Lo que si se documenta es el contrato de entrada: dos vistas de caracteristicas de audio alineadas temporalmente, una lenta (`slow`, forma [T, 9, 258], hasta 1378 frames a 44100/512 Hz) y otra rapida (`fast`, forma [2T, 9, 48] a 44100/256 Hz), mas un vector `present` de nueve booleanos que indica las vistas disponibles y una lista `beats` con entre 2 y 97 fronteras de pulso en segundos. Las nueve vistas corresponden a mezcla, bateria, bajo, otros, voces, guitarra, piano SW, teclas Mega y sintetizador Mega.

La salida es una probabilidad por cada una de las 12 posiciones candidatas de una rejilla de 48 ticks por pulso, con un umbral de seleccion por defecto de 0,5. El parametro de dificultad es un strain temporal normalizado entre 0 y 1, no un nivel de juego. La model card indica que los pesos no han cambiado respecto al paso 14.000 de R20 y cita una revision de codigo del encoder y decoder (`d80a2e2c181105edbd07086ad0f1387519e6fc20`), pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de onsets sobre audio musical con rejilla de 48 ticks por pulso y 12 posiciones candidatas por pulso.
- Condicionamiento por dificultad mediante un parametro continuo de strain temporal normalizado (0 a 1).
- Funcionamiento con nueve vistas de audio separadas por fuente (mezcla, bateria, bajo, otros, voces, guitarra, piano, teclas y sintetizador).
- Inferencia local en CPU o GPU; el ejemplo de Python del repositorio usa `device="cpu"`.
- Pipeline de escritorio con BPM automatico, separacion de fuentes y cache de analisis para reajustar la dificultad sin repetir la separacion.
- Exportacion de resultados a MIDI o JSON.
- Soporte de `first_bar_index` para alinear el primer pulso dentro de un compas de cuatro tiempos.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Creacion de borradores de charts para juegos de ritmo: el modelo genera un esqueleto de notas a partir de una cancion y una dificultad; el autor ajusta despues la disposicion de teclas, los holds y el feel. Es adecuado porque el modelo esta entrenado especificamente sobre rejillas de 48 ticks y datos de Bandori, PJSK y osu!mania.
- Conversion rapida entre dificultades: gracias a la cache de separacion de fuentes, cambiar la dificultad sobre una misma cancion tarda entre 1,9 y 2,2 segundos en una RTX 5050, lo que permite iterar sobre el resultado sin reanalizar el audio.
- Prototipado de contenido para comunidades de charts: un creador puede obtener en menos de un minuto un borrador para una cancion nueva y decidir si merece la pena trabajarla, reduciendo el coste inicial de transcripcion manual.
- Investigacion en transcripcion ritmica: el modelo sirve como linea base reproducible para experimentos de deteccion de onsets con condicionamiento de dificultad, con una metrica publicada (Exact F1 sobre Current40) y un contrato de entrada bien definido.
- Herramientas de analisis musical: al exponer probabilidades por posicion candidata, se puede integrar en utilidades que visualicen la densidad ritmica de una pista o comparen versiones de una misma cancion.
- Integracion en pipelines de audio offline: el contrato de entrada acepta caracteristicas precalculadas, de modo que un sistema externo puede alimentar ventanas alineadas y obtener predicciones sin depender del paquete de escritorio.
- Generacion de datos sinteticos para entrenar otros modelos de ritmo: las salidas MIDI/JSON pueden usarse como etiquetas debiles en conjuntos donde no hay anotaciones manuales.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Rana-Next Preview 1 con v2 D0 75K sobre el conjunto de regresion Current40 (Eval_v2.3 / EvalData_v2.3), con rejilla de pulso prealineada. La metrica es Exact F1: un punto de onset debe caer en la misma celda que la referencia, y tanto los falsos positivos como los falsos negativos penalizan.

| Fuente de chart | Canciones | v2 D0 75K | Rana-Next Preview 1 |
|---|---:|---:|---:|
| Bandori oficial | 8 | 88,28 % | 89,49 % |
| PJSK oficial | 8 | 78,85 % | 81,86 % |
| PJSK fan-made | 8 | 32,59 % | 80,52 % |
| osu!mania | 16 | 5,08 % | 83,33 % |
| Media ponderada igual de las cuatro categorias | 40 | 51,20 % | 83,80 % |

Ademas, restringiendo a las posiciones de subdivision correspondientes a notas de 12, 16, 24 y 32, el F1 combinado pasa de 18,06 % a 59,96 %. La model card advierte que las escalas de dificultad y los umbrales difieren entre versiones (D0 75K usa el umbral 0,06 y la entrada de dificultad antigua; R20 usa `generic_v26` mapeado a strain y umbral 0,5) y que estas cifras miden la posicion de los onsets, no la precision del BPM automatico ni la calidad de juego del chart resultante.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 42,9 millones de parametros, los pesos en fp32 ocupan aproximadamente 172 MB, por lo que la inferencia cabe con holgura en cualquier GPU de consumo; el cuello de botella real es el pipeline de separacion de fuentes del paquete de escritorio.
- GPU recomendadas: la model card cita pruebas en una RTX 5050 de 8 GB con CUDA. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- GPU de consumo: si, cabe en GPU de consumo; el ejemplo de Python del repositorio funciona incluso en CPU.
- Opciones de despliegue: paquete de escritorio para Windows x64 (1,17 GB), macOS Apple Silicon (1,12 GB) y Linux con codigo fuente y pesos (748 MB). Para el ejemplo de Python se requiere PyTorch, safetensors y NumPy. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: en una RTX 5050 de 8 GB, con cache vacia, 104 segundos de audio tardaron 44,9 segundos y 118 segundos de audio tardaron 42,9 segundos, incluyendo generacion de vista previa, MIDI y JSON. Cambiar la dificultad sobre la misma cancion tarda entre 1,9 y 2,2 segundos. Los tiempos no incluyen el arranque del programa ni la instalacion.
- Estado de plataformas: Windows probado con CUDA en RTX 5050; el flujo de instalacion inicial, Linux y AMD ROCm estan pendientes de verificacion en hardware real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (Exact F1, Current40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rana-Next Preview 1 (R20) | 42,9 M | hasta 1378 frames (44100/512 Hz) | 83,80 % (media de cuatro categorias) | Apache 2.0 (con avisos sobre terceros) | Hugging Face, paquetes de escritorio |
| Rana v2 D0 75K | no disponible | no disponible | 51,20 % (media de cuatro categorias) | no disponible | predecesor citado en la model card |
| Otros modelos de onset detection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de deteccion de onsets para juegos de ritmo con metricas publicadas.

## Limitaciones y advertencias

- El BPM automatico puede duplicarse o reducirse a la mitad; si el chart entero aparece desalineado, hay que revisar primero la deteccion de pulso.
- La salida es un esqueleto de onsets: la disposicion de teclas, los holds y el feel del chart requieren ajuste manual.
- El parametro de dificultad (0 a 100 en la interfaz) es un strain normalizado y no se corresponde con niveles de juego.
- La evaluacion se realizo sobre rejilla de pulso prealineada, por lo que las cifras de Exact F1 no reflejan la precision del pipeline completo con BPM automatico.
- Los umbrales y escalas de dificultad cambian entre versiones, lo que impide comparar resultados sin tener en cuenta la configuracion.
- La licencia Apache 2.0 cubre el codigo, la configuracion y los pesos R20, pero la redistribucion de los pesos SW6 y Mega53 esta pendiente de verificacion y FFmpeg impone requisitos GPL de disponibilidad de codigo fuente.
- El repositorio no incluye datos de canciones; el ejemplo de Python requiere caracteristicas precalculadas por el usuario y una cache W035 no puede pasarse directamente.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica, al no tratarse de un modelo de lenguaje.
- El flujo de instalacion inicial en Windows, el soporte en Linux y AMD ROCm no estaban verificados en hardware real en el momento de la publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xiaobaihe5090/rana-next
- Directorio de descargas y ficheros SHA-256: https://huggingface.co/Xiaobaihe5090/rana-next/tree/main/downloads
- Paquete Windows x64 (1,17 GB): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_1-windows-x64.zip?download=true
- Paquete macOS Apple Silicon (1,12 GB): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_1-macos-arm64.zip?download=true
- Paquete Linux con codigo fuente y pesos (748 MB): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_1-linux-source.zip?download=true
- Foro de discusiones del modelo: https://huggingface.co/Xiaobaihe5090/rana-next/discussions
- Licencia Apache 2.0: https://huggingface.co/Xiaobaihe5090/rana-next/blob/main/LICENSE
- Avisos de componentes de terceros: https://huggingface.co/Xiaobaihe5090/rana-next/blob/main/THIRD_PARTY_NOTICES.md
