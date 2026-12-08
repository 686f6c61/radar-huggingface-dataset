# Smite79/H3-Longvideos

## Resumen

H3-Longvideos es un nodo personalizado para ComfyUI desarrollado por Smite79 que extiende las capacidades del modelo de generacion de video MiniMax-H3, permitiendo crear videos largos con audio sincronizado a partir de una historia escrita en parrafos. Cada parrafo se convierte en un plano que comienza en el ultimo fotograma del anterior, logrando continuidad visual y sonora a lo largo de toda la secuencia. El repositorio de Hugging Face actua como espejo del codigo fuente alojado en GitHub, y no contiene pesos de modelo (tamano del repo: 0.0 GB).

El nodo resuelve un problema concreto de los pipelines de generacion de video: la consistencia entre planos. Para ello incorpora verificacion de dialogo mediante Whisper large-v3-turbo, separacion de voces con HDemucs para eliminar balbuceos, gestion de memoria de personajes con imagenes de referencia y correccion de deriva de color entre planos. El modelo base subyacente es MiniMaxAI/MiniMax-H3, un modelo text-to-video de MiniMax que el nodo orquesta mediante los nodos core de ComfyUI (Load Diffusion Model, Load CLIP con encoder Qwen3-VL, VAE de video y VAE de audio).

Es relevante para desarrolladores que trabajan en generacion de video narrativo de larga duracion dentro de ComfyUI, ya que automatiza tareas de control de calidad (retakes por dialogo incorrecto, limpieza de fotogramas finales, estabilizacion cromatica) que de otro modo requeririan intervencion manual plano a plano. La licencia es GPL-3.0 y el proyecto se declara explicitamente como trabajo en progreso constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nodo de orquestacion para ComfyUI sobre el modelo MiniMax-H3 (text-to-video con audio) |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limitada por el encoder Qwen3-VL y el modelo H3) |
| Tipos de cuantizacion | no disponible (depende de los pesos H3 cargados por el usuario) |
| Idiomas soportados | en |
| Licencia | GPL-3.0 |
| Formato de pesos | no aplica (nodo de codigo); el modelo base se carga en el formato que soporte ComfyUI |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| FPS de salida | 24 |
| Dependencias descargadas automaticamente | Whisper large-v3-turbo (~1.6 GB), HDemucs (~330 MB) |
| Entradas opcionales | anchor, character_memory, picture_1 a picture_6, place_picture, first_frame |
| Salidas | images, audio, fps, frames, info, prompts |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: es un nodo personalizado de ComfyUI escrito en Python que compone y orquesta llamadas al modelo MiniMax-H3. La arquitectura del pipeline encadena el modelo de difusion H3 (cargado via Load Diffusion Model, con posibilidad de intercalar un Load LoRA solo de modelo), el encoder de texto Qwen3-VL configurado con tipo minimax, el VAE de video y el VAE de audio. Cada parrafo de la historia genera un plano cuya duracion se ajusta a lo que el parrafo necesita, con un limite configurable, y cada plano arranca sobre el ultimo fotograma del anterior para garantizar continuidad.

La innovacion tecnica principal esta en la capa de control de calidad post-generacion. Tras cada toma, Whisper large-v3-turbo transcribe el audio y lo compara con el guion: si falta una linea o es incorrecta, se regenera el plano; si aparecen palabras no guionizadas, solo se rehacen esos momentos (imagen y sonido juntos) conservando el audio original del resto del plano. Los balbuceos persistentes se eliminan mediante separacion de fuentes con HDemucs, que corre en CPU usando el torchaudio incluido en ComfyUI. Ademas, el nodo detecta el destello del fotograma de referencia al final de algunos planos de H3 y los recorta o regenera, y aplica una correccion de color y contraste de cada plano respecto al primero para evitar deriva cromatica en videos largos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generacion de video largo con audio sincronizado a partir de una historia escrita en parrafos.
- Un plano por parrafo, con duracion ajustada al contenido y limite configurable.
- Consistencia de personajes mediante imagenes de referencia (hasta seis) inyectadas en cada plano.
- Memoria de personajes: seguimiento de quien aparece en pantalla y que lleva puesto a lo largo de la narracion.
- Gestion de logos en prendas: una imagen puede actuar como logo de una prenda y mostrarse solo mientras esta se lleva.
- Separacion entre descripcion y dialogo: las lineas habladas se envian a H3 en su formato de dialogo propio, evitando que las descripciones se lean en voz alta.
- Verificacion automatica de dialogo con Whisper large-v3-turbo y retakes selectivos por linea o por momento.
- Eliminacion de balbuceos mediante separacion de voz con HDemucs.
- Correccion de fotogramas finales con destello de la imagen de referencia.
- Estabilizacion de color y contraste entre planos respecto al primer plano.
- Informe detallado por salida `info` con longitudes, reintentos y correcciones aplicadas por plano.
- Salida `prompts` con el prompt exacto enviado a H3 en cada plano.
- Etiquetas en corchetes para control de plano (por ejemplo, close-up o new shot) y marcas de duracion como `[6s]`.

