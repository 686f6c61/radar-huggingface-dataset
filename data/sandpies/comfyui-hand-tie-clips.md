# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

ComfyUI-Hand-Tie-Clips es un conjunto de nodos personalizados (custom nodes) para ComfyUI, desarrollado por el usuario sandpies, que actúa como estudio multi-plano para el modelo de generación de vídeo MiniMax H3. No es un modelo de lenguaje ni un modelo de pesos en sí: es una capa de orquestación, interfaz y caché que permite encadenar múltiples generaciones de vídeo (text-to-video e image-to-video) de forma coherente, con control de referencias, línea temporal y reutilización de resultados.

El repositorio ocupa 0,3 GB e incluye flujos de trabajo, scripts de descarga de checkpoints y una interfaz web de demostración. Su propuesta diferencial es un "Control Room" con pestañas para guion, referencias, línea temporal, audio, extensión de clips y anuncios editoriales, todo ello apoyado en una caché sin pérdidas por salto que permite regenerar un único plano sin repetir el resto de la cadena.

Es relevante para desarrolladores e investigadores que trabajan con generación de vídeo en local, porque resuelve el problema de la consistencia entre planos y la gestión de referencias (hasta 9 imágenes fijas con etiquetas `@tag`) sin salir de ComfyUI, y porque la licencia MIT facilita su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal propio; es un conjunto de nodos para ComfyUI que orquesta el modelo MiniMax H3 (arquitectura del modelo subyacente: no disponible) |
| Parametros totales | No disponible (los parámetros pertenecen al checkpoint MiniMax H3 que el usuario debe aportar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (referida a vídeo: planos de 5 a 15 s por salto, cadenas de hasta 2 min o más en los ejemplos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la model card; la interfaz está en inglés |
| Licencia | MIT |
| Formato de pesos | No aplica al repositorio (contiene workflows JSON, scripts Python y documentación; los pesos se descargan aparte mediante `htc_fetch.py`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo de red neuronal. Su arquitectura es la de un plugin de ComfyUI escrito en Python que expone nodos personalizados y una interfaz de control ("Control Room") con pestañas: Script, Refs, Timeline, Media, Write, Swap, Extend, Standard, Editorial y Downloads. La cadena de generación se apoya en el modelo MiniMax H3 (checkpoint `ref2va`), un codificador de texto y VAEs que el usuario debe apuntar desde los nodos de carga del flujo de trabajo `HandTieClips_Starter.json`.

Las innovaciones técnicas destacables son de ingeniería de orquestación, no de entrenamiento: una caché sin pérdidas por salto ("lossless per-hop cache") que permite relanzar un único plano manteniendo el resto; un sistema de referencias con hasta 9 imágenes fijas etiquetadas con `@tags`, números de sujeto, topes de megapíxeles por foto y programaciones por salto; soporte de `motion_context` con cortes `restart` para montar vídeos musicales cortados al ritmo; y una función de extensión que continúa un clip a partir de sus últimos fotogramas y su audio. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO, porque el repositorio no entrena modelos.

## Capacidades

- Generación de vídeo texto-a-vídeo e imagen-a-vídeo mediante el modelo MiniMax H3 orquestado desde ComfyUI.
- Cadenas multi-plano con tarjetas de plano ("shot cards") de 5 a 15 s por salto, con control de cámara, encuadre, ritmo y tipo de unión entre planos.
- Gestión de referencias visuales: hasta 9 imágenes fijas en el nodo, etiquetas `@tag`, números de sujeto y programaciones por salto.
- Línea temporal con inspección de fotogramas de unión, bloqueo de planos válidos y regeneración individual de un plano desde caché sin pérdidas.
- Soporte de audio: fotograma inicial, hasta 3 vídeos de referencia, 3 clips de voz, lecho musical con atenuación y archivo de audio maestro para fijar el sincronismo labial.
- Intercambio de personaje o cabeza en un solo plano (`replace_person`, `head_swap`, `face_only`, `keep_person`) con LoRAs de intercambio cargados automáticamente.
- Extensión de clips: continuar un vídeo desde sus últimos fotogramas y su sonido, devolviendo fuente más saltos nuevos.
- Generación de anuncios editoriales de 15 o 20 s con cortes al ritmo, tipografía de gran tamaño, 8 paletas, 3 a 12 cortes entre 50 diseños y 12 preajustes de spot.
- Borrador de guiones mediante un LLM local compatible con la API de OpenAI (pestaña Write, marcada como WIP).
- Interfaz web de demostración ejecutable en navegador.
- No se documentan capacidades de razonamiento, código, matemáticas, tool calling ni agentes conversacionales, ajenas al propósito del repositorio.

## Casos de uso

- Vídeo musical de una sola toma: el ejemplo incluido muestra un vídeo de 2:03 sin cortes con la canción bloqueada, usando la cadena de saltos y el audio maestro para mantener el sincronismo. Es adecuado porque la caché por salto permite iterar planos concretos sin regenerar el conjunto.
- Vídeo musical cortado al ritmo: el ejemplo de 2:14 emplea `motion_context` con cortes `restart` para alinear los cambios de plano con la música; útil para productoras que montan piezas musicales con muchos cortes.
- Anuncio editorial de 20 s: la pestaña Editorial convierte 1 a 3 fotos en un spot con cortes al ritmo y tipografía grande en formatos 3:4, 9:16 y 16:9; encaja en publicidad de redes sociales donde se necesita variantes rápidas por formato.
- Selfie caminando de larga duración: el ejemplo de 65 s en una toma con reescalado a 2 MP demuestra la extensión de clips a partir de los últimos fotogramas, útil para contenido de creadores que graban planos continuos.
- Intercambio de personaje en postproducción: la pestaña Swap sustituye un personaje o una cabeza en un plano concreto usando el movimiento y el audio de un vídeo de referencia, lo que permite corregir un plano sin rehacer toda la secuencia.
- Publicación de flujos reproducibles en un estudio: al ser nodos de ComfyUI con licencia MIT, un equipo puede versionar los workflows JSON y los scripts de descarga en su propio repositorio y compartirlos entre estaciones de trabajo.
- Exploración de prompts de vídeo: la pestaña Standard (SandTie Scribe) ofrece un entorno de generación única con 19 controles, Reference Bible y sincronización de tiempos, adecuado para investigar cómo afectan los prompts a la coherencia entre planos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del checkpoint MiniMax H3, el codificador de texto y los VAEs que el usuario aporte, no del repositorio de nodos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la pestaña Editorial incluye un modo "Instant Deck" que no requiere GPU, pero el resto de funciones depende del modelo subyacente.
- Opciones de despliegue: ComfyUI (requisito), con instalación mediante `git clone` en `ComfyUI/custom_nodes`; la cadena principal no necesita paquetes pip, aunque algunas funciones opcionales sí. Descarga de archivos mediante la pestaña Downloads o `python htc_fetch.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| ComfyUI-Hand-Tie-Clips | Nodos para ComfyUI sobre MiniMax H3 | MIT | Estudio multi-plano con caché por salto, referencias y línea temporal | Hugging Face y GitHub |
| ComfyUI base | Interfaz de nodos | GPL-3.0 (según proyecto ComfyUI) | Orquestación genérica de modelos de difusión | GitHub |
| Flujos de vídeo estándar de ComfyUI | Workflows JSON | Variable según autor | Generación de vídeo plano a plano sin caché por salto | Comunidad |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas concretas, porque el repositorio no publica métricas y el modelo subyacente (MiniMax H3) no se detalla en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de pesos: requiere que el usuario aporte el checkpoint MiniMax H3 `ref2va`, el codificador de texto y los VAEs; sin ellos los nodos no generan nada.
- La pestaña Write (borrador de guiones con LLM local) está marcada como WIP y el propio autor advierte de que es una ayuda de redacción que debe revisarse antes de renderizar.
- La información sobre idiomas soportados no está disponible; la interfaz y la documentación están en inglés.
- No se documentan sesgos conocidos ni tasas de alucinación, al no tratarse de un modelo de lenguaje.
- La licencia MIT del repositorio no cubre necesariamente los pesos de MiniMax H3 ni los LoRAs de intercambio, cuyas condiciones deben verificarse por separado antes de uso comercial.
- El tamaño del repositorio (0,3 GB) no incluye los checkpoints, que se descargan aparte y pueden requerir mucho más espacio y VRAM.
- Algunas funciones opcionales necesitan paquetes pip adicionales; la cadena principal funciona sin ellos.
- Los ejemplos de vídeo y los flujos están orientados a ComfyUI; integrarlos en otros entornos exige adaptar los nodos.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Repositorio GitHub: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Demo en navegador: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Guía de prompting: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/PROMPTING.md
- Documentación de modelos: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/docs/MODELS.md
- Registro de cambios: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/CHANGELOG.md
- Vídeo de ejemplo (vídeo musical de una toma): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-mv-walk-me-through-the-night.mp4
- Vídeo de ejemplo (vídeo musical con cortes): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/kyo-finale-nukero-mv.mp4
- Vídeo de ejemplo (anuncio editorial de 20 s): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/editorial-ad-20s.mp4
- Vídeo de ejemplo (selfie caminando de 65 s): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-walking-selfie-65s.mp4
