# SerejkaP/EmptyDepth3D

## Resumen

EmptyDepth3D es un modelo de estimacion de profundidad orientado a panoramas equirectangulares de 360 grados de interiores. Lo desarrolla Sergei Pisarenko (HSE University) y se publica en Hugging Face bajo el identificador SerejkaP/EmptyDepth3D. Su particularidad es que predice la profundidad de una habitacion **vacia** a partir de una unica panoramica amueblada, de modo que cuando la camara se desplaza y quedan a la vista paredes y suelos antes ocultos por muebles, la reconstruccion 3D puede rellenar esa geometria con una estimacion plausible en lugar de depender de un inpainting previo.

El modelo es un fine-tuning de DAP (Depth Any Panoramas, de Insta360 Research) al que se anaden tres cabezas de prediccion (oclusion, fronteras y visibilidad) y un adaptador de habitacion vacia. El repo ocupa 2,5 GB y el checkpoint compacto de cabezas y adaptador pesa 495 MB; el checkpoint completo con los tensores de DAP pesa 1,96 GB. La salida no es solo un mapa de profundidad: el pipeline exporta una nube de puntos 3D en formato PLY mediante Gaussian splatting.

Es relevante ahora porque ataca un cuello de botella concreto en reconstruccion de interiores a partir de panoramicas: la geometria de fondo que un unico punto de vista no puede observar. El autor reporta mejoras medibles sobre la linea base de inpainting mas profundidad en el benchmark OB3D (reduccion del 5,8 % en RMSE de profundidad alineada a escala y +1,16 puntos de cobertura).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estimacion de profundidad (base DAP, con backbone DINOv3) con tres cabezas adicionales (oclusion, fronteras, visibilidad) y adaptador de habitacion vacia |
| Parametros totales | no disponible (el checkpoint combina 256 tensores de cabezas y adaptador con 858 tensores congelados de DAP; no se indica el recuento de parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable; entrada de una unica panoramica equirectangular RGB 2:1 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la senal de entrada es imagen, no texto) |
| Licencia | other, con nombre emptydepth3d; contribuciones del autor bajo CC BY-NC 4.0 y terminos de componentes upstream (incluida DINOv3 License Agreement) |
| Formato de pesos | PyTorch state dictionary (.pth); salida de reconstruccion en .ply |

## Arquitectura y entrenamiento

El modelo parte de DAP (Depth Any Panoramas) y mantiene congelados sus 858 tensores originales. Sobre esa base se anaden tres cabezas de prediccion —oclusion, fronteras y visibilidad— y un adaptador especifico para inferir la profundidad de la habitacion vacia. El entrenamiento se hizo en dos fases sobre panoramicas emparejadas (amuebladas y vacias) del dataset Structured3D: primero, con DAP congelado, se entrenaron las tres cabezas durante 10 epocas; despues se inicializo el cuello del adaptador a partir de los pesos equivalentes de la cabeza de profundidad de DAP y se entreno unicamente el adaptador durante 30 epocas.

El checkpoint compacto conserva el estado completo de cabezas y adaptador (256 tensores). Cuatro tensores de `empty_adapter.neck.scratch.refinenet4.resConfUnit1` son identicos byte a byte a los de DAP, porque esa rama solo se ejecuta cuando el bloque recibe dos mapas de caracteristicas y aqui recibe uno. La reconstruccion completa del pipeline combina EmptyDepth3D con OneFormer (segmentacion ADE20K, Swin-Large) y Big LaMa (inpainting), y exporta Gaussian splats a PLY. La version probada uso Python 3.11, PyTorch 2.9.1 y huggingface_hub 0.36.2.

## Capacidades

- Estimacion de profundidad densa a partir de una unica panoramica equirectangularentrada en RGB 2:1.
- Prediccion especifica de la profundidad de la habitacion vacia, es decir, de superficies ocultas tras muebles en la escena observada.
- Tres cabezas auxiliares que modelan oclusion, fronteras (boundaries) y visibilidad.
- Exportacion de la reconstruccion a nube de puntos / Gaussian splatting en formato PLY, con opcion `--finite-scales` para reparar anchos gaussianos invalidos en los polos.
- Integracion con segmentacion semantica (OneFormer) e inpainting (Big LaMa) en el pipeline de reconstruccion de referencia.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues de texto.

## Casos de uso

- Reconstruccion 3D de interiores desde una panoramica amueblada: el modelo infiere la geometria de paredes y suelos ocultos por muebles para que, al desplazar la camara, la escena completa no muestre huecos.
- Arquitectura y visualizacion inmobiliaria: generar un recorrido virtual de una vivienda amueblada con la geometria de la habitacion vacia reconstruida, util para simulaciones de reforma.
- Investigacion en vision por computador: banco de pruebas para estimacion de profundidad en dominio equirectangular con oclusiones severas, usando OB3D como referencia.
- Generacion de datos sinteticos: producir pares panoramica amueblada / geometria vacia para entrenar otros modelos de reconstruccion o de inpainting 3D.
- Planificacion de robotica domestica en simulacion: obtener un mapa de profundidad aproximado de la sala sin obstaculos para planificar trayectorias antes de colocar los muebles.
- Prototipado de pipelines Gaussian splatting: exportar directamente splats a PLY para renderizado en visores 3D, con reparacion de artefactos polares mediante `--finite-scales`.
- Evaluacion comparativa de metodos de inpainting: usar la salida de EmptyDepth3D como alternativa a la linea base inpainting + profundidad en experimentos con LPIPS, RMSE alineada y cobertura.

