# PixivFE/ArtCNN

## Resumen

ArtCNN es una familia de modelos de superresolucion de imagenes especializada en ilustraciones anime y stills digitales limpios, desarrollada por PixivFE. A diferencia de los modelos generativos de difusion, ArtCNN emplea redes convolucionales (CNN) puras de muy pocos parametros, disenadas para funcionar en el navegador mediante WebGPU, WebGL 2 o CPU, sin dependencias externas. El repositorio incluye variantes de reescalado 2x y 4x nativo, junto con checkpoints "teacher" de mayor tamano usados para destilacion.

La propuesta de valor es la eficiencia de Pareto: el modelo mas pequeno (C3F8 Clean, 3.460 parametros, 8 KB en FP16) supera a interpolaciones clasicas como bicubic o Lanczos4 en PSNR, SSIM, LPIPS y DISTS, mientras que la variante R6F48 (277.020 parametros) alcanza 37,198 dB de PSNR en el holdout v2. Todos los pesos se distribuyen como `.safetensors` en formato OIHW, con checkpoints FP32 plegados para entrenamiento en PyTorch y versiones FP16 listas para inferencia en navegador.

El modelo resuelve un problema concreto: el reescalado de arte anime en aplicaciones web (galerias, visores, clientes de Pixiv) donde no es viable cargar un modelo de difusion de varios GB. Con pesos de entre 8 KB y 544 KB, ArtCNN puede ejecutarse en tiempo real sobre imagenes de 1024x1024 en 8-23 ms en una GPU integrada AMD RDNA-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red convolucional con bloques residuales en la serie R) |
| Parametros totales | 3.460 (C3F8) / 50.732 (C4F32) / 277.020 (R6F48) / 637.004 (teacher 2x) / 657.776 (teacher 4x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP32 (checkpoints canonicos) y FP16 (version web); QAT en FP16 durante entrenamiento |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (layout OIHW) |

## Arquitectura y entrenamiento

La serie C (`C3F8`, `C4F32`) procesa una entrada RGB de 3 canales mediante `conv0`, seguida de N convoluciones densas 3x3 con PReLU por canal, una conexion `mix_global + conv0`, una capa de features que proyecta de F a `3 * scale^2` canales y un `PixelShuffle(scale)` final. El salto RGB residual usa Catmull-Rom en `C3F8` y bilineal en `C4F32`. La serie R (`R6F48`, y los teachers `R8F64`) inserta bloques residuales (`conv3x3 -> PReLU -> conv3x3 + residual`) entre `conv0` y `mix_global`, con salto bilineal.

El entrenamiento se realizo en dos etapas con weight souping sobre 5.643 ilustraciones anime PNG sin perdida verificadas como nitidas, procedentes de `deepghs/danbooru2024-sfw`, usando downscales multi-kernel limpios (AREA, BICUBIC, entre otros). Los checkpoints canonicos se exportan plegando `FoldableECB` en convoluciones 3x3 estandar, con `ArtCNNRGBConfig` almacenado en los metadatos `__metadata__` del safetensors. Los modelos de navegador se obtuvieron por destilacion desde los teachers `R8F64` con QAT en FP16.

## Capacidades

- Superresolucion de imagenes 2x y 4x nativo sobre ilustraciones anime y stills digitales limpios.
- Inferencia en navegador sin dependencias mediante WebGPU, WebGL 2 o CPU.
- Exportacion a `.safetensors` OIHW compatible con PyTorch para entrenamiento o fine-tuning.
- Ejecucion por tiles (`tileSize=256`) para imagenes grandes con memoria acotada.
- Soporte de `shader-f16` en WebGPU para acelerar la inferencia en FP16.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo de imagen).

## Casos de uso

