# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

Hand Tie Clips es un paquete de nodos personalizados para ComfyUI que actúa como estudio multi-toma para el modelo de generación de vídeo MiniMax H3. Lo desarrolla el autor independiente sandpies y no es un modelo de IA en sí mismo, sino una capa de orquestación que permite encadenar varias generaciones de vídeo (hops) de MiniMax H3 en una sola toma continua, gestionando la continuidad visual entre fragmentos. Resuelve el problema clásico de la generación de vídeo por segmentos: los cortes, flashes y saltos de identidad al unir clips generados de forma independiente.

La herramienta permite escribir tarjetas de plano por hop (de 5 a 15 segundos cada uno), gestionar imágenes de referencia y voces sobre un carril visual, bloquear o rehacer tomas individuales desde una caché sin pérdidas, aplicar intercambios guiados de personaje o cabeza y reescalar hasta 2 MP. El repositorio ocupa 0,2 GB e incluye documentación, una demo interactiva de la interfaz y varios vídeos de ejemplo.

Es relevante ahora porque la generación de vídeo con modelos como MiniMax H3 está alcanzando calidad de producción, y el cuello de botella se ha desplazado hacia el control narrativo y la continuidad entre planos. Esta herramienta aborda precisamente ese problema de ingeniería de flujo de trabajo, no el de la calidad por fotograma del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (es un paquete de nodos para ComfyUI, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los hops individuales van de 5 a 15 s de vídeo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo contiene código, documentación y recursos, no pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de nodos personalizados (custom nodes) para ComfyUI escritos para integrarse con el modelo de vídeo MiniMax H3. La arquitectura relevante es la del propio MiniMax H3, que la model card no describe: no hay información sobre parámetros, tipo de transformer, mecanismo de atención ni composición del dataset de entrenamiento en la información proporcionada.

La innovación técnica de esta herramienta reside en la capa de orquestación: un sistema de caché sin pérdidas que permite bloquear tomas ya renderizadas y rehacer únicamente un hop concreto mientras el resto se carga desde caché; control de continuidad entre fotogramas de unión; gestión de hasta 9 imágenes de referencia con etiquetas estables y planificación por hop; y soporte de un archivo de audio maestro que fija el lip-sync a lo largo de toda la pieza. También incluye un asistente de redacción (WRITE) experimental que se conecta a servidores locales compatibles con OpenAI (nInfer, LM Studio, llama.cpp) para proponer películas y editar planos.

## Capacidades

- Generación de vídeo multi-toma a partir de prompts de texto e imagen (pipeline image-to-video), encadenando hops de 5 a 15 segundos en una toma continua.
- Modo Simple para pasar prompts estándar de MiniMax H3 (ref2va / t2va de 6 campos) sin modificarlos, o prosa libre para generaciones de un solo clip con segunda pasada de reescalado.
- Modo Shots para escribir tarjetas por hop con control de cámara, encuadre, ritmo y tipo de unión.
- Gestión de referencias visuales: hasta 9 imágenes de personaje o escenario con etiquetas @, numeración de sujeto, límites de megapíxeles por foto y planificación por hop.
- Gestión de voces: hasta 3 clips de timbre de voz, banda sonora de fondo con atenuación automática y archivo de audio maestro para lip-sync global.
- Hasta 3 vídeos de referencia y carga de fotograma inicial.
- Retake selectivo por hop desde caché sin pérdidas, con bloqueo de tomas.
- Intercambios guiados de personaje y cabeza.
- Re escalado hasta 2 MP.
- Asistente de redacción experimental para proponer películas, borrar planos y editar hops concretos.
- Compatibilidad con LiteGraph clásico y con ComfyUI Vue Nodes 2.0.

## Casos de uso

- Vídeos musicales de una sola toma: la herramienta permite fijar un archivo de audio maestro y repartir la canción en hops sincronizados con los compases, como demuestran los ejemplos de 2:03 y 12x15 s incluidos en el repositorio.
- Cortometrajes narrativos con continuidad de personaje: usando hasta 9 imágenes de referencia con etiquetas estables, se mantiene la identidad del personaje a lo largo de todos los hops sin saltos visuales en las uniones.
- Publicidad de producto con múltiples planos: se escriben tarjetas por hop con control de cámara y encuadre, se bloquean los planos aprobados y se rehacen solo los que el cliente rechaza, ahorrando el coste de regenerar toda la pieza.
- Selfies y planos en movimiento de formato corto: el ejemplo de selfie caminando de 65 s upsampled muestra el uso para contenido de redes sociales con movimiento de cámara continuo.
- Escenas con dos o más personajes en un mismo espacio: el ejemplo de dos personas en una toma de 52 s de calle a paseo marítimo demuestra el cambio de localización dentro de una toma única.
- Iteración de preproducción: el modo Simple permite probar prompts estándar de MiniMax H3 rápidamente antes de comprometerse a un guion multi-hop completo.
- Sustitución de personaje o cabeza en postproducción: los intercambios guiados permiten corregir la identidad de un sujeto sin regenerar el plano entero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende enteramente del modelo MiniMax H3 subyacente, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible. El repositorio no indica requisitos de GPU ni memoria para ejecutar los nodos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (LiteGraph clásico o ComfyUI Vue Nodes 2.0). El asistente WRITE requiere un servidor local compatible con OpenAI (nInfer, LM Studio o llama.cpp) para la redacción de planos.
- Latencia y throughput: no disponible. El uso de caché sin pérdidas reduce el tiempo de re-render al rehacer solo un hop, pero no se publican cifras.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hand Tie Clips | Nodos ComfyUI para MiniMax H3 | Continuidad multi-hop, retake selectivo, referencias y audio maestro | MIT | Hugging Face |
| Alternativas de orquestación multi-clip para ComfyUI | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre herramientas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: es un paquete de nodos que depende de MiniMax H3 y de ComfyUI. Sin esos componentes no genera nada por sí mismo.
- El asistente WRITE es una funcionalidad experimental y en desarrollo (WIP); la propia model card advierte de que no es un piloto automático sin intervención y que requiere supervisión.
- La model card está truncada en la información disponible; pueden existir limitaciones adicionales no recogidas aquí.
- No hay información sobre sesgos, riesgo de alucinación visual, limitaciones de idioma ni calidad de las uniones en casos extremos.
- La licencia MIT permite uso comercial del código, pero el uso comercial de los vídeos generados depende de la licencia del modelo MiniMax H3 subyacente, que no se detalla.
- El repositorio ocupa 0,2 GB, principalmente documentación y vídeos de ejemplo; los pesos del modelo de vídeo no están incluidos.
- Algunos ejemplos de la model card corresponden a configuraciones ya retiradas (hand_tie), lo que puede generar confusión al reproducir los flujos de trabajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Demo interactiva de la interfaz: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Repositorio en GitHub: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Vídeo de ejemplo, vídeo musical Sand Tie (2:03): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-mv-walk-me-through-the-night.mp4
- Vídeo de ejemplo, dos personas 52 s: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-two-person-place-change-52s.mp4
- Vídeo de ejemplo, selfie caminando 65 s: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-walking-selfie-65s.mp4