## Casos de uso

- Produccion de cortometrajes narrativos: el usuario escribe la historia en parrafos y el nodo genera un video continuo con audio, manteniendo la identidad de los personajes gracias a las imagenes de referencia y la memoria de vestuario.
- Creacion de contenido serializado para redes: historias por capitulos donde la continuidad entre planos y la estabilidad cromatica son criticas en videos de varios minutos.
- Prototipado rapido de guiones: la salida `prompts` y la salida `info` permiten revisar que prompt recibio H3 en cada plano y cuantos reintentos necesito, util para iterar sobre el guion antes de una produccion final.
- Doblaje y verificacion de dialogo automatizada: Whisper comprueba cada toma contra el guion y regenera solo las lineas fallidas, lo que reduce el coste de produccion en escenas con mucho dialogo.
- Publicidad con productos o logos: la funcion de logos en prendas permite mostrar una marca solo mientras se lleva la prenda, util para integraciones de producto en video generado.
- Documentales o piezas educativas con narracion: el uso de `anchor` para describir el lugar y la luz mantiene coherencia de escenario entre planos, mientras el audio se genera y verifica de forma automatica.
- Investigacion en pipelines de video generativo: el nodo sirve como banco de pruebas para estudiar la consistencia entre planos, la deriva cromatica y la fidelidad de dialogo en modelos text-to-video con audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el nodo en si; depende enteramente de los pesos del modelo MiniMax-H3 cargados en ComfyUI (modelo de difusion, encoder Qwen3-VL, VAE de video y VAE de audio).
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base H3 condiciona los requisitos.
- Compatibilidad con GPU de consumo: no disponible; debe evaluarse segun la cuantizacion de los pesos H3 que se utilice.
- Almacenamiento adicional: Whisper large-v3-turbo (~1.6 GB) y HDemucs (~330 MB) se descargan en el primer arranque en `ComfyUI/models/H3-LongVideos`.
- CPU: HDemucs se ejecuta en CPU mediante torchaudio, por lo que se necesita un equipo con CPU suficiente para la separacion de fuentes durante los retakes.
- Opciones de despliegue: ComfyUI con soporte integrado de MiniMax H3; el nodo se instala en `ComfyUI/custom_nodes/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles; dependen del hardware y del modelo H3. El nodo anade coste por los retakes con Whisper y la separacion con HDemucs.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelo base | Audio | Consistencia entre planos | Licencia |
|---|---|---|---|---|---|
| H3-Longvideos (Smite79) | Nodo ComfyUI | MiniMax-H3 | Si, con verificacion Whisper | Si, via referencia y memoria de personajes | GPL-3.0 |
| MiniMax-H3 (uso directo) | Modelo text-to-video | MiniMax-H3 | Si | Limitada, sin orquestacion multi-plano | Segun MiniMaxAI |
| Nodos de video genericos en ComfyUI | Nodos ComfyUI | Varios (Wan, etc.) | Depende del modelo | No especifica | Variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto se declara explicitamente como trabajo en progreso constante; pueden aparecer fallos y cambios incompatibles entre versiones.
- El autor advierte que los modelos 10Eros/Sulphur3 son propensos al balbuceo y que usarlos con este nodo conlleva aceptar ese riesgo.
- El nodo depende de una version de ComfyUI con soporte integrado de MiniMax H3 y de los cuatro archivos del modelo base (difusion, encoder Qwen3-VL, VAE de video y VAE de audio).
- Si falla la descarga de Whisper, el nodo recurre a una verificacion de voz basada en tono, menos fiable; si falla HDemucs, los balbuceos que sobrevivan a los retakes permanecen en el video.
- La licencia GPL-3.0 impone obligaciones de copyleft sobre el codigo del nodo; el uso comercial del modelo base H3 depende de la licencia de MiniMaxAI, no cubierta por esta ficha.
- Idioma soportado declarado: solo ingles, lo que limita el uso con guiones en castellano u otros idiomas.
- Riesgo de alucinacion y balbuceo inherente al modelo generativo subyacente, mitigado pero no eliminado por los retakes.
- Las descripciones y acciones deben redactarse de forma que no se confundan con dialogo; el nodo separa lineas entre comillas dobles, pero un guion mal formateado puede provocar lecturas no deseadas.
- No se proporcionan datos de sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Smite79/H3-Longvideos
- Repositorio en GitHub: https://github.com/Smite79/MiniMax-H3-LongVideos
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Whisper large-v3-turbo: no disponible en la informacion proporcionada
- HDemucs (torchaudio): no disponible en la informacion proporcionada