- Visores de galerias de arte en navegador: el cliente descarga un safetensors de 8-544 KB y aplica upscaling 2x o 4x en WebGPU sobre las imagenes visibles, con latencias de 8-23 ms por imagen de 1024x1024, sin enviar datos a un servidor.
- Aplicaciones de Pixiv o clientes de terceros: integracion del runtime de ArtCNN para mejorar miniaturas y stills antes de mostrarlas a pantalla completa, aprovechando el peso minimo de los modelos C3F8.
- Pipelines de restauracion de archivo de ilustraciones: uso de los checkpoints FP32 R6F48 o teachers R8F64 en PyTorch para reescalar lotes de PNG sin perdida con calidad superior a Lanczos4 (37,198 dB frente a 32,522 dB en v2).
- Edicion y postprocesado en herramientas de diseno: upscaling 4x nativo de stills limpios antes de impresion o composicion, con un modelo de 121 KB en FP16.
- Servicios de CDN de imagenes: preprocesado en el borde con modelos C3F8/C4F32 para servir versiones ampliadas sin coste de GPU dedicada.
- Investigacion en superresolucion eficiente: uso de la familia como baseline Pareto-optimo para comparar tecnicas de destilacion, QAT y plegado de convoluciones.
- Aplicaciones offline en movil o escritorio: inferencia en CPU con los modelos mas pequenos (8 KB) para entornos sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre los holdouts sin perdida y disjuntos por artista de `PixivFE/artcnn-clean-stills`: v2 (121 imagenes, 120 clusters de artista) y v3 (210 imagenes, 210 clusters, 70 por bucket de estilo), promediando downscales `area`, `bicubic` y `lanczos4`. La latencia GPU es la mediana en una imagen de 1024x1024 (`tileSize=256`, `shader-f16`) en Chromium sobre AMD RDNA-2.

### Upscaling 2x

| Modelo | Skip | Parametros | Tamano FP16 | MACs/px | 1024² GPU (f16) | v2 PSNR | v2 SSIM | v2 LPIPS | v2 DISTS | v3 PSNR | v3 DISTS |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bilinear | — | — | — | — | — | 31,273 dB | 0,94392 | 0,10578 | 0,10984 | 31,491 dB | 0,10830 |
| Bicubic | — | — | — | — | — | 32,520 dB | 0,95292 | 0,08984 | 0,08813 | 32,746 dB | 0,08628 |
| Lanczos4 | — | — | — | — | — | 32,522 dB | 0,94911 | 0,09712 | 0,08527 | 32,754 dB | 0,08329 |
| C3F8 Clean | Catmull-Rom | 3.460 | 8,0 KB | 3.384 | 8,5 ms | 35,085 dB | 0,96445 | 0,03034 | 0,03764 | 35,169 dB | 0,03670 |
| C4F32 Clean | Bilinear | 50.732 | 100,6 KB | 50.400 | 9,3 ms | 36,332 dB | 0,96915 | 0,02369 | 0,02884 | 36,276 dB | 0,02851 |
| R6F48 Clean | Bilinear | 277.020 | 544,1 KB | 276.048 | 22,7 ms | 37,198 dB | 0,97162 | 0,01872 | 0,02215 | 37,059 dB | 0,02208 |

### Upscaling 4x nativo

| Modelo | Skip | Parametros | Tamano FP16 | MACs/px | 1024² GPU (f16) | v2 PSNR | v2 SSIM | v2 LPIPS | v2 DISTS | v3 PSNR | v3 DISTS |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bilinear | — | — | — | — | — | 26,422 dB | 0,86720 | 0,29690 | 0,22325 | 26,609 dB | 0,22129 |
| Bicubic | — | — | — | — | — | 26,544 dB | 0,86754 | 0,30265 | 0,21894 | 26,734 dB | 0,21674 |
| Lanczos4 | — | — | — | — | — | 26,414 dB | 0,85644 | 0,30905 | 0,22235 | 26,604 dB | 0,22006 |
| C3F8 Clean (encadenado 2x->2x) | Catmull-Rom | 3.460 | 8,0 KB | 16.920 | — | 27,600 dB | 0,88866 | 0,15602 | 0,16119 | 27,712 dB | 0,15859 |
| C3F8 Clean 4x | Catmull-Rom | 6.088 | 13,2 KB | 5.976 | 15,7 ms | 27,778 dB | 0,89075 | 0,14850 | 0,15395 | 27,898 dB | 0,15152 |
| C4F32 Clean (encadenado 2x->2x) | Bilinear | 50.732 | 100,6 KB | 252.000 | — | 28,252 dB | 0,89945 | 0,12712 | 0,13513 | 28,317 dB | 0,13345 |
| R6F48 Clean (encadenado 2x->2x) | Bilinear | 277.020 | 544,1 KB | 1.380.240 | — | 28,508 dB | 0,90367 | 0,11996 | 0,12620 | 28,551 dB | 0,12404 |
| C4F32 Clean 4x | Bilinear | 61.136 | 121,0 KB | 60.768 | 17,3 ms | 28,931 dB | 0,90705 | 0,10627 | 0,10342 | 28,969 dB | 0,10354 |

