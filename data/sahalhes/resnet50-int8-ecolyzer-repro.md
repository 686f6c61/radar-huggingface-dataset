# sahalhes/resnet50-int8-ecolyzer-repro

## Resumen

ResNet50 int8 (static PTQ) es una versión totalmente cuantizada a int8 del modelo de visión por computador torchvision ResNet50, empleando los pesos ImageNet1K_V2. Lo publica el usuario sahalhes como artefacto de reproducción del artículo arXiv:2511.06694, centrado en medir el ahorro energético que aporta la cuantización en inferencia. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imágenes de 50 capas convolucionales en formato TorchScript, pensado para ejecutarse en CPU x86.

El interés del artefacto es metodológico más que de rendimiento absoluto. El autor documenta una receta de cuantización estática post-entrenamiento (PTQ) reproducible, con calibración sobre 128 imágenes del test de CIFAR-10 reescaladas a 224×224 y normalización ImageNet, y publica métricas de energía por inferencia, latencia y retención de precisión. Según la model card, la versión int8 consume 0,389 J por inferencia frente a 1,101 J de la versión fp32 en CPU (una reducción del 64,7%) y reduce la latencia de 34,3 ms a 12,9 ms.

La relevancia actual reside en la creciente atención a la eficiencia energética en despliegue de modelos, y en que el paquete incluye el harness de medición (`harness.py`) y el script de exportación (`export_int8.py`), lo que permite replicar las cifras en hardware propio. El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red neuronal convolucional residual, torchvision) |
| Parametros totales | no disponible (ResNet50 estándar: ~25,6 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | int8 estática (PTQ), x86 default qconfig mapping |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | TorchScript (`resnet50-int8-scripted.pt`, carga con `torch.jit.load`) |

## Arquitectura y entrenamiento

La arquitectura es la ResNet50 canónica de torchvision, una CNN residual de 50 capas con bloques bottleneck, tomada con los pesos preentrenados `ResNet50_Weights.IMAGENET1K_V2` en modo evaluación. Sobre ella se aplica cuantización estática post-entrenamiento mediante `torch.ao.quantization.quantize_fx.prepare_fx` y `convert_fx`, con el mapeo de configuración por defecto para x86. La calibración se realiza sobre las primeras 128 imágenes del conjunto de test de CIFAR-10, reescaladas a 224×224 y con normalización ImageNet.

No se ha reentrenado ni ajustado el modelo: el proceso es puramente de cuantización y exportación. El resultado se serializa como módulo TorchScript. La model card no detalla el número de tokens ni la composición del dataset de entrenamiento original (más allá de ImageNet1K_V2) ni menciona RLHF, DPO ni técnicas de decodificación, al no tratarse de un modelo generativo. La innovación técnica destacable es la publicación conjunta del harness de medición energética y del script de exportación exacto, que hacen reproducible la receta completa.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet (heredadas de los pesos ImageNet1K_V2).
- Inferencia en CPU x86 con aceleración int8 (operadores cuantizados de PyTorch).
- Medición de energía por inferencia reproducible mediante el harness incluido.
- Exportación y carga vía TorchScript (`torch.jit.load`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el modelo int8 reduce la energía por inferencia un 64,7% frente a fp32 en CPU, lo que lo hace adecuado para dispositivos con presupuesto energético limitado que ejecutan clasificación de imágenes en local.
- Servidores sin GPU: al ejecutarse en CPU x86 con operadores cuantizados y una latencia de 12,9 ms por inferencia, permite desplegar clasificación de imágenes en infraestructura exclusivamente de CPU.
- Reproducción de investigación en eficiencia energética: el paquete incluye `harness.py` y `export_int8.py`, de modo que un investigador puede replicar las cifras de J/inferencia y latencia en su propio hardware y contrastarlas con las del artículo arXiv:2511.06694.
- Evaluación comparativa de técnicas de cuantización: sirve como línea base int8 estática frente a fp16 o fp32 para estudiar el compromiso entre precisión, latencia y energía.
- Prototipado rápido de pipelines de visión: al cargarse con `torch.jit.load` y no requerir GPU, se integra fácilmente en scripts de preprocesado y clasificación por lotes.
- Docencia y experimentación con PTQ: la receta completa (calibración con 128 imágenes, qconfig x86) es un ejemplo didáctico de cuantización estática post-entrenamiento con métricas de retención de precisión.

## Benchmarks y rendimiento

Datos publicados en la model card (CPU: contenedor de 8 vCPU cpu-upgrade; GPU T4 como referencia):

| Variante | J/inferencia | Latencia | Precisión mapeada CIFAR-10 | Acuerdo de predicción vs fp32 |
|---|---|---|---|---|
| ResNet50 fp32 CPU | 1,101 | 34,3 ms | 0,400 | 1,000 |
| ResNet50 int8 CPU (este modelo) | 0,389 (−64,7%) | 12,9 ms (−63%) | 0,395 (retención 98,8%) | 0,491 |
| ResNet50 fp32 T4 | 0,428 | 6,2 ms | no disponible | no disponible |
| ResNet50 fp16 T4 | 0,291 | 7,5 ms | 0,401 | 0,998 |

La energía se mide como media sobre tres ventanas de 45 s con muestreo software a 5 Hz, corregida por consumo en reposo según la metodología del artículo. El acuerdo de predicción int8 frente a fp32 es de 0,491, valor que el autor describe como típico de una PTQ estática agresiva, mientras que la precisión mapeada se mantiene dentro del 0,5% de fp32.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU. En GPU requeriría memoria mínima (del orden de cientos de MB), aunque la model card no publica cifras de VRAM.
- GPU de referencia en las mediciones: NVIDIA T4 (solo como comparación fp32/fp16; la variante int8 medida es de CPU).
- Cabe en cualquier CPU x86 moderna; no requiere GPU de consumo.
- Despliegue: PyTorch con TorchScript (`torch.jit.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia medida: 12,9 ms por inferencia en CPU de 8 vCPU (int8) frente a 34,3 ms (fp32). Throughput no publicado de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50 int8 (este modelo) | no disponible (~25,6 M en ResNet50 estándar) | no aplica | 0,395 en CIFAR-10 mapeada | apache-2.0 | Hugging Face |
| ResNet50 fp32 (torchvision IMAGENET1K_V2) | ~25,6 M | no aplica | 0,400 en CIFAR-10 mapeada | BSD-3-Clause (torchvision) | torchvision |
| ResNet50 fp16 (T4) | ~25,6 M | no aplica | 0,401 en CIFAR-10 mapeada | según pesos base | referencia en la model card |

No se dispone de datos comparativos con otros modelos de clasificación (por ejemplo, EfficientNet o MobileNet) en la información proporcionada.

## Limitaciones y advertencias

- El acuerdo de predicción frente a fp32 es de solo 0,491, lo que indica que, aunque la precisión agregada se mantiene, las predicciones individuales cambian sustancialmente en casi la mitad de los casos.
- La calibración se realizó con solo 128 imágenes de CIFAR-10 reescaladas, no con el dominio ImageNet original; esto puede sesgar la calibración de rangos de activación.
- La evaluación de precisión se hace sobre CIFAR-10 mapeada a clases ImageNet, no sobre el benchmark ImageNet completo, por lo que las cifras no son directamente comparables con resultados estándar de ImageNet.
- Las mediciones energéticas dependen del hardware y del método de muestreo software a 5 Hz; los valores no son necesariamente extrapolables a otros entornos.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Licencia apache-2.0 declarada; conviene verificar las condiciones de los pesos base de torchvision (BSD-3-Clause) antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahalhes/resnet50-int8-ecolyzer-repro
- Artículo de referencia: https://arxiv.org/abs/2511.06694
- Resultados de la reproducción: https://huggingface.co/datasets/sahalhes/ml-ecolyzer-repro-results
- Demo (dashboard): https://huggingface.co/spaces/sahalhes/ml-ecolyzer-repro-dashboard
