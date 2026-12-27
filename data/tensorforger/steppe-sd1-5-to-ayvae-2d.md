# TensorForger/Steppe-SD1.5-to-AyVAE-2D

## Resumen

Steppe SD 1.5 → AyVAE-2D es un traductor de latentes (latent translator) desarrollado por TensorForger que convierte una muestra generada con Stable Diffusion 1.5 en un latente compatible con el decoder AyVAE-2D a la resolución original. No es un modelo generativo de difusion propiamente dicho: actúa como puente entre el layout latente de cuatro canales de SD 1.5 y el layout de 48 canales de AyVAE-2D, manteniendo las dimensiones espaciales H/8 × W/8 intactas.

El proposito practico es permitir que imagenes de 512 × 640 generadas con SD 1.5 (o fine-tunes compatibles como DreamShaper 8, Realistic Vision o AbsoluteReality) puedan decodificarse con AyVAE-2D y despues ampliarse a 1024 × 1280 o 2048 × 2560 sin volver a ejecutar el modelo de difusion. Esto abre un flujo de superresolucion mucho mas barato que re-samplear el modelo generativo.

El repo, publicado el 21 de diciembre de 2026 y actualizado el 26 de diciembre de 2026, ocupa 0,5 GB y contiene dos variantes del traductor: una de un paso y otra base de cuatro pasos. Se integra en ComfyUI mediante el nodo personalizado ComfyUI-Steppe 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de traduccion de latentes (latent translator); no disponible con mas detalle |
| Parametros totales | 100M (segun el nombre de los ficheros `100M`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no tiene contexto de tokens) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (habitualmente fp16/fp32) |
| Idiomas soportados | No aplica (modelo de imagen, no de texto) |
| Licencia | creativeml-openrail-m (con restricciones de parrafo 5 y Anexo A) |
| Formato de pesos | safetensors (`steppe_sd_1_5_to_ayvae_2d_100M_1step.safetensors` y `steppe_sd_1_5_to_ayvae_2d_100M_base.safetensors`) |

## Arquitectura y entrenamiento

El modelo opera sobre el latente de salida de SD 1.5 con forma `[B, 4, H/8, W/8]` y lo transforma en un latente de 48 canales con forma `[B, 48, H/8, W/8]` compatible con AyVAE-2D. Las ultimas 16 canales se rellenan con ceros, lo que codifica una imagen opaca. Al conservar la resolucion espacial H/8 × W/8, la imagen no se remuestrea en la traduccion: el pixel original sigue siendo el mismo, solo cambia la representacion latente.

El paquete incluye dos variantes: una de un paso (`100M_1step`, 32,5 ms a 1024²) y una base de cuatro pasos (`100M_base`, 125,2 ms a 1024²). La variante de un paso ignora la guia (guidance) y esta pensada para integrarse directamente en pipelines de ComfyUI con `steps=0`, `hff=-1` y `guidance=1`. Los detalles del conjunto de datos de entrenamiento, la composicion del dataset y si se emplearon tecnicas como DPO o refuerzo no estan disponibles en la informacion proporcionada.

## Capacidades

- Traduccion de latentes SD 1.5 → AyVAE-2D a resolucion nativa 1×, sin remuestreo espacial.
- Compatibilidad con SD 1.5 base, DreamShaper 8, Realistic Vision V6.0 B1 y AbsoluteReality 1.81 (todos con layout SD 1.5 de cuatro canales).
- Dos modos de ejecucion: un paso (rapido, 32,5 ms a 1024²) y cuatro pasos (mayor fidelidad, 125,2 ms).
- Encadenamiento con el upscaler Steppe-AyVAE-2D Recursive 500M para ampliar a 2× o 4× (con `repeats=2`) sin volver a ejecutar el generador.
- Integracion nativa en ComfyUI mediante el nodo Steppe Translate Latent y los loaders propios.
- No incluye generacion de texto, vision por computador ni razonamiento simbolico; su unica funcion es la traduccion de latentes.

## Casos de uso

