# vanch007/TRELLIS.2-Turbo-MLX-Q8

## Resumen

TRELLIS.2-Turbo-MLX-Q8 es un paquete de pesos cuantizados en formato MLX para Apple Silicon que empaqueta la variante Turbo de TRELLIS.2, un modelo de imagen a 3D de 4B parámetros de Microsoft. Lo publica vanch007 y combina el modelo base microsoft/TRELLIS.2-4B con la destilación de pocos pasos voyager-so/TRELLIS.2-Turbo, ejecutable mediante la librería Swift trellis.2-mlx-swift sin PyTorch ni CUDA.

El problema que resuelve es la inferencia nativa de generación de mallas 3D en Mac con memoria unificada: los flujos de forma destilados reducen el muestreo de 12 a 4 pasos, con una aceleración medida de 1,32× en 512 y de hasta 1,66× normalizada en la cascada 1024 sobre un M3 Max de 128 GiB. Las siete etapas cuantizables se guardan en Q8 afín con grupo de 64, mientras que un decodificador convolucional 3D permanece en FP16.

Es relevante ahora porque permite prototipar pipelines de imagen a 3D localmente en Apple Silicon con un bundle de 8,1 GB, aunque requiere descargar por separado el condicionador DINOv3 ViT-L/16, sujeto a licencia propia de Meta y no redistribuido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT de flujos (flow matching) sobre representaciones latentes dispersas (SLAT) con decodificadores convolucionales 3D; pipeline en cascada 512/1024 |
| Parámetros totales | 4B en el modelo base (microsoft/TRELLIS.2-4B); no se detalla el desglose por checkpoint |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantización | Q8 afín group-64 (`q8g64`) en 7 de 8 checkpoints; FP16 sin cuantizar en `ss_dec_conv3d_16l8_fp16`; 8.106.895.566 bytes de pesos totales |
| Idiomas soportados | No disponible (la entrada es imagen; las etiquetas de idioma no están especificadas) |
| Licencia | MIT |
| Formato de pesos | Bundle MLX formato v2 (`formatVersion: 2`) con safetensors y manifiesto `pipeline.json` |

## Arquitectura y entrenamiento

El pipeline se compone de ocho checkpoints: flujos de imagen a forma en 512 y 1024, flujo de estructura dispersa, decodificador de estructura dispersa (convolucional 3D, 16 capas, FP16), decodificador de forma SLAT y dos flujos más un decodificador de textura SLAT. Los dos flujos de forma (`slat_flow_img2shape_dit_1_3B_512_bf16` y `..._1024_bf16`) están destilados a partir de voyager-so/TRELLIS.2-Turbo (revisión `8e7a565b9d7f`); el resto proviene sin cambios de signalNotNoise/trellis2-mlx, derivado de microsoft/TRELLIS.2-4B, salvo el decodificador de estructura dispersa, que procede de microsoft/TRELLIS-image-large.

`pipeline.json` fija los valores del muestreador Turbo: para el flujo de forma SLAT, 4 pasos, `guidance_strength=1.0`, `guidance_rescale=0.5` y `rescale_t=3.0`; para estructura dispersa, 12 pasos con CFG 7,5; para textura SLAT, 12 pasos con CFG 1,0. El pipeline por defecto es `1024_cascade`, que produce primero una malla a 512 y la refina en 1024. No hay información sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO. La condicionalidad por imagen depende externamente de DINOv3 ViT-L/16.

## Capacidades

- Generación de mallas 3D (vértices y caras) a partir de una imagen RGBA recortada y orientada hacia arriba, con salida en GLB.
- Modo 512 directo y modo `1024_cascade` para mayor resolución geométrica (en el benchmark, hasta 3,9 millones de vértices y 8,4 millones de caras).
- Generación de textura SLAT acoplada a la forma en ambos flujos de textura (512 y 1024).
- Se ejecuta íntegramente en Apple Silicon con MLX y Swift, sin PyTorch ni CUDA; el repositorio incluye argumentos CLI como `--shape-steps`, `--shape-cfg` y `--mode vertex`.
- Perfilado integrado mediante la variable de entorno `TRELLIS2_PROFILE=1`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá de la entrada de imagen.

## Casos de uso

- Prototipado de pipeline imagen a 3D en Mac: generar un GLB desde una imagen recortada con `TRELLIS2CLI --generate` usando el condicionador DINOv3 y el bundle Q8, idóneo para desarrollo local sin GPU NVIDIA.
- Iteración rápida de diseño de producto: el modo Turbo de 4 pasos reduce el tiempo por generación a 78 s en 512 sobre M3 Max, lo que permite probar decenas de variantes de una misma referencia visual en una sesión de trabajo.
- Activos 3D para turismo o comercio electrónico: convertir fotografías de producto sobre fondo transparente en mallas texturizadas de resolución 1024, con 3,75 millones de vértices, para visores web una vez optimizadas.
- Evaluación de calidad de cuantización: el repositorio documenta un A/B reproducible (Base vs Turbo, `q8g64`, semilla 42, `chair.png`) que sirve como protocolo de verificación en un flujo de integración continua de modelos 3D.
- Integración en aplicaciones Swift de escritorio: el bundle en formato v2 y la compatibilidad con `BundleManifest.load(from:)` facilitan empaquetar la generación 3D dentro de una app macOS nativa.
- Investigación sobre marcha de flujos destilados: los ajustes de guía (`guidance_rescale=0.5`, `rescale_t=3.0`) y la reducción de pasos ofrecen un punto de partida controlado para estudiar destilación de flow matching geométrico.
- Generación de modelos para impresión 3D o prototipado físico: las mallas de 1024 en cascada (hasta 8,36 millones de caras en modo Base) se pueden exportar a GLB y retopologizar antes de fabricación.

