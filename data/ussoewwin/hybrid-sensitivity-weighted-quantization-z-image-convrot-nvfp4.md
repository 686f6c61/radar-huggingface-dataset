# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Z-Image-ConvRot-NVFP4

## Resumen

Hybrid-Sensitivity-Weighted-Quantization-Z-Image-ConvRot-NVFP4 es una coleccion de checkpoints cuantizados del modelo de difusion texto-a-imagen Z-Image Turbo (Tongyi-MAI), publicada por el usuario ussoewwin bajo el identificador `ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Z-Image-ConvRot-NVFP4`. No se trata de un modelo entrenado desde cero, sino de una tecnica de cuantizacion (HSWQ, Hybrid Sensitivity-Weighted Quantization) aplicada a un UNet ConvRot INT8 nativo mediante un metodo inverso que convierte a NVFP4 las capas de menor impacto en la trayectoria de difusion, en orden ascendente de sensibilidad.

El objetivo es reducir el consumo de VRAM entre un 53 % y un 58 % manteniendo alta fidelidad de imagen y eliminando bifurcaciones de trayectoria (trajectory bifurcations) que aparecen en cuantizaciones agresivas convencionales. La libreria de referencia es `nunchaku`, el pipeline es `text-to-image` y el repo ocupa 172,8 GB, lo que refleja la presencia de multiples variantes (13 checkpoints listados) mas los pesos originales.

Es relevante para quienes despliegan Z-Image Turbo en entornos con GPU de memoria limitada, especialmente en ComfyUI, donde existe un nodo personalizado (ComfyUI-HSWQ-Loader-and-Tools) para cargar estos pesos ConvRot NVFP4. La licencia es "other": cada checkpoint hereda los terminos del modelo base de Civitai sobre el que se construyo, con la base Apache-2.0 de Z-Image Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (UNet) derivado de Z-Image Turbo, cuantizado con HSWQ ConvRot NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | NVFP4 hibrido (ConvRot), partiendo de UNet ConvRot INT8 nativo; variantes nv80, nv90, nv99, nv100, nv110 |
| Idiomas soportados | no disponible (prompts texto; idiomas no declarados) |
| Licencia | other (terminos de Civitai por checkpoint + Apache-2.0 del modelo base) |
| Formato de pesos | safetensors (compatible con nunchaku y ComfyUI via nodo HSWQ) |

## Arquitectura y entrenamiento

La ficha no describe un entrenamiento nuevo: HSWQ es una metodologia de cuantizacion post-entrenamiento. Se parte de un UNet ConvRot INT8 nativo de Z-Image Turbo y se aplica el "reverse method": se identifican las capas con menor impacto en la trayectoria de difusion y se convierten a NVFP4 en orden ascendente de impacto. El resultado es una mezcla hibrida de precisiones (INT8 + NVFP4) que preserva las capas sensibles en mayor precision y comprime las menos criticas.

Las variantes nv80, nv90, nv99, nv100 y nv110 parecen indicar el grado de agresividad de la cuantizacion (a mayor numero, presumiblemente mayor proporcion convertida a NVFP4), aunque la model card no detalla la definicion exacta de cada nivel. Los checkpoints publicados son mezclas (merges) de modelos de la comunidad sobre Z-Image Turbo: Moody Pro Mix, Moody Real Mix, DarkBeast 7X, unStable Revolution ZIT, GonzaLomo ZPop, Diving-Z-Image Turbo, BEYOND REALITY, 2127 Z Image Asian Utopian, Copax TimeLess, UnstableBastard y Zimage Turbo by Stable Yogi. No se especifican tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, ya que el trabajo es de compresion, no de entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen fotorrealistas a partir de prompts, heredando las capacidades de Z-Image Turbo y de cada merge base.
- Estilos diferenciados segun el checkpoint: retrato fotorrealista (Moody Pro Mix, BEYOND REALITY), realismo editorial (Moody Real Mix), estetica asiatica (2127 Z Image Asian Utopian), estilo pop (GonzaLomo ZPop), etc.
- Compatibilidad con ControlNet (etiqueta declarada en el repo).
- Carga en ComfyUI mediante nodo personalizado HSWQ Loader.
- Ejecucion con la libreria `nunchaku` (SVDQ) para inferencia cuantizada.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio: es un modelo de difusion puro.
- No se documentan capacidades multilingues explicitas; los prompts se procesan con el text encoder de Z-Image Turbo.

## Casos de uso

