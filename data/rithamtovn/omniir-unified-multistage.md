# rithamtoVN/OmniIR-Unified-MultiStage

## Resumen
OmniIR Unified Multi-Stage es un modelo de restauracion y completado de imagen todo-en-uno desarrollado por rithamtoVN. Combina una arquitectura hibrida de tres etapas: un analizador de defectos basado en reglas que enruta la entrada, un modulo de difusion en espacio de pixeles para bajo nivel de luz, sobreexposicion, desenfoque y superresolucion, y dos caminos alternativos para corregir distorsiones de borde panoramico: un mesh warping diferenciable y un bloque de inpainting con difusion latente.

El modelo resuelve un problema practico: aplicar distintos tipos de restauracion segun el defecto detectado sin requerir seleccion manual de tarea. Sus modulos suman aproximadamente 16,8 millones de parametros propios (13,7M del modulo de difusion y 3,09M del mesh net), mas el bloque de inpainting basado en un modelo preentrenado de terceros y un adaptador LoRA de rango 8. El peso total del repositorio es de 0,1 GB, lo que lo hace desplegable en GPU de consumo. Es relevante por su enfoque multi-etapa y por separar explicitamente la correccion geometrica de la reconstructiva generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida multi-etapa: router basado en reglas (DefectAnalyzer), difusion residual en espacio de pixeles (ResShift v2 + PatchGAN, 13,7M), 2D mesh warping diferenciable (RectanglingMeshNet, 3,09M) y difusion latente de inpainting (Uminosachi/realisticVisionV51_v51VAE-inpainting + LoRA rank 8) |
| Parametros totales | Aproximadamente 16,8M en modulos propios (13,7M + 3,09M) mas el bloque de inpainting preentrenado de terceros y 3,08 MB en pesos LoRA; el total del bloque de terceros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch `.pt` (omni_ir_unified_v2.pt, 64,15 MB) y safetensors para el LoRA (stage3b_inpaint_lora.safetensors, 3,08 MB) |

## Arquitectura y entrenamiento
El modelo combina cuatro bloques: un `DefectAnalyzer` que actua como auto-router basado en reglas y extrae mascaras mediante inundacion de bordes (regla de vacio en dos esquinas, proteccion de escenas nocturnas y pre-relleno consciente de mascara); `ResShift v2 + PatchGAN` para difusion de desplazamiento residual en espacio de pixeles con muestreo determinista en 4 pasos; `RectanglingMeshNet`, un warping de malla 2D diferenciable con `F.grid_sample` (3,09M parametros, 0,05–0,12 s/imagen) pensado para distorsiones moderadas con menos del 10% faltante; y un `GenerativeInpaintBlock` de difusion latente basado en realisticVisionV51-inpainting adaptado con extrapolacion direccional de borde, prompting consciente de escena y un adaptador LoRA fine-tuneado de rango 8.

El entrenamiento se realizo sobre el dataset propio `rithamtoVN/OmniIR-22K`. Segun la model card, no hay detalles sobre numero de pasos, composicion del dataset, uso de RLHF/DPO ni tecnicas de alineacion adicionales.

## Capacidades
- Restauracion de imagen en condiciones de baja luz, contraluz y sobreexposicion.
- Eliminacion de desenfoque por movimiento y superresolucion.
- Correccion de distorsiones de borde en panoramicas con hasta aproximadamente un 10% de area faltante mediante mesh warping.
- Relleno generativo por inpainting para casos donde el warping no es suficiente.
- Enrutado automatico por tipo de defecto (`mode="auto"`) sin intervencion del usuario.
- Pre-relleno consciente de mascaras y proteccion especifica de escenas nocturnas.
- Salida con diccionario de informacion (`info`) devuelto por el modelo, util para diagnosticar la etapa activada.

