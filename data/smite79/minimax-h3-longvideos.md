# Smite79/MiniMax-H3-Longvideos

## Resumen

MiniMax-H3-Longvideos es un nodo personalizado para ComfyUI, desarrollado por el usuario Smite79, que permite generar vídeos largos con audio sincronizado a partir de una historia escrita en párrafos. El nodo no es un modelo en sí, sino una capa de orquestación que envuelve al modelo base MiniMaxAI/MiniMax-H3, un modelo de difusión texto-a-vídeo con capacidad de generar audio. Cada párrafo del texto se convierte en un plano (shot) que arranca desde el último fotograma del plano anterior, consiguiendo continuidad visual y sonora a lo largo de la secuencia.

El componente resuelve un problema práctico de los modelos de generación de vídeo: la imposibilidad de mantener coherencia de personajes, vestuario y color a lo largo de múltiples planos. Para ello incorpora memoria de personajes con imágenes de referencia, comprobación de voces por tono, corrección de derivas de color respecto al primer plano y limpieza de fotogramas finales contaminados por la imagen de referencia. Está pensado para usuarios de ComfyUI que quieran producir narrativas audiovisuales de varios minutos sin editar manualmente cada plano.

La relevancia actual del proyecto radica en su enfoque de "historia como guion técnico": el prompt se estructura en párrafos, etiquetas de cámara y diálogos entrecomillados, lo que reduce la carga de ingeniería de prompts. El repositorio tiene 449 descargas y 142 likes, con licencia GPL-3.0 y tamaño de 0.0 GB (solo contiene el código del nodo, no los pesos del modelo base). El modelo subyacente MiniMax-H3 no expone en esta información detalles de arquitectura, parámetros ni contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (nodo de orquestación sobre el modelo de difusión MiniMax-H3) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el texto se segmenta en párrafos, un plano por párrafo) |
| Tipos de cuantización | No disponible (depende de los ficheros del modelo base cargados en ComfyUI) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; el nodo carga el modelo de difusión, el text encoder Qwen3-VL, el VAE de vídeo y el VAE de audio desde ComfyUI) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni distribuye un modelo generativo. Es un nodo personalizado de ComfyUI escrito para orquestar el pipeline de MiniMax-H3, que según la model card incluye cuatro componentes: un modelo de difusión, un text encoder basado en Qwen3-VL (configurado con `type` en `minimax`), un VAE de vídeo y un VAE de audio. El nodo encadena generaciones plano a plano: cada plano se inicia con el último fotograma del anterior, salvo que se marque con `[new shot]` o `[cut]`, y el audio se genera de forma conjunta con la imagen.

La lógica del nodo añade capas de control sobre la generación: memoria de personajes (una línea de descripción por personaje u objeto, emparejada con hasta seis imágenes de referencia), un ancla de escenario (`anchor`) para fijar luz y localización, y etiquetas de cámara en corchetes (`[front]`, `[side]`, `[from behind]`, `[close-up]`, `[wide]`, `[inset: texto]`). Además, implementa una verificación por tono tras cada plano para detectar voces del sexo equivocado y regenerar solo esos fragmentos, y una corrección de color y contraste que referencia el plano 1 para evitar derivas en vídeos largos. No se dispone de información sobre datos de entrenamiento, número de tokens ni técnicas de alineación del modelo base.

## Capacidades

- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con audio sincronizado, heredada del modelo base MiniMax-H3.
- Segmentación automática de una historia en planos: un párrafo equivale a un plano, con duración configurable mediante la etiqueta `[6s]` y el parámetro `longest_shot`.
- Continuidad entre planos: cada plano arranca en el último fotograma del anterior, salvo corte explícito.
- Consistencia de personajes mediante imágenes de referencia (`picture_1` a `picture_6`) asociadas a líneas de memoria de personaje.
- Gestión de vestuario y logos: una imagen puede actuar como logo de una prenda y mostrarse solo mientras se lleva puesta.
- Formato de diálogo dedicado: las líneas habladas van entre comillas dobles tras un verbo de habla, separadas de las descripciones de escena.
- Etiquetas de cámara y composición: ángulo, distancia y recuadros insertados (`[inset: texto]`).
- Verificación de voces por tono tras cada plano, con regeneración parcial de imagen y audio en los momentos afectados.
- Corrección de fotogramas finales contaminados por la imagen de referencia y estabilización de color y contraste respecto al plano 1.
- Salidas de diagnóstico: `info` (longitudes, reintentos, correcciones) y `prompts` (prompt enviado a H3 en cada plano).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes; el nodo es específicamente de generación audiovisual.

## Casos de uso

