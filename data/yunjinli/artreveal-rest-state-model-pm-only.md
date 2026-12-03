# yunjinli/artreveal-rest-state-model-pm-only

## Resumen

ArtReveal rest-state model (checkpoint ArtReveal-PM) es un modelo de generación de objetos 3D articulados a partir de una única fotografía, desarrollado por Jim Yun-Jin Li en el Learning Systems and Robotics Lab (LSY) de la Universidad Técnica de Múnich. Dada una imagen de un objeto con todas sus partes cerradas y una máscara por cada parte móvil, el modelo produce mallas texturizadas por pieza y una articulación por parte (tipo, eje y rango), exportables como GLB y URDF. Resuelve el problema de reconstruir la estructura interna oculta de muebles y electrodomésticos (armarios, cajones, puertas, solapas) que solo se revela al abrirlos.

Técnicamente se construye sobre TRELLIS mediante modelos de flujo con conciencia de partes: un flujo de estructura dispersa (fine-tuned de microsoft/TRELLIS-image-large) y un flujo de latente estructurado con LoRA sobre omnipart/OmniPart, más una cabeza de articulación que predice las juntas. El repositorio ocupa 3,5 GB y se distribuye con licencia MIT.

Este checkpoint concreto está entrenado únicamente con el split de entrenamiento SINGAPO de PartNet-Mobility, por lo que está pensado para comparaciones controladas con métodos entrenados sobre los mismos datos. Para fotografías de objetos reales, el autor recomienda el modelo rest-state por defecto, que añade el conjunto RevealTrain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de flujo con conciencia de partes (estructura dispersa y latente estructurado) con cabeza de articulación, sobre TRELLIS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: una imagen y máscaras por parte) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal imagen-a-3D, no orientado a texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (ss_flow.pt, slat_flow.pt, articulation_head.pt); salidas en GLB y URDF |

## Arquitectura y entrenamiento

El modelo combina dos flujos: un flujo de estructura dispersa inicializado desde microsoft/TRELLIS-image-large y un flujo de latente estructurado implementado como LoRA sobre omnipart/OmniPart. Sobre esa representación se aplica una cabeza de articulación que predice, para cada parte móvil, el tipo de junta, su eje y su rango. Los VAE y decodificadores se cargan del repositorio de TRELLIS. La generación parte de una imagen en estado de reposo (todas las partes cerradas) y de máscaras por parte, que el pipeline obtiene automáticamente con un modelo visión-lenguaje y SAM3, aunque también pueden aportarse manualmente mediante un fichero `cond.npz`.

El entrenamiento de este checkpoint se limita a renders en estado de reposo de objetos de PartNet-Mobility (muebles de almacenamiento, mesas, frigoríficos, lavavajillas, hornos, lavadoras y microondas), usando el split de entrenamiento SINGAPO. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de activos 3D articulados a partir de una sola imagen en estado de reposo.
- Predicción de juntas por parte: tipo (revoluta o prismática), eje y rango de movimiento.
- Producción de mallas texturizadas por pieza, exportadas como GLB, junto con un URDF con sus mallas.
- Segmentación automática de partes mediante modelo visión-lenguaje y SAM3, o uso de máscaras propias.
- Soporte de objetos con puertas, cajones y solapas unidos a un cuerpo fijo.
- No soporta tool calling, agentes ni razonamiento multi-turno: es un modelo generativo 3D de una sola pasada.
- Capacidades multilingües: no aplica.

## Casos de uso

- Reconstrucción de muebles para simulación robótica: a partir de una foto de un armario o una cómoda, generar el URDF con juntas para cargarlo en un simulador físico y entrenar políticas de manipulación.
- Digitalización de electrodomésticos para gemelos digitales: fotografiar un horno o un lavavajillas cerrado y obtener mallas por parte con sus rangos de apertura para documentación técnica o visualización interactiva.
- Generación de activos para videojuegos y realidad aumentada: producir muebles articulados con jerarquía de juntas exportable a motores que consumen GLB y URDF.
- Benchmarking de métodos de generación articulada: al estar entrenado solo con el split SINGAPO de PartNet-Mobility, sirve como referencia controlada frente a SINGAPO, Articulate-Anything o PWM-ArtGen.
- Prototipado de catálogos de e-commerce: convertir fotos de producto en modelos 3D con partes móviles para visores web interactivos.
- Investigación en percepción 3D: evaluar la predicción de estructura oculta (interiores y ejes de junta) a partir de una única vista en estado cerrado.
- Automatización de pipelines de assets: integrar el comando `pixi run artreveal` en flujos por lotes que procesen fotografías y generen GLB y URDF de forma desatendida.

## Benchmarks y rendimiento

Resultados de generación en estado de reposo a partir de una imagen sobre los splits de test SINGAPO de PartNet-Mobility (PM, 77 objetos) y ACD (135 objetos no vistos en entrenamiento), con dos vistas aleatorias por objeto. dgIoU más alto es mejor; dCD (x100) más bajo es mejor. RS = estado de reposo; AS = media sobre estados articulados.

