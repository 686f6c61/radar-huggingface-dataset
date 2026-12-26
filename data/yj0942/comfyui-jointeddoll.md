# yj0942/ComfyUI-JointedDoll

## Resumen

Jointed Doll (球关节人偶) v0.3.4 es un paquete de nodos personalizados para ComfyUI que convierte a las personas presentes en un vídeo o en una imagen fija en figuras de tipo muñeco articulado (ball-jointed doll), manteniendo el audio original en la salida. El desarrollo pertenece al usuario yj0942, que mantiene el código fuente en GitHub y publica en Hugging Face únicamente un espejo de descarga del paquete y de sus recursos asociados.

El flujo técnico combina segmentación y seguimiento de personas (SAM 3.1 multiplex), estimación de pose y forma corporal 3D (SAM 3D Body con backbone DINOv3) y, de forma opcional, estimación geométrica de la escena (MoGe 2) para componer el render de la marioneta sobre el vídeo original. El componente de segmentación y pose proviene de distintos repositorios de Comfy-Org, mientras que las mallas de los muñecos son recursos 3D adaptados de modelos de Sketchfab (CC BY 4.0).

Su relevancia es operativa más que de investigación: encapsula un pipeline de vídeo-a-vídeo con identidad de color por persona, tres estilos de muñeco y procesamiento por segmentos para vídeos largos, todo dentro de la interfaz de ComfyUI sin dependencias de Python extra y sin publicar benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline sobre SAM 3.1 (segmentación multiplex), SAM 3D Body con DINOv3 (pose y forma 3D) y MoGe 2 ViT-L (geometría, opcional); mallas de muñeco articulado |
| Parametros totales | No disponible (depende de los checkpoints SAM 3.1, SAM 3D Body y MoGe 2 cargados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | fp16 (`sam3.1_multiplex_fp16`), bf16 (`sam_3d_body_dinov3_bf16`), fp16 (`moge_2_vitl_normal_fp16`); otras variantes pueden seleccionarse en el nodo de carga |
| Idiomas soportados | No disponible (pipeline visual; la documentación del paquete está en inglés y chino) |
| Licencia | Código: AGPL-3.0-or-later con cláusula de atribución (Copyright 2026 YJ). Modelos de muñeco: CC BY 4.0 (modificados). Manos: MHR body model de Meta, Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Jointed Doll no es un modelo entrenado desde cero, sino un sistema de nodos de ComfyUI que orquesta tres modelos preentrenados. En primer lugar, SAM 3.1 en su variante multiplex (fp16, 1,6 GB) segmenta y sigue a las personas a lo largo del vídeo, asignando a cada individuo un identificador y un color propio. En segundo lugar, SAM 3D Body con backbone DINOv3 (bf16, 2,6 GB) estima la pose y la forma corporal 3D de cada persona segmentada. En tercer lugar, de manera opcional, MoGe 2 ViT-L (fp16, 0,6 GB) estima la geometría de la escena. Sobre esas salidas, el paquete sustituye la apariencia de cada persona por una malla de muñeco articulado en uno de los tres estilos disponibles y recompone el fotograma con el audio original.

Los recursos 3D proceden de mallas adaptadas de Sketchfab: "Rigged Characters" de MotionStreamStudios y "Ball Joint Doll Basemesh" y "Ball Joint Doll Rigged Basemesh - Male ver" de ChamberSu, todas bajo CC BY 4.0 y modificadas para el paquete; las manos usan el MHR body model de Meta (Apache 2.0). No se publican datos de entrenamiento, tokens, composición de dataset ni fases de RLHF/DPO, ya que el paquete reutiliza modelos existentes. Tampoco se documentan innovaciones como decodificación especulativa; la característica técnica destacada es el procesamiento por segmentos para vídeos largos y el mantenimiento de la identidad de color por persona en escenas con varias figuras.

## Capacidades

- Conversión de vídeo a vídeo: toma un vídeo, detecta a las personas y reemplaza su apariencia por un muñeco articulado, conservando el audio original.
- Conversión de imagen a imagen: transforma una imagen fija con personas en un muñeco articulado con el estilo seleccionado.
- Seguimiento multipersona con color por individuo, para que cada figura mantenga su identidad a lo largo del clip.
- Selección de una sola persona: permite aislar y transformar únicamente a un individuo del vídeo o de la imagen.
- Tres estilos de muñeco disponibles (el README menciona, entre otros, los estilos shell y athletic).
- Procesamiento por segmentos para vídeos largos, evitando procesar todo el clip de una vez.
- Estimación de geometría de escena opcional mediante MoGe 2 para integrar el muñeco en el entorno original.
- Integración como nodos de ComfyUI con cuatro flujos de trabajo de ejemplo incluidos en el paquete.
- Generación de imágenes de referencia (vistas frontal, lateral y trasera de dos muñecos) para usarlas como reference images en modelos de vídeo como MiniMax H3.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes ni multilingües en sentido estricto.

## Casos de uso

- Postproducción de vídeo musical o de baile: el flujo `JointedDoll_video` convierte a los bailarines en muñecos articulados manteniendo el audio original, útil para canales con estética de stop-motion o de juguete.
- Anonimización creativa de personas en grabaciones: al sustituir los cuerpos por mallas de muñeco y mantener el color por persona, se evita mostrar rostros y cuerpos reales en material que se va a publicar.
- Creación de avatares de marca: con el flujo `JointedDoll_image` se transforman fotos de producto o de presentadores en un personaje de muñeco consistente con uno de los tres estilos.
- Generación de material de referencia para modelos de vídeo: las vistas frontal, lateral y trasera incluidas en `reference_images/` sirven como reference images para modelos como MiniMax H3 en lugar de describir el personaje con texto.
- Producción de vídeos de juguete o animación artesanal: el procesamiento por segmentos permite abordar clips largos sin cargar todo el vídeo de una sola vez en memoria.
- Prototipado rápido en ComfyUI: al no requerir paquetes Python adicionales y ofrecer plantillas (`JointedDoll_video` y `JointedDoll_image`), un artista técnico puede iterar sobre estilos y color por persona sin montar un pipeline propio.
- Investigación sobre retargeting de pose a mallas articuladas: el paquete expone de facto un pipeline de segmentación, pose 3D y geometría que puede reutilizarse o modificarse para experimentar con otras mallas de muñeco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete no es un modelo de lenguaje ni de visión con métricas estándar (MMLU, HumanEval, GSM8K); la model card solo documenta requisitos de entorno (ComfyUI 0.47 o superior, 16 GB de VRAM recomendados, probado en Windows con GPU NVIDIA) y tamaños de los checkpoints.

## Requisitos de hardware

- VRAM recomendada: 16 GB o más, según la model card.
- Checkpoints cargados: SAM 3.1 multiplex fp16 (1,6 GB), SAM 3D Body DINOv3 bf16 (2,6 GB) y, opcionalmente, MoGe 2 ViT-L fp16 (0,6 GB); el total ronda los 4,8 GB en pesos, más los buffers de procesamiento de vídeo y mallas.
- GPU recomendadas: no especificadas; la card indica que se ha probado en Windows con tarjetas NVIDIA. Por el rango de VRAM recomendado (16 GB), encajan tarjetas de gama alta de consumo como la RTX 4090 (24 GB) o la RTX 4080 (16 GB); no se documenta compatibilidad con GPU de gama media o inferior.
- Cabe en consumer GPU: previsiblemente en tarjetas NVIDIA con 16 GB o más (confirmado en RTX 4080/4090 por los requisitos publicados), no se garantiza en tarjetas con menos VRAM.
- Despliegue: como paquete de nodos en ComfyUI (`ComfyUI/custom_nodes/`), sin dependencias Python adicionales; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Requisitos de VRAM | Estado |
|---|---|---|---|---|
| Jointed Doll v0.3.4 | Nodos ComfyUI con segmentación SAM 3.1, pose 3D SAM 3D Body y geometría MoGe 2 | AGPL-3.0-or-later (código), CC BY 4.0 (mallas) | 16 GB recomendados | Publicado en GitHub y espejo en HF |
| ComfyUI-SAM (nodos oficiales de ComfyUI para SAM 3.x) | Nodos de segmentación | Según el repositorio de ComfyUI | No disponible | Disponible en ComfyUI |
| Modelos de vídeo de referencia como MiniMax H3 | Generación de vídeo a partir de reference images | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas; la tabla recoge solo la información disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0-or-later con cláusula de atribución: el uso en producción, incluso como servicio en red, obliga a liberar el código modificado bajo la misma licencia y a mantener la atribución.
- Las mallas de los muñecos están bajo CC BY 4.0, por lo que cualquier redistribución debe citar a MotionStreamStudios y ChamberSu; las manos están bajo Apache 2.0 (MHR body model de Meta).
- Riesgo de rigidez de la transformación: al sustituir el cuerpo real por una malla articulada, la expresividad, el vestuario y los rasgos finos del sujeto no se conservan; solo se preservan identidad de color por persona y pose.
- Dependencia de la segmentación y del seguimiento: si SAM 3.1 multiplex falla en escenas con oclusión o varios sujetos muy solapados, la asignación de color por persona puede intercambiarse.
- Requisitos de entorno: se recomienda ComfyUI 0.47 o superior y 16 GB de VRAM; no se ha documentado el funcionamiento en CPU ni en GPU no NVIDIA.
- El repositorio en Hugging Face es solo un espejo de descarga (0,4 GB); las actualizaciones, la documentación y la licencia vigente están en GitHub, con lo que el usuario debe verificar la sincronización entre ambos.
- Idiomas soportados no disponibles; la documentación está en inglés y chino, y la ficha no aclara el tratamiento de enlaces o rótulos dentro del vídeo.
- No se han publicado benchmarks ni garantías de calidad en producción; las pruebas documentadas se limitan a Windows con GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/yj0942/ComfyUI-JointedDoll
- GitHub (código fuente, documentación y actualizaciones): https://github.com/1113800942/ComfyUI-JointedDoll
- SAM 3.1 (checkpoints de Comfy-Org): https://huggingface.co/Comfy-Org/sam3.1
- SAM 3D Body (checkpoints de Comfy-Org): https://huggingface.co/Comfy-Org/sam-3d-body
- MoGe 2 (checkpoints de Comfy-Org): https://huggingface.co/Comfy-Org/MoGe
- Imágenes de ejemplo (raw del repositorio): https://raw.githubusercontent.com/1113800942/ComfyUI-JointedDoll/main/docs/images/dance.webp
