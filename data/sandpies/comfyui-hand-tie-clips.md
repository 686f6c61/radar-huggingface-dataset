# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

Hand Tie Clips es un paquete de nodos personalizados para ComfyUI, no un modelo de pesos en sentido estricto. Lo publica el usuario sandpies y actúa como una capa de orquestación ("multi-shot studio") sobre el modelo de vídeo MiniMax H3, al que el autor se refiere como `ref2va` / `t2va`. Su función es convertir una generación de vídeo puntual en un flujo de trabajo por planos: tarjetas de plano, riel de referencias, caché sin pérdidas por salto, retakes individuales, planos largos en una sola toma, swaps guiados y reescalado a 2 MP.

El repositorio ocupa 0,3 GB, se distribuye bajo licencia MIT y declara el pipeline `image-to-video`, con etiquetas de generación de vídeo texto-a-vídeo e imagen-a-vídeo. La librería declarada es `minimax-h3`, lo que indica que depende de un backend de MiniMax H3 que el usuario debe aportar por separado (checkpoint, codificador de texto y VAE).

Su relevancia práctica es que resuelve un problema real de producción con modelos de vídeo: la consistencia entre planos y la iteración económica. En lugar de regenerar una secuencia completa cuando un plano falla, el nodo mantiene una caché por salto y permite relanzar solo ese plano, además de encadenar clips existentes para extenderlos. No se dispone de datos sobre arquitectura, parámetros ni contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un conjunto de nodos de ComfyUI sobre MiniMax H3; no incluye pesos de un modelo propio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene código de nodos, flujos de trabajo JSON y activos de demostración, 0,3 GB en total) |

Datos adicionales del repositorio: ID `sandpies/ComfyUI-Hand-Tie-Clips`, pipeline declarado `image-to-video`, 373 descargas y 14 likes en el momento de la consulta, creado el 29 de agosto de 2026 y actualizado el 18 de diciembre de 2026.

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red ni sobre entrenamiento, porque el repositorio no publica un modelo entrenado. Lo que contiene es una cadena de nodos personalizados para ComfyUI que envuelve a MiniMax H3 y añade lógica de producción: gestión de referencias con etiquetas `@tag` (hasta 9 imágenes fijas en el propio nodo, con topes de megapíxeles por foto y tamaños opcionales para el codificador de texto `qwen`), programación de referencias por salto y voces por personaje.

Las innovaciones técnicas documentadas son de flujo de trabajo, no de modelo: caché sin pérdidas por salto con retakes de un solo plano, encadenado de tomas largas en una única generación, extensión de clips a partir de sus últimos fotogramas y su audio, y "motion context" con cortes de tipo `restart` para montar vídeos musicales sincronizados con la canción. El autor menciona además un módulo de swap que carga LoRAs de intercambio por el usuario (`replace_person`, `head_swap`, `face_only`, `keep_person`) y una pestaña de escritura asistida por un LLM local compatible con la API de OpenAI, marcada como trabajo en curso.

## Capacidades

- Generación de vídeo multi-plano a partir de texto (`t2va`) y de imagen o referencias (`ref2va`, `i2va`, `fl2va`, `l2va`), con tarjetas de plano de 5 a 15 segundos por salto.
- Consistencia de personajes mediante riel de referencias con etiquetas `@tag`, numeración de sujetos y programación por salto.
- Retakes selectivos de un plano con caché sin pérdidas del resto de la secuencia.
- Planos largos en una sola toma y extensión de clips existentes usando sus últimos fotogramas y su pista de audio.
- Montaje musical: pista de música con atenuación automática y "Master Audio File" para bloquear el sincronismo labial en toda la pieza.
- Intercambio de personaje o de cabeza guiado por el movimiento y el audio de un vídeo de referencia, con sustitución de vestuario.
- Reescalado de salida hasta 2 MP.
- Escritura asistida de guiones, tarjetas de plano y ediciones de un solo salto mediante un LLM local (función en desarrollo).
- Flujo editorial automatizado: de 1 a 3 fotos a un anuncio de 15 o 20 segundos con cortes a ritmo, tipografía de gran tamaño, 8 paletas, entre 3 y 12 cortes sobre 50 diseños y 12 preajustes de spot.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento de propósito general: no aplica, al no ser un modelo de lenguaje.

## Casos de uso