- Superresolucion de imagenes SD 1.5 sin re-samplear: permite ampliar una imagen 512 × 640 a 1024 × 1280 o 2048 × 2560 usando el upscaler Recursive 500M en lugar de volver a ejecutar el modelo de difusion, lo que ahorra tiempo y computo.
- Migracion de pipelines SD 1.5 existentes a AyVAE-2D: cualquier proyecto que ya genere con SD 1.5 puede adaptarse a AyVAE-2D insertando el traductor antes del decoder, sin reescribir el pipeline de generacion.
- Flujos ComfyUI con nodos propios: instalando ComfyUI-Steppe 2.1 se pueden ejecutar workflows encadenados (generador SD 1.5 → traductor → AyVAE Decode → upscaler Recursive 500M) con un maximo de 4 pasos en la etapa de traduccion.
- Mejora de detalle en imagenes fotograficas: segun la model card, al traducir y ampliar una fotografia reducida (576 × 704 con Lanczos) se obtienen resultados con mayor definicion en detalles finos como escamas, ojos o texturas.
- Iteracion rapida de estilos: traduciendo muestras 1× con el modo de 1 paso se obtiene una decodificacion con AyVAE High practicamente inmediata (32,5 ms a 1024²), adecuada para explorar variantes antes de comprometerse a un upscale.
- Reproducibilidad en experimentos: el traductor usa semillas fijas y parametros por defecto, lo que permite resultados reproduciblemente comparables entre ejecuciones (el autor advierte que los detalles finos pueden variar).
- Reduccion de coste en produccion: al no requerir el modelo de difusion para el upscale, el coste computacional del escalado depende solo del traductor (100M) y del upscaler, facilitando despliegues en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye tiempos de ejecucion medidos a 1024² para las dos variantes:

| Variante | Pasos | Tiempo a 1024² |
|---|---:|---:|
| `steppe_sd_1_5_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,5 ms |
| `steppe_sd_1_5_to_ayvae_2d_100M_base.safetensors` | 4 | 125,2 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 100M parametros en precision fp16 el peso ronda los 200 MB, por lo que la inferencia es muy ligera (en la practica, dominada por el coste del decoder AyVAE-2D y del upscaler asociados).
- GPU recomendadas: no disponibles; por el tamano (520 MB de repo, 100M parametros) cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: principalmente ComfyUI mediante el nodo ComfyUI-Steppe 2.1 (instalable con `comfy node install steppe` o desde ComfyUI-Manager). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 32,5 ms a 1024² con la variante de un paso y 125,2 ms con la base de cuatro pasos (medido por el autor, probablemente en GPU no especificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Proposito |
|---|---|---|---|---|
| Steppe SD 1.5 → AyVAE-2D (este) | 100M | latente H/8 × W/8, 4→48 canales | creativeml-openrail-m | Traduccion latente SD 1.5 → AyVAE-2D |
| Steppe SDXL → AyVAE-2D | No disponible | latente SDXL | No disponible | Traduccion latente SDXL → AyVAE-2D |
| Steppe-AyVAE-2D (Recursive 500M) | 500M (Recursive) | upscaling 2×/4× | No disponible | Upscaling con AyVAE-2D |
| AyVAE-2D | No disponible | decoder 48 canales | No disponible | Decoder nativo del espacio AyVAE |

La comparativa directa con modelos de la misma categoria (traductores de latentes SD 1.5 → AyVAE-2D) no esta disponible publicamente; las alternativas cercanas son las otras piezas del ecosistema Steppe de TensorForger.

## Limitaciones y advertencias

- Solo acepta layout latente SD 1.5 de cuatro canales. Los checkpoints SDXL de cuatro canales requieren un traductor distinto (`Steppe-SDXL-to-AyVAE-2D`).
- El resultado no es determinista bit a bit: el autor advierte que los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijadas.
- La licencia CreativeML OpenRAIL-M incluye restricciones de uso sujetas al parrafo 5 y al Anexo A del texto de la licencia; es necesario leerla antes de uso comercial.
- No se documentan sesgos conocidos ni datos sobre el dataset de entrenamiento, por lo que no es posible evaluar su procedencia ni cobertura.
- La variante de un paso ignora la guia (guidance), lo que limita el control fino sobre la traduccion; para mayor fidelidad hay que recurrir a la variante base de cuatro pasos.
- El autor recomienda usar la variante `100M_1step` con `steps=0`, `hff=-1`, `guidance=1` y ruido por defecto; usarla con otros valores no esta documentado.
- No se ofrece informacion sobre cuantizacion, cuantizaciones disponibles ni soporte fuera del ecosistema ComfyUI.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el traductor puede introducir artefactos o pequenos cambios en el contenido al cambiar de espacio latente (el autor recomienda verificar detalles finos como pupilas o texturas).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TensorForger/Steppe-SD1.5-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de upscaling: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Traductor para SDXL: https://huggingface.co/TensorForger/Steppe-SDXL-to-AyVAE-2D
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Realistic Vision V6.0 B1: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- AbsoluteReality 1.81: https://huggingface.co/Lykon/absolute-reality-1.81
- Dataset Axis-V1 (fuente de una imagen de ejemplo): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Animals_Photo/animals_056.jpg
- Licencia CreativeML OpenRAIL-M (referencia): https://creativecommons.org/licenses/by/4.0/ (solo para la imagen de ejemplo viper; la licencia del modelo es creativeml-openrail-m)
