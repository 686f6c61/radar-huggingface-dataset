# yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot

## Resumen

MiniMax H3 es un modelo de generación de vídeo a partir de imagen (image-to-video) con salida conjunta de audio y vídeo, desarrollado por MiniMaxAI. Esta ficha concreta, publicada por el usuario yichengup, no es el checkpoint oficial, sino una cuantización int8 en un único archivo safetensors (20,97 GB) pensada para ejecutarse en ComfyUI 0.32 o superior mediante el nodo `Load Diffusion Model`. El autor (Yicheng) indica que parte del release oficial podado de H3, lo ha ajustado y cuantizado, y que no ha reentrenado los pesos.

La relevancia de esta variante es práctica: reduce el peso del checkpoint oficial a un solo archivo de ~21 GB y lo integra en el flujo de ComfyUI, con un workflow preconstruido publicado en RunningHub. El modelo está afinado para que la acción rápida tenga más energía (golpes, carreras, gestos bruscos) y para que el movimiento cotidiano y los detalles finos (pelo, tela, follaje) sigan moviéndose de forma natural entre keyframes.

La información pública disponible es escasa: la model card no detalla arquitectura, número de parámetros, longitud de contexto, idiomas ni datos de entrenamiento. La licencia es la MiniMax H3 Community License, que restringe ciertos usos (por ejemplo, generar la imagen de personas reales sin consentimiento).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax H3; no se detalla en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (tensorwise + convrot) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors, archivo único (20,97 GB) |
| Modelo base | MiniMaxAI/MiniMax-H3 (finetune) |
| Pipeline | image-to-video (con audio) |
| Cargador | `Load Diffusion Model` (ComfyUI 0.32+) |
| Tamaño del repo | 21,0 GB |
| Text encoder y VAE | los estándar de H3 (sin componentes personalizados) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, componentes de audio) en la documentación proporcionada. La model card solo indica que se trata de una variante del release oficial podado de MiniMax H3, ajustada y cuantizada por Yicheng, y que los pesos no se han reentrenado. Los archivos incluyen un `NOTICE` que registra que los pesos fueron modificados respecto al release oficial.

La cuantización aplicada es int8 con esquema tensorwise más convrot, empaquetada en un único safetensors. El text encoder y los VAE son los estándar de H3, por lo que no se requiere ningún componente adicional para cargarlo en ComfyUI. No hay datos públicos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video) con salida de audio y vídeo.
- Ejecución de acción rápida con mayor energía: carreras, golpes y gestos bruscos ganan peso visual frente al checkpoint estándar.
- Movimiento cotidiano natural: caminar, girar y gestos pequeños mantienen un ritmo pausado sin rigidez.
- Preservación de movimiento en detalles finos: pelo, tela y follaje siguen animándose entre poses clave.
- Integración directa en ComfyUI mediante el nodo `Load Diffusion Model` (versión 0.32 o superior).
- Workflow preconstruido (`minimax h3 ref · fighting`) disponible en RunningHub, en sitio internacional y en China.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual en la información disponible.

## Casos de uso

- Previsualización de animáticas con audio: a partir de un fotograma clave se genera un clip corto con sonido para validar ritmo y puesta en escena antes de producir la animación final en un motor 3D.
- Prototipado de secuencias de acción para videojuegos: el sesgo hacia movimiento explosivo permite generar referencias rápidas de golpes y carreras que el equipo de animación usa como guía de timing.
- Creación de contenido para redes sociales: clips breves image-to-video con audio integrado, generados en ComfyUI con un único checkpoint de ~21 GB que cabe en GPUs de gama alta de consumo.
- Storyboards animados para publicidad: se parte de un frame de estilo aprobado y se animan movimientos moderados de cámara y sujeto, manteniendo el look del keyframe original.
- Pruebas de concepto de VFX: simulación de elementos finos en movimiento (pelo, ropa, vegetación) para evaluar la viabilidad de un plano antes de invertir en simulación física.
- Docencia y demostraciones de IA generativa: el workflow publicado en RunningHub permite ejecutar el modelo en la nube sin montar infraestructura local, útil para talleres y clases.
- Iteración de dirección de arte: comparar el checkpoint estándar con esta variante afinada para decidir qué grado de "punch" en el movimiento encaja con el proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint pesa 20,97 GB en int8, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más la memoria del text encoder, los VAE y las activaciones durante la generación.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del checkpoint, encajan GPUs con 24 GB o más de VRAM (RTX 4090, A100, H100); en GPUs de 16 GB o menos es probable que no quepa sin técnicas adicionales de offloading, que no se documentan.
- ¿Cabe en GPU de consumo? Con 24 GB de VRAM (RTX 4090) es el escenario más plausible según el tamaño del archivo, aunque el autor no lo confirma.
- Opciones de despliegue: ComfyUI 0.32+ con el nodo `Load Diffusion Model`; también ejecutable en la nube mediante el workflow de RunningHub publicado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimax_h3-tyc-zs05-ltxqnorm-int8-convrot (esta ficha) | no disponible | no disponible | safetensors int8, 20,97 GB | MiniMax H3 Community License | Hugging Face, RunningHub |
| MiniMaxAI/MiniMax-H3 (oficial) | no disponible | no disponible | no disponible en la información | MiniMax H3 Community License | Hugging Face |
| Otras variantes de MiniMax H3 | no disponible | no disponible | no disponible | MiniMax H3 Community License | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El sesgo hacia movimiento agresivo puede provocar tearing, mezclas o deriva en acciones rápidas, y arrastrar objetos cercanos al sujeto en movimiento. Funciona mejor en planos cortos y movimientos de cámara moderados.
- Es un finetune no reentrenado: los pesos difieren del release oficial y el archivo `NOTICE` documenta esas modificaciones; los resultados no serán idénticos a los del modelo base.
- Licencia MiniMax H3 Community License: prohíbe generar la imagen de personas reales sin consentimiento, contenido ilegal y cualquier uso vetado por la licencia upstream. Es imprescindible revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- No hay información pública sobre sesgos demográficos, riesgo de alucinación visual o limitaciones idiomáticas del modelo base.
- La cuantización int8 puede introducir pérdida de calidad frente al checkpoint oficial en precisión completa; el autor no publica métricas de esa degradación.
- Requiere ComfyUI 0.32 o superior; versiones anteriores no cargarán el archivo con el nodo indicado.
- No se documentan límites de duración de clip, resolución de salida ni requisitos exactos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia (referencia upstream): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Workflow en RunningHub (sitio internacional): https://www.runninghub.ai/post/2124859013204983810/?inviteCode=rh-v1091
- Workflow en RunningHub (sitio China): https://www.runninghub.cn/post/2124852615547801601/?inviteCode=cn-v1079
