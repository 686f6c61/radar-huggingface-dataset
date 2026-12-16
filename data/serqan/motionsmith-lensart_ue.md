# Serqan/MotionSmith-LensArt_UE

## Resumen

MotionSmith LensArt no es un modelo de lenguaje, sino un plugin para Unreal Engine 5.8 que integra un backend de generacion de imagenes basado en ComfyUI para texturizar escenas 3D directamente en el editor. El plugin permite encuadrar una camara en el viewport, generar una imagen con modelos de difusion (checkpoints de ComfyUI) y proyectarla sobre las mallas seleccionadas, horneando el resultado en las UV del mesh. Lo desarrolla MotionSmith AI (Sertan Koç) y se distribuye como repositorio de Hugging Face con un backend empaquetado para Windows.

El flujo de trabajo cubre tres etapas: encuadre de camara (una o varias vistas combinadas), generacion y proyeccion con guia de escena (profundidad, normales, mascaras, imagenes de referencia) y refinado en el viewport con pintura por pincel, inpainting y derivacion de mapas PBR mediante CHORD. Incluye un modo especifico de estilizado anime y manga con iluminacion toon, cel shading, contornos de tinta y screentone.

Es relevante porque traslada el texturizado asistido por IA generativa al flujo nativo de Unreal, evitando exportar mallas a herramientas externas. La version actual es 0.0.1, en desarrollo, y el repositorio no contiene pesos de modelo: solo el plugin y el backend ComfyUI empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: plugin de Unreal Engine con backend ComfyUI (difusion para generacion de imagenes) |
| Parametros totales | No disponible (depende del checkpoint de ComfyUI seleccionado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene un ZIP del backend ComfyUI, no pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado propio. Se trata de un plugin de Unreal Engine 5.8 (Win64) que actua como cliente de un backend ComfyUI empaquetado en `Backend/MotionSmith-LensArt-Comfyui.zip`, que incluye ComfyUI, Python, PyTorch, nodos personalizados de LensArt y PBRnxt. La generacion de texturas la realizan los checkpoints de difusion que el usuario seleccione dentro de ComfyUI, por lo que la calidad y las capacidades dependen del modelo elegido en cada flujo.

El componente tecnico diferenciador es la proyeccion de camara: las imagenes generadas se proyectan sobre las mallas y se hornean en sus coordenadas UV, con soporte de mezcla multivista para cubrir mas superficie. El modulo PBR usa CHORD en ComfyUI para derivar mapas de materiales, y el modulo de pintura permite pinceles con presion de tableta, estabilizacion, simetria y mascaras, ademas de inpainting por region. No se publican datos de entrenamiento, dataset ni proceso de ajuste, porque no hay un modelo propio que entrenar.

## Capacidades

- Texturizado de escenas 3D por proyeccion de camara sobre mallas en Unreal Engine 5.8.
- Mezcla de varias vistas de camara para cubrir mas superficie de una malla.
- Guia de escena basada en profundidad, normales, mascaras e imagenes de referencia.
- Pintura en el viewport con presets de pincel, presion de tableta, estabilizacion, simetria y mascaras.
- Inpainting por region seleccionada para regenerar solo una parte de la textura.
- Generacion de mapas PBR con CHORD, aplicacion de decals y exportacion de mapas.
- Estilizado anime y manga: iluminacion toon, cel shading, contornos de tinta, screentone y model sheets.
- Integracion con ComfyUI como backend, con soporte parcial de WebUI y Forge para algunos flujos.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Texturizado rapido de prototipos en Unreal: encuadrar una camara sobre una malla gris, generar con un checkpoint y hornear en UV para obtener una primera pasada de textura sin salir del editor.
- Produccion de assets anime: aplicar iluminacion toon, cel shading y contornos de tinta sobre personajes o props para prototipado de estilo visual antes del render final.
- Refinado de materiales PBR: derivar mapas de rugosidad, metalness y normales con CHORD a partir de la textura generada y exportarlos para su uso en materiales de Unreal.
- Correccion localizada de texturas: usar inpainting sobre una region marcada para arreglar artefactos o cambiar un detalle sin regenerar toda la textura.
- Creacion de decals y variaciones: generar variantes de una textura base y aplicarlas como decals sobre superficies ya texturizadas.
- Flujos de look development: combinar varias vistas de camara para cubrir zonas de una malla que una sola proyeccion no alcanza, utiles en objetos con geometria compleja.
- Preparacion de model sheets y referencias: generar hojas de estilo con el modulo anime para documentar un personaje o asset antes de modelarlo en detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Editor: Unreal Engine 5.8 sobre Windows (Win64).
- GPU: NVIDIA GPU obligatoria para el backend empaquetado y para PBRnxt.
- VRAM estimada: no disponible; depende del checkpoint de difusion que se cargue en ComfyUI y de la resolucion de generacion.
- GPU recomendadas: no disponible. El requisito explicito es una GPU NVIDIA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: plugin de Unreal Engine con backend ComfyUI empaquetado; WebUI y Forge soportados parcialmente para algunos flujos.
- Latencia y throughput: no disponible.
- Almacenamiento: el backend se extrae en `C:\` (ruta recomendada); el tamano del ZIP no se indica en la informacion disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion disponible. Como referencia conceptual, la categoria es la de plugins de texturizado asistido por IA para motores 3D (por ejemplo, herramientas de proyeccion de texturas en Unreal o Blender con backend de difusion), pero no se dispone de datos de esos productos en la informacion proporcionada.

## Limitaciones y advertencias

- Version 0.0.1 en desarrollo: la propia model card indica que el estado es "In development", por lo que la estabilidad en produccion no esta garantizada.
- Sin licencia declarada: el campo de licencia no esta disponible en el repositorio; antes de uso comercial hay que consultar los terminos en la web del autor.
- Dependencia de terceros: cada checkpoint y nodo de ComfyUI mantiene su propia licencia, que puede restringir el uso comercial de las texturas generadas.
- Solo Windows y GPU NVIDIA: no hay soporte documentado para Linux, macOS ni GPU AMD o Intel.
- Requiere Unreal Engine 5.8: no se indica compatibilidad con versiones anteriores del editor.
- Dependencia de ComfyUI: algunos flujos necesitan modelos o nodos concretos; el checklist de instalacion del plugin indica que archivos requiere cada backend.
- Idioma: la documentacion y la interfaz estan en ingles.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- Riesgo de artefactos de proyeccion: la proyeccion desde una sola camara puede dejar zonas de la malla sin cubrir o con estiramientos en superficies muy curvadas; la mezcla multivista mitiga pero no elimina el problema.
- El repositorio no contiene pesos: el tamano del repo es de 0.0 GB y la generacion depende enteramente de los modelos que el usuario instale en ComfyUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-LensArt_UE
- Pagina del producto: https://www.motionsmithai.com/p/motionsmith-lensart-ue.html
- Documentacion: https://www.motionsmithai.com/p/motionsmith-lensart-docs.html
- Texture Paint: https://www.motionsmithai.com/p/motionsmith-lensart-ue-texture-paint.html
- Anime & Manga: https://www.motionsmithai.com/p/motionsmith-lensart-ue-anime-studio.html
- Soporte: https://www.motionsmithai.com/p/support.html
- Web del autor: https://www.motionsmithai.com/
