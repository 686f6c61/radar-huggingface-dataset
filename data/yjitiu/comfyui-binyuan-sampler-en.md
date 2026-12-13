# yjitiu/ComfyUI-Binyuan-Sampler-EN

## Resumen

ComfyUI Binyuan Sampler V2.3 EN es un nodo personalizado (custom node) para ComfyUI, no un modelo de pesos. Lo desarrolla el usuario yjitiu y actúa como un muestreador todo en uno que unifica la carga de checkpoints, la gestión de LoRA, el encadenado de modelos y la selección de backend de atención en una sola interfaz bilingüe (inglés y chino). Su función es reducir la fragmentación de nodos en flujos de trabajo de generación de imágenes y dar soporte explícito a familias de modelos recientes como MOSS-Image, FLUX 3 Image y Qwen-Image-2.1.

El componente resuelve un problema concreto de integración: la carga de pesos con atención QKV fusionada frente a pesos con proyecciones Q/K/V separadas, y la aplicación correcta de desplazamientos de muestreo (Shift) y de capas de omisión de condicionamiento incondicional (SLG) según el modelo. La versión V2.3 corrige la carga de QKV fusionado en MOSS-Image y preserva el multiplicador de timestep nativo del modelo al aplicar Shift.

Es relevante para quienes trabajan con pipelines de difusión en ComfyUI porque abstrae diferencias de arquitectura (FLUX, MOSS, Qwen-Image, Krea2) tras un único nodo, con mensajes de error bilingües y sin modificar el núcleo de ComfyUI. El repositorio no contiene pesos de modelo: su tamaño es de 0.0 GB y la descarga de modelos no es automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: nodo de muestreo para ComfyUI (no es un modelo de pesos) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Soporta carga de archivos `.gguf` mediante ComfyUI-GGUF (dependencia opcional); safetensors mediante el cargador oficial |
| Idiomas soportados | Ingles y chino (interfaz bilingue; valores de combo y mensajes de error en ambos idiomas) |
| Licencia | MIT |
| Formato de pesos | No aplica al nodo; consume safetensors y GGUF de los modelos que carga |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay dataset, tokens de entrenamiento ni fases de RLHF o DPO. Técnicamente es un plugin de Python para ComfyUI que expone el nodo `BinyuanUltimateSamplerEN` (categoría `Binyuan`) y se apoya en las API públicas de nodos y modelos de ComfyUI, sin rutas específicas de paquetes de integración.

El nodo implementa varias rutas de carga y muestreo: modo `Checkpoint (whole file)` para archivos completos y modo `Separate` con selección de modelo de difusión, CLIP 1/2 y VAE, más un campo `CLIP Type` que debe coincidir con la arquitectura. Para MOSS-Image reutiliza los cargadores locales oficiales del plugin `custom_nodes/moss-image` y aplica automáticamente `moss_shift=5` y `moss_uncond_skip_layers=22` en la carga interna, con valores recomendados de `steps=50`, `cfg=3`, `sampler=euler` y `scheduler=sgm_uniform`. Para FLUX 3 exige un núcleo con `CLIPType.FLUX3` y `comfy.model_base.Flux3`, con codificador Qwen3-VL-4B y `clip_2=None`. El backend de atención se controla con las opciones Auto safe, Core default, Comfy Kitchen y Sub-quadratic, aplicadas solo al modelo cargado dentro del nodo.

## Capacidades

- Carga unificada de checkpoints completos o de componentes separados (modelo de difusión, CLIP, VAE) con selección de tipo de CLIP.
- Gestión de LoRA integrada mediante panel `+ Add LoRA` o entrada JSON en `LoRA JSON`.
- Encadenado de modelos con modo `Inherit upstream` y entradas opcionales `External Model/CLIP/VAE`.
- Soporte de MOSS-Image en modos Base (QKV fusionado) y SFT (Q/K/V separados), con error explícito si el núcleo no puede cargar QKV fusionado.
- Soporte de FLUX 3 Image para generación y edición con referencia nativa, codificando varias imágenes por separado y fijando `denoise=1`.
- Soporte de Qwen-Image-2.1 con modos Auto, Native reference edit y VAE redraw, incluida resolución de referencia configurable (0 conserva el tamaño original redondeado a múltiplo de 32).
- Prompts de layout en JSON para MOSS-Image y FLUX 3, con posibilidad de conectar el nodo de layout del núcleo.
- Muestreo avanzado por segmentos y control de intensidad de ruido inicial (añadido el 2026-10-06).
- Interfaz bilingüe con etiquetas traducidas mediante `locales/en|zh/nodeDefs.json` y mensajes de error en ambos idiomas.
- Selección de backend de atención por modelo (Comfy Kitchen o sub-cuadrático) sin alterar otros nodos ni flags de arranque de ComfyUI.

## Casos de uso

