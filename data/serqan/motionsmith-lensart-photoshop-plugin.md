# Serqan/MotionSmith-LensArt-Photoshop-Plugin

## Resumen

MotionSmith LensArt for Adobe Photoshop no es un modelo de IA, sino un plugin (panel de Photoshop) y un paquete de instalación que conecta Adobe Photoshop con una instancia local de ComfyUI. El autor, Serqan, publica el paquete en Hugging Face bajo licencia GPL-3.0 (versión 0.6.2). El plugin permite enviar una selección o el lienzo completo a un servidor ComfyUI local y devolver el resultado como una nueva capa enmascarada, con opciones de relleno, reemplazo, img2img, txt2img, outpainting y mejora de detalle.

El paquete incluye el panel, un módulo de ComfyUI y tres scripts de configuración para Windows de 64 bits: preparación del backend, descarga de modelos con verificación SHA-256 e instalación del plugin. No contiene pesos propios: el descargador obtiene modelos de terceros (Flux-2-Klein-4B, RealVisXL V5.0 Lightning, ControlNet Union SDXL, SeedVR2 y Z-Image-Turbo) desde sus repositorios originales en Hugging Face, que conservan sus respectivas licencias.

Su relevancia en el repositorio es baja: 0 descargas y 0 likes, repo de 0,0 GB, creado el 24 de diciembre de 2026 y actualizado el 26 de diciembre de 2026. La ficha se centra en describir el paquete, sus requisitos y las características de los modelos que orquesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: plugin de Photoshop (Uxp .ccx) + scripts de instalación + integración con ComfyUI |
| Parámetros totales | No disponible (no aplica; no incluye pesos) |
| Parámetros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No disponible (no aplica; depende de los modelos que descargue el usuario) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 (el plugin); los modelos descargados conservan su propia licencia |
| Formato de pesos | No disponible (el paquete distribuye .zip y .ccx; descarga los pesos desde los repositorios de origen) |

## Arquitectura y entrenamiento

No aplica como modelo generativo: MotionSmith LensArt es una capa de integración entre Adobe Photoshop y ComfyUI. El panel se empaqueta como archivo `.ccx` (extensión de Adobe UXP para plugins de Photoshop) y una vez instalado envía la selección o la imagen completa a un servidor ComfyUI local. Este servidor ejecuta grafos de inferencia configurados por el plugin según el modo elegido (Auto, Fill, Replace, img2img, txt2img, Outpaint o Enhance) y devuelve la imagen resultante, que Photoshop inserta como nueva capa enmascarada.

El instalador configura un backend de ComfyUI con PyTorch. Detecta si hay una GPU NVIDIA con controladores actualizados y, si no la encuentra, instala la versión CPU de PyTorch (el autor advierte que en ese caso el rendimiento es muy lento). Opcionalmente instala `comfyui_controlnet_aux` (necesario para ControlNet SDXL). El modo Enhance combina los modelos SeedVR2 y Z-Image-Turbo; el resto de modos usan Flux-2-Klein-4B, RealVisXL V5.0 Lightning y ControlNet Union SDXL.

## Capacidades

- Relleno de selecciones (inpainting) con prompt de texto.
- Reemplazo de contenido dentro de la selección.
- Extensión del lienzo (outpainting).
- Conversión imagen a imagen (img2img) y texto a imagen (txt2img).
- Mejora de detalle (Enhance) con los modelos SeedVR2 y Z-Image-Turbo.
- Soporte de ControlNet SDXL (Union), condición de entrada y LoRA como opciones.
- Presets de prompt y ajustes numéricos configurables.
- Flujo de trabajo por capas: el resultado se entrega como nueva capa enmascarada, eliminable con un único "undo".
- Integración con ComfyUI local: no requiere cuenta ni token para descargar modelos; verifica cada modelo con SHA-256.
- Modo automático que selecciona el workflow idóneo según la acción del usuario.

## Casos de uso

