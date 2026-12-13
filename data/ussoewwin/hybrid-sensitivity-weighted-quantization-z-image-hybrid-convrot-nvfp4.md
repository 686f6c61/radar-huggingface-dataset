# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Z-Image-Hybrid-ConvRot-NVFP4

## Resumen

Hybrid-Sensitivity-Weighted-Quantization (HSWQ) para Z-Image Hybrid ConvRot NVFP4 es un conjunto de pesos cuantizados de modelos de difusion Z-Image Turbo, publicados por el usuario ussoewwin bajo el identificador `ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Z-Image-Hybrid-ConvRot-NVFP4`. No se trata de un modelo entrenado desde cero, sino de una familia de checkpoints derivados del modelo base `Tongyi-MAI/Z-Image-Turbo` y de trece fine-tunes comunitarios de Civitai (Moody Pro Mix, Moody Real Mix, DarkBeast 7X, unStable Revolution, GonzaLomo ZPop, Diving-Z-Image Turbo, BEYOND REALITY, entre otros), convertidos a un esquema de cuantizacion hibrido NVFP4 sobre un UNet ConvRot INT8 nativo.

El problema que resuelve es el consumo de VRAM en la inferencia de modelos de difusion de alta fidelidad: el autor declara un ahorro de aproximadamente 53-58 % de memoria respecto a los pesos originales, manteniendo la fidelidad de imagen y evitando las bifurcaciones de trayectoria que aparecen en cuantizaciones agresivas convencionales. La tecnica consiste en partir de un UNet ConvRot INT8 completo y aplicar un "metodo inverso": convertir a NVFP4 las capas de menor impacto en la trayectoria, en orden ascendente de impacto, de modo que solo las capas mas sensibles permanecen en INT8.

La relevancia actual es practica: permite ejecutar fine-tunes fotorealistas de Z-Image Turbo en GPUs con VRAM limitada dentro de ComfyUI, mediante un nodo personalizado del mismo autor. El repositorio ocupa 172,8 GB porque agrupa los trece safetensors en un unico espacio, no porque cada checkpoint tenga ese tamano. La libreria declarada es `nunchaku` y la licencia es "other", heredada de los terminos de Civitai de cada modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (modelo base Z-Image Turbo) con cuantizacion hibrida ConvRot INT8 + NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | NVFP4 hibrido con capas ConvRot INT8 preservadas; variantes nv80, nv90, nv99, nv100, nv110 segun checkpoint |
| Idiomas soportados | no disponible |
| Licencia | other (terminos de Civitai por modelo base; Apache-2.0 en el base Z-Image Turbo) |
| Formato de pesos | safetensors (13 archivos) |
| Libreria de inferencia | nunchaku |
| Modelo base | Tongyi-MAI/Z-Image-Turbo |
| Tamano del repositorio | 172,8 GB (conjunto completo) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo subyacente es Z-Image Turbo, un modelo de difusion texto-a-imagen de Tongyi-MAI. Sobre el se aplican fine-tunes comunitarios de Civitai orientados a estetica fotorealista y a distintos estilos (retrato, realismo, "asian utopian", etc.). El trabajo de HSWQ no reentrena el modelo: parte de un UNet ya cuantizado a ConvRot INT8 nativo y aplica una conversion selectiva a NVFP4 capa por capa.

La innovacion tecnica es el criterio de sensibilidad por impacto en la trayectoria. En lugar de cuantizar uniformemente, el autor ordena las capas por su impacto medido en la trayectoria de muestreo y convierte a NVFP4 en orden ascendente de impacto (el "metodo inverso"), dejando en INT8 las capas criticas. El resultado es un modelo hibrido con dos precisiones conviviendo en el mismo UNet. El sufijo numerico de cada checkpoint (nv80, nv90, nv100, nv110) indica el nivel de agresividad de la mezcla. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni sobre el uso de RLHF o DPO, ya que el autor no entrena el modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta fidelidad, con enfasis en resultados fotorealistas segun el fine-tune elegido.
- Compatibilidad con ControlNet, segun los tags del repositorio.
- Integracion en ComfyUI mediante el nodo personalizado ComfyUI-HSWQ-Loader-and-Tools.
- Ejecucion con ahorro de VRAM de aproximadamente 53-58 % frente a los pesos sin cuantizar.
- Preservacion de la fidelidad de imagen y eliminacion de bifurcaciones de trayectoria, segun el autor.
- Varios niveles de cuantizacion (nv80 a nv110) para ajustar el equilibrio entre calidad y memoria.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es exclusivamente un modelo de generacion de imagenes.

## Casos de uso