- Cortometrajes narrativos de varios minutos: el usuario escribe la historia en párrafos y el nodo genera planos encadenados con audio, manteniendo continuidad de personajes gracias a las imágenes de referencia. Adecuado para prototipos audiovisuales sin equipo de rodaje.
- Storyboards animados para preproducción: cada párrafo puede describir una escena con etiquetas de cámara (`[close-up]`, `[wide]`, `[from behind]`), lo que permite explorar decisiones de puesta en escena antes de grabar.
- Contenido educativo o explicativo con personajes recurrentes: la memoria de personajes y el ancla de escenario mantienen la apariencia de un presentador o un aula a lo largo de varios planos, útil para vídeos formativos seriados.
- Doblaje y diálogo controlado: el formato de diálogo entrecomillado y la verificación de voces por tono permiten generar escenas habladas donde solo los personajes previstos tienen línea, reduciendo voces no deseadas.
- Publicidad y demostraciones de producto: un objeto descrito en la memoria de personajes (por ejemplo, un paraguas o una prenda con logo) puede mantenerse visible y coherente entre planos, con el logo apareciendo solo cuando se lleva puesto.
- Vídeos musicales o narrativos con audio integrado: al generarse imagen y sonido de forma conjunta, el nodo sirve para piezas donde la sincronía entre acción y sonido es parte del atractivo.
- Iteración rápida en investigación de generación de vídeo: las salidas `info` y `prompts` permiten auditar qué prompt recibió el modelo en cada plano, útil para estudiar el comportamiento de MiniMax-H3 ante cambios de instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo de difusión MiniMax-H3, del text encoder Qwen3-VL y de los dos VAE (vídeo y audio) cargados simultáneamente en ComfyUI.
- GPU recomendadas: no disponible en la información proporcionada. El pipeline requiere cargar un modelo de difusión de vídeo junto con un text encoder de tipo Qwen3-VL, lo que en la práctica exige GPUs de gama alta con VRAM abundante.
- ¿Cabe en GPU de consumo? No disponible. No se especifican requisitos mínimos ni configuraciones probadas.
- Opciones de despliegue: ComfyUI con soporte nativo de MiniMax H3, más este nodo personalizado instalado en `ComfyUI/custom_nodes/`. Se puede intercalar un nodo Load LoRA (solo modelo) entre el cargador del modelo de difusión y el nodo.
- Latencia y throughput: no disponibles. La generación es secuencial plano a plano, con posibles reintentos parciales por la verificación de voces y la limpieza de fotogramas finales, lo que incrementa el tiempo total respecto a una generación única.
- Salida a 24 fps según el propio nodo (`fps` = 24).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base MiniMax-H3 que permitan una comparación cuantitativa con alternativas de generación de vídeo. Como referencia cualitativa, el nodo se distingue de otros flujos de ComfyUI por su enfoque de narrativa por párrafos con memoria de personajes y verificación de audio, pero no se dispone de cifras para contrastar.

## Limitaciones y advertencias

- El autor advierte de que el nodo es un trabajo en curso y recomienda comprobar actualizaciones con frecuencia; la interfaz y el comportamiento pueden cambiar.
- Riesgo de "babble" (vocalizaciones o ruido no deseados) en el audio generado; el autor señala que los modelos 10Eros/Sulphur3 son especialmente propensos y que su uso con este nodo corre por cuenta y riesgo del usuario.
- La verificación de voces por tono no distingue dos voces del mismo sexo y se desactiva en planos con radio, televisión, multitud o música, por lo que no cubre todos los casos.
- El nodo puede fallar al detectar el flash de la imagen de referencia al final de un plano; la limpieza consiste en recortar o regenerar esos fotogramas, no en una garantía absoluta.
- Los diálogos largos aumentan la probabilidad de artefactos de voz; la model card recomienda una o dos líneas cortas por plano.
- Idioma: el proyecto está etiquetado únicamente en inglés, tanto en la documentación como en el formato de prompt esperado.
- Licencia GPL-3.0: impone obligaciones de copyleft si se redistribuye o modifica el nodo; conviene revisar la compatibilidad con el uso comercial previsto. La licencia del modelo base MiniMax-H3 no se detalla en esta información y debe consultarse por separado.
- El repositorio no contiene pesos (tamaño 0.0 GB); es necesario obtener el modelo de difusión, el text encoder Qwen3-VL, el VAE de vídeo y el VAE de audio por otras vías.
- No se documentan sesgos del modelo base, límites de contexto ni restricciones de uso comercial más allá de la licencia del nodo.

## Enlaces

- Hugging Face del nodo: https://huggingface.co/Smite79/MiniMax-H3-Longvideos
- Repositorio GitHub: https://github.com/Smite79/MiniMax-H3-LongVideos
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
