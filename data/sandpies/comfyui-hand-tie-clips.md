# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

ComfyUI-Hand-Tie-Clips es un paquete de nodos personalizados (custom nodes) para ComfyUI, publicado por el usuario sandpies, que actúa como estudio multi-plano para el modelo de generación de vídeo MiniMax H3. No es un modelo de lenguaje ni un conjunto de pesos entrenados: es una capa de orquestación que añade a ComfyUI una interfaz de "Control Room" con pestañas para guion, referencias, línea de tiempo, audio, extensión de clips y edición por planos, orientada a producir vídeos de varios planos y larga duración a partir de checkpoints MiniMax H3 (ref2va/t2va) que el usuario debe aportar.

El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT. Su propuesta diferencial es la gestión de caché sin pérdidas por salto (hop) con retomas individuales, la posibilidad de generar planos largos en una sola toma, el encadenado de clips a partir de los últimos fotogramas y sonido de un vídeo fuente, y un flujo de intercambio de personaje o cabeza guiado por vídeo de referencia. La librería declarada es `minimax-h3` y el pipeline es `image-to-video`.

Es relevante ahora porque la generación de vídeo con modelos tipo MiniMax H3 produce clips cortos por generación, y este tipo de nodos resuelve el problema práctico de encadenar, retomar y montar esos clips en piezas coherentes de minutos de duración sin regenerar todo el material desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de nodos de ComfyUI; no es un modelo con pesos propios) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los saltos o hops se describen de 5 a 15 s por tarjeta de plano) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene 0,3 GB de código, documentación y medios de ejemplo; los checkpoints MiniMax H3 se cargan aparte) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red neuronal ni sobre entrenamiento: el repositorio no entrena ni publica un modelo generativo. Lo que implementa es un conjunto de nodos y una interfaz para ComfyUI que orquesta checkpoints MiniMax H3 (ref2va, t2va, I2VA/FL2VA/L2VA), un codificador de texto y VAEs que el usuario debe apuntar en los nodos de carga del flujo de trabajo.

Las innovaciones técnicas que documenta la model card son de tipo de sistema, no de modelo: caché sin pérdidas por salto con retomas individuales, generación de planos largos en una sola toma, encadenado de clips (`Extend`) a partir de los últimos fotogramas y el audio de un vídeo fuente, reemplazo de personaje o cabeza guiado por el movimiento y el audio de un vídeo de referencia (`replace_person`, `head_swap`, `face_only`, `keep_person`), reescalado a 2 MP, y un modo de edición de un tramo concreto de un plano ya generado (`Fix a part`) que requiere activar `cache_hops`. También incluye un "Master Audio File" que fija el lip sync a lo largo de toda la pieza y un nodo independiente SandTie PromptRig (H3) para construir prompts de una sola generación.

## Capacidades

- Orquestación de generación de vídeo texto-a-vídeo e imagen-a-vídeo mediante checkpoints MiniMax H3 cargados por el usuario.
- Guion multi-plano: tarjetas de plano (5-15 s) con cámara, encuadre, ritmo y tipo de unión, o modo `Simple` con un prompt H3 `ref2va`/`t2va` de seis campos pasado sin modificar.
- Referencias visuales: hasta 9 imágenes fijas en el propio nodo con etiquetas `@tag`, números de sujeto, límites de megapíxeles por foto, planificación por salto y voces por personaje.
- Línea de tiempo con inspección de fotogramas de unión, bloqueo de tomas válidas y regeneración de un solo plano mientras el resto se carga desde caché sin pérdidas.
- Encadenado de clips: a partir de un vídeo de entrada continúa desde sus últimos fotogramas y su sonido.
- Intercambio de personaje o cabeza guiado por vídeo de referencia, con sustitución de vestuario y carga automática de LoRAs de intercambio.
- Entrada de audio: fotograma inicial, hasta 3 vídeos de referencia, 3 clips de voz, música atenuada o archivo de audio maestro para bloquear el lip sync.
- Estudio editorial: de 1 a 3 fotos a un anuncio de 15 o 20 s con cortes al ritmo, tipografía de gran tamaño, 8 paletas o personalizada, de 3 a 12 cortes entre 50 maquetas y elección de idioma cantado.
- Borrador de guiones con un LLM local compatible con OpenAI (pestaña `Write`, marcada como WIP), incluyendo tarjetas de plano, ediciones de un salto y vídeos musicales sincronizados al compás.
- Conversión de vídeo a secuencia de planos y utilidades de prompt (Reference Bible, Eye Scan, tiempos ligados).

## Casos de uso