- Retoque fotográfico en estudio: rellenar objetos o personas eliminadas de una selección mediante Fill o Replace, manteniendo la imagen original intacta y el resultado en una capa aparte para ajustar opacidad o aplicar máscaras de capa.
- Extensiones de encuadre para redes sociales: usar Outpaint para ampliar los márgenes de una fotografía y adaptarla a formatos 4:5, 16:9 o 1:1 sin recortar el sujeto principal.
- Estilizado y variantes creativas: aplicar img2img o txt2img sobre una selección (por ejemplo, un fondo o una prenda) con RealVisXL V5.0 Lightning o Flux-2-Klein-4B y ControlNet para conservar la composición.
- Mejora de detalle y reescalado: emplear Enhance (SeedVR2) sobre recortes o tomas de baja resolución para preparar impresión o catálogo.
- Prototipado de ilustración en producción editorial: encadenar txt2img con ControlNet para respetar bocetos, bocetos a línea o siluetas, y refinar en capas dentro de Photoshop sin salir de la preparación.
- Uso en equipos con privacidad exigente: al ejecutarse todo en local (ComfyUI, modelos y PyTorch), las imágenes no salen del ordenador; útil en contextos con datos sensibles (retratos de clientes, material bajo NDA).
- Preproducción de fotografía publicitaria: combinar Fill para eliminar objetos con Outpaint para reencuadrar y Enhance para detalle fino en una misma sesión y con el mismo ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Sistema operativo: Windows 64 bits; Photoshop 25.10 o posterior.
- GPU NVIDIA recomendada con controladores actuales; sin GPU se instala PyTorch para CPU y el rendimiento es muy lento (advertencia explícita del autor).
- Disco: ~10 GB libres para ComfyUI, más los modelos seleccionados: 16,1 GB (Klein 4B), 9,5 GB (SDXL + ControlNet), 16,8 GB (Enhance; 8,7 GB adicionales si ya hay Klein 4B) o 34,3 GB para el conjunto.
- Software adicional: Git para Windows y Python 3.12 de 64 bits (salvo que ya exista una build portable de ComfyUI).
- No se indican estimaciones de VRAM, latencia ni throughput en la información disponible.
- Opciones de despliegue: ComfyUI local sobre PyTorch (CUDA `cu126`, `cu128`, `cu130` o `cpu` según la opción `--cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos que utiliza | Licencia | Disponibilidad |
|---|---|---|---|---|
| MotionSmith LensArt for Photoshop (0.6.2) | Plugin Photoshop + ComfyUI | Flux-2-Klein-4B, RealVisXL V5.0 Lightning, ControlNet Union SDXL, SeedVR2, Z-Image-Turbo | GPL-3.0 (plugin) | Hugging Face, Windows |
| Wineglass / plugins genéricos de ComfyUI para Photoshop | Alternativa de integración | Configurable por el usuario | Según plugin | No disponible en la información |
| WebUI/ComfyUI con extensión de Photoshop | Integración manual | Igual que arriba | Según componentes | No disponible en la información |

## Limitaciones y advertencias

- No es un modelo de IA: no tiene pesos, benchmarks ni rendimiento propio que evaluar.
- Restricción de plataforma: solo Windows 64 bits y Photoshop 25.10 o posterior.
- Rendimiento muy lento sin GPU NVIDIA (se instala PyTorch CPU).
- Licencia GPL-3.0 para el plugin: permite uso comercial, pero obliga a compartir el código fuente de las modificaciones que se distribuyan.
- Los modelos descargados (Flux-2-Klein-4B, RealVisXL, ControlNet Union, SeedVR2, Z-Image-Turbo, comfyui_controlnet_aux) tienen licencias propias; el autor advierte de revisarlas antes de un uso comercial.
- El modo `--minimal` desactiva `comfyui_controlnet_aux` y con ello ControlNet SDXL no funcionará.
- Repositorio con 0 descargas y 0 likes y versión 0.6.2: proyecto joven, con posibles errores; el propio README indica cómo reejecutar los archivos si detectan problemas.
- Documentación y texto disponibles en inglés; no se ha publicado documentación en castellano.
- Riesgo de alucinación/artefactos propio de los modelos generativos subyacentes (Flux-2-Klein-4B, SDXL, SeedVR2) no evaluado en la información disponible.
- No se ha especificado un rango de VRAM recomendado por modelo; la elección de modelos queda a criterio del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serqan/MotionSmith-LensArt-Photoshop-Plugin
- Descarga del paquete (.zip v0.6.2): https://huggingface.co/Serqan/MotionSmith-LensArt-Photoshop-Plugin/resolve/main/MotionSmith-LensArt-Photoshop.zip
- Suma SHA-256: https://huggingface.co/Serqan/MotionSmith-LensArt-Photoshop-Plugin/resolve/main/MotionSmith-LensArt-Photoshop.zip.sha256
- Documentación: https://www.motionsmithai.com/p/motionsmith-lensart-photoshop-docs.html
- Página del producto: https://www.motionsmithai.com/p/motionsmith-lensart-photoshop.html
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- comfyui_controlnet_aux: https://github.com/Fannovel16/comfyui_controlnet_aux
- Modelo Flux-2-Klein-4B: https://huggingface.co/Comfy-Org/Flux-2-Klein-4B
- Modelo RealVisXL V5.0 Lightning: https://huggingface.co/SG161222/RealVisXL_V5.0_Lightning
- ControlNet Union SDXL: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2
- Z-Image-Turbo: https://huggingface.co/Comfy-Org/Z-Image-Turbo
- Git para Windows: https://git-scm.com/download/win
- Python para Windows: https://www.python.org/downloads/windows/
