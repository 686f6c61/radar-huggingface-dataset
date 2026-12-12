# UntMods/FaceSwap_MiniMaxH3_REF2VA

## Resumen

FaceSwap_MiniMaxH3_REF2VA es un adaptador LoRA publicado por UntMods que se aplica sobre el modelo de generación de vídeo MiniMax H3 en su variante ref2va (referencia a vídeo/audio). Su función es sustituir la identidad facial que aparece en un vídeo de referencia por la identidad de una o varias imágenes de referencia aportadas por el usuario, manteniendo el resto de la escena, el movimiento y la iluminación del vídeo original. No es un modelo base autónomo: es un peso adicional que modifica el comportamiento del modelo subyacente.

El adaptador se activa mediante una única palabra disparadora ("Faceswap") y está pensado para usarse a fuerza 1. Según el autor, el LoRA ha sido podado (pruned) de los bloques por debajo de un umbral de Frobenius definido, lo que reduce el tamaño del fichero y los artefactos típicos de los LoRA sin pérdida de intensidad respecto al modelo entrenado completo. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque el face swapping en vídeo generativo ha pasado de requerir pipelines dedicados (detectores faciales, warping, blending por fotogramas) a resolverse dentro del propio modelo de difusión de vídeo, con coherencia temporal nativa. Este LoRA empaqueta esa capacidad en un adaptador ligero que se puede cargar sobre MiniMax H3 sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de vídeo MiniMax H3 ref2va |
| Parametros totales | no disponible (repo de 0,3 GB; el LoRA está podado por umbral de Frobenius) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende del modelo base MiniMax H3) |
| Idiomas soportados | no disponible (modelo de vídeo; no aplica idioma textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,3 GB; presumiblemente safetensors, no confirmado en la model card) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango entrenado sobre MiniMax H3 en la variante ref2va, que toma como entrada imágenes o vídeos de referencia junto con un vídeo fuente. La innovación declarada por el autor es la poda por umbral de Frobenius: se eliminan los bloques cuyos pesos quedan por debajo de un umbral fijado, lo que reduce el peso del fichero y, según la model card, disminuye los artefactos del LoRA manteniendo la misma intensidad que el modelo entrenado sin podar.

No se especifican en la información disponible el número de pasos de entrenamiento, el dataset utilizado, la composición de identidades, ni si hubo técnicas de regularización o aumento de datos. Tampoco se detalla el rango del LoRA ni los módulos objetivo (attention, cross-attention, MLP) sobre los que se aplica. La activación se hace con la palabra disparadora "Faceswap" a fuerza 1, y el autor indica que el flujo de trabajo de referencia se comparte mediante CRT-Nodes, aunque se puede usar cualquier workflow propio siempre que el vídeo de entrada respete el formato de MH3.

## Capacidades

- Sustitución de identidad facial en vídeo: reemplaza la cara del vídeo de referencia por la identidad de una o varias imágenes de referencia.
- Coherencia temporal: al operar dentro del modelo de difusión de vídeo, mantiene la identidad a lo largo de los fotogramas sin parpadeos propios de pipelines por fotograma.
- Soporte de múltiples referencias: la model card indica "Reference(s)", es decir, admite más de una imagen de referencia de identidad.
- Control mediante palabra disparadora única ("Faceswap") a fuerza 1.
- Integración con workflows de ComfyUI mediante CRT-Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual, ya que es un adaptador de generación de vídeo.

## Casos de uso

- Postproducción audiovisual: sustituir la cara de un actor de doblaje o de un doble por la del actor principal en planos concretos, manteniendo el resto de la interpretación y la iluminación originales.
- Prototipado de casting: generar versiones de una misma escena con distintas identidades faciales para evaluar encaje antes de rodar.
- Anonimización reversible en material de investigación: sustituir rostros reales por identidades sintéticas de referencia conservando expresiones y movimientos para datasets de vídeo.
- Contenido de marca: adaptar un vídeo presentador a la identidad de un embajador de marca autorizado, con una sola imagen de referencia.
- Localización de campañas: reutilizar un mismo vídeo base con presentadores distintos por mercado, cambiando solo la identidad facial mediante referencias.
- Pruebas de concepto en pipelines de vídeo generativo: validar la integración de CRT-Nodes y MiniMax H3 en ComfyUI antes de escalar a producción.
- Restauración de continuidad en series: mantener la identidad de un personaje entre planos rodados con sustitutos o con cambios de reparto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye vídeos de ejemplo cualitativos (Faceswap_00120.mp4, Faceswap_00114.mp4, Faceswap_00058.mp4, entre otros) sin métricas cuantitativas de identidad, fidelidad o coherencia temporal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende enteramente del modelo base MiniMax H3 y de su cuantización.
- GPU recomendadas: no disponible; el adaptador en sí ocupa 0,3 GB y no añade requisitos propios significativos sobre el modelo base.
- ¿Cabe en GPU de consumo? El LoRA sí; el modelo base MiniMax H3 probablemente no en configuraciones de consumo, aunque no se confirma en la información disponible.
- Opciones de despliegue: ComfyUI con CRT-Nodes (workflow compartido por el autor); otros backends no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| FaceSwap_MiniMaxH3_REF2VA | LoRA sobre MiniMax H3 | Face swap en vídeo por referencia | Apache 2.0 | Hugging Face (UntMods) |
| Alternativas de face swap en vídeo | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre adaptadores equivalentes para MiniMax H3 ni sobre métricas comparables con otras soluciones de face swapping en vídeo, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Requiere el modelo base MiniMax H3 ref2va; no funciona de forma autónoma.
- El vídeo de entrada debe respetar el formato de MH3; vídeos fuera de formato pueden producir resultados incorrectos.
- La fuerza recomendada es 1; no se documenta el comportamiento a otras fuerzas.
- Riesgo de artefactos en rostros ocluidos, perfiles extremos, iluminación muy dura o resoluciones bajas; la poda por umbral reduce artefactos pero no los elimina.
- Sesgos de identidad: el adaptador hereda los sesgos del dataset de entrenamiento y del modelo base, no documentados.
- Riesgo de uso indebido: el face swapping sin consentimiento puede vulnerar derechos de imagen y normativa de protección de datos (RGPD en la UE); se recomienda uso solo con consentimiento explícito.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base MiniMax H3 puede tener condiciones propias que deben verificarse por separado.
- No se documentan limitaciones de idioma ni de contexto porque no aplican a un modelo de vídeo, pero tampoco se documenta el rendimiento en distintos grupos demográficos.
- El autor incluye enlaces de afiliado (RunPod) y donaciones; no afecta a la licencia pero conviene tenerlo en cuenta al evaluar la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/UntMods/FaceSwap_MiniMaxH3_REF2VA
- Ejemplo de vídeo: https://huggingface.co/UntMods/FaceSwap_MiniMaxH3_REF2VA/resolve/main/videos/Faceswap_00120.mp4
- RunPod (referido del autor): https://runpod.io?ref=u7b2habt
- Buy Me a Coffee (autor): https://buymeacoffee.com/designedbycrt
- CRT-Nodes (workflow mencionado, sin URL en la model card): no disponible