## Benchmarks y rendimiento

Resultados del pipeline de reconstruccion completo sobre OB3D (100 panoramicas de entrada, 15.000 vistas RGB; 14.955 vistas retenidas para metricas de profundidad tras excluir errores alineados indefinidos). Ambas variantes usan OneFormer y LaMa.

| Geometria de fondo | LPIPS ↓ | RMSE alineada ↓ | Cobertura ↑ |
|---|---:|---:|---:|
| Inpainting + profundidad | 0.4620 | 0.6570 | 95.82 % |
| EmptyDepth3D | 0.4584 | 0.6187 | 96.98 % |

EmptyDepth3D reduce el RMSE medio de profundidad alineada a escala un 5,8 % e incrementa la cobertura 1,16 puntos porcentuales. Las metricas se calculan sobre vistas completas, no solo sobre las superficies reveladas por el movimiento de camara, y la escala de profundidad se alinea a la referencia, por lo que estos resultados no establecen precision de escala absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el pipeline ejecuta DAP, OneFormer (Swin-Large) y Big LaMa, por lo que se requiere una GPU con memoria suficiente para cargar los tres modelos de forma secuencial o concurrente. El checkpoint completo pesa 1,96 GB en disco.
- GPU recomendadas: el ejemplo de reconstruccion usa CUDA de forma explicita (`examples/reconstruct.py`), pero no se listan modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible. No se documentan pruebas en RTX 4090 ni similares.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje). El despliegue previsto es la ejecucion del script `scripts/download_weights.py` y del ejemplo de reconstruccion con PyTorch, o el uso del checkpoint completo `full/emptydepth3d-full.pth`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmptyDepth3D | no disponible | Panoramica equirectangular 2:1 | RMSE 0.6187 / cobertura 96.98 % (OB3D, pipeline completo) | other (emptydepth3d), CC BY-NC 4.0 para contribuciones | Hugging Face, repo GitHub |
| DAP (Insta360 Research) | no disponible | Panoramica 360 | no disponible en los datos de este modelo | no disponible | Hugging Face (Insta360-Research/DAP-weights) |
| Linea base inpainting + profundidad (OneFormer + LaMa) | no disponible | Panoramica 360 | RMSE 0.6570 / cobertura 95.82 % (OB3D) | segun componentes | OneFormer en Hugging Face, LaMa en GitHub |

La comparativa se limita a los componentes del propio pipeline, pues la informacion proporcionada no incluye otros estimadores de profundidad para panoramas con los que medirse directamente.

## Limitaciones y advertencias

- Una unica observacion no puede determinar toda la geometria oculta: la habitacion estimada es una reconstruccion plausible, no una medida exacta.
- Estructuras finas, desorden, desplazamientos grandes de camara y zonas muy alejadas tras los muebles pueden generar huecos o superficies estiradas.
- En la visualizacion de ejemplo persisten estrias cerca de la particion.
- Las metricas se evaluan sobre vistas completas, no sobre las superficies reveladas, y con escala alineada a la referencia, por lo que la precision de escala absoluta no esta validada.
- El checkpoint compacto contiene cuatro tensores identicos a DAP en una rama que aqui no se ejecuta; no afecta a la inferencia pero conviene tenerlo en cuenta al inspeccionar pesos.
- Restriccion de licencia: las contribuciones del autor estan bajo CC BY-NC 4.0, lo que prohibe el uso comercial directo, y adicionalmente aplica la DINOv3 License Agreement y los terminos de los componentes upstream (DAP, OneFormer, LaMa, Structured3D).
- Entrenado sobre Structured3D (interiores domesticos), por lo que la generalizacion a exteriores, escenarios industriales o panoramicas no domesticas es no disponible.
- No es un modelo de lenguaje: no soporta generacion de texto, agente ni tool calling.
- Uso previsto: investigacion en reconstruccion de panoramas de interiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SerejkaP/EmptyDepth3D
- Codigo y benchmark: https://github.com/SerejkaP/EmptyDepth3D
- Licencia del modelo: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/LICENSE
- Licencia DINOv3: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/licenses/DINOv3-LICENSE.md
- Checksums: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/SHA256SUMS
- Pesos de cabezas y adaptador: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/emptydepth3d-heads.pth
- Script de descarga: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/download_weights.py
- Checkpoint completo: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/full/emptydepth3d-full.pth
- DAP (modelo base): https://huggingface.co/Insta360-Research/DAP-weights
- Repositorio DAP: https://github.com/Insta360-Research-Team/DAP
- OneFormer ADE20K Swin-Large: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large
- Big LaMa: https://github.com/Sanster/models/releases/tag/add_big_lama
- Structured3D: https://structured3d-dataset.org/
- OB3D: https://github.com/gsisaoki/Omnidirectional_Blender_3D_Dataset
- DINOv3: https://github.com/facebookresearch/dinov3
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