- Vídeos musicales de larga duración: la model card muestra piezas de 2:03 y 2:14 generadas con `motion_context` y cortes `restart`, y una toma continua de 65 s con reescalado. El modelo de trabajo es fijar el audio con el archivo maestro y encadenar saltos con la caché activada para no regenerar planos ya validados.
- Anuncios cortos con montaje al ritmo: la pestaña Editorial convierte 1 a 3 fotos en un anuncio de 15 o 20 s con entre 3 y 12 cortes, tipografía y paleta; es adecuado para prototipado rápido de creatividades verticales 9:16 o 3:4.
- Retomas quirúrgicas de un plano: con `cache_hops` activado, `Fix a part` redibuja solo un tramo de un plano terminado a partir de una línea de texto, lo que evita regenerar el plano completo cuando falla un detalle concreto.
- Extensión de material existente: `Extend` toma un clip y continúa desde sus últimos fotogramas y su sonido; útil para alargar una toma aprobada sin volver a rodarla desde el principio.
- Intercambio de personaje en postproducción: `Swap` permite sustituir un personaje o solo la cabeza en un plano usando el movimiento y el audio de un vídeo de referencia, con control de vestuario y LoRAs cargados automáticamente.
- Consistencia de personaje entre planos: la barra de referencias admite hasta 9 imágenes etiquetadas con `@tag` y planificación por salto, de modo que un mismo personaje se mantiene reconocible a lo largo de varios planos generados por separado.
- Borrador automatizado de guiones y tarjetas de plano: la pestaña `Write` conecta con un LLM local compatible con OpenAI para redactar películas, tarjetas de plano y ediciones de un salto; el propio autor advierte de que es una ayuda de redacción y que los planos deben revisarse antes de renderizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete no publica requisitos de memoria; dependen del checkpoint MiniMax H3, del codificador de texto y de los VAEs que el usuario cargue, datos que no figuran en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible. La cadena principal de nodos no requiere paquetes pip adicionales, pero algunas funciones opcionales sí los necesitan, según la model card.
- Opciones de despliegue: ComfyUI (instalación como custom node en `ComfyUI/custom_nodes` mediante `git clone`), con un flujo de trabajo de inicio `workflows/HandTieClips_Starter.json`. Existe una demo de la interfaz en navegador y una utilidad `htc_fetch.py` para descargar archivos que falten a la carpeta correcta. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un paquete de nodos de vídeo.
- Latencia y throughput: no disponible. La única referencia de rendimiento es cualitativa: la caché sin pérdidas permite recargar el resto de planos al rehacer uno solo, y el modo `♻ Instant De...` (texto truncado en la model card) de la pestaña Editorial funciona sin GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros paquetes de nodos de ComfyUI para MiniMax H3 ni de modelos de vídeo comparables, por lo que no es posible establecer una comparación con cifras.

| Criterio | ComfyUI-Hand-Tie-Clips | Alternativas |
|---|---|---|
| Tipo | Paquete de nodos de ComfyUI para MiniMax H3 | no disponible |
| Parametros | no disponible (no es un modelo) | no disponible |
| Contexto / duracion | saltos de 5 a 15 s encadenables; ejemplos de 2:03 y 2:14 | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | Hugging Face y GitHub (sandpies) | no disponible |

## Limitaciones y advertencias

- No es un modelo: no incluye pesos de MiniMax H3 ni del codificador de texto. El usuario debe aportar los checkpoints `ref2va`, el text encoder y los VAEs; sin ellos el flujo de trabajo no funciona.
- La pestaña `Write` está marcada como WIP y usa un LLM local compatible con OpenAI; el autor la describe como ayuda de redacción y recomienda revisar los planos antes de renderizar, por lo que no debe usarse como generador de guiones sin supervisión.
- La funcionalidad `Fix a part` depende de tener `cache_hops` activado; sin esa opción no está disponible.
- La pestaña Editorial tiene un modo sin GPU, pero el resto de funciones requieren GPU y checkpoints cargados; no se documentan requisitos mínimos de memoria.
- La licencia MIT del paquete no cubre los checkpoints MiniMax H3, los LoRAs de intercambio ni los modelos de texto que el usuario cargue, cuyas condiciones deben verificarse por separado.
- No hay información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni límites de contexto del modelo subyacente; al tratarse de generación de vídeo, la coherencia temporal y de identidad entre planos depende de las referencias y de la caché, no de un entrenamiento propio.
- El repositorio declara 0,3 GB, pero los medios de ejemplo y las descargas de checkpoints pueden requerir bastante más espacio en disco.
- Varias funciones opcionales necesitan paquetes pip adicionales; la cadena principal no.
- La información de la model card está parcialmente truncada (por ejemplo, el modo `♻ Instant De...`), por lo que algunos detalles de la pestaña Editorial no se pueden confirmar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Repositorio en GitHub: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Demo de la interfaz en navegador: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Guía de prompting: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/PROMPTING.md
- Documentación de modelos: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/docs/MODELS.md
- Registro de cambios: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/CHANGELOG.md