- Producción de vídeos musicales: el nodo admite `motion_context` con cortes `restart` para alinear planos con la estructura de la canción, y el ejemplo publicado muestra una pieza de 2:14 cortada al ritmo. Es adecuado porque la caché por salto permite rehacer un estribillo sin regenerar todo el vídeo.
- Publicidad de formato corto: la pestaña Editorial convierte de 1 a 3 fotos en un spot de 15 o 20 segundos con tipografía y cortes a ritmo en `3:4`, `9:16` o `16:9`. Encaja en equipos de marketing que necesitan variantes rápidas sin montaje manual.
- Vídeo con personaje recurrente: fijando hasta 9 referencias con `@tag` y voces por personaje, se mantiene la identidad visual entre planos de una misma serie. Útil para canales con presentador o personaje fijo.
- Extensión de material rodado: la pestaña Extend continúa un clip desde sus últimos fotogramas y su sonido, de modo que la salida es el vídeo original más los saltos nuevos. Sirve para alargar tomas sin volver a grabar ni a generar desde cero.
- Sustitución de intérprete en posproducción: con un vídeo de referencia como guía de movimiento y audio, el módulo Swap aplica `replace_person` o `head_swap` cargando los LoRAs necesarios. Aplicable a doblaje o cambios de reparto en material ya montado.
- Iteración con cliente: la línea de tiempo permite revisar cada salto, bloquear los planos aprobados y relanzar solo el que no convence. Reduce el coste de cómputo frente a regenerar la secuencia completa.
- Autogeneración de guiones previa al render: la pestaña Write, con un LLM local, redacta películas, tarjetas de plano y ediciones de un salto. El propio autor advierte de que es un apoyo de redacción y que los beats deben revisarse antes de renderizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica pesos ni requisitos de memoria; el consumo vendrá determinado por el checkpoint de MiniMax H3 que el usuario aporte.
- GPU recomendadas: no disponible. El autor no indica modelos concretos.
- Ajuste en GPU de consumo: no disponible. La pestaña Editorial incluye un modo `Instant Deck` que, según la documentación, no necesita GPU, pero se refiere a la generación de la plantilla, no a la inferencia de vídeo.
- Opciones de despliegue: ComfyUI como entorno principal, mediante clonado del repositorio en `ComfyUI/custom_nodes` y reinicio del servidor. La cadena principal no requiere paquetes pip; algunas funciones opcionales sí. El autor ofrece un script `htc_fetch.py` y una pestaña de descargas para obtener los archivos que falten.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de pesos, sino una extensión de interfaz para ComfyUI, por lo que no hay comparación directa con modelos de la misma categoría en términos de parámetros, contexto o licencia. La alternativa funcional sería un nodo de generación de vídeo nativo de ComfyUI o un flujo de trabajo manual con los nodos de MiniMax H3, pero no se dispone de datos comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Dependencia externa no incluida: el repositorio no trae los pesos de MiniMax H3 ni el codificador de texto o los VAE; sin esos archivos el flujo no funciona. El tamaño de 0,3 GB corresponde a código, flujos y activos de demostración.
- Documentación incompleta en la ficha: no hay datos de arquitectura, parámetros, contexto, cuantizaciones ni idiomas del modelo subyacente, lo que impide estimar requisitos de memoria o calidad de salida a partir de esta fuente.
- Funcionalidad en desarrollo: la pestaña Write está marcada explícitamente como WIP y el propio autor recomienda revisar los beats antes de renderizar, por lo que no debe usarse como generador automático sin supervisión.
- Riesgo de alucinación del módulo de escritura: al apoyarse en un LLM local, los guiones y tarjetas de plano generados pueden contener descripciones incoherentes con las referencias; conviene validarlos.
- Restricciones de licencia: el código del repositorio es MIT, pero la licencia del modelo MiniMax H3 y de los LoRAs de swap no se detalla en la información disponible y debe verificarse por separado antes de uso comercial.
- Dependencias opcionales: algunas funciones requieren paquetes pip adicionales; la cadena básica no, pero un despliegue en producción debe auditar qué extras se instalan.
- Idiomas: no disponibles. No se puede confirmar el soporte multilingüe de las voces ni de los textos generados.
- Sin benchmarks: no hay métricas de calidad de vídeo, fidelidad de referencias ni tasas de éxito en swaps, de modo que la evaluación debe hacerse con pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Código fuente en GitHub: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Demostración de la interfaz en el navegador: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Guía de prompting: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/PROMPTING.md
- Documentación de modelos: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/docs/MODELS.md
- Registro de cambios: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/CHANGELOG.md
- Flujo de trabajo inicial: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/workflows/HandTieClips_Starter.json
