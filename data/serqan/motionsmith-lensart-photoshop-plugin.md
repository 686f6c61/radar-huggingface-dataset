# Serqan/MotionSmith-LensArt-Photoshop-Plugin

## Resumen

MotionSmith LensArt-Photoshop-Plugin no es un modelo de IA generativa, sino un repositorio de utilidades de instalacion para un plugin no oficial de Adobe Photoshop que actua como cliente de un backend ComfyUI local. El plugin envia la seleccion o el lienzo del usuario a un servidor ComfyUI en el mismo equipo y devuelve el resultado como una capa nueva dentro de Photoshop. El repositorio contiene unicamente dos archivos de configuracion (`.bat` con su logica asociada) y **no incluye ni los pesos de los modelos ni el plugin en si**.

Lo desarrolla el usuario Serqan, bajo la marca MotionSmith, y publica el repositorio bajo el identificador `Serqan/MotionSmith-LensArt-Photoshop-Plugin`. Su relevancia practica reside en que automatiza la puesta en marcha de un pipeline local de inpainting, outpainting y upscaling (entre otras tareas) usando modelos de terceros descargados directamente desde Hugging Face con verificacion SHA-256, sin requerir cuenta ni token.

El repositorio no contiene ninguna arquitectura de red neuronal propia: las capacidades reales dependen de los modelos que descarga el script (entre ellos Flux-2-Klein-4B, RealVisXL V5.0 Lightning, ControlNet Union SDXL, SeedVR2 y Z-Image-Turbo), cuyos pesos y licencias pertenecen a sus respectivos autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo; es un conjunto de scripts de instalacion para un plugin de Photoshop con backend ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo pesa 0.0 GB; descarga pesos de terceros, previsiblemente safetensors, aunque no se detalla) |

## Arquitectura y entrenamiento

No aplica: este repositorio no define ni entrena ningun modelo. Tecnicamente es un instalador que prepara un entorno ComfyUI (con soporte opcional para `comfyui_controlnet_aux`) y descarga los pesos de modelos publicados por terceros en Hugging Face, comprobando su SHA-256 y renombrandolos al formato que espera el plugin.

Los modelos descargables que el script puede instalar son: Flux-2-Klein-4B (16.1 GB) para fill, replace, img2img, txt2img y outpaint; RealVisXL V5.0 Lightning junto con ControlNet Union SDXL (9.5 GB) para la ruta SDXL con ControlNet; y SeedVR2 mas Z-Image-Turbo (16.8 GB, o 8.7 GB si ya se dispone de Klein 4B) para la ruta de mejora (sharpen y anadido de detalle). El conjunto completo suma 34.3 GB. No se describen datos de entrenamiento ni tecnicas de entrenamiento porque el repositorio no entrena nada.

## Capacidades

- Generacion de imagenes en local (txt2img) dentro de un flujo de trabajo de Photoshop.
- Inpainting: relleno y reemplazo de regiones seleccionadas.
- Outpainting: extension del lienzo mas alla de sus limites originales.
- Mejora de imagen: sharpen y anadido de detalle.
- Upscaling (hasta 4x segun el titulo del proyecto).
- Integracion con ControlNet (via SDXL + `comfyui_controlnet_aux`) para condicionar la generacion.
- Comunicacion con Photoshop mediante una capa nueva como destino del resultado.
- Deteccion de conexion del panel (indicador verde en el panel).
- No soporta: generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni audio (el repositorio no lo contempla).

## Casos de uso

- Retoque fotografico en produccion: el usuario selecciona una region defectuosa en Photoshop y el plugin envia esa seleccion a ComfyUI para ejecutar inpainting (por ejemplo, con Klein 4B), devolviendo el resultado como capa, de modo que permanece dentro del flujo de edicion sin salir de Photoshop.
- Extension de encuadres: para fotografia editorial o diseno grafico es habitual necesitar mas cielo, suelo o fondo; el plugin ejecuta outpainting sobre el lienzo y permite ajustar la composicion sin recomponer desde cero.
- Upscaling de imagenes para impresion o e-commerce: la ruta Enhance (SeedVR2 / Z-Image-Turbo) permite escalar productos o ilustraciones hasta 4x manteniendo control local de los datos, sin enviar imagenes a servicios en la nube.
- Generacion de activos con ControlNet: con SDXL y ControlNet Union, el usuario puede condicionar la generacion por bocetos, poses o mapas de profundidad, util para concept art o variaciones de producto.
- Prototipizado de pipelines creativos: desarrolladores que quieran integrar Photoshop en un flujo ComfyUI pueden usar este backend como puente para probar prompts y modelos (Klein 4B frente a SDXL) antes de industrializar el proceso.
- Entornos con requisitos de privacidad: al ejecutarse en una GPU NVIDIA local (o en CPU, con rendimiento penalizado), todo el procesamiento sucede en el equipo del usuario, lo que es adecuado para material sensible que no puede salir a servicios gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows de 64 bits (exclusivo; no se documenta soporte para Linux ni macOS).
- Version de Photoshop: 25.10 o superior, con la aplicacion Creative Cloud instalada.
- GPU: tarjeta NVIDIA con driver actualizado. Sin GPU, el instalador coloca la build CPU de PyTorch y el rendimiento es "muy lento" segun la model card; no se dan cifras concretas de latencia ni throughput.
- VRAM estimada: no disponible. Los tamanos citados (9.5 GB, 16.1 GB, 16.8 GB, 34.3 GB) son de espacio en disco, no de VRAM.
- Disco: aproximadamente 10 GB libres para ComfyUI, mas los modelos (hasta 34.3 GB en la opcion "All").
- Software auxiliar: Git, Python 3.12 64-bit (o la build portable de ComfyUI) y el runtime de NVIDIA (CUDA 12.6, 12.8 o 13.0, o build CPU, configurables con `--cuda`).
- Despliegue: ComfyUI ejecutado localmente mediante `run_comfyui_lensart.bat`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Opciones de instalacion: `--minimal` (omite `comfyui_controlnet_aux`, con lo que ControlNet de SDXL no funcionara), `--update` (actualiza ComfyUI y la extension de ControlNet), y descarga selectiva de modelos con `--klein`, `--sdxl`, `--enhance` o `--all`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa se realiza frente a otros repositorios de utilidades de instalacion o plugins de Photoshop con backend local; no se dispone de datos suficientes para comparar modelos concretos.

