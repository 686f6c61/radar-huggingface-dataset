# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

Hand Tie Clips es un conjunto de nodos personalizados para ComfyUI, desarrollado por el usuario sandpies, que actúa como estudio multi-toma para el modelo de generación de vídeo MiniMax H3. No se trata de un modelo de pesos en sí, sino de una herramienta de orquestación que permite encadenar varias generaciones de vídeo (denominadas "hops") de forma coherente, gestionando tarjetas de plano, imágenes de referencia, voces y audio maestro desde una única interfaz visual.

El problema que resuelve es la fragmentación en la generación de vídeo de larga duración: en lugar de producir clips aislados con saltos de identidad o cortes visibles, el nodo permite unir tomas consecutivas sin corte aparente, bloquear tomas ya validadas y repetir únicamente un segmento concreto reutilizando una caché sin pérdidas. Incluye además funciones de intercambio guiado de personaje o cabeza y reescalado hasta 2 MP.

Es relevante ahora porque el ecosistema de generación de vídeo open source está madurando hacia flujos de trabajo de producción (vídeos musicales, narrativa multi-escena), y este tipo de nodos cubre la capa de control de continuidad que los modelos base no ofrecen por sí mismos. El repositorio ocupa 0,2 GB, está publicado con licencia MIT y acumula 159 descargas y 13 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de nodos personalizados para ComfyUI sobre el modelo MiniMax H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana por hop configurable entre 5 s y 15 s de vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de código y assets; tamaño del repo 0,2 GB) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una extensión de nodos para ComfyUI que envuelve y orquesta el modelo de vídeo MiniMax H3. La arquitectura interna del modelo base no se detalla en la información disponible; la librería declarada en Hugging Face es `minimax-h3` y el pipeline indicado es `image-to-video`, con soporte adicional de text-to-video según las etiquetas.

La innovación técnica principal es la gestión de continuidad entre hops: caché sin pérdidas para retakes selectivos, control de fotogramas de unión entre tomas consecutivas, asignación de etiquetas estables `@tags` a imágenes de referencia (hasta 9), planificación de referencias por hop, límites de megapíxeles por foto (incluida una copia opcional con tamaño distinto para el codificador de texto) y bloqueo de audio maestro para sincronización labial a lo largo de toda la pieza. No se dispone de datos sobre el dataset de entrenamiento ni sobre técnicas de alineación como RLHF o DPO del modelo subyacente.

## Capacidades

- Generación de vídeo multi-toma encadenada con continuidad visual entre hops, sin cortes ni saltos de identidad en los fotogramas de unión.
- Modo `Simple` para prompts de seis campos de MiniMax H3 (`ref2va` / `t2va`) o prosa libre, con segunda pasada de reescalado.
- Modo `Shots` para autoría de tarjetas de plano por hop (5 s a 15 s), con control de cámara, encuadre, ritmo y parámetros de unión.
- Gestión de hasta 9 imágenes de referencia de personaje o escenario con etiquetas estables, numeración de sujeto y planificación por hop.
- Carga de fotograma inicial, hasta 3 vídeos de referencia y hasta 3 clips de timbre de voz.
- Audio maestro que fija la sincronización labial en toda la pieza y cama de música de fondo con atenuación automática.
- Retake selectivo de un hop concreto manteniendo el resto desde caché sin pérdidas, y bloqueo de tomas validadas.
- Intercambio guiado de personaje y cabeza.
- Re escalado hasta 2 MP.
- Asistente de redacción experimental (`WRITE`) conectable a servidores locales compatibles con OpenAI (nInfer, LM Studio, llama.cpp) para proponer películas, borradores de planos y edición de hops, incluida disposición de vídeos musicales sincronizados por compás.
- Compatibilidad con LiteGraph clásico y con ComfyUI Vue Nodes 2.0.

## Casos de uso

