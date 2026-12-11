# Serqan/MotionSmith-ArtBrush-Runtime

## Resumen

MotionSmith ArtBrush Runtime no es un modelo de IA en el sentido estricto, sino un repositorio de distribucion de instaladores para los backends locales (ComfyUI y WebUI con Forge Neo) que utiliza la aplicacion de escritorio MotionSmith ArtBrush, una herramienta de texturizado 3D asistido por IA, pintura de texturas y flujos de trabajo PBR. Lo desarrolla Serqan y se publica bajo licencia GPL-3.0 en Hugging Face.

El repositorio resuelve el problema de aprovisionamiento del entorno de inferencia: en lugar de que el usuario configure manualmente ComfyUI o Forge Neo con PyTorch CUDA, los ZIP incluidos contienen scripts de instalacion que crean un entorno uv aislado y descargan las dependencias en el primer arranque. Los pesos de los modelos de IA no se alojan aqui, sino que se descargan por separado desde la propia aplicacion ArtBrush.

Es relevante para desarrolladores que integren generacion de imagenes en pipelines de texturizado 3D, ya que estandariza el backend (ComfyUI v0.43.0 con ShadowR e IPAdapter Plus, o Forge Neo con ControlNet preprocessors) y reduce la friccion de instalacion en Windows. No obstante, el repositorio no contiene arquitectura de modelo, parametros ni datos de entrenamiento, por lo que las secciones tecnicas siguientes reflejan esa ausencia de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio distribuye instaladores de backend, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (los ZIP contienen scripts de instalacion; los modelos se descargan aparte) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF, DPO) en la model card. El contenido del repositorio son paquetes de instalacion: por un lado, MotionSmith ComfyUI, que incluye ComfyUI v0.43.0, ShadowR, IPAdapter Plus y el branding de MotionSmith dentro de un entorno uv aislado con PyTorch CUDA; por otro, MotionSmith WebUI, basado en Forge Neo con Portable MinGit y preprocesadores de ControlNet.

La unica innovacion tecnica documentada es de empaquetado y despliegue: entornos uv aislados, instalacion automatizada mediante `install.bat` con requisito de conexion a internet en el primer arranque y arranque del backend con `run.bat`. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Distribucion de backends locales de generacion de imagenes para el flujo de texturizado de ArtBrush.
- Backend ComfyUI con nodos de IPAdapter Plus y ShadowR para proyeccion y control de imagen.
- Backend WebUI con Forge Neo y preprocesadores de ControlNet.
- Proyeccion de imagenes generadas sobre modelos 3D, pintura e inpainting de texturas y preparacion de mapas PBR para exportacion.
- Gestion de modelos desde la propia aplicacion (Install > Backends & Models), con seleccion de carpeta de instalacion y descarga de modelos.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues o modos de pensamiento, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Texturizado 3D por proyeccion: el usuario genera una imagen con el backend local y la proyecta sobre la malla desde el panel de camara de ArtBrush, lo que permite texturizar assets sin salir de la aplicacion.
- Pintura e inpainting de texturas: sobre la textura proyectada se aplican retoques e inpainting para corregir zonas, usando el backend ComfyUI con IPAdapter Plus para mantener coherencia con la referencia.
- Preparacion de mapas PBR para exportacion: el flujo integra la generacion de albedo y la preparacion de mapas PBR, adecuado para pipelines de videojuegos y visualizacion en tiempo real.
- Despliegue de estaciones de trabajo Windows: los instaladores con entorno uv aislado permiten estandarizar la configuracion en equipos de artistas tecnicos sin intervencion manual de dependencias CUDA.
- Integracion en estudios con multiples puestos: al poder elegir entre ComfyUI y Forge Neo y reinstalar con `install.bat`, se facilita la replicacion del entorno en varios equipos.
- Automatizacion de generacion de imagenes en local: el backend ComfyUI puede reutilizarse para otros flujos de generacion de imagen fuera de ArtBrush, siempre que se respete la GPL-3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de los modelos que se descarguen por separado en ArtBrush, no del repositorio.
- GPU recomendadas: no disponible; la model card solo indica que el entorno usa PyTorch CUDA.
- Compatibilidad con GPU de consumo: no disponible.
- Sistema operativo: los instaladores son `.bat`, por lo que el flujo documentado esta orientado a Windows.
- Rutas de instalacion: deben carecer de espacios y de caracteres no ASCII (por ejemplo, `C:\MotionSmith-ComfyUI`).
- Opciones de despliegue: ComfyUI v0.43.0 (con ShadowR e IPAdapter Plus) o Forge Neo (con ControlNet preprocessors), ambos en entorno uv aislado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos de modelo ni metricas que permitan compararlo con alternativas; la comparacion relevante es entre los dos backends distribuidos:

| Criterio | MotionSmith ComfyUI | MotionSmith WebUI (Forge Neo) |
|---|---|---|
| Base | ComfyUI v0.43.0 | Forge Neo |
| Extras incluidos | ShadowR, IPAdapter Plus, branding MotionSmith | Portable MinGit, ControlNet preprocessors |
| Entorno | uv aislado con PyTorch CUDA | uv aislado con PyTorch CUDA |
| Modelos | descarga separada | descarga separada |

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, arquitectura ni datos de entrenamiento; quien busque un modelo para inferencia directa no lo encontrara aqui.
- El repositorio figura con 0.0 GB, lo que es coherente con que solo aloje scripts e instaladores, no artefactos de modelo.
- Requiere conexion a internet en la primera instalacion para descargar el backend y sus dependencias.
- Los modelos de IA se descargan aparte desde ArtBrush, por lo que el rendimiento y los requisitos de VRAM dependen de esa eleccion y no estan documentados en esta ficha.
- Licencia GPL-3.0: impone obligaciones de copyleft si se redistribuye o modifica el software; conviene revisarlas antes de integrarlo en productos propietarios.
- El flujo documentado esta orientado a Windows (`.bat`); no se documenta soporte para Linux o macOS.
- Las rutas de instalacion con espacios o caracteres no ASCII pueden romper la instalacion.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no aplica a un modelo de lenguaje.
- Riesgo de dependencia de un unico proveedor: la aplicacion de escritorio ArtBrush y la gestion de modelos estan ligadas a MotionSmith.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-ArtBrush-Runtime
- Archivos del runtime: https://huggingface.co/Serqan/MotionSmith-ArtBrush-Runtime/tree/main
- Paquete ComfyUI: https://huggingface.co/Serqan/MotionSmith-ArtBrush-Runtime/tree/main/ArtBrush-ComfyUI
- Instalador ComfyUI (ZIP): https://huggingface.co/Serqan/MotionSmith-ArtBrush-Runtime/resolve/main/ArtBrush-ComfyUI/MotionSmith-ComfyUI.zip?download=true
- Paquete WebUI: https://huggingface.co/Serqan/MotionSmith-ArtBrush-Runtime/tree/main/ArtBrush-WebUI
- Instalador WebUI (ZIP): https://huggingface.co/Serqan/MotionSmith-ArtBrush-Runtime/resolve/main/ArtBrush-WebUI/MotionSmith-WebUI.zip?download=true
- Pagina del producto ArtBrush: https://www.motionsmithai.com/p/motionsmith-artbrush.html
