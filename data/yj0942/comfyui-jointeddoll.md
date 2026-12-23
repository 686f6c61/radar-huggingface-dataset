# yj0942/ComfyUI-JointedDoll

## Resumen

ComfyUI-JointedDoll es un paquete de nodos personalizados para ComfyUI, publicado por el usuario yj0942, que convierte a las personas presentes en un vídeo o en una imagen en figuras de tipo muneco articulado (ball-jointed doll). El flujo es de vídeo a vídeo: se introduce una grabación y se obtiene un vídeo final con el sonido original, con soporte para varias personas, asignación de color por persona, tres estilos de muneco y procesamiento por segmentos en vídeos largos.

La ficha corresponde a un espejo de descarga del proyecto; el código fuente, la documentación y las actualizaciones se alojan en el repositorio de GitHub del autor. El paquete se apoya en modelos de segmentación y estimación de cuerpo 3D (etiquetas sam-3d-body y sam-3d-body-dinov3) junto con un modelo opcional de estimación de geometría (MoGe), y no requiere paquetes Python adicionales más allá de los ya presentes en ComfyUI.

Es relevante porque demuestra un caso de uso de posprocesado de vídeo con identidad y sonido preservados, empaquetado como nodos reutilizables y con modelos de terceros redistribuidos bajo licencias permisivas (CC BY 4.0 y Apache 2.0), aunque el código del nodo se distribuye bajo AGPL-3.0-or-later con cláusula de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; pipeline de vídeo a vídeo sobre ComfyUI con segmentación (sam3.1 multiplex), estimación de cuerpo 3D (sam_3d_body_dinov3) y geometría opcional (MoGe) |
| Parametros totales | No disponible (no se publican recuentos de parámetros; los pesos se distribuyen en fp16/bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vídeo/imagen, no de texto) |
| Tipos de cuantizacion | Pesos en fp16 y bf16 (sam3.1_multiplex_fp16, sam_3d_body_dinov3_bf16, moge_2_vitl_normal_fp16); no se documentan cuantizaciones GGUF ni int8/int4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la interfaz y la documentación están en inglés y chino) |
| Licencia | Código: AGPL-3.0-or-later con cláusula de atribución (Copyright 2026 YJ). Modelos de muneco: CC BY 4.0 (modificados). Manos: MHR body model de Meta, Apache 2.0 |
| Formato de pesos | safetensors (fp16/bf16) para los modelos auxiliares; el nodo se distribuye como ZIP con modelos y workflows de ejemplo |
| Version | v0.3.4 |
| Tamano del repositorio | 0,1 GB (espejo de descarga del nodo) |
| Requisitos de ComfyUI | ComfyUI 0.47 o superior |
| Pipeline | video-to-video |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de un paquete de nodos que orquesta varios modelos preentrenados de terceros dentro de ComfyUI. La segmentación de personas y la detección multiplexada se delegan en sam3.1 (sam3.1_multiplex_fp16.safetensors, 1,6 GB), la reconstrucción de cuerpo 3D en sam_3d_body_dinov3_bf16.safetensors (2,6 GB) y, de forma opcional, la estimación de geometría en moge_2_vitl_normal_fp16.safetensors (0,6 GB). Sobre esas salidas, el nodo aplica los mallas de muneco articulado (rigged) para sustituir la apariencia de las personas por la de una figura de bola articulada.

Los modelos de muneco provienen de "Rigged Characters" de MotionStreamStudios y de "Ball Joint Doll Basemesh" y "Ball Joint Doll Rigged Basemesh - Male ver" de ChamberSu, ambos en Sketchfab bajo CC BY 4.0 y modificados para este paquete; las manos usan el MHR body model de Meta bajo Apache 2.0. No se publican datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, porque el autor no entrena modelos base. Tampoco se documentan innovaciones técnicas propias más allá de la integración en ComfyUI, la asignación de color por persona, el soporte de múltiples personas y el procesamiento por segmentos para vídeos largos.

## Capacidades

- Conversión de vídeo a vídeo: transforma a las personas de un vídeo en munes articulados y conserva el audio original.
- Conversión de imagen a imagen: plantilla específica (JointedDoll_image) para fotografías.
- Soporte de múltiples personas en la misma escena, con asignación de color estable por persona para que no se mezclen.
- Tres estilos de muneco seleccionables.
- Modo de persona única: permite conservar solo a una persona del vídeo.
- Procesamiento por segmentos para vídeos largos.
- Inferencia local dentro de ComfyUI, sin paquetes Python adicionales.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo de lenguaje natural, al no ser un modelo de lenguaje.

