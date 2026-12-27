# SOLRICKS/comfyui-solricks

## Resumen

SOLRICKS ComfyUI Video & Optimization Tools es un conjunto de nodos personalizados para ComfyUI orientado a producción y postprocesado de vídeo con IA, junto con utilidades de optimización de inferencia en GPU. Lo desarrolla SOLRICKS y se distribuye bajo licencia MIT a través de un repositorio de Hugging Face con pipeline declarado `video-to-video`. El paquete cubre restauración guiada por referencia de texto, logotipos y etiquetas de producto en vídeos generados por IA, anti-aliasing temporal y espacial (TAA + DLAA), mejora HDR con exportación SDR/HDR10, reescalado en espacio latente específico para MiniMax H3 y un optimizador de inferencia con núcleos Triton.

No se trata de un modelo de pesos únicos, sino de un repositorio de herramientas que incluye utilidades de ComfyUI, una aplicación web independiente (frontend) para gestionar flujos de trabajo y un pequeño conjunto de pesos DLAA ligeros (`DLAANet.safetensors`, `DLAATexture.safetensors`) pensados para usarse con los nodos del propio paquete. Su relevancia actual radica en que aborda dos cuellos de botella habituales en pipelines de vídeo generativo: la coherencia temporal de detalles finos (textos y logotipos) y el coste computacional de la inferencia sobre GPU.

El autor declara una reducción de hasta el 32,6 % en el tiempo de pared de muestreo en pruebas warm-run con MiniMax H3 usando el modo de optimización de GPU. El tamaño del repositorio es de 0,0 GB, lo que confirma que el paquete no incluye modelos base pesados. No se dispone de información sobre arquitectura de red, número de parámetros ni longitud de contexto de un modelo de lenguaje, dado que el proyecto no es un LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (suite de nodos ComfyUI; pesos DLAA ligeros de tipo red neuronal para anti-aliasing) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (safety checker descrito como multilingüe) |
| Licencia | MIT para el código de nodos; pesos descargados aparte conservan sus respectivas licencias (H3 refiner bajo MiniMax H3 Community License) |
| Formato de pesos | safetensors (`DLAANet.safetensors`, `DLAATexture.safetensors`) |

## Arquitectura y entrenamiento

El proyecto no publica arquitectura de un modelo base. Se compone de nodos de ComfyUI que envuelven funcionalidades de procesamiento de vídeo y de optimización de inferencia. Los pesos DLAA incluidos (`DLAANet.safetensors` para limpieza de bordes y `DLAATexture.safetensors` para refinado opcional de textura) se describen como una implementación independiente en PyTorch, sin dependencias del SDK propietario DLAA o DLSS de NVIDIA. Se enlaza un conjunto de datos de entrenamiento, `SOLRICKS/DLAA-Trainer`, pero no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

Las innovaciones técnicas declaradas son el uso de atención `Sol-Attn` en el nodo `GB10-Attn (Beta)` sobre sistemas NVIDIA GB10 compatibles, kernels Triton y gestión de memoria consciente de VRAM en `GPU Optimizer`, con modos Fast (por defecto), Optimize y Monitor. El nodo TrueHDR incorpora contraste adaptativo, refinado de detalle y estabilización temporal, con exportación a HDR10 (BT.2020, ST.2084 PQ, HEVC Main 10). El MiniMax H3 Upscaler opera en espacio latente con refinado LoRA, chunking temporal, teselado espacial y soporte de audio. No hay información sobre el dataset de entrenamiento del refiner H3 ni sobre el esquema de optimización de los pesos DLAA.

## Capacidades

- Restauración guiada por referencia de texto, logotipos y etiquetas de producto en vídeos generados por IA, con seguimiento adaptativo de superficie, reconstrucción de impresión y protección frente a oclusiones.
- Anti-aliasing temporal y espacial (TAA + DLAA) para reducir parpadeo, shimmer y bordes dentados a la resolución original.
- Mejora de vídeo acelerada por GPU con exportación SDR y HDR10.
- Reescalado de vídeo en espacio latente con refinado LoRA de MiniMax H3, soporte de audio y gestionado mediante chunking temporal y teselado espacial.
- Optimización de inferencia de tipo `Load Diffusion Model → LoRA → GPU Optimizer → Sampler`, con modos Fast, Optimize y Monitor y kernels Triton.
- Detección y reparación de deriva de identidad facial y de defectos de cuadros cortos confirmados (nodo Shot Repair).
- Comprobación de seguridad de prompts mediante comprobaciones de texto multilingües en CPU.
- Integración nativa con `Sol-Attn` en sistemas NVIDIA GB10 (nodo GB10-Attn, beta).
- Frontend web independiente para ComfyUI local con descubrimiento de flujos, selección dinámica de modelos y LoRA y generación por lotes.

