# Serqan/MotionSmith-Mocap-Blender-Addon

## Resumen

MotionSmith Mocap es una extensión (add-on) gratuita para Blender 5.2 LTS en Windows x64 que permite realizar captura de movimiento (mocap) sin marcadores a partir de vídeo offline y streaming de cámara en tiempo real. No es un modelo de lenguaje ni una red neuronal publicada como pesos: se trata de un complemento GPL-3.0 que actúa como interfaz entre Blender y un runtime externo propietario denominado MotionSmith V2 Mocap Runtime, que es quien ejecuta los modelos de IA de captura de movimiento.

El complemento integra seis modelos de IA offline para vídeo (GEM-X, FlowHMR, ExMR, GVHMR, PromptHMR y MAMMA multicámara) y un sistema de enlace en vivo llamado PEAR Live Link que acepta webcam de PC, cámara IP Android (HTTP/RTSP) o un stream externo de escritorio de mocap RGB en 127.0.0.1:49168. Funciona de forma autónoma o conectado con MotionSmith Animate, incluyendo retargeting a Mixamo/Rigify, biblioteca de mocap y grabación de tomas en Actions ranuradas de Blender 5.2.

Su relevancia radica en que ofrece un flujo de mocap completo y gratuito dentro de Blender, sin necesidad de trajes ni marcadores, con soporte para dedos (calibración anatómica de palma de 3 DOF), shape keys de ARKit y corrección de movimiento. La información disponible corresponde a la ficha de un complemento, no a un modelo de IA con pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (complemento de Blender; los modelos de IA residen en el runtime externo MotionSmith V2 Mocap Runtime) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | No disponible (el complemento se distribuye como ZIP de extensión de Blender, 106 KB, v0.0.3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de los modelos de IA subyacentes: el repositorio contiene únicamente el complemento de Blender (ZIP de 106 KB) y no publica pesos ni documentación técnica de las redes. Los modelos de captura de movimiento mencionados (GEM-X, FlowHMR, ExMR, GVHMR, PromptHMR y MAMMA) se ejecutan desde un runtime externo que el usuario debe descargar por separado desde la web del fabricante y colocar en `%LOCALAPPDATA%\MotionSmith\Mocap\`.

La innovación destacable a nivel de producto es la integración con Blender 5.2: el complemento gestiona la decodificación de vídeo, la corrección de movimiento, el remuestreo SO(3) SLERP para vídeos por debajo de 30 fps con eliminación automática de fotogramas duplicados (pulldown) y el suavizado SO(3) seleccionable de GEM-X. No se detalla si hubo entrenamiento con RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Captura de movimiento offline desde vídeo mediante seis modelos de IA: GEM-X (opción por defecto, sin clave de API), FlowHMR, ExMR, GVHMR, PromptHMR y MAMMA multicámara.
- Funciones de MAMMA: detección de personas (Find People) y corrección de movimiento (Motion Correction).
- Remuestreo SO(3) SLERP automático con eliminación de fotogramas duplicados para vídeos de menos de 30 fps.
- Suavizado SO(3) de GEM-X seleccionable.
- PEAR Live Link: streaming en tiempo real desde webcam de PC, cámara IP Android (HTTP/RTSP) o stream externo de mocap RGB en 127.0.0.1:49168.
- Suavizado en vivo y función Re-Level Upright.
- Seguimiento de dedos con calibración anatómica de palma de 3 DOF y alineación de brazos en A-pose.
- Generación de shape keys de ARKit.
- Grabación de tomas (Record Take) en Actions ranuradas de Blender 5.2.
- Retargeting a Mixamo y Rigify.
- Biblioteca de mocap independiente.
- Cambio de pestaña lateral con un clic cuando MotionSmith Animate está instalado.
- Funcionamiento autónomo o en conjunto con MotionSmith Animate.

## Casos de uso

- Animación de personajes en producción indie: el complemento permite capturar actuaciones desde vídeo grabado con un móvil y aplicar el resultado directamente a rigs Mixamo o Rigify en Blender, eliminando la necesidad de trajes de mocap.
- Captura en vivo para streaming o previsualización: con PEAR Live Link y una webcam de PC se puede previsualizar movimiento en tiempo real dentro de Blender, útil para comprobar tomas antes de renderizar.
- Animación de manos y expresiones faciales: el seguimiento de dedos con calibración de palma de 3 DOF y las shape keys de ARKit permiten generar gestos y expresiones para personajes en escenas de diálogo.
- Grabación de múltiples cámaras: el modelo MAMMA con Find People y Motion Correction está pensado para escenas con varias personas o cámaras, útil en grabaciones de grupo o coreografías.
- Integración en pipelines de Blender 5.2: al grabar en Actions ranuradas, las tomas capturadas conviven con animaciones existentes y se pueden mezclar o reutilizar en la biblioteca de mocap.
- Flujos de trabajo con MotionSmith Animate: los usuarios que ya emplean Animate pueden alternar entre ambos complementos desde la misma pestaña lateral, combinando mocap y animación asistida.
- Corrección de material grabado a baja tasa de fotogramas: el remuestreo SO(3) SLERP y la eliminación de fotogramas duplicados permiten rescatar vídeos de móviles que graban a menos de 30 fps.
- Educación y prototipado: al ser gratuito y funcionar sin marcadores, es adecuado para docencia de animación 3D y pruebas rápidas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows x64 (único soportado según la documentación).
- Software: Blender 5.2 LTS y el MotionSmith V2 Mocap Runtime externo, que debe instalarse en `%LOCALAPPDATA%\MotionSmith\Mocap\` (subcarpetas `Video\` y `Live\`, configurables en Preferences → Mocap Models).
- VRAM estimada: no disponible. Depende del runtime externo y del modelo de IA seleccionado (GEM-X, FlowHMR, ExMR, GVHMR, PromptHMR o MAMMA), cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: extensión de Blender instalada desde disco (Edit → Preferences → Get Extensions → Install from Disk) más el runtime externo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El complemento menciona streaming en tiempo real y procesamiento offline, pero no publica cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye alternativas comparables de mocap sin marcadores para Blender ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo funciona en Windows x64 y requiere Blender 5.2 LTS; no hay soporte documentado para Linux ni macOS.
- El complemento no incluye los modelos de IA: es necesario descargar e instalar por separado el MotionSmith V2 Mocap Runtime desde la web del fabricante, y su disponibilidad o condiciones no se detallan en la ficha.
- La licencia GPL-3.0-or-later aplica al complemento; las condiciones del runtime externo y de los modelos de IA (GEM-X, FlowHMR, ExMR, GVHMR, PromptHMR, MAMMA) no se especifican y podrían ser distintas, lo que debe verificarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; no hay evidencia pública de adopción ni de soporte de la comunidad.
- No se publican métricas de precisión, latencia ni requisitos de hardware, por lo que el rendimiento real es desconocido.
- El enlace de descarga directa apunta a otro repositorio (Serqan/MotionSmith-Mocap-Runtime) y la versión del ZIP es 0.0.3, lo que sugiere un desarrollo temprano.
- La captura de movimiento a partir de vídeo monocámara sin marcadores suele presentar ambigüedades en oclusiones y movimientos rápidos; no se documenta cómo los seis modelos las mitigan.
- No se especifican sesgos, idiomas ni riesgos de alucinación porque no es un modelo generativo de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-Mocap-Blender-Addon
- Runtime y descargas principales: https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime
- ZIP directo de la extensión (v0.0.3): https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime/resolve/main/blender-addon/motionsmith_mocap-0.0.3-windows_x64.zip?download=true
- Página de producto: https://www.motionsmithai.com/p/motionsmith-mocap.html
- Descarga del Mocap Runtime: https://www.motionsmithai.com/p/motionsmith-docs-v2.html#mocap
- Guía de modelos opcionales: https://www.motionsmithai.com/p/motionsmith-v2-mocap-models-runtime.html#pipelines
- Guía de configuración de Live Link: https://www.motionsmithai.com/p/motionsmith-v2-mocap-models-runtime.html#live-link
- MotionSmith Animate: https://www.motionsmithai.com/p/motionsmith-animate.html
- Tienda MotionSmith: https://www.motionsmithai.com/p/motionsmith-store.html
- Imagen de portada: https://huggingface.co/Serqan/MotionSmith-Mocap-Blender-Addon/resolve/main/assets/cover.webp