| Proyecto | Tipo | Modelo incluido | Contexto de instalador | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| MotionSmith LensArt-Photoshop-Plugin | Scripts de instalacion + plugin de Photoshop (no oficial) | No (descarga modelos de terceros) | Windows 64-bit, Photoshop 25.10+, ComfyUI | no disponible | no disponible |
| Otros plugins de Photoshop con backend Stable Diffusion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos o proyectos comparables con datos verificables para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene ningun modelo de IA: no debe confundirse con una ficha de modelo; descarga pesos de terceros (Flux-2-Klein-4B, RealVisXL V5.0 Lightning, ControlNet Union SDXL, SeedVR2, Z-Image-Turbo) cuyas licencias son independientes y deben revisarse antes de cualquier uso comercial.
- El plugin en si no esta incluido en este repositorio (se distribuye aparte como `MotionSmith-LensArt-Photoshop-<version>.ccx` y `motionsmith_ps-<version>.zip`), por lo que el repo no es autosuficiente.
- Requisitos exclusivos de Windows de 64 bits y Photoshop 25.10 o superior con Creative Cloud; no se documenta soporte para Linux, macOS ni versiones anteriores de Photoshop.
- Dependencia de una GPU NVIDIA: sin ella el instalador usa PyTorch CPU y el rendimiento es muy bajo.
- El plugin no está hecho ni respaldado por Adobe; Photoshop y Adobe son marcas registradas de Adobe Inc., y su uso esta sujeto a las condiciones correspondientes.
- La opcion `--minimal` desactiva `comfyui_controlnet_aux` y, por tanto, ControlNet de SDXL.
- No se documenta sesgo ni riesgo de alucinacion en este repositorio porque no contiene modelos propios; los sesgos vendrian determinados por los modelos descargados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria publica.
- Los `id` de modelo como Klein 4B no cuentan con ficha ni parametros detallados en la informacion disponible: se recomienda acudir a las fuentes originales antes de dimensionar el hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-LensArt-Photoshop-Plugin
- Pagina del producto: https://www.motionsmithai.com/p/motionsmith-lensart-photoshop.html
- Documentacion: https://www.motionsmithai.com/p/motionsmith-lensart-photoshop-docs.html
- Soporte: https://www.motionsmithai.com/p/support.html
- Web principal: https://www.motionsmithai.com/
- Setup backend (.zip): https://huggingface.co/Serqan/MotionSmith-LensArt-Photoshop-Plugin/resolve/main/Backend/MotionSmith_Photoshop-setup_backend.zip
- SHA-256 del setup: https://huggingface.co/Serqan/MotionSmith-LensArt-Photoshop-Plugin/resolve/main/Backend/MotionSmith_Photoshop-setup_backend.zip.sha256
- Modelo Klein 4B (Flux-2-Klein-4B): https://huggingface.co/Comfy-Org/Flux-2-Klein-4B
- Modelo SDXL (RealVisXL V5.0 Lightning): https://huggingface.co/SG161222/RealVisXL_V5.0_Lightning
- ControlNet Union SDXL: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- Modelo Enhance (SeedVR2): https://huggingface.co/Comfy-Org/SeedVR2
- Modelo Enhance (Z-Image-Turbo): https://huggingface.co/Comfy-Org/Z-Image-Turbo
- Extension `comfyui_controlnet_aux`: https://github.com/Fannovel16/comfyui_controlnet_aux
- Descarga de Git para Windows: https://git-scm.com/download/win
- Descarga de Python para Windows: https://www.python.org/downloads/windows/