## Casos de uso

- Restauración de rótulos en anuncios generados con IA: aplicar Video Text Tracking para fijar y reconstruir textos y logotipos coherentes entre cuadros, evitando el "hervor" típico de texto en vídeo generativo.
- Postprocesado de material promocional con etiquetas de producto: usar el seguimiento guiado por referencia para conservar legibilidad de etiquetas en primeros planos y planos con oclusión parcial.
- Mejora HDR en piezas de vídeo para distribución: pasar un máster SDR por TrueHDR y exportar a HDR10 (BT.2020, ST.2084 PQ, HEVC Main 10) para plataformas compatibles.
- Reescalado de vídeos generados con MiniMax H3: aplicar el upscaler en espacio latente con chunking temporal y teselado espacial para pasar de 1376×768 a 1952×1088 en clips de 243 cuadros a 24 FPS, manteniendo audio.
- Reducción de parpadeo y shimmer en vídeo upscalado: integrar TAA + DLAA en un flujo de ComfyUI para limpiar bordes sin alterar resolución, con `DLAANet.safetensors` y opcionalmente `DLAATexture.safetensors`.
- Aceleración de inferencia de modelos de difusión para vídeo: insertar GPU Optimizer entre el cargador de modelo y el sampler para reducir el tiempo de pared de muestreo manteniendo VRAM bajo control.
- Corrección de identidad facial en planos generados: usar Shot Repair para detectar deriva de identidad y reparar defectos de cuadros cortos confirmados en producciones con personajes recurrentes.
- Producción por lotes con interfaz dedicada: desplegar la aplicación web local de SOLRICKS sobre un ComfyUI en marcha para descubrir flujos, seleccionar modelos y LoRA y lanzar generaciones por lotes.
- Filtrado previo de prompts en flujos de contenido sensible: ejecutar Safety Checker en CPU para comprobaciones multilingües antes de llegar al modelo generativo.

## Benchmarks y rendimiento

| Medición | Valor declarado | Contexto |
|---|---|---|
| Reducción de tiempo de pared de muestreo | Hasta 32,6 % | MiniMax H3, warm-run, modo optimizado |
| Resolución de entrada/salida en el ejemplo del upscaler | 1376×768 → 1952×1088 | 243 cuadros a 24 FPS |
| Salida HDR10 | BT.2020, ST.2084 PQ, HEVC Main 10 | Nodo TrueHDR |

No se han publicado resultados de benchmarks de calidad estándar (PSNR, SSIM, LPIPS, FID, VBench) en la información disponible. El autor advierte que el rendimiento y la calidad de salida dependen del hardware, la carga de trabajo y el modo de optimización.

## Requisitos de hardware

- GPU NVIDIA CUDA recomendada; AMD ROCm con funcionalidad limitada, según la documentación del proyecto.
- Los modos de optimización de GPU distinguen entre Fast (por defecto), Optimize y Monitor; no se detallan cifras mínimas de VRAM.
- Nodo GB10-Attn (beta) requiere sistemas NVIDIA GB10 compatibles para la integración nativa de `Sol-Attn`.
- Evaluación del upscaler H3 realizada con clips de 243 cuadros a 24 FPS y teselado espacial; el teselado y el chunking temporal están pensados para acotar uso de VRAM.
- Seguridad de prompts (Safety Checker) se ejecuta en CPU, sin GPU.
- Aplicación ComfyUI-SOLRICKS requiere Node.js 20+ y una instancia local de ComfyUI en ejecución.
- No se dispone de cifras de latencia absoluta ni de throughput medido en tokens/s o cuadros/s, más allá del 32,6 % de reducción relativa en wall time reportado para MiniMax H3.
- Opciones de despliegue: ComfyUI (vía ComfyUI Manager o instalación manual desde el repositorio GitHub) y la aplicación web local incluida.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| SOLRICKS comfyui-solricks | Suite de nodos ComfyUI + pesos DLAA ligeros | MIT (código) | Restauración de texto, HDR, upscaling latente, optimización de GPU | Hugging Face y GitHub |
| MiniMax H3 Upscaler (SOLRICKS) | Modelo/flujo de upscaling latente para MiniMax H3 | MiniMax H3 Community License para el refiner | Upscaling en espacio latente con LoRA | Hugging Face (enlace en la ficha) |
| Implementaciones propietarias NVIDIA DLAA/DLSS | Anti-aliasing y reescalado | Propietaria | Anti-aliasing y superresolución vía SDK NVIDIA | Requiere SDK de NVIDIA |