- Flujos de trabajo con múltiples familias de modelos: un único nodo permite alternar entre FLUX 3, MOSS-Image, Qwen-Image-2.1 y Krea2 cambiando `CLIP Type` y los componentes, lo que simplifica el mantenimiento de grafos grandes en ComfyUI.
- Edición con imagen de referencia en FLUX 3: se conecta una o varias imágenes upstream, se selecciona `clip_type=flux3` con el codificador Qwen3-VL-4B y el nodo codifica cada imagen como referencia con lienzo de salida vacío y `denoise=1`.
- Segunda pasada de refinado con VAE redraw en Qwen-Image-2.1: se reutiliza el latente VAE de la primera imagen de referencia como lienzo inicial y se ajusta `Denoise` en el rango típico de 0.25 a 0.55 para preservar la composición.
- Generación condicionada por layout en MOSS-Image: se pasa un JSON de layout completo y se ajusta el tamaño del lienzo a las coordenadas del layout, con `steps=50`, `cfg=3` y `moss_shift=5` para obtener la imagen final.
- Ajuste fino con LoRA sin nodos adicionales: el panel interno `+ Add LoRA` o el campo `LoRA JSON` permiten apilar adaptadores sobre el checkpoint cargado, útil en iteraciones rápidas de estilo o personaje.
- Despliegue en hardware con VRAM limitada: la opción de backend de atención Sub-quadratic fuerza el fallback de menor memoria cuando Comfy Kitchen no está disponible o falla, a costa de mayor latencia.
- Integración en instalaciones existentes de ComfyUI: el nodo convive con la edición china (`BinyuanUltimateSamplerEN` frente a la clave de la edición china), de modo que ambos pueden instalarse en paralelo sin conflictos de claves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM propia del nodo: el consumo depende del modelo de difusión, el codificador de texto y el VAE cargados. Para FLUX 3 se requiere un codificador Qwen3-VL-4B; para MOSS-Image, un Qwen3.5-9B y el VAE de FLUX.2.
- GPU recomendadas: no disponible en la informacion proporcionada. El nodo no impone requisitos de GPU propios.
- Compatibilidad con GPU de consumo: no confirmada. La model card documenta un fallo de atención en GPUs con capacidad de compute (12, 0) cuando xformers está instalado, porque sus kernels precompilados exigen capacidad menor o igual a (9, 0). En ese caso debe desinstalarse xformers o forzarse otro backend de atención.
- Despliegue: ComfyUI 0.37.0 como entorno verificado; para archivos `.gguf` se requiere ComfyUI-GGUF en `custom_nodes/ComfyUI-GGUF` (opcional, solo si se elige un archivo GGUF); para MOSS-Image se requiere el plugin oficial `custom_nodes/moss-image`.
- Latencia y throughput: no disponibles. La documentación advierte que el backend Sub-quadratic puede ser más lento que Comfy Kitchen.
- La carga interna del VAE usa FP32.

## Comparativa con modelos similares

| Herramienta | Tipo | Familias soportadas | Licencia | Interfaz | Notas |
|---|---|---|---|---|---|
| Binyuan Sampler V2.3 EN | Nodo de muestreo para ComfyUI | FLUX 3, MOSS-Image, Qwen-Image-2.1, Krea2 | MIT | Bilingue EN/ZH | Carga, LoRA, encadenado y backend de atencion en un solo nodo |
| Nodos nativos de ComfyUI | Nodos de muestreo del nucleo | Segun version del nucleo | GPL-3.0 (ComfyUI) | Ingles | Requiere actualizar el nucleo para `CLIPType.FLUX3` y `comfy.model_base.Flux3` |
| Plugin oficial moss-image | Cargadores locales | MOSS-Image | No disponible | No disponible | Necesario como dependencia para la ruta MOSS del nodo Binyuan |
| ComfyUI-GGUF | Cargadores GGUF | Cualquier modelo con pesos GGUF | No disponible | No disponible | Dependencia opcional para archivos `.gguf` |

## Limitaciones y advertencias

- No es un modelo: no genera capacidades por sí mismo y su comportamiento depende de la versión del núcleo de ComfyUI y de las dependencias instaladas. No se establece garantía de compatibilidad universal ni versión mínima.
- La compatibilidad de modelos y CLIP depende del núcleo instalado; la ruta MOSS-Image requiere el plugin oficial y falla de forma explícita si el núcleo no admite QKV fusionado.
- No hay soporte de MOSS en GGUF en esta versión, y no se descargan modelos automáticamente.
- No se reclama soporte de edición nativa con imagen de referencia para MOSS-Image; solo texto a imagen, generación por layout y repintado con VAE tradicional.
- Los latentes externos solo deben conectarse si son compatibles con el modelo activo; entre familias distintas debe pasarse IMAGE y usar VAE redraw.
- En modo avanzado se ignora la intensidad de redibujado y la intensidad de ruido inicial solo se aplica si "Añadir ruido" está activo.
- El widget `Upstream Image Handling` se conserva por compatibilidad, pero el comportamiento efectivo lo determina `Latent Source`.
- La validación se realizó en ComfyUI 0.37.0 con pruebas de interfaz y lógica, sin garantía para todos los modelos, paquetes de integración o versiones de núcleo.
- Riesgo operativo con xformers en GPUs muy nuevas (capacidad 12, 0): los kernels precompilados no soportan esa arquitectura y el muestreo falla con error de atención.
- Licencia MIT: permite uso comercial, pero las licencias de los modelos cargados (FLUX, MOSS, Qwen) se aplican por separado y deben verificarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yjitiu/ComfyUI-Binyuan-Sampler-EN
- Guia de uso completa (Markdown): USAGE_V2.3_EN.md (referenciada en la model card, dentro del repositorio)
- Guia de uso (TXT): USAGE_V2.3_EN.txt (referenciada en la model card, dentro del repositorio)
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Plugin oficial moss-image: custom_nodes/moss-image (referenciado en la model card, sin URL publica en la informacion disponible)