## Casos de uso

- Posproducción de vídeo creativo: sustituir a los actores de una grabación por munes articulados manteniendo el audio original, útil para piezas de animación, videoclips o contenido experimental sin volver a rodar.
- Anonimización de personas en vídeos: al reemplazar los cuerpos por munes se reduce la exposición de la identidad visual de los sujetos, con la ventaja de conservar la expresión de movimiento y el sonido.
- Creación de contenido para redes sociales: generar versiones estilizadas de vídeos existentes con tres estilos de muneco y asignación de color por persona para mantener la legibilidad en escenas con varios sujetos.
- Prototipado de animación y previsualización: usar la salida como referencia de movimiento para animadores, ya que el pipeline estima pose y cuerpo 3D antes de aplicar el muneco.
- Procesado de vídeos largos por lotes: el soporte de segmentación permite tratar grabaciones extensas en fragmentos, encajando en flujos de trabajo de ComfyUI con colas de trabajos.
- Educación y demostraciones técnicas: ilustrar conceptos de segmentación, estimación de cuerpo 3D y retargeting de malla dentro de ComfyUI con workflows de ejemplo incluidos en el ZIP.
- Investigación en visión por computador: servir como banco de pruebas para combinar sam3.1, sam_3d_body y MoGe en una misma cadena de nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 16 GB o más, según la documentación del autor.
- Modelos auxiliares: sam3.1_multiplex_fp16 (1,6 GB), sam_3d_body_dinov3_bf16 (2,6 GB) y moge_2_vitl_normal_fp16 (0,6 GB, opcional); el consumo real de VRAM depende de la resolución y la longitud del vídeo.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se ha probado en Windows con tarjeta NVIDIA. Por el requisito de 16 GB, encajan GPU de gama alta de consumo (por ejemplo, RTX 4080/4090 con 16-24 GB) y GPU de centro de datos (A100, H100) si se necesita más margen.
- Cabe en GPU de consumo: sí, siempre que se cumpla el umbral de 16 GB recomendado.
- Despliegue: exclusivamente como nodos personalizados de ComfyUI (carpeta custom_nodes), con ComfyUI 0.47 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de alternativas en la información proporcionada. Como referencia estructural, el paquete se apoya en modelos de terceros que sí tienen alternativas conocidas en el ecosistema ComfyUI (segmentación con SAM, estimación de cuerpo 3D con modelos tipo SMPL/MHR y estimación de geometría con Depth Anything o MiDaS), pero no se han publicado métricas que permitan una comparación rigurosa.

| Aspecto | ComfyUI-JointedDoll | Alternativas |
|---|---|---|
| Tipo | Paquete de nodos ComfyUI (vídeo a vídeo con munes) | No disponible |
| Licencia | AGPL-3.0-or-later con atribución; modelos CC BY 4.0 y Apache 2.0 | No disponible |
| Requisitos | ComfyUI 0.47+, 16 GB VRAM recomendados | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Licencia AGPL-3.0-or-later con cláusula de atribución para el código: el uso en servicios en red puede obligar a liberar el código derivado; revisar NOTICE.md y LICENSES/ antes de un uso comercial.
- Los modelos de muneco son CC BY 4.0 y las manos Apache 2.0: es obligatorio mantener la atribución a MotionStreamStudios, ChamberSu y Meta.
- Requisito de 16 GB de VRAM recomendado: en GPU de consumo con menos memoria puede fallar o requerir reducir resolución o segmentar el vídeo.
- Solo se ha probado en Windows con GPU NVIDIA; el comportamiento en Linux, macOS o aceleradores no NVIDIA no está documentado.
- Es un espejo de descarga: la versión del espejo puede quedar desactualizada respecto al repositorio de GitHub.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad de la conversión; la fidelidad del resultado depende de los modelos de segmentación y de cuerpo 3D subyacentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en producción.
- La documentación está en inglés y chino; no hay versión en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/yj0942/ComfyUI-JointedDoll
- Repositorio de código fuente: https://github.com/1113800942/ComfyUI-JointedDoll
- Modelo sam3.1 (Comfy-Org): https://huggingface.co/Comfy-Org/sam3.1
- Modelo sam-3d-body (Comfy-Org): https://huggingface.co/Comfy-Org/sam-3d-body
- Modelo MoGe (Comfy-Org): https://huggingface.co/Comfy-Org/MoGe
- Espejo de descarga: sustituir huggingface.co por hf-mirror.com en la URL de Hugging Face
