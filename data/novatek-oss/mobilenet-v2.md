# Novatek-OSS/mobilenet-v2

## Resumen

MobileNetV2 es una red neuronal convolucional (CNN) de clasificación de imágenes publicada originalmente por Google y disponible en torchvision. Esta ficha concreta corresponde a la conversión realizada por Novatek-OSS (`Novatek-OSS/mobilenet-v2`), que adapta los pesos originales de PyTorch a un formato binario propietario (`nvt_model.bin`) ejecutable sobre los aceleradores de visión (NPU/ISP) de los SoC de la familia Novatek, orientados a cámaras IP, videovigilancia y dispositivos de borde.

El modelo no es un modelo de lenguaje ni un transformer: es una CNN ligera de clasificación de imágenes con aproximadamente 3,4 millones de parámetros y una entrada típica de 224x224 píxeles, pensada para inferencia de muy baja latencia y bajo consumo en hardware embebido. La conversión incluye versiones cuantizadas para once chips distintos (NT98331, NT98336, NT98528, NT98530, NT9856x, NT98567, NT98533, NT98539A, NT98635, NT98690 y NT98800), lo que la hace relevante para desarrolladores que integren visión artificial en firmware de cámaras y dispositivos IoT con SDK de Novatek.

La relevancia de esta ficha es acotada: no aporta pesos en safetensors ni GGUF, no documenta el proceso de entrenamiento ni el dataset más allá de la evaluación sobre ImageNet ILSVRC2012, y el repositorio de Hugging Face tiene 0 GB y 0 descargas en el momento de la consulta. Su utilidad práctica está en el despliegue embebido mediante el Novaic Model Zoo, no en pipelines de servidor con frameworks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV2, inverted residual blocks con linear bottlenecks) |
| Parámetros totales | aproximadamente 3,4 millones (arquitectura MobileNetV2 estándar; no confirmado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 según la arquitectura original) |
| Tipos de cuantización | modelos cuantizados para NPU Novatek (bit-mode y op-mode documentados por chip); no se especifican esquemas estándar como INT8/FP16 en la información disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binario propietario `nvt_model.bin` por chip; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2, basada en bloques residuales invertidos con cuellos de botella lineales y convoluciones separables en profundidad, diseñada para minimizar operaciones y parámetros en dispositivos con recursos limitados. Esta ficha no reentrena el modelo: parte de los pesos de `torchvision.models.mobilenetv2` y los convierte a un binario optimizado para los aceleradores de los SoC Novatek, con cuantización específica por chip (los modos `bit-mode` y `op-mode` varían según el modelo de SoC).

