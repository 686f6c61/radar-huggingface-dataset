# Simzy/FaceSwap_MiniMaxH3_REF2VA

## Resumen

FaceSwap_MiniMaxH3_REF2VA es un adaptador LoRA desarrollado por Simzy (también conocido como UntMods/DesignedByCRT) que se aplica sobre el modelo base MiniMax H3 en su variante ref2va (reference-to-video-and-audio). Su función concreta es sustituir la identidad facial del sujeto presente en un vídeo de referencia por la identidad de una o varias imágenes de referencia proporcionadas por el usuario, manteniendo la estructura temporal, el movimiento y la sincronización audiovisual del vídeo original.

El adaptador se activa mediante una única palabra disparadora ("Faceswap") y está diseñado para utilizarse a fuerza 1. Según el autor, el LoRA ha sido podado (pruned) eliminando los bloques por debajo de un umbral de magnitud, lo que reduce el tamaño del fichero y los artefactos típicos de los LoRA sin degradar la fuerza aprendida respecto al modelo entrenado original. El repositorio ocupa aproximadamente 0,2 GB, coherente con un adaptador podado.

Es relevante para flujos de posproducción de vídeo generativo y de doblaje visual, donde se necesita preservar una actuación concreta (voz, gestos, ritmo) pero cambiar el rostro del intérprete. Al ser un LoRA sobre un modelo de vídeo con audio, hereda las capacidades multimodales del base, aunque la información pública disponible sobre este adaptador es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMax H3 ref2va |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,2 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se inyecta en el modelo base MiniMax H3 ref2va, un modelo de generación de vídeo con audio a partir de referencias. La model card no detalla el número de pasos de entrenamiento, el dataset utilizado, la resolución de las referencias ni la composición de los datos. El autor indica únicamente que el LoRA ha sido podado por debajo de un umbral (threshold) de magnitud de bloques, técnica habitual para eliminar componentes de bajo impacto y reducir artefactos.

No se especifica si el entrenamiento empleó RLHF, DPO ni ninguna otra técnica de alineación, ni se documentan innovaciones técnicas adicionales más allá de la propia poda del adaptador. Tampoco se indica la dimensión de rango (rank) del LoRA ni los módulos objetivo (attention, MLP, etc.).

## Capacidades

- Sustitución de identidad facial en vídeo: reemplaza el rostro del sujeto del vídeo de referencia por el de una o varias imágenes de referencia.
- Preservación de la estructura temporal y del movimiento del vídeo original.
- Integración con el pipeline de referencia a vídeo y audio del modelo base MiniMax H3 ref2va.
- Activación mediante palabra disparadora única ("Faceswap") a fuerza 1.
- Compatibilidad con flujos de trabajo de ComfyUI mediante nodos CRT-Nodes (workflow compartido por el autor).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo propias del adaptador; estas dependerían del modelo base.

## Casos de uso

- Posproducción de doblaje visual: sustituir el rostro de un actor por el de un doble o actor de voz manteniendo la actuación original, útil en localización de contenidos audiovisuales.
- Prototipado de reparto (casting virtual): generar versiones de una misma escena con distintas identidades faciales para evaluar opciones antes de rodar.
- Anonimización de personas en material grabado: reemplazar rostros reales por identidades sintéticas en vídeos que deban publicarse sin exponer a los sujetos.
- Publicidad personalizada: adaptar un anuncio con un mismo movimiento y audio a distintas identidades de prescriptor para campañas segmentadas.
- Contenido para redes sociales: crear variantes de un vídeo con el rostro de un avatar o personaje concreto preservando el ritmo y la sincronización labial.
- Investigación en generación de vídeo: estudiar cómo el modelo base ref2va transfiere identidad a través del tiempo y evaluar la fidelidad del face swap en condiciones controladas.
- Restauración de archivos: sustituir rostros dañados o borrosos en material antiguo por referencias nítidas de la misma persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende íntegramente del modelo base MiniMax H3 ref2va, cuyos requisitos no se detallan en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de un modelo de vídeo con audio, es probable que requiera GPUs de gama alta o profesionales, pero no hay datos que lo confirmen.
- Opciones de despliegue: ComfyUI con nodos CRT-Nodes (workflow compartido por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| FaceSwap_MiniMaxH3_REF2VA (Simzy) | LoRA de face swap sobre vídeo con audio | MiniMax H3 ref2va | Apache 2.0 | Hugging Face, 0 descargas |
| Otros LoRA de face swap para modelos de vídeo | LoRA | Distintos modelos de vídeo (Wan, Hunyuan, etc.) | Variable | no disponible |
| Herramientas dedicadas de face swap (p. ej. InsightFace, Roop) | Pipeline de visión por computador | No aplica | Variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no documenta dataset, hiperparámetros, rango del LoRA ni métricas de calidad.
- El adaptador solo funciona correctamente si el vídeo de entrada respeta el formato exigido por MiniMax H3; el autor lo advierte explícitamente.
- La fuerza de activación recomendada es 1; valores distintos pueden degradar el resultado o introducir artefactos.
- Riesgo de artefactos en rostros ocluidos, perfiles extremos, iluminación inconsistente o resoluciones bajas, habitual en face swap generativo.
- Riesgo de uso indebido: la sustitución de identidad facial sin consentimiento puede vulnerar derechos de imagen y normativa de protección de datos (RGPD en la UE).
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base MiniMax H3, que deben verificarse por separado.
- No hay información sobre sesgos demográficos del adaptador ni sobre su comportamiento con distintas etnias, edades o géneros.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del resultado.
- No se documentan limitaciones de contexto ni de idioma porque el adaptador no procesa texto de forma directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Simzy/FaceSwap_MiniMaxH3_REF2VA
- Ejemplos en vídeo (referenciados en la model card): https://huggingface.co/UntMods/FaceSwap_MiniMaxH3_REF2VA/resolve/main/videos/Faceswap_00120.mp4
- Nodos CRT para ComfyUI (workflow compartido por el autor): no disponible (enlace no incluido en la model card)
- RunPod (referido del autor): https://runpod.io?ref=u7b2habt
- Buy Me a Coffee del autor: https://buymeacoffee.com/designedbycrt
