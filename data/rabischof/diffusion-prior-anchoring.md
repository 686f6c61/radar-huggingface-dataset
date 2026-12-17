# rabischof/diffusion-prior-anchoring

## Resumen

Diffusion Prior Anchoring (DPA) es un método de regularización para afinar el VAE de un modelo de difusión latente sobre una nueva modalidad, publicado por Rafael Bischof y colaboradores (arXiv:2611.31651). El repositorio `rabischof/diffusion-prior-anchoring` contiene los modelos de FLUX 3 empleados en el artículo: cuatro subcarpetas con adaptadores LoRA de rango 128 sobre FLUX 3 Image Klein Base (en modo edición) junto con su VAE afinado con DPA.

El problema que resuelve es la pérdida de fidelidad de reconstrucción cuando se entrena un VAE sobre modalidades distintas de RGB (profundidad, normales de superficie, resonancia magnética). DPA aplica una actualización de destilación de puntuación desde el modelo de difusión congelado para mantener los latentes sobre la variedad donde el difusionador deniega con precisión; después se afina el difusionador sobre los latentes del nuevo VAE.

Es relevante porque permite reutilizar un modelo de difusión de imágenes grande como prior geométrico o médico sin entrenar desde cero, con resultados medidos en benchmarks estándar (AbsRel 4,39 % en profundidad, error angular medio de 17,84° en normales). El repositorio ocupa 4,9 GB y se distribuye bajo la licencia FLUX Kommunity, solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 128 sobre el transformer DiT de FLUX 3 Image Klein Base (modo edición) + VAE afinado con DPA |
| Parametros totales | no disponible (el repo pesa 4,9 GB; el LoRA es de rango 128 en fp32) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusión; procesa imágenes a su resolución, redondeada a múltiplos de 16) |
| Tipos de cuantizacion | no disponible (pesos del LoRA en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen; el codificador de texto no es necesario) |
| Licencia | FLUX Kommunity License (uso no comercial); código en GitHub bajo Apache 2.0 |
| Formato de pesos | safetensors (`transformer_lora.safetensors`, `text_state.safetensors`, carpeta `vae/`, `config.json`) |

Subcarpetas del repositorio:

| Subcarpeta | Salida | Imágenes de entrenamiento | Resultado del paper |
|---|---|---|---|
| `flux3-depth` | profundidad relativa | 90K (Hypersim, Virtual KITTI 2) | AbsRel 4,39 % |
| `flux3-normals` | normales de superficie | 61K (Hypersim, Virtual KITTI 2) | error angular medio 17,84° |
| `flux3-depth-normals` | profundidad y normales desde un latente de cuatro canales | 60K (Hypersim, Virtual KITTI 2) | AbsRel 4,89 %, 17,61° |
| `flux3-mri-vae` | VAE DPA para resonancia de rodilla, slices codificados como (real, imaginario, 0); sin predictor | 14 exploraciones de rodilla (mridata.org) | PSNR round-trip 28,98 dB, reconstrucción 29,52 dB |

## Arquitectura y entrenamiento

Cada predictor es un LoRA de rango 128 para FLUX 3 Image Klein Base en modo edición, acompañado de un VAE cuyo decodificador se afinó conjuntamente con el LoRA. El latente de la imagen RGB original (obtenido con el VAE de FLUX 3) actúa como referencia; el latente del objetivo se genera en dos pasos Euler a partir de ruido con semilla y lo decodifica el VAE DPA. El archivo `text_state.safetensors` fija la entrada de texto de los bloques conjuntos, de modo que no se necesita el codificador de texto.

El entrenamiento de DPA consiste en una actualización de destilación de puntuación desde el modelo de difusión congelado que regulariza el ajuste del VAE sobre la nueva modalidad, seguida del afinado del difusionador sobre los latentes del nuevo VAE. Los predictores de profundidad y normales se entrenaron con imágenes de Hypersim (CC BY-SA 3.0) y Virtual KITTI 2 (CC BY-NC-SA 3.0). El VAE de resonancia se entrenó con 14 exploraciones de rodilla de mridata.org. La reconstrucción de MRI emplea un DiT de FLUX 3 afinado sobre los latentes de este VAE, que no se ha publicado.

## Capacidades

- Estimación de profundidad relativa monocular (profundidad logarítmica relativa, función afín de la profundidad log, aproximadamente -1 cerca y 1 lejos).
- Estimación de normales de superficie en el marco de cámara (x derecha, y arriba, z hacia la cámara).
- Predicción conjunta de profundidad y normales desde un único latente de cuatro canales.
- Codificación y reconstrucción de slices de resonancia magnética de rodilla mediante el VAE DPA.
- Procesamiento a la resolución nativa de cada imagen, redondeada a múltiplos de 16.
- Salidas en arrays NumPy (`.npy`) y visualizaciones PNG.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de difusión de imagen, no un modelo de lenguaje.

## Casos de uso