| Metodo | PM dgIoU RS | PM dgIoU AS | PM dCD RS | PM dCD AS | ACD dgIoU RS | ACD dgIoU AS | ACD dCD RS | ACD dCD AS |
|---|---|---|---|---|---|---|---|---|
| SINGAPO | 17.12 | 19.41 | 0.49 | 2.20 | 62.67 | 63.60 | 4.78 | 6.78 |
| Articulate-Anything | 28.93 | 31.22 | 2.99 | 6.68 | 76.19 | 77.19 | 7.06 | 10.46 |
| PWM-ArtGen | 48.58 | 49.58 | 1.88 | 4.86 | 67.29 | 68.43 | 6.20 | 7.23 |
| URDF-Anything+ | 61.38 | 62.05 | 5.63 | 11.72 | 75.05 | 75.60 | 7.75 | 11.52 |
| PhysX-Anything | 45.53 | 46.56 | 8.98 | 14.64 | 67.90 | 68.50 | 15.63 | 24.69 |
| TRELLIS+Particulate | 51.94 | 52.93 | 7.40 | 11.33 | 75.69 | 76.29 | 8.98 | 13.58 |
| SPARK | 34.43 | 35.56 | 1.96 | 11.45 | 69.31 | 70.18 | 5.27 | 11.00 |
| PAct | 18.65 | 20.53 | 0.82 | 2.82 | 44.19 | 45.91 | 2.91 | 4.51 |
| ArtReveal-PM (este modelo) | 15.01 | 16.70 | 0.39 | 1.96 | 32.84 | 35.14 | 1.19 | 2.09 |
| ArtReveal (modelo completo, pendiente de publicación) | 14.97 | 16.92 | 0.38 | 1.79 | 33.82 | 35.57 | 1.14 | 1.80 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio de pesos ocupa 3,5 GB, a lo que hay que sumar los VAE y decodificadores cargados desde TRELLIS.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del checkpoint es razonable esperar GPUs con al menos 16-24 GB de VRAM, pero el dato no está confirmado.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: el pipeline oficial se ejecuta con `pixi run artreveal photo.jpg --model yunjinli/artreveal-rest-state-model-pm-only --out out/` desde el repositorio de código; también existe un Space de demostración que ejecuta el modelo rest-state por defecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrenamiento | PM dgIoU AS | ACD dgIoU AS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ArtReveal-PM (este modelo) | Imagen a 3D articulado, flujos con conciencia de partes | PartNet-Mobility, split SINGAPO | 16.70 | 35.14 | MIT | Pesos en Hugging Face |
| SINGAPO | Imagen a 3D articulado | PartNet-Mobility | 19.41 | 63.60 | no disponible | no disponible |
| Articulate-Anything | Imagen a 3D articulado | PartNet-Mobility | 31.22 | 77.19 | no disponible | no disponible |
| URDF-Anything+ | Imagen a 3D articulado con URDF | PartNet-Mobility | 62.05 | 75.60 | no disponible | no disponible |
| ArtReveal (completo) | Igual que ArtReveal-PM, más RevealTrain | PartNet-Mobility + RevealTrain | 16.92 | 35.57 | MIT | Pendiente de publicación |

## Limitaciones y advertencias

- Solo estado de reposo: este checkpoint no actualiza el activo a partir de fotografías posteriores con partes abiertas.
- La foto debe mostrar un único objeto con todas sus partes cerradas.
- No soporta categorías fuera de muebles de almacenamiento, mesas, frigoríficos, lavavajillas, hornos, lavadoras y microondas.
- No soporta cadenas cinemáticas (una parte montada sobre otra parte móvil).
- Los ejes, rangos e interiores ocultos se predicen desde una sola vista y pueden ser incorrectos en mecanismos poco habituales.
- Las máscaras de partes se generan automáticamente; el autor recomienda revisar `out/masks/overview.png` antes de confiar en el resultado.
- Entrenado solo con datos sintéticos de PartNet-Mobility (SINGAPO), lo que puede limitar la generalización a fotos reales; para ese caso el autor recomienda el modelo rest-state por defecto.
- Riesgo de sesgo hacia las categorías y geometrías presentes en PartNet-Mobility.
- Licencia MIT, que permite uso comercial, pero sin garantías del autor sobre la calidad del resultado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjinli/artreveal-rest-state-model-pm-only
- Modelo rest-state por defecto: https://huggingface.co/yunjinli/artreveal-rest-state-model
- Página del proyecto: https://learnsyslab.github.io/artreveal/
- Paper (arXiv 2611.36394): https://arxiv.org/abs/2611.36394
- Código: https://github.com/learnsyslab/artreveal
- Demo (Space): https://huggingface.co/spaces/yunjinli/artreveal
- Modelo base TRELLIS: https://huggingface.co/microsoft/TRELLIS-image-large
- Modelo base OmniPart: https://huggingface.co/omnipart/OmniPart
- SINGAPO (arXiv 2410.16499): https://arxiv.org/abs/2410.16499
- Articulate-Anything (arXiv 2410.13882): https://arxiv.org/abs/2410.13882
- PWM-ArtGen (arXiv 2607.02045): https://arxiv.org/abs/2607.02045
- URDF-Anything+ (arXiv 2603.14010): https://arxiv.org/abs/2603.14010
- PhysX-Anything (arXiv 2511.13648): https://arxiv.org/abs/2511.13648
- TRELLIS+Particulate (arXiv 2512.11798): https://arxiv.org/abs/2512.11798
- SPARK (arXiv 2512.01629): https://arxiv.org/abs/2512.01629
- PAct (arXiv 2602.14965): https://arxiv.org/abs/2602.14965