- Generacion de retratos fotorrealistas en GPU de consumo: usar los checkpoints Moody Pro Mix o BEYOND REALITY con el nodo HSWQ en ComfyUI permite generar imagenes de alta fidelidad con un ahorro de VRAM del 53-58 % frente al modelo INT8 completo.
- Despliegue en estaciones con 8-12 GB de VRAM: las variantes nv80 y nv90, al retener mas capas en INT8, son las adecuadas cuando la memoria es el factor limitante y se prioriza fidelidad sobre compresion maxima.
- Pipelines de generacion por lotes en servidor: la reduccion de VRAM permite mayor concurrencia por GPU, lo que se traduce en mas imagenes por hora en un mismo hardware.
- Prototipado de estilos en ComfyUI: los 13 checkpoints cubren estilos distintos (realismo, pop, asiatico, artistico), lo que permite cambiar de estetica sin recargar modelos base distintos.
- Integracion con ControlNet para edicion controlada: la etiqueta controlnet del repo sugiere uso en flujos de img2img con poses o mapas de profundidad, manteniendo la ventaja de memoria.
- Investigacion en cuantizacion de modelos de difusion: comparar las variantes nv80-nv110 con los benchmarks publicados por el autor permite estudiar el compromiso fidelidad/VRAM en NVFP4.
- Generacion de material grafico para marketing o ilustracion: los merges de estilo fotografico permiten producir imagenes listas para revision con menos infraestructura.

## Benchmarks y rendimiento

El autor publica tablas de benchmark en el repositorio GitHub (`benchmark result/benchmark_zi_nvfp4.md`), pero en la informacion proporcionada no se incluyen los valores numericos. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor declara un ahorro del 53-58 % respecto al UNet ConvRot INT8 nativo; el valor absoluto en GB no se especifica en la informacion disponible.
- GPU recomendadas: no disponibles de forma explicita; por el perfil de cuantizacion NVFP4 se orienta a GPUs con soporte de formatos de 4 bits (serie RTX 40/50, A100, H100), aunque no se confirma en la model card.
- GPU de consumo: el objetivo declarado es gestionar VRAM estrictamente, lo que sugiere viabilidad en GPUs consumer, pero no se indican modelos concretos.
- Despliegue: libreria `nunchaku` y nodo ComfyUI-HSWQ-Loader-and-Tools para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Cuantizacion | Ahorro VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSWQ Z-Image ConvRot NVFP4 (este) | Z-Image Turbo + merges Civitai | Hibrida INT8/NVFP4 | 53-58 % | other (Civitai + Apache-2.0) | Hugging Face, ComfyUI |
| Z-Image Turbo original | Tongyi-MAI | BF16/FP16 | referencia | Apache-2.0 (segun base) | Hugging Face |
| Nunchaku SVDQ (nunchaku-tech) | SDXL y otros | SVDQ INT4 | no disponible | segun modelo base | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar la diferencia de calidad frente al modelo sin cuantizar.

## Limitaciones y advertencias

- Licencia "other" y heterogenea: cada checkpoint hereda los terminos de Civitai del merge base, con restricciones como "No Deriv", "Credit Req." o "RentCivit"; es imprescindible revisar la licencia de cada archivo antes de uso comercial.
- La base Z-Image Turbo es Apache-2.0, pero los merges de la comunidad anaden condiciones adicionales que pueden impedir derivados o exigir atribucion.
- Riesgo de perdida de fidelidad en las capas convertidas a NVFP4; el autor afirma eliminar bifurcaciones de trayectoria, pero no se aportan numeros verificables en la informacion disponible.
- Dependencia de tooling especifico (nunchaku y nodo HSWQ para ComfyUI); no funciona con cargadores estandar sin conversion.
- Repo de 172,8 GB: requiere espacio en disco considerable y descarga selectiva del checkpoint deseado.
- Sin datos de sesgos, alucinacion visual o limitaciones de idioma documentados en la model card.
- Modelo de difusion: no soporta tool calling, agentes ni razonamiento multi-paso.
- Fecha de creacion 2026-08-01 y actualizacion 2026-12-06; 0 descargas y 1 like en el momento de la consulta, lo que indica adopcion muy temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Z-Image-ConvRot-NVFP4
- Repositorio tecnico HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia de cuantizacion Z-Image Hybrid NVFP4: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/How%20to%20quantize%20Z%20Image%20-%20Hybrid%20NVFP4.md
- Nodo ComfyUI HSWQ Loader: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Benchmarks publicados: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/benchmark%20result/benchmark_zi_nvfp4.md
- Nunchaku (SVDQ): https://huggingface.co/nunchaku-tech/nunchaku-sdxl
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
