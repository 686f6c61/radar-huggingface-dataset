# yosftag/controllable-image-restoration-v7

## Resumen

`yosftag/controllable-image-restoration-v7` es un conjunto de adaptadores de inferencia (solo pesos) para un marco de restauracion de imagen controlable y espacialmente ortogonal, construido sobre dos modelos congelados: `facebook/dinov2-with-registers-base` como extractor de caracteristicas y `stabilityai/sd-turbo` como difusion de un solo paso (destilado ADD, con `t = 499`). El autor es `yosftag`, que publica el codigo y los scripts de entrenamiento en un repositorio de GitHub independiente.

El modelo resuelve tareas de restauracion de imagen (super-resolucion, deblurring, denoising) mediante adaptadores ligeros en lugar de reentrenar el backbone de difusion. El repositorio de Hugging Face pesa unos 0,1 GB y contiene dos ficheros de pesos en `fp16`: un adaptador Stage-1 con LoRA-MoE enrutado, puentes SkipVAE y cabeza de tono (67,94 M de parametros, 130,58 MB) y un corrector de caracteristicas Stage-2 sobre `up_1` y `up_2` del UNet (3,19 M de parametros, 6,11 MB).

Es relevante ahora porque propone una alternativa de un solo paso a los pipelines de restauracion por difusion de decenas de pasos, con control espacial explicito por region y una huella de memoria reducida al reutilizar `sd-turbo` congelado. La licencia es MIT. La model card no proporciona datos de benchmarks ni de idiomas (no aplica a un modelo de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA-MoE enrutados + puentes SkipVAE + cabeza de tono sobre `stabilityai/sd-turbo` (UNet, difusion de 1 paso, `t = 499`) y `facebook/dinov2-with-registers-base` congelado; corrector de caracteristicas Stage-2 sobre `up_1, up_2` del UNet |
| Parametros totales | 71,13 M en adaptadores exportados (67,94 M Stage-1 + 3,19 M Stage-2); los backbones congelados (`sd-turbo`, DINOv2-base) no se incluyen en el repo |
| Parametros activos | no disponible (el termino "MoE" se aplica al enrutado de LoRA; no se detalla el numero de expertos ni cuantos se activan por inferencia) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica) |
| Tipos de cuantizacion | no disponible; los pesos se exportan en `fp16` |
| Idiomas soportados | no disponible (modelo de imagen, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | `PyTorch` `.pt` (`model_best.pt`, `feature_corrector_best.pt`), `fp16`; libreria declarada `diffusers` |

## Arquitectura y entrenamiento

El marco se describe como una restauracion por difusion de un solo paso, espacialmente controlable y ortogonal. La rama de difusion parte de `stabilityai/sd-turbo`, un SD-Turbo destilado con ADD, y opera en un unico paso con `t = 499`. Sobre ese backbone congelado se insertan adaptadores ligeros: una etapa Stage-1 compuesta por LoRA-MoE enrutado, un "Action Overlay", puentes SkipVAE y una cabeza de tono (67,94 M de parametros); y una etapa Stage-2 con un `UNetFeatureCorrector` que actua sobre las capas `up_1` y `up_2` del UNet (3,19 M de parametros). La rama de condicionamiento usa `facebook/dinov2-with-registers-base` congelado como extractor de caracteristicas.

El control espacial por region ("7-Control") es el elemento diferencial: permite aplicar acciones de restauracion distintas en zonas distintas de la imagen dentro de un mismo paso de difusion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o alguna etapa de ajuste por preferencias. Tampoco se especifica el esquema de destilacion ADD mas alla de la referencia a `sd-turbo` y al paso `t = 499`.

## Capacidades

- Restauracion de imagen en un solo paso de difusion: super-resolucion, deblurring y denoising combinados o seleccionables.
- Control espacial por region ("7-Control"): aplicacion de acciones de restauracion diferenciadas por zona de la imagen.
- Adaptacion ligera sobre backbones congelados: los adaptadores suman 71,13 M de parametros frente a los cientos de millones de `sd-turbo` y DINOv2-base.
- Condicionamiento mediante caracteristicas DINOv2 con registros (`dinov2-with-registers-base`), orientado a preservar estructura y contenido semantico.
- Correccion de caracteristicas del UNet en Stage-2 mediante `UNetFeatureCorrector` sobre `up_1` y `up_2`.
- Cabeza de tono para ajuste de color/tono tras la restauracion.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto, audio o video.

## Casos de uso

- Restauracion de fotografia antigua o de baja calidad: el modelo aplica denoising, deblurring y super-resolucion en un unico paso de difusion, lo que reduce el coste frente a pipelines de decenas de pasos y permite procesar lotes grandes en hardware modesto.
- Mejora de imagenes medicas o cientificas de baja resolucion: el control espacial por region permite tratar con distinta intensidad zonas con distinto nivel de degradacion, manteniendo el resto de la imagen sin alterar.
- Restauracion selectiva en edicion fotografica: el usuario define regiones (rostro, fondo, texto) y el modelo aplica acciones de restauracion diferenciadas por zona gracias al esquema "7-Control".
- Limpieza de capturas y documentos escaneados: denoising y deblurring sobre texto impreso o manuscrito, con la cabeza de tono para normalizar el color de fondo.
- Preprocesado para pipelines de vision por computador: mejora de imagenes de entrada antes de tareas de deteccion, segmentacion u OCR, aprovechando el condicionamiento DINOv2 para no alterar la semantica.
- Prototipado e investigacion en restauracion de imagen: al ser adaptadores solo-pesos sobre `sd-turbo` y DINOv2 congelados, permite experimentar con el marco sin reentrenar los backbones, y el repositorio de GitHub incluye los scripts de entrenamiento.
- Despliegue en espacios de Hugging Face o Gradio: la model card documenta el arranque mediante `python app.py --hf-repo yosftag/controllable-image-restoration`, pensado para demos interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una pagina de explicacion interactiva con benchmarks (`yosftag1.github.io/Controllable_Image_Restoration/`), pero las cifras no aparecen en el material proporcionado y no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los adaptadores exportados ocupan 130,58 MB (Stage-1) y 6,11 MB (Stage-2) en `fp16`; a eso hay que sumar la memoria de los backbones congelados (`sd-turbo` y `dinov2-with-registers-base`), que no se cuantifica en la informacion disponible.
- GPU recomendadas: no disponible. Por la naturaleza del pipeline (UNet de SD-Turbo en un solo paso mas DINOv2-base), es esperable que quepa en GPU de consumo, pero no hay datos confirmados en la model card.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: Gradio Studio y Hugging Face Spaces segun la model card (`python app.py --hf-repo yosftag/controllable-image-restoration`); la libreria declarada es `diffusers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible. El diseno de un solo paso (`t = 499`) sugiere latencia muy inferior a los pipelines de difusion multi-paso, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `stabilityai/sd-turbo` (difusion de un paso, licencia no indicada en este material) y `facebook/dinov2-with-registers-base` (extractor de caracteristicas congelado, licencia no indicada en este material), pero no se comparan parametros, contexto ni rendimiento frente a alternativas de restauracion de imagen.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yosftag/controllable-image-restoration-v7` | 71,13 M en adaptadores + backbones congelados | no aplica | no disponible | MIT | Hugging Face (0 descargas) |
| Alternativas de restauracion de imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al heredar caracteristicas de `sd-turbo` y DINOv2, es esperable que arrastre los sesgos de sus datos de entrenamiento, pero no hay informacion especifica.
- Riesgo de alucinacion: al ser un modelo de difusion de un solo paso, puede generar detalle plausible no presente en la imagen original; no se documenta ninguna evaluacion de fidelidad.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); no se especifican resoluciones de entrada o salida soportadas.
- Restricciones de licencia: licencia MIT para los adaptadores publicados; las licencias de los backbones congelados (`sd-turbo`, DINOv2-base) no se detallan en la model card y deben verificarse antes de uso comercial.
- Caveat de produccion: el modelo se publica como "weights-only inference adapters"; requiere clonar el repositorio de GitHub y ejecutar `app.py`, por lo que no es un pipeline `diffusers` autocontenido.
- Madurez: el repositorio tiene 0 descargas y 0 likes, con fecha de creacion y actualizacion el 2026-12-15; no hay evidencia de uso en produccion ni de validacion externa.
- No se documenta el numero de expertos del LoRA-MoE ni el esquema de enrutado, lo que dificulta estimar el coste real de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/yosftag/controllable-image-restoration-v7
- Repositorio de codigo y scripts de entrenamiento: https://github.com/yosftag1/Controllable_Image_Restoration
- Explicacion interactiva y benchmarks: https://yosftag1.github.io/Controllable_Image_Restoration/
- Backbone de difusion: https://huggingface.co/stabilityai/sd-turbo
- Backbone de caracteristicas: https://huggingface.co/facebook/dinov2-with-registers-base
