# RamiHashish/car-damage-classifier

## Resumen

El car-damage-classifier es un modelo de visión por computador basado en EfficientNetV2-M, afinado para clasificar daños en vehículos y estimar rangos de coste de reparación en el contexto de siniestros de seguros de automoción. Lo desarrolla RamiHashish y se publica bajo licencia MIT. El modelo resuelve un problema concreto de la industria aseguradora: la preevaluación automática de daños a partir de una imagen, mapeando cada predicción a un intervalo de coste en zlotys polacos (PLN).

El modelo distingue siete categorías de severidad de daño (desde daños menores en cristales o neumáticos hasta pérdida total) e integra intervalos históricos de coste de reclamaciones. Se distribuye en dos formatos: pesos PyTorch (`.pth`) y un modelo ONNX exportado con su fichero de datos externo, pensado para inferencia de alto rendimiento con TensorRT, C++ o despliegue en el borde.

La relevancia actual del modelo es limitada pero específica: cubre un nicho de clasificación de imágenes para el sector asegurador con una licencia permisiva y un pipeline de inferencia listo para producción. No es un modelo de lenguaje ni un modelo fundacional; es un clasificador de imágenes de dominio restringido con un tamaño de repositorio de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-M (red neuronal convolucional) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible (se distribuyen pesos PyTorch y ONNX en precisión original) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`), ONNX (`.onnx` + `.onnx.data`) |

## Arquitectura y entrenamiento

El modelo se basa en EfficientNetV2-M, una red convolucional de la familia EfficientNetV2 que combina bloques de convolución con conexiones residuales y utiliza entrenamiento con escalado compuesto. La arquitectura se afina para una tarea de clasificación de imágenes con siete clases de daño vehicular. La entrada se preprocesa a 224x224 píxeles en RGB, con normalización según las medias y desviaciones estándar de ImageNet (0,485/0,456/0,406 y 0,229/0,224/0,225).

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de aumento de datos, regularización o ajuste fino con RLHF (no aplica en visión). Tampoco se especifica el número de épocas ni la estrategia de validación. El modelo se exporta a ONNX para inferencia optimizada, lo que sugiere un flujo de trabajo orientado a despliegue en producción.

## Capacidades

- Clasificación de daños vehiculares en siete categorías: `glass_damage`, `tire_damage`, `minor_dent`, `moderate_damage`, `severe_damage`, `flood_damage` y `total_loss`.
- Estimación de rangos de coste de reparación en PLN asociados a cada clase, integrando intervalos históricos de reclamaciones de aseguradoras.
- Inferencia en dos formatos: PyTorch y ONNX Runtime, lo que permite despliegue en CPU, GPU o entornos embebidos.
- Salida de probabilidades por clase (softmax) y etiqueta predicha con el intervalo de coste correspondiente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), visión general más allá de la clasificación ni audio.

## Casos de uso

- Preevaluación de siniestros en aseguradoras: el modelo clasifica una foto del vehículo dañado y devuelve una categoría de severidad con un rango de coste estimado, lo que permite priorizar la revisión manual de casos graves o de pérdida total.
- Triaje automático en aplicaciones móviles de declaración de siniestros: el usuario sube una imagen y recibe una estimación orientativa del coste antes de la inspección pericial, agilizando la comunicación con el cliente.
- Filtrado de reclamaciones de bajo importe: las clases `glass_damage`, `tire_damage` y `minor_dent` con costes de 300 a 3.000 PLN pueden procesarse de forma semiautomática, reduciendo la carga de peritaje en casos menores.
- Detección de casos críticos: las clases `flood_damage` y `total_loss` (15.000–50.000 PLN y >50.000 PLN) pueden marcarse para revisión inmediata por un perito, evitando subestimaciones graves.
- Integración en pipelines de inspección con drones o cámaras fijas en talleres: el modelo ONNX puede ejecutarse en dispositivos de borde para clasificar daños en tiempo real durante la recepción del vehículo.
- Análisis de siniestralidad agregada: clasificar lotes de imágenes históricas para construir estadísticas de severidad y coste por tipo de daño, apoyando la tarificación y la gestión de reservas técnicas.
- Validación cruzada en peritajes: usar la predicción del modelo como segunda opinión frente a la evaluación humana, especialmente en clases con alto coste de error como `severe_damage` o `total_loss`.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (no verificados de forma independiente):

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| Overall Accuracy | 1,0 (100%) | Vehicle Damage Benchmark (420 muestras balanceadas) |
| Macro F1 | 1,0 | Vehicle Damage Benchmark |
| Weighted F1 | 1,0 | Vehicle Damage Benchmark |
| Business Misclassification Cost | 0,00 PLN | Test set |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes. Los valores de accuracy y F1 del 100% deben interpretarse con cautela: proceden de un conjunto de evaluación de 420 muestras y no han sido verificados por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. EfficientNetV2-M tiene del orden de 54 millones de parámetros; en FP32 los pesos ocupan aproximadamente 0,2 GB, por lo que la VRAM necesaria es modesta (menos de 2 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como NVIDIA RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes. El modelo también puede ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1650 o superior) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch nativo, TensorRT (a través de la exportación ONNX), y potencialmente en dispositivos de borde con C++.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo y la entrada de 224x224, se espera una latencia baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que EfficientNetV2-M es una arquitectura estándar de visión por computador, y que existirían alternativas genéricas como ResNet-50, ConvNeXt-T o ViT-B/16, pero no se aportan datos de rendimiento ni comparativas específicas para la tarea de clasificación de daños vehiculares. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Los resultados de accuracy y F1 del 100% proceden de un conjunto de evaluación de 420 muestras y no han sido verificados de forma independiente; es probable que exista sobreajuste o que el conjunto de test no sea representativo de condiciones reales.
- El modelo está entrenado para un dominio muy específico (daños vehiculares) y no generaliza a otras tareas de visión.
- Los rangos de coste están expresados en PLN (zlotys polacos) y basados en intervalos históricos de aseguradoras; no son válidos para otros mercados sin recalibración.
- No se especifican sesgos conocidos, pero al ser un modelo de clasificación de imágenes puede verse afectado por sesgos en el dataset de entrenamiento (tipo de vehículo, iluminación, ángulo de la foto, región geográfica).
- Riesgo de alucinación: en clasificación de imágenes, el equivalente es la asignación errónea de clase con alta confianza; no se aportan métricas de calibración.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se dispone de información sobre el proceso de entrenamiento, lo que dificulta evaluar la robustez del modelo ante condiciones adversas (imágenes borrosas, oclusiones, daños múltiples en una misma imagen).
- El modelo clasifica una única categoría por imagen; no detecta múltiples daños simultáneos ni localiza espacialmente las áreas dañadas.

## Enlaces

- Hugging Face: https://huggingface.co/RamiHashish/car-damage-classifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