- Generacion de retratos fotorealistas en equipos de consumo: usar los checkpoints Moody Real Mix o BEYOND REALITY con el loader HSWQ permite obtener imagenes de estudio en GPUs de 12-16 GB que no podrian cargar el modelo en BF16.
- Ilustracion de estilo asiatico contemporaneo: el checkpoint 2127 Z Image Asian Utopian v4.0 Turbo esta afinado para ese registro estetico y la cuantizacion nv100 mantiene el detalle facial.
- Produccion de contenido para redes sociales: el checkpoint GonzaLomo ZPop insta2 (nv80) prioriza velocidad y bajo consumo, adecuado para lotes grandes de imagenes cuadradas.
- Flujos con ControlNet en ComfyUI: al soportar ControlNet, el modelo puede usarse para img2img guiado por pose o profundidad en pipelines de diseno grafico.
- Prototipado rapido de conceptos visuales: la variante nv110 de Moody Real Mix reduce aun mas la VRAM, util para iterar bocetos en portatiles con GPU discreta.
- Fine-tuning artistico sobre el resultado: los checkpoints DarkBeast 7X y BEYOND REALITY tienen licencia Civitai permisiva (sin credito, uso comercial completo, derivados permitidos), lo que facilita su uso como base en proyectos comerciales.
- Render por lotes en servidores modestos: al reducir la huella de memoria, se pueden ejecutar varias instancias en paralelo en una sola GPU de 24 GB.

## Benchmarks y rendimiento

El autor publica tablas de benchmark en el repositorio GitHub (`benchmark result/benchmark_zi_nvfp4.md`), pero no se han incluido los valores numericos en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor declara un ahorro de 53-58 % respecto a los pesos originales; no se especifica la VRAM absoluta por checkpoint.
- GPU recomendadas: no disponible de forma explicita; por el rango de ahorro, cabe esperar GPUs de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y profesionales (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: si, segun el objetivo declarado de gestion estricta de VRAM.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-HSWQ-Loader-and-Tools; libreria nunchaku. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSWQ Z-Image Hybrid ConvRot NVFP4 | no disponible | no aplica | NVFP4 + INT8 hibrido | other (Civitai por base) | Hugging Face |
| Z-Image Turbo (base) | no disponible | no aplica | BF16/FP16 original | Apache-2.0 | Hugging Face |
| nunchaku-sdxl (SVDQ) | no disponible | no aplica | SVDQ INT4 | segun modelo base | Hugging Face |
| Fine-tunes originales de Civitai | no disponible | no aplica | FP16/BF16 | terminos Civitai | Civitai |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y cada checkpoint hereda los terminos de Civitai de su modelo base: algunos prohiben derivados (Moody Pro Mix, unStable Revolution, Copax TimeLess) y otros permiten uso comercial completo (DarkBeast 7X, BEYOND REALITY). Es imprescindible revisar el termino concreto antes de un uso comercial.
- El modelo base Z-Image Turbo es Apache-2.0, pero los fine-tunes anaden restricciones adicionales que prevalecen.
- Riesgo de artefactos y perdida de fidelidad en las capas convertidas a NVFP4, especialmente en las variantes nv110; el autor afirma eliminarlas, pero no se aportan metricas verificables en la informacion disponible.
- Requiere hardware compatible con NVFP4 (GPUs NVIDIA Blackwell o superior para aceleracion nativa); en arquitecturas anteriores la ventaja puede reducirse.
- Dependencia de un nodo de ComfyUI mantenido por un unico autor, con riesgo de abandono o incompatibilidad futura.
- No soporta texto, codigo, razonamiento ni agentes: su unico dominio es la generacion de imagenes.
- Sesgos esteticos y de representacion heredados de los datasets de los fine-tunes de Civitai, no documentados.
- El repositorio de 172,8 GB agrupa trece checkpoints; la descarga completa es costosa y conviene bajar solo el safetensors necesario.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Z-Image-Hybrid-ConvRot-NVFP4
- Repositorio tecnico: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia de cuantizacion: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/How%20to%20quantize%20Z%20Image%20-%20Hybrid%20NVFP4.md
- Nodo ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Benchmarks: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/benchmark%20result/benchmark_zi_nvfp4.md
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Nunchaku SDXL (referencia): https://huggingface.co/nunchaku-tech/nunchaku-sdxl
- Moody Pro Mix: https://civitai.red/models/620406
- Moody Real Mix: https://civitai.red/models/621441
- DarkBeast 7X: https://civitai.red/models/2242173
- unStable Revolution ZIT: https://civitai.red/models/2193942
- GonzaLomo ZPop: https://civitai.red/models/2192562
- Diving-Z-Image Turbo: https://civitai.red/models/2276359
- BEYOND REALITY: https://civitai.red/models/1090420
- 2127 Z Image Asian Utopian: https://civitai.red/models/2247533
- Copax TimeLess: https://civitai.red/models/118111
- UnstableBastard: https://civitai.red/models/2135695
- Zimage Turbo by Stable Yogi: https://civitai.red/models/2221503