No se dispone de información sobre el dataset de entrenamiento original más allá de la referencia a torchvision, ni sobre procesos de ajuste fino, destilación o calibración de cuantización empleados en la conversión. La evaluación documentada se realiza sobre el conjunto de validación de ImageNet ILSVRC2012. La innovación técnica relevante no está en el modelo en sí, sino en el pipeline de conversión y despliegue: binarios por chip, sample de clasificación (`classification_sample`) y guía de instalación vía SD card en el SDK de Novatek.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet (salida tipo softmax con puntuaciones por clase).
- Inferencia en dispositivos embebidos con NPU Novatek, con binarios específicos para once SoC distintos.
- Ejecución local de baja latencia en cámaras y dispositivos de borde, sin dependencia de servidores.
- Procesamiento de imágenes JPEG de entrada en el sample oficial (requiere `libjpeg.so.10` en el dispositivo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación.

## Casos de uso

- Clasificación de escenas en cámaras IP: el modelo etiqueta el contenido de fotogramas (por ejemplo, "ski", "snowmobile") y permite filtrar eventos o activar grabaciones según la categoría detectada, aprovechando su bajo coste computacional en la NPU del SoC.
- Detección de presencia de objetos genéricos en videovigilancia: al clasificar cada frame en categorías ImageNet, se puede construir un pipeline de alertas simples (vehículos, animales, personas) sin necesidad de un detector dedicado.
- Preprocesado en dispositivos IoT con batería: su reducido número de parámetros y la cuantización por chip permiten ejecutarlo en dispositivos alimentados por batería o PoE con presupuesto térmico ajustado.
- Automatización industrial de inspección visual básica: clasificación de piezas o estados en líneas de producción donde las categorías se mapean a las clases de ImageNet o a un subconjunto de ellas.
- Clasificación en el borde para reducir ancho de banda: el dispositivo envía solo metadatos de la categoría detectada en lugar del vídeo completo, lo que es útil en despliegues con conectividad limitada.
- Prototipado y validación de hardware Novatek: el sample `classification_sample` sirve para verificar el funcionamiento de la NPU y del SDK antes de integrar modelos propios convertidos.
- Filtrado previo en pipelines de visión: usar la clasificación como etapa de descarte para decidir si una imagen merece un análisis más costoso en el servidor.

## Benchmarks y rendimiento

La model card incluye tablas de precisión y rendimiento de los modelos cuantizados evaluados sobre ImageNet ILSVRC2012 para los chips CNN30, pero el contenido de esas tablas no está disponible en la información proporcionada (aparece truncado). No se han publicado resultados numéricos de benchmarks en la información disponible.

Como referencia no verificada en esta ficha, la arquitectura MobileNetV2 original reporta aproximadamente un 72 % de top-1 en ImageNet, pero no se confirma que las versiones cuantizadas de Novatek mantengan ese valor.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en NPU de SoC Novatek, no en GPU convencional.
- GPU recomendadas: no aplica para el binario `nvt_model.bin`; para la versión PyTorch original, cualquier GPU consumer es suficiente.
- ¿Cabe en GPU consumer? El modelo original sí (menos de 1 GB en FP32); el binario Novatek no se ejecuta en GPU.
- Opciones de despliegue: SDK de Novatek con el sample `classification_sample` del Novaic Model Zoo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del chip, del `bit-mode` y del `op-mode` configurados.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2 (Novatek-OSS) | ~3,4 M | 224x224 | BSD-3-Clause | `nvt_model.bin` por chip | Hugging Face (0 descargas) |
| MobileNetV2 (torchvision) | ~3,4 M | 224x224 | BSD-3-Clause | PyTorch `.pth` | torchvision |
| MobileNetV3-Small (torchvision) | ~2,5 M | 224x224 | BSD-3-Clause | PyTorch `.pth` | torchvision |
| EfficientNet-B0 (torchvision) | ~5,3 M | 224x224 | BSD-3-Clause | PyTorch `.pth` | torchvision |

La comparación con alternativas de la misma categoría se limita a la familia de CNN ligeras de torchvision; no se dispone de datos de rendimiento comparativo de las versiones cuantizadas de Novatek frente a estas alternativas.

## Limitaciones y advertencias

- Solo clasifica en las 1000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto.
- No se documentan sesgos específicos, pero hereda los sesgos del dataset ImageNet original (representación desigual de categorías y contextos culturales).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- El binario es específico por chip; usar el `nvt_model.bin` incorrecto puede provocar fallos de ejecución o resultados inválidos.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar las condiciones del SDK de Novatek y de los pesos originales de torchvision.
- El repositorio tiene 0 GB y 0 descargas; la disponibilidad y el mantenimiento del artefacto no están garantizados.
- No se ofrece soporte para frameworks estándar de servidor (PyTorch, ONNX Runtime, TensorRT) en esta ficha; para ello habría que usar la versión original de torchvision.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha habitual de consulta; verificar la vigencia antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Novatek-OSS/mobilenet-v2
- Repositorio de origen (torchvision): https://github.com/pytorch/vision/blob/main/torchvision/models/mobilenetv2.py
- Licencia original de torchvision: https://github.com/pytorch/vision/blob/main/LICENSE
- Novaic Model Zoo (sample MobileNet): https://github.com/Novatek-OSS/novaic-model-zoo/tree/main/samples/mobilenet