## Casos de uso
- Restauracion masiva de fondos de archivo fotografico: procesar lotes con el modo automatico para corregir defectos de iluminacion y desenfoque sin etiquetar manualmente cada imagen.
- Fotografia panoramica desde movil: aplicar `RectanglingMeshNet` sobre panoramicas con huecos en los bordes y corregir la geometria en 0,05–0,12 s por imagen.
- Digitalizacion de fotografias impresas escaneadas: usar el inpainting generativo para rellenar bordes deteriorados y zonas faltantes.
- Restauracion de metraje de camaras de vigilancia en baja luz: la proteccion de escena nocturna del router evita sobrecorreccion en tomas oscuras.
- Pipeline de superresolucion en preprocesado para modelos de vision: aplicar la etapa de superresolucion de `ResShift v2` antes de inferencia de clasificacion o deteccion.
- Mejora de miniaturas y previsualizaciones: al caber en GPU de consumo, puede desplegarse como servicio ligero para enriquecer imagenes subidas por usuarios.
- Correccion de fondo y ampliacion de encuadre en herramientas de edicion: reutilizar el bloque de inpainting con prompts de escena para rellenar regiones fuera de marco.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM en inferencia: el checkpoint combinado pesa 64,15 MB y el LoRA 3,08 MB; el bloque de inpainting basado en realisticVisionV51 (modelo de terceros) no tiene tamano publicado, pero los modelos de difusion latente de ese tipo suelen requerir varios GB de VRAM. VRAM total exacta no disponible.
- El bloque de restaurion propio (Stages 1, 2 y 3A) cabe ampliamente en GPU de consumo, incluso en tarjetas con poca VRAM.
- GPU recomendadas: no disponible explicitamente; por tamano, cualquier GPU con suficiente VRAM para el bloque de inpainting, p. ej. RTX 3060/4090 o superiores.
- Opciones de despliegue: el modelo se distribuye como codigo PyTorch; no constan integraciones en vLLM, llama.cpp, Ollama ni TGI (no seria el caso de uso).
- Latencia: el bloque `RectanglingMeshNet` reporta 0,05–0,12 s/imagen; el muestreo de `ResShift v2` es determinista en 4 pasos. No hay throughput total publicado.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Licencia |
|---|---|---|---|
| OmniIR Unified Multi-Stage | Multi-etapa hibrida (difusion + warp + inpainting) | ~16,8M propios + bloque de terceros | MIT |
| Restormer (referencia) | Transformer para restauracion | Aprox. 26M (variante base) | MIT |
| DiffIR (referencia) | Difusion guiada para restauracion | No disponible | Ver repositorio |
| SUPIR (referencia) | Difusion escala grande para superresolucion | Varios miles de millones | Investigacion | 

Los modelos de referencia se citan como categorias conocidas; no hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias
- No se ha publicado evaluacion cuantitativa (PSNR, SSIM, LPIPS): el rendimiento real frente a alternativas no se puede validar con datos disponibles.
- El router `DefectAnalyzer` es basado en reglas, por lo que su comportamiento en escenas fuera de las clases previstas es incierto.
- La etapa de inpainting depende de un modelo de terceros (`Uminosachi/realisticVisionV51_v51VAE-inpainting`) cuyas condiciones de licencia deben verificarse por separado antes de uso comercial, aunque el repo declare MIT.
- El bloque generativo puede alucinar texturas o detalles plausibles pero falsos en regiones rellenadas.
- El mesh warping esta indicado solo para distorsiones moderadas (<10% faltante); por encima, la calidad no esta garantizada.
- No hay informacion sobre sesgos por composicion del dataset OmniIR-22K ni sobre el reparto de dominios.
- El modelo no es un modelo de texto; los campos de idiomas y contexto no aplican.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad o pruebas externas que validen el modelo.
- Repositorio recien creado (subida y ultima actualizacion el mismo dia), por lo que el codigo y los pesos no han sido auditados de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rithamtoVN/OmniIR-Unified-MultiStage
- Repositorio GitHub: https://github.com/rithamto/Diffusion-IR-image
- Dataset: https://huggingface.co/datasets/rithamtoVN/OmniIR-22K
- Modelo base de inpainting referenciado: https://huggingface.co/Uminosachi/realisticVisionV51_v51VAE-inpainting