Segun el autor, todos los modelos publicados se sitúan estrictamente en la frontera de Pareto en computo, tamano de pesos, PSNR, SSIM, LPIPS y DISTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de pesos (8 KB a 2,64 MB) la huella de memoria es despreciable frente a la de la imagen de entrada y los tiles de trabajo.
- GPU recomendadas: cualquier GPU con WebGPU y soporte `shader-f16` (la medicion de referencia se hizo en AMD RDNA-2); tambien funciona en WebGL 2 y CPU.
- Cabe en cualquier GPU consumer e integrada, e incluso en CPU, gracias al rango de 3.460 a 277.020 parametros.
- Opciones de despliegue: runtime propio de PixivFE para WebGPU/WebGL 2/CPU, o PyTorch con los checkpoints FP32 (los `FoldableECB` se pliegan a convoluciones 3x3 estandar).
- Latencia y throughput: 8,5 ms (C3F8 2x), 9,3 ms (C4F32 2x) y 22,7 ms (R6F48 2x) por imagen 1024x1024 en FP16; 15,7 ms (C3F8 4x) y 17,3 ms (C4F32 4x) para 4x nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PSNR v2 2x) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArtCNN C3F8 Clean | 3.460 | No aplica | 35,085 dB | MIT | Hugging Face y GitLab |
| ArtCNN C4F32 Clean | 50.732 | No aplica | 36,332 dB | MIT | Hugging Face y GitLab |
| ArtCNN R6F48 Clean | 277.020 | No aplica | 37,198 dB | MIT | Hugging Face y GitLab |
| Bicubic (interpolacion) | 0 | No aplica | 32,520 dB | No aplica | Universal |
| Lanczos4 (interpolacion) | 0 | No aplica | 32,522 dB | No aplica | Universal |

No se han facilitado datos de benchmarks de otros modelos de superresolucion CNN o de difusion en la informacion disponible; la comparativa se limita a las interpolaciones clasicas incluidas en la evaluacion del autor.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre ilustraciones anime y stills digitales limpios; el rendimiento en fotografias, video o arte con ruido o texturas complejas no esta documentado.
- No es un modelo generativo: no inventa detalle semantico, por lo que el upscaling 4x puede producir resultados mas suaves que un modelo de difusion en escenas muy degradadas.
- El holdout v3 muestra una ligera caida de PSNR respecto a v2 en todos los modelos (por ejemplo, R6F48 pasa de 37,198 a 37,059 dB), lo que sugiere cierta sensibilidad a la variacion de estilo.
- Los modelos de navegador dependen de `shader-f16` para las latencias publicadas; sin esa extension el rendimiento puede degradarse.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion comunitaria es minima.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero se recomienda revisar los terminos de los datasets de origen (`deepghs/danbooru2024-sfw`) si se redistribuyen derivados.
- No hay informacion sobre sesgos, alucinacion o comportamiento fuera del dominio anime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PixivFE/ArtCNN
- Codigo fuente, runtime de navegador y pipeline de entrenamiento: https://gitlab.com/pixivfe/ArtCNN
- Dataset de manifiestos y evaluacion: https://huggingface.co/datasets/PixivFE/artcnn-clean-stills
- Dataset de entrenamiento: https://huggingface.co/datasets/deepghs/danbooru2024-sfw
- Licencia MIT: https://huggingface.co/PixivFE/ArtCNN/blob/main/LICENSE
