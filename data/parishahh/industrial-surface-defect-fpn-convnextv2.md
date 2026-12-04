# parishahh/industrial-surface-defect-fpn-convnextv2

## Resumen

El modelo `industrial-surface-defect-fpn-convnextv2` es un segmentador semantico orientado a la deteccion de defectos superficiales en entornos industriales. Lo publica el usuario `parishahh` en Hugging Face y combina un encoder ConvNeXtV2-Tiny, preentrenado con el esquema FCMAE sobre ImageNet-22k e ImageNet-1k, con un decoder FPN de la libreria `segmentation-models-pytorch`. El resultado se entrena para producir cuatro mascaras de defecto simultaneas mas una cabeza de clasificacion a nivel de imagen.

El modelo trabaja con imagenes en escala de grises de un solo canal y una resolucion fija de 128x800 pixeles, un formato habitual en inspeccion de superficies planas como tiras de acero, tejidos o laminas. La salida incluye umbrales por clase definidos en el fichero `experiment_config.json`, lo que indica que el autor ha calibrado cada clase de defecto por separado en lugar de aplicar un umbral global.

Es relevante porque aplica una arquitectura moderna de vision (ConvNeXtV2 con FPN) a un problema industrial muy concreto, con pesos publicados en formato PyTorch (`.pth`) y un ejemplo de carga reproducible. El repositorio ocupa aproximadamente 0,1 GB y no acumula descargas ni interacciones en el momento de redactar esta ficha. No se dispone de informacion sobre licencia, idiomas ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ConvNeXtV2-Tiny (FCMAE, fine-tuned en ImageNet-22k e ImageNet-1k) + decoder FPN de `segmentation-models-pytorch` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 128x800) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en precision original) |
| Idiomas soportados | no disponible (modelo sin componente de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch, `convnextv2_fpn_best.pth`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder es ConvNeXtV2-Tiny con el checkpoint `tu-convnextv2_tiny.fcmae_ft_in22k_in1k`, es decir, preentrenado con el metodo FCMAE (Fully Convolutional Masked Autoencoder) y posteriormente afinado en ImageNet-22k e ImageNet-1k. El decoder es un FPN de `segmentation-models-pytorch` configurado con `in_channels=1`, `classes=4` y `activation=None`, de modo que la salida son logits que requieren aplicar sigmoide y los umbrales por clase del fichero de configuracion.

La cabeza auxiliar (`aux_params`) usa pooling promedio, `dropout=0.2` y cuatro clases, lo que anade una clasificacion a nivel de imagen junto a la segmentacion. La normalizacion de entrada es `(img / 255.0 - 0.449) / 0.226`, coherente con estadisticas de un unico canal en escala de grises. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento, RLHF o ajuste fino adicional. Tampoco se detalla el proceso de calibracion de los umbrales por clase.

## Capacidades

- Segmentacion semantica multi-clase de defectos superficiales: genera cuatro mascaras de defecto por imagen.
- Clasificacion a nivel de imagen mediante la cabeza auxiliar (`aux_params`) con cuatro clases.
- Procesamiento de imagenes en escala de grises de un solo canal, pensado para superficies planas y alargadas (128x800).
- Inferencia por lotes en PyTorch, compatible con GPU o CPU mediante `torch.load(..., map_location="cpu")`.
- Umbrales por clase ajustables desde `experiment_config.json`, lo que permite adaptar la sensibilidad a cada tipo de defecto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente de vision.

## Casos de uso

- Inspeccion de tiras de acero en linea de produccion: el modelo recibe imagenes de 128x800 en escala de grises y devuelve mascaras por tipo de defecto, lo que permite clasificar y localizar grietas, manchas o rayones en tiempo real sobre la banda.
- Control de calidad en fabricacion de tejidos: la ventana alargada 128x800 encaja con la geometria de rollos de tela, y la cabeza de clasificacion permite descartar piezas completas sin revisar cada mascara.
- Deteccion de defectos en laminas de aluminio o papel: el canal unico simplifica la adquisicion con camaras lineales monocromas, habituales en estas lineas.
- Pre-filtrado en pipelines de inspeccion visual: usar la salida de clasificacion como primer filtro y solo pasar a revision humana las imagenes con alta probabilidad de defecto, reduciendo carga de operarios.
- Investigacion en segmentacion industrial: el checkpoint sirve como baseline reproducible para comparar con otras arquitecturas (U-Net, DeepLab, SegFormer) sobre datasets propios de superficies.
- Prototipado rapido con `segmentation-models-pytorch`: el ejemplo de carga del model card permite integrar el modelo en un script de inferencia en pocas lineas y evaluar umbrales por clase.
- Analisis post-mortem de lotes defectuosos: aplicar el modelo a imagenes archivadas para localizar patrones espaciales de defectos y correlacionarlos con parametros de proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repositorio (0,1 GB) y el encoder ConvNeXtV2-Tiny, la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para lotes grandes conviene 8 GB o mas.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime (previa exportacion), Triton Inference Server. No hay pesos GGUF ni soporte directo en llama.cpp u Ollama al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Dependen del hardware, del tamano de lote y de si se ejecuta en FP32 o FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `parishahh/industrial-surface-defect-fpn-convnextv2` | no disponible (ConvNeXtV2-Tiny + FPN) | 128x800, 1 canal | Segmentacion de defectos + clasificacion | no disponible | Hugging Face, pesos `.pth` |
| U-Net con encoder ResNet (via `segmentation-models-pytorch`) | ~20-30 M (ResNet-34) | variable | Segmentacion semantica general | MIT (libreria) | Amplia, multiples checkpoints |
| SegFormer (MiT-B0/B1) | 3,7-13,7 M | variable | Segmentacion semantica | Apache 2.0 / NVIDIA | Hugging Face Transformers |
| DeepLabV3+ con MobileNetV3 | ~5-10 M | variable | Segmentacion semantica | BSD (libreria) | Torchvision / `smp` |

La comparativa es aproximada: no hay benchmarks publicados de este checkpoint concreto frente a las alternativas, por lo que la eleccion deberia validarse sobre el dataset industrial objetivo.

## Limitaciones y advertencias

- No se especifica licencia: antes de cualquier uso comercial es imprescindible contactar con el autor o verificar los terminos del repositorio.
- Entrada muy restrictiva: solo imagenes de 1 canal, 128x800 y normalizacion concreta `(img / 255.0 - 0.449) / 0.226`. Cambiar resolucion o canales requiere reentrenar o adaptar el modelo.
- Sin informacion sobre el dataset de entrenamiento: se desconoce la distribucion de clases, el dominio industrial concreto y el posible sesgo hacia ciertos tipos de defecto.
- Riesgo de sobreajuste al dominio original: al no documentarse la composicion de los datos, el rendimiento en superficies distintas (vidrio, ceramica, plastico) es incierto.
- Umbrales por clase calibrados por el autor: sin acceso al conjunto de validacion no se puede verificar su robustez; conviene recalibrarlos.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso comunitario ni validacion externa.
- No apto para tareas de lenguaje, agentes ni razonamiento; cualquier expectativa en ese sentido es erronea.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/parishahh/industrial-surface-defect-fpn-convnextv2
- `segmentation-models-pytorch`: https://github.com/qubvel-org/segmentation_models_pytorch
- ConvNeXtV2 (paper y pesos FCMAE): https://github.com/facebookresearch/ConvNeXt-V2
- Timm (checkpoint `tu-convnextv2_tiny.fcmae_ft_in22k_in1k`): https://github.com/huggingface/pytorch-image-models
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