- Vídeos musicales de una sola toma: el nodo encadena decenas de hops manteniendo el audio maestro bloqueado, de modo que la sincronización labial y el ritmo se conservan durante toda la canción; el ejemplo publicado alcanza 2:03 sin cortes.
- Narrativa multi-escena con personajes recurrentes: asignando `@tags` estables a las imágenes de referencia, el modelo mantiene la identidad del personaje entre planos y localizaciones, lo que resulta adecuado para cortometrajes y series cortas.
- Publicidad y contenido de producto: el modo `Shots` permite definir encuadre, cámara y ritmo por hop, y el retake selectivo evita regenerar toda la pieza cuando solo falla un plano.
- Iteración de producción con presupuesto de cómputo ajustado: la caché sin pérdidas y el bloqueo de tomas reducen el coste de regeneración al limitar el recálculo al hop defectuoso.
- Intercambio de personaje o cabeza en posproducción: útil para sustituir un actor, corregir una identidad inconsistente o adaptar una pieza a distintas variantes creativas sin rehacer la grabación completa.
- Flujos con referencias visuales controladas: hasta 9 imágenes de referencia con límites de megapíxeles por foto permiten ajustar el detalle que ve el modelo de vídeo y el que ve el codificador de texto de forma independiente.
- Borradores asistidos por LLM local: conectando un servidor compatible con OpenAI se pueden generar propuestas de guion y tarjetas de plano, útil para explorar variaciones antes de gastar cómputo en renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del modelo MiniMax H3 subyacente, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: requiere una instalación de ComfyUI con los nodos personalizados; el repositorio ocupa 0,2 GB. El asistente `WRITE` opcional se conecta a servidores locales compatibles con OpenAI (nInfer, LM Studio, llama.cpp).
- Latencia y throughput: no disponible. El coste por hop está acotado por la duración configurada (5 s a 15 s de vídeo) y el reescalado a 2 MP en segunda pasada.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Contexto / duración | Licencia |
|---|---|---|---|---|
| Hand Tie Clips (sandpies) | Nodos ComfyUI sobre MiniMax H3 | Multi-toma con continuidad, retake selectivo, audio maestro | Hops de 5 s a 15 s, ejemplos de hasta 2:03 | MIT |
| ComfyUI (core) | Interfaz de nodos | Orquestación genérica de modelos de difusión | Según modelo | GPL-3.0 |
| Herramientas de extensión de vídeo genéricas | Nodos o scripts | Extensión de clips por fotograma | no disponible | variable |

No se dispone de datos de rendimiento comparativo con alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de pesos: no puede evaluarse con métricas de calidad de modelo ni desplegarse de forma independiente a ComfyUI y a MiniMax H3.
- El asistente `WRITE` está marcado explícitamente como trabajo en curso y experimental; el autor advierte de que no es un piloto automático sin intervención.
- Los ejemplos de configuración `hand_tie` de diez hops aparecen como retirados en la model card, por lo que los flujos antiguos pueden requerir adaptación.
- No hay información sobre sesgos, riesgo de alucinación visual, limitaciones idiomáticas ni comportamiento en dominios sensibles.
- La licencia MIT del repositorio no cubre necesariamente los pesos ni los términos de uso del modelo MiniMax H3, que deben verificarse por separado antes de un uso comercial.
- El rendimiento en producción depende de la estabilidad de ComfyUI y de la compatibilidad entre versiones de nodos (LiteGraph clásico frente a Vue Nodes 2.0).
- No se documentan límites de resolución distintos del reescalado a 2 MP ni restricciones de duración total más allá de los ejemplos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Demo interactiva de la interfaz de nodos: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Repositorio GitHub (referenciado en los assets): https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Ejemplo de vídeo musical de una toma (2:03): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-mv-walk-me-through-the-night.mp4
- Ejemplo de dos personas, toma de 52 s: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-two-person-place-change-52s.mp4
- Ejemplo de selfie caminando, 65 s: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/sand-tie-walking-selfie-65s.mp4
- Ejemplo Hand-Tie 10x8s (configuración retirada): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/hand-tie-10hop-00138.mp4
- Ejemplo de vídeo musical 12x15s (configuración retirada): https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/resolve/main/docs/img/hand-tie-mv-hold-me-anyway.mp4