No se han identificado en la información disponible modelos o paquetes comparables adicionales de la misma categoría (nodos ComfyUI para vídeo y optimización de GPU). La comparación con DLAA/DLSS de NVIDIA es sólo de categoría funcional: el paquete de SOLRICKS se describe como implementación independiente en PyTorch sin dependencias de esos SDK.

## Limitaciones y advertencias

- No es un modelo base: la ficha no describe parámetros, contexto ni arquitectura de un LLM, por lo que no debe evaluarse como tal.
- El rendimiento del optimizador de GPU y de la SNR/output quality depende de hardware, carga de trabajo y modo seleccionado; la cifra del 32,6 % corresponde a pruebas warm-run con MiniMax H3 y no es extrapolable.
- Soporte AMD ROCm limitado; el nodo GB10-Attn requiere hardware NVIDIA GB10 compatible y está marcado como beta.
- Licencias mixtas: el código es MIT, pero los pesos descargados por separado conservan sus licencias (el refiner H3 sigue la MiniMax H3 Community License), lo que debe revisarse antes de uso comercial.
- No se publican benchmarks estándar de calidad de vídeo (PSNR, SSIM, LPIPS, VBench) ni evaluaciones de sesgo o de alucinación; no se dispone de evidencia independiente al respecto.
- Los pesos DLAA incluidos en el repositorio están pensados para usarse con los nodos SOLRICKS; su comportamiento fuera de ese contexto no está documentado.
- No hay datos de idiomas soportados formalmente; sólo se describe el Safety Checker como multilingüe.
- La aplicación frontend requiere Node.js 20+ y una instancia local de ComfyUI en marcha; no se describe despliegue remoto ni en contenedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SOLRICKS/comfyui-solricks
- Repositorio en GitHub: https://github.com/SOLRICKS/comfyui-solricks
- Instalación (GitHub): https://github.com/SOLRICKS/comfyui-solricks#installation
- Documentación de GPU Optimizer: https://github.com/SOLRICKS/comfyui-solricks#gpu-optimizer
- Licencia MIT: https://github.com/SOLRICKS/comfyui-solricks/blob/main/LICENSE
- Aplicación ComfyUI SOLRICKS (ZIP): https://huggingface.co/SOLRICKS/comfyui-solricks/resolve/main/comfyui-solricks-app/comfyui-solricks-app.zip?download=true
- Pesos DLAA y adjuntos: https://huggingface.co/SOLRICKS/comfyui-solricks/tree/main
- Conjunto de datos DLAA-Trainer: https://huggingface.co/datasets/SOLRICKS/DLAA-Trainer
- Flujos de trabajo de ejemplo: https://huggingface.co/SOLRICKS/comfyui-solricks/tree/main/workflows
- Modelos MiniMax H3 Upscaler: https://huggingface.co/SOLRICKS/MiniMax-H3-Upscaler
- Vídeo original de ejemplo (MiniMax H3 Upscaler): https://huggingface.co/SOLRICKS/MiniMax-H3-Upscaler/resolve/main/Minimax_H3_I2V.mp4
- Vídeo reescalado de ejemplo: https://huggingface.co/SOLRICKS/MiniMax-H3-Upscaler/resolve/main/Minimax_H3_I2V_Upscaler.mp4
- Demostración de TrueHDR: https://huggingface.co/SOLRICKS/comfyui-solricks/resolve/main/TrueHDR-Comparison.mp4
