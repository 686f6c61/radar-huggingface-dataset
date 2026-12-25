# Serqan/MotionSmith-Painter

## Resumen

MotionSmith-Painter (titulado internamente "MotionSmith LensArt for Substance 3D Painter: ComfyUI backend") es un repositorio de Serqan que aloja el instalador de backend para un plugin de Adobe Substance 3D Painter. El plugin genera texturas con IA (proyección de texturas y mapas PBR) dentro de Painter, delegando la inferencia en un servidor ComfyUI local. Este repositorio no contiene pesos de modelo ni el plugin en sí: solo el archivo de instalación que despliega ComfyUI y los nodos personalizados necesarios.

El setup instala ComfyUI junto con nodos como ComfyUI-Chord (de Ubisoft La Forge), Ultimate SD Upscale e IP-Adapter, y prepara una estructura de carpetas (`ComfyUI\models\`) donde el usuario debe colocar manualmente los checkpoints y modelos auxiliares que desee emplear: SD 1.5, SDXL, FLUX, SD 3.5, Z-Image, Qwen-Image, ControlNets, LoRAs, upscalers, IP-Adapter, detectores de rostro para ADetailer y ficheros de AI Delight.

Es relevante ahora porque permite montar un pipeline local de generación de texturas PBR para artistas 3D sin depender de servicios en la nube, aunque requiere Windows 64-bit, Git, Python 3.11/3.12 y, en la práctica, una GPU NVIDIA para un rendimiento utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de backend/instalador; la arquitectura depende de los modelos que cargue el usuario en ComfyUI (SD 1.5, SDXL, FLUX, SD 3.5, Z-Image, Qwen-Image) |
| Parametros totales | No disponible (no incluye pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los checkpoints y del backend de ComfyUI) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 (solo para el archivo de setup); ComfyUI, nodos y modelos mantienen sus propias licencias |
| Formato de pesos | No incluido; el setup espera safetensors (p. ej. `chord_v1.safetensors`) y otros ficheros en `ComfyUI\models\` |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino un paquete de instalación y configuración. El script `MotionSmith_Painter-setup_backend.bat` descarga e instala ComfyUI, selecciona la build de PyTorch adecuada para la GPU del usuario (opciones `auto`, `cu126`, `cu128`, `cu130` o `cpu`) y añade los nodos personalizados que consume el plugin: CHORD (Ubisoft La Forge), Ultimate SD Upscale e IP-Adapter en el modo `--minimal`. El plugin de Painter se comunica con el servidor local mediante `run_comfyui_lensart.bat`.

No hay datos de entrenamiento, RLHF/DPO ni innovaciones algorítmicas propias del autor: el comportamiento depende de los modelos de difusión que el usuario descargue por separado (checkpoints SD 1.5/SDXL, FLUX, SD 3.5, Z-Image, Qwen-Image, ControlNets de depth/normal/canny/pose/union, LoRAs, upscalers 4x-UltraSharp, IP-Adapter y detectores de rostro Ultralytics).

## Capacidades

- Generación y proyección de texturas con IA dentro de Adobe Substance 3D Painter mediante un panel denominado LensArt.
- Producción de mapas PBR y modo Anti-Shade usando CHORD (ComfyUI-Chord).
- Soporte de pipelines condicionados por ControlNet: depth, normal, canny, pose y union.
- Referencia de estilo mediante IP-Adapter / CLIP Vision.
- Upscaling con modelos tipo 4x-UltraSharp a través de Ultimate SD Upscale.
- Detección de rostros para ADetailer (Ultralytics BBox).
- "AI Delight" mediante los ficheros `shadowremoval.pkl` y `refinement.pkl` ubicados en `shadow_r`.
- Gestión de servidor local ComfyUI (inicio, conexión y refresco desde el panel Models del plugin).
- Opciones de instalación por CLI: `--dir`, `--cuda`, `--minimal`, `--update`, `--yes`.
- Comprobación de integridad del paquete mediante SHA-256 publicado.

## Casos de uso

- Texturizado PBR en producción 3D: el artista trabaja dentro de Substance 3D Painter y LensArt envía la petición al ComfyUI local, recibiendo mapas alineados con la malla sin salir de la aplicación.
- Prototipado rápido de materiales: con SDXL o FLUX configurados en ComfyUI, se generan variantes de textura desde prompts y se comparan sobre el modelo 3D antes de esculpir detalle manual.
- Proyección guiada por geometría: el uso de ControlNets de depth, normal, canny, pose y union permite condicionar la textura a la topología y a las curvas del bake.
- Transferencia de estilo entre assets: con IP-Adapter y CLIP Vision se replican estilos de referencia sobre nuevas piezas manteniendo consistencia en una biblioteca.
- Limpieza de iluminación horneada (delight): el modo AI Delight, con `shadowremoval.pkl` y `refinement.pkl`, elimina sombras y ajusta el albedo tras un bake.
- Ampliación de resolución de texturas: Ultimate SD Upscale con 4x-UltraSharp permite subir texturas de baja resolución sin repintar manualmente.
- Retoque de personajes con ADetailer: los detectores de rostro en `ultralytics\bbox` automatizan el refinado de zonas faciales en texturas de personajes.
- Automatización por lotes en estudio: combinando `--minimal`, `--update` y `--yes` se replican entornos homogéneos en varias estaciones de trabajo Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows de 64 bits.
- GPU: NVIDIA con driver actualizado; sin GPU, el setup instala PyTorch para CPU, que el autor describe como "muy lento".
- VRAM: no disponible de forma cerrada; depende del modelo que se cargue en ComfyUI (SD 1.5 frente a SDXL, FLUX, SD 3.5, Qwen-Image, Z-Image). No se han publicado cifras específicas para este backend.
- GPU recomendadas: no disponible; el instalador soporta builds CUDA `cu126`, `cu128`, `cu130`, `auto` y `cpu`, lo que cubre desde GPUs con soporte CUDA 12.6 en adelante.
- Cabida en GPU de consumo: no confirmada en la información; viable para modelos SD 1.5/SDXL en GPUs de consumo con VRAM suficiente, pero depende de cada checkpoint y de las extensiones activas.
- Software auxiliar: Git, Python 3.11 o 3.12 (64 bits) en el PATH, y varios GB de disco libre más espacio para los modelos.
- Opciones de despliegue: ComfyUI como servidor local, con los nodos ComfyUI-Chord, Ultimate SD Upscale e IP-Adapter; el plugin de Painter se conecta al endpoint local.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | MotionSmith-Painter (setup) | Backend ComfyUI manual | Servicios de generación de texturas en la nube |
|---|---|---|---|
| Tipo | Instalador de backend para plugin de Painter | Instalación de ComfyUI gestionada a mano | Herramientas SaaS |
| Pesos incluidos | No | No | No (siempre remoto) |
| GPU requerida | NVIDIA recomendada (CPU muy lento) | NVIDIA recomendada | No (cálculo en servidor) |
| Licencia | Apache 2.0 solo en el setup; CHORD con licencia de investigación | Según cada componente | Propietaria |
| Coste local | Cero en licencias (si las de cada modelo lo permiten) | Cero en licencias | Suscripción |
| Reproducibilidad | Alta (instalación versionada y SHA-256) | Media | Baja |

No se ha encontrado en la información proporcionada comparativa con repositorios similares concretos; los datos de descargas y likes del repo son cero en el momento de la consulta.

## Limitaciones y advertencias

- Este repositorio no incluye el plugin de Painter ni los pesos de ningún modelo: sin descargar los checkpoints por separado el sistema no funciona.
- CHORD, instalado por el setup, está publicado bajo Ubisoft Machine Learning License (Research-Only - Copyleft). Se usa para los mapas PBR y el modo Anti-Shade y debe revisarse antes de cualquier uso comercial.
- La licencia Apache 2.0 del repositorio solo cubre el archivo de instalación; ComfyUI, los nodos y los modelos tienen licencias propias.
- Requiere Windows 64 bits, Git y Python 3.11/3.12 en PATH; no se documenta soporte para Linux ni macOS.
- El autor advierte de que la ejecución en CPU es muy lenta; sin GPU NVIDIA el flujo de trabajo en Painter resulta impracticable para texturas de resolución alta.
- La proyección de texturas depende de la calidad de los ControlNets y del bake; pueden aparecer artefactos en costuras UV, zonas con geometría compleja o materiales especulares.
- No se han publicado benchmarks ni métricas de calidad en la información disponible.
- Repositorio recién creado (22-12-2026) con 0 descargas y 0 likes: la comunidad de usuarios y la documentación de errores es todavía inexistente.
- El estado del instalador se verifica con la salida del script de setup, que muestra `WITH PROBLEMS` si hay fallos; no se describen diagnósticos más detallados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-Painter
- Descarga del backend (ZIP): https://huggingface.co/Serqan/MotionSmith-Painter/resolve/main/Backend/MotionSmith_Painter-setup_backend.zip
- Checksum SHA-256: https://huggingface.co/Serqan/MotionSmith-Painter/resolve/main/Backend/MotionSmith_Painter-setup_backend.zip.sha256
- ComfyUI-Chord (Ubisoft La Forge): https://github.com/ubisoft/ComfyUI-Chord
- Git para Windows: https://git-scm.com/download/win
- Python para Windows: https://www.python.org/downloads/windows/