- Reconstrucción 3D y percepción monocular: usar `flux3-depth` para obtener mapas de profundidad relativa a partir de fotografías y alimentar pipelines de reconstrucción de escena o SLAM; el AbsRel de 4,39 % sobre cinco benchmarks lo hace adecuado para prototipado geométrico.
- Estimación de normales para renderizado y relighting: `flux3-normals` produce normales en marco de cámara con error angular medio de 17,84°, útiles para pipelines de captura de materiales o mejora de mallas.
- Predicción conjunta profundidad-normales en un solo pase: `flux3-depth-normals` evita ejecutar dos modelos y comparte latente de cuatro canales, reduciendo coste de inferencia en aplicaciones de robótica o conducción.
- Reconstrucción acelerada de resonancia magnética: el VAE `flux3-mri-vae` codifica slices con submuestreo 12x y alcanza PSNR de 29,52 dB en reconstrucción, aplicable a investigación en imagen médica.
- Investigación en adaptación de VAEs a nuevas modalidades: el método DPA y los pesos permiten reproducir el artículo (semilla 0 exacta para `flux3-normals` y `flux3-depth-normals`) y extenderlo a otras modalidades.
- Generación de datos sintéticos geométricos: combinar el difusionador FLUX 3 con los latentes del VAE DPA para muestrear profundidad o normales sintéticas en aumento de datos.
- Evaluación comparativa de modelos de profundidad: el repositorio sirve como referencia reproducible en benchmarks NYUv2, KITTI, ETH3D, ScanNet y DIODE.

## Benchmarks y rendimiento

| Tarea | Metrica | Conjuntos | Resultado |
|---|---|---|---|
| Profundidad (`flux3-depth`) | AbsRel medio | NYUv2, KITTI, ETH3D, ScanNet, DIODE | 4,39 % |
| Normales (`flux3-normals`) | Error angular medio | NYUv2, ScanNet, iBims-1, Sintel | 17,84° |
| Profundidad y normales (`flux3-depth-normals`) | AbsRel / error angular | mismos conjuntos | 4,89 % / 17,61° |
| MRI (`flux3-mri-vae`) | PSNR round-trip / reconstrucción | 96 slices de test, submuestreo 12x | 28,98 dB / 29,52 dB |

Los números del paper son medias sobre cuatro semillas, una muestra cada una. La verificación indica que los archivos liberados reproducen exactamente las predicciones de la semilla 0 para `flux3-normals` y `flux3-depth-normals`; en `flux3-depth` el AbsRel por benchmark coincide dentro de 0,01 % al reproducir el ruido de la GPU del paper, con variaciones de hasta 0,07 AbsRel-% por benchmark entre GPUs con distinto número de multiprocesadores.

## Requisitos de hardware

- VRAM estimada: unos 12,5 GB de GPU para una imagen de 480 × 640, según la model card.
- Tiempo de inferencia: aproximadamente 1,2 s por imagen de 480 × 640.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de 12,5 GB, encaja en GPUs con 16 GB o más (RTX 4080/4090, A100, H100). No cabe en GPUs consumer de 8-12 GB sin reducir resolución.
- Despliegue: el repositorio se usa con la librería `diffusers` y el paquete `dpa` del proyecto (`python -m dpa.predict` o la clase `Predictor`). El VAE de MRI se carga con `dpa.vae.load_vae`.
- Requisito previo: aceptar la licencia de `black-forest-labs/flux-3-image-klein-base` en Hugging Face, ya que el modelo base está restringido (gated).
- Throughput estimado: no disponible más allá del dato de 1,2 s por imagen a 480 × 640.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DPA FLUX 3 (`flux3-depth`, `flux3-normals`) | LoRA + VAE sobre DiT | LoRA rango 128 (total no disponible) | Resolución nativa, múltiplos de 16 | AbsRel 4,39 %, 17,84° | FLUX Kommunity (no comercial) | Hugging Face, requiere aceptar licencia del base |
| Depth Anything (familia) | Modelo de profundidad monocular | no disponible | Resolución variable | no disponible en esta ficha | no disponible | no disponible |
| MiDaS / DPT | Modelo de profundidad monocular | no disponible | Resolución variable | no disponible en esta ficha | no disponible | no disponible |

No se han publicado en la información disponible comparativas directas con modelos de profundidad o normales alternativos; los únicos datos de rendimiento son los del propio artículo.

## Limitaciones y advertencias

- Licencia FLUX Kommunity: los pesos son derivados de FLUX 3 Image Klein Base y solo permiten uso no comercial. Cualquier despliegue comercial requiere licencia aparte de Black Forest Labs.
- El modelo base está restringido (gated): hay que aceptar su licencia en Hugging Face antes de descargar los pesos.
- Los datos de entrenamiento incluyen Virtual KITTI 2 bajo CC BY-NC-SA 3.0 (no comercial), lo que refuerza la restricción de uso comercial.
- La reconstrucción de MRI depende de un DiT de FLUX 3 afinado que no se ha publicado; sin él, el VAE `flux3-mri-vae` solo sirve para codificación y reconstrucción, no para reconstrucción desde submuestreo.
- Los resultados de una sola muestra varían ligeramente entre GPUs con distinto número de multiprocesadores (hasta 0,07 AbsRel-% por benchmark en `flux3-depth`).
- La profundidad es relativa (función afín de la profundidad log), no métrica; requiere calibración para aplicaciones que necesiten distancias absolutas.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo.
- Riesgo de alucinación geométrica en escenas fuera de la distribución de Hypersim y Virtual KITTI 2 (interiores y conducción simulada), no cuantificado en la información disponible.
- Sesgos de los datasets de entrenamiento (escenas sintéticas y de conducción) no evaluados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/rabischof/diffusion-prior-anchoring
- Paper: https://arxiv.org/abs/2611.31651
- Código: https://github.com/rbischof/diffusion-prior-anchoring
- Página del proyecto: https://rbischof.github.io/diffusion-prior-anchoring/
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Dataset Hypersim: https://github.com/apple/ml-hypersim
- Dataset Virtual KITTI 2: https://europe.naverlabs.com/proxy-virtual-worlds-vkitti-2/
- Dataset mridata.org: http://mridata.org