## Benchmarks y rendimiento

El autor publica un benchmark A/B controlado en Apple M3 Max con 128 GiB, sin uso de swap, misma imagen `chair.png`, `--seed 42`, `--mode vertex`:

| Modo | Tiempo total (s) | Aceleración vs Base | RAM pico (GiB) | Vértices | Caras | Tamaño GLB |
|---|---:|---:|---:|---:|---:|---:|
| Base 512 (12 pasos, CFG 7,5) | 103,00 | 1,00× | 19,94 | 903.164 | 2.031.838 | 57,71 MB |
| Turbo 512 (4 pasos, CFG 1,0) | 78,04 | 1,32× (-24,2 %) | 20,17 | 905.778 | 2.042.616 | 57,93 MB |
| Base 1024_cascade (12 pasos, CFG 7,5) | 476,20 | 1,00× | 78,67 | 3.925.146 | 8.355.772 | 245,36 MB |
| Turbo 1024_cascade (4 pasos, CFG 1,0) | 257,41 | 1,85× bruto / 1,66× normalizado | 73,30 | 3.753.750 | 7.902.878 | 233,64 MB |

Nota del autor: en 1024 en cascada, Base se solapó brevemente con una cuantización Q8 en CPU con numpy, y Turbo generó un 5,4 % menos de caras. Contando solo el ahorro puro del flujo de forma (230,89 s → 41,66 s, 5,54×), la aceleración conservadora extremo a extremo es de 1,66×. No hay datos de MMLU, HumanEval ni GSM8K por tratarse de un modelo de imagen a 3D.

## Requisitos de hardware

- Target exclusivo Apple Silicon con MLX y Swift; no hay soporte de CUDA ni de PyTorch en este repositorio.
- RAM pico medida en M3 Max de 128 GiB: 19,94–20,17 GiB en 512 y 73,30–78,67 GiB en `1024_cascade`. El modo 1024 exige al menos 96 GB de memoria unificada para evitar swap; el modo 512 cabe en equipos de 32 GB.
- El bundle pesa 8,1 GB; hay que añadir aparte DINOv3 ViT-L/16 (~1,13 GiB) y un modelo de eliminación de fondo si se necesita (BRIA RMBG-2.0 o BiRefNet), que no están incluidos.
- Rendimiento observado: 78 s por generación en 512 y 257 s en 1024 en cascada sobre M3 Max de 128 GB.
- Despliegue mediante el CLI `TRELLIS2CLI` del repositorio `vanch007/trellis.2-mlx-swift` (rama `feat/turbo-pipeline-and-profiler`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / modo | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| TRELLIS.2-Turbo-MLX-Q8 (este) | 4B (base) | 512 y 1024 en cascada | MIT (pesos), DINOv3 aparte | Bundle MLX para Apple Silicon | 78 s / 257 s en M3 Max 128 GB |
| microsoft/TRELLIS.2-4B | 4B | 512 y 1024 | No disponible en la ficha | Origen oficial | Referencia del benchmark Base: 103 s / 476 s en el mismo equipo |
| voyager-so/TRELLIS.2-Turbo | 4B (base) | Flujos de forma destilados a 4 pasos | No disponible en la ficha | Fuente de la destilación | Sin datos propios en la información proporcionada |
| signalNotNoise/trellis2-mlx | 4B (base) | Mismo pipeline sin Turbo | No disponible en la ficha | Bundle MLX previo | Sin datos propios en la información proporcionada |

No se dispone de datos de alternativas de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia bloqueada: DINOv3 ViT-L/16 no se redistribuye y exige aceptar la licencia de Meta con cuenta de Hugging Face; sin él no hay condicionalidad por imagen.
- La eliminación de fondo no está incluida; la entrada debe ser un PNG RGBA recortado y orientado, o la calidad de la malla se degrada.
- El benchmark del autor reconoce solapamiento de procesos en Base 1024 y una diferencia del 5,4 % en número de caras, por lo que las cifras brutas no son estrictamente equivalentes.
- `manifest.json` conserva `sourceRepository: "microsoft/TRELLIS.2-4B"` en las dos entradas destiladas por una validación estricta de la librería; la procedencia real de los pesos Turbo solo consta en el archivo `NOTICE`.
- La cuantización Q8 group-64 introduce pérdida de precisión frente a BF16/FP16 originales; no se documenta una evaluación de calidad geométrica sistemática más allá del caso `chair.png`.
- La cuantización de estructura dispersa permanece en FP16, con mayor huella de memoria relativa.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre idiomas; al ser un modelo de imagen a 3D estos factores afectan a la distribución de objetos representados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.
- La licencia MIT cubre los pesos empaquetados, pero los componentes externos (DINOv3) mantienen sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/TRELLIS.2-Turbo-MLX-Q8
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Fuente Turbo: https://huggingface.co/voyager-so/TRELLIS.2-Turbo
- Bundle MLX previo: https://huggingface.co/signalNotNoise/trellis2-mlx
- Repositorio Swift/MLX upstream: https://github.com/signalnotnoise/trellis.2-mlx-swift
- Fork con soporte Turbo y perfilador: https://github.com/vanch007/trellis.2-mlx-swift/tree/feat/turbo-pipeline-and-profiler
- Pull request upstream: https://github.com/signalnotnoise/trellis.2-mlx-swift/pull/2
- Condicionador DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
