# tazmannner/H3-Image-to-Splat

## Resumen

H3 Image-to-Splat es un conjunto de flujos de trabajo para ComfyUI que convierte una sola imagen en un modelo 3D de Gaussian splatting de forma local y con un solo clic. Lo publica el usuario tazmannner en Hugging Face bajo licencia MIT y combina varios modelos: MiniMax H3 para generar orbitas de camara a partir de la imagen, SAM 3.1 para segmentar al personaje, VGGT-1B para estimar las camaras, gsplat para entrenar el splat y de nuevo MiniMax H3 para redibujar los renders del splat y afinar el resultado.

No es un modelo de pesos unicos, sino un paquete de orquestacion: el repositorio pesa 0,0 GB y contiene los JSON de los flujos, los nodos personalizados necesarios y los enlaces de descarga de los modelos que consume. La relevancia actual esta en que demuestra un pipeline completo de image-to-3D ejecutable en hardware de consumo de gama alta, con un resultado en formato estandar `.ply` de 3DGS que se abre en cualquier visor de splats.

El autor advierte explicitamente de que los flujos compartidos no se han probado de principio a fin y que no se ha probado nada en Windows. Es, por tanto, un proyecto experimental y de investigacion mas que una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo sobre ComfyUI (difusion MiniMax H3, segmentacion SAM 3.1, VGGT-1B, gsplat) |
| Parametros totales | No disponible (depende de los modelos componentes; el text encoder Qwen3-VL es de 32B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos int8 con convrot (pruned_int8_convrot) para los modelos de difusion y el text encoder; fp16 para el VAE |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors para los modelos componentes; salida en `.ply` (3DGS estandar) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado propio, sino dos grafos de ComfyUI (`image_to_splat_photo.json` e `image_to_splat_anime.json`) que encadenan modelos preentrenados. El primero esta pensado para fotos, accion real, cosplay y renders realistas y usa RealESRGAN x2 como upscaler; el segundo para anime e ilustracion cel-shaded y usa AnimeSR dentro de Relay Hires. Ambos comparten la misma topologia y solo difieren en los prompts y el upscaler.

El pipeline tiene ocho etapas: H3 image aisla al personaje sobre un fondo gris de estudio; MiniMax H3 filma dos orbitas desde la unica imagen (una a la altura de los ojos y otra que asciende para ver la parte superior de la cabeza); SAM 3.1 recorta al personaje en cada fotograma con una segunda pista para objetos sostenidos; Relay Hires escala cada orbita a 1,5x; VGGT-1B estima las camaras y gsplat entrena el splat 30.000 pasos; Splat Reference Views selecciona vistas lateral, trasera y de perfil y H3 image dibuja una hoja de personaje; Render Splat Orbit renderiza el splat con sus propias camaras y H3 (Ref2VA + Relay Hires) redibuja el video usando la hoja como referencia; y Fine-tune Splat reentrena el splat sobre el redibujado durante 10.000 pasos. El autor documenta que encadenar mas rondas de render, redibujado y fine-tuning (no incluidas en el flujo de un clic) llevo un splat de anime de 300.000 a 2,2 millones de gaussianas.

## Capacidades

- Conversion de imagen a 3D: genera un Gaussian splat `.ply` estandar a partir de una sola fotografia o ilustracion.
- Generacion de orbitas de camara: MiniMax H3 sintetiza video multiangulo desde una imagen fija.
- Segmentacion de personaje y de objetos sostenidos: SAM 3.1 con dos pistas combinadas.
- Estimacion de poses de camara: VGGT-1B.
- Entrenamiento y refinado de splats: gsplat con 30.000 pasos iniciales y 10.000 de fine-tuning.
- Redibujado guiado por referencia: H3 Ref2VA usa una hoja de personaje para mantener la consistencia entre vistas.
- Upscaling especializado: RealESRGAN x2 para foto y AnimeSR para anime.
- Salida en formato abierto: `.ply` compatible con cualquier visor de splats, mas `views_refined.mp4` y el splat inicial en `v_pose/`.
- Ejecucion local: todo el proceso corre en la maquina del usuario, sin dependencia de APIs externas.

## Casos de uso

- Prototipado rapido de assets 3D: un artista carga una ilustracion de personaje y obtiene en aproximadamente una hora un splat navegable para evaluar silueta y volumen antes de modelar en malla.
- Previsualizacion de cosplay y figuras: a partir de una foto de un traje o una figura, el flujo de foto genera un splat con detalle realista util para presentaciones o catalogos.
- Investigacion en image-to-3D: el pipeline sirve como banco de pruebas reproducible para comparar VGGT, gsplat y el redibujado con difusion en un mismo grafo de ComfyUI.
- Generacion de contenido para videojuegos y VR: el `.ply` resultante se importa en visores de splats y motores compatibles para fondos, NPC estaticos o elementos decorativos.
- Creacion de hojas de personaje consistentes: la etapa Splat Reference Views mas H3 image produce una hoja multiangulo derivada de una unica entrada, util para pipelines de arte conceptual.
- Docencia y demostraciones de Gaussian splatting: el flujo completo, con sus etapas separadas, permite explicar cada componente del proceso en un entorno local con GPU de consumo.
- Refinado iterativo de splats: encadenar rondas de render, redibujado y fine-tuning permite subir el numero de gaussianas y limpiar rostros en personajes de anime, como documenta el autor con Frieren.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los modelos de difusion ocupan 21,0 GB cada uno en int8 y el text encoder Qwen3-VL 27,1 GB, por lo que se requiere una GPU de gran capacidad y carga secuencial de modelos.
- GPU recomendadas: el autor reporta aproximadamente una hora de ejecucion en una RTX 5090; no se documentan tiempos en A100, H100 ni otras GPU.
- GPU de consumo: cabe en tarjetas de gama alta con suficiente VRAM para los modelos int8; no se especifica el minimo exacto.
- Software: ComfyUI 0.45.0, torch 2.13 con CUDA 13.0, toolkit CUDA con `nvcc` de la misma version mayor que torch, `ffmpeg` en el PATH y compilacion de gsplat en el primer uso (unos 75 segundos).
- Nodos personalizados: ComfyUI-H3-Splat, ComfyUI-H3-RelayHires, ComfyUI-H3-FastDerope y ComfyUI-VideoHelperSuite.
- Despliegue: exclusivamente mediante ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput: aproximadamente una hora por imagen en RTX 5090 segun el autor; sin mas datos.

## Comparativa con modelos similares

| Proyecto | Enfoque | Entrada | Salida | Licencia | Estado |
|---|---|---|---|---|---|
| H3 Image-to-Splat | Pipeline ComfyUI multi-modelo | 1 imagen | Splat 3DGS `.ply` | MIT | Experimental, no probado de extremo a extremo |
| TripoSR | Modelo unico feed-forward | 1 imagen | Malla 3D | MIT | Publicado y ampliamente usado |
| InstantMesh | Modelo unico feed-forward | 1 imagen | Malla 3D | No disponible en la informacion | Publicado |
| LGM | Modelo unico feed-forward | 1 imagen | Gaussian splat | No disponible en la informacion | Publicado |

La comparativa es orientativa: H3 Image-to-Splat no es un modelo entrenado sino una orquestacion de modelos existentes, por lo que su calidad depende de MiniMax H3, SAM 3.1, VGGT y gsplat, y su coste computacional es mucho mayor que el de los enfoques feed-forward de una sola pasada.

## Limitaciones y advertencias

- El autor declara que los flujos compartidos no se han ejecutado completos de principio a fin y que nada se ha probado en Windows; cabe esperar fallos y asperezas.
- La accion real funciona mejor que el anime: los splats de anime se leen como pinceladas pictoricas en 3D y algunas vistas se sostienen peor que otras.
- El splat inicial sale blando porque MiniMax H3 dibuja cada fotograma de forma ligeramente distinta y el entrenamiento promedia las diferencias; el afilado depende del redibujado y del fine-tuning.
- La calidad depende de la segmentacion: si SAM 3.1 no aisla bien al personaje o a los objetos sostenidos, el splat arrastra artefactos.
- Requiere descargar varios modelos de 21 a 27 GB y compilar gsplat, lo que exige GPU de gama alta, toolkit CUDA y espacio en disco considerable.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion cuantitativa del resultado 3D.
- La licencia MIT cubre el repositorio, pero el uso comercial de los modelos componentes (MiniMax H3, SAM 3.1, VGGT) queda sujeto a sus propias licencias, que no se detallan en la informacion disponible.
- Proyecto sin descargas ni likes en el momento de la consulta y publicado en diciembre de 2026; no hay senales de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tazmannner/H3-Image-to-Splat
- Nodo ComfyUI-H3-Splat: https://github.com/tazmannner/ComfyUI-H3-Splat
- Nodo ComfyUI-H3-RelayHires: https://github.com/tazmannner/ComfyUI-H3-RelayHires
- Nodo ComfyUI-H3-FastDerope: https://github.com/tazmannner/ComfyUI-H3-FastDerope
- ComfyUI-VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- Pesos MiniMax H3 Image: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Pesos MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
