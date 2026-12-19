# TYUT-NTP-ljx/SARATR-O

## Resumen

SARATR-O es un repositorio de investigación publicado por TYUT-NTP-ljx que reúne 288 checkpoints de PyTorch (24,98 GB en total) correspondientes a experimentos de clasificación de objetivos en imágenes de radar de apertura sintética (SAR). No es un modelo de lenguaje generativo, sino una colección de pesos entrenados sobre seis conjuntos de datos SAR civiles (ATRNet-STAR/SOC-40, FUSAR-Ship, HRSAR-Vehicle/Scene1-Stratified, OpenSARShip/SLC-Fine-8, SAR-ACD y SAR-AIRcraft-1.0) con 16 métodos distintos y tres semillas de entrenamiento (128, 129 y 130).

El paquete está pensado para reproducir los resultados de un artículo académico: cada archivo `best.pt` corresponde a una combinación de dataset, método y semilla, e incluye parámetros y metadatos del experimento. Los métodos publicados abarcan desde CNN clásicas (resnet18, resnet50, vgg16_bn, inception_v3, efficientnet_b2, convnext_base) hasta arquitecturas más recientes (fastvit_mci0, dinov3_vits16, hdanet_repo_ce, fennet, esenet, manet, sel_cd, crgan, aconvnet, hssl_cnn).

Su relevancia es acotada: sirve como referencia reproducible para investigaciones de reconocimiento automático de objetivos (ATR) en SAR, pero no es un modelo desplegable como servicio. La licencia no está definida de forma unificada y el propio autor indica que el uso previsto es investigación académica civil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de 16 arquitecturas CNN/ViT (resnet18/50, vgg16_bn, inception_v3, efficientnet_b2, convnext_base, fastvit_mci0, dinov3_vits16, hdanet_repo_ce, fennet, esenet, manet, sel_cd, crgan, aconvnet, hssl_cnn) |
| Parametros totales | No disponible (varía por checkpoint; el repo completo ocupa 24,98 GB en 288 archivos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (etiquetas del repositorio; no aplica al modelo en sí) |
| Licencia | No disponible como licencia unificada; uso declarado para investigación académica civil. Los checkpoints derivados de DINOv3 se rigen por DINOv3 License Agreement |
| Formato de pesos | PyTorch checkpoints (`best.pt`) con parámetros y metadatos de experimento |

## Arquitectura y entrenamiento

El repositorio agrupa 16 métodos de clasificación de imágenes SAR, cada uno entrenado sobre seis datasets civiles. La tabla de la model card detalla 48 checkpoints por dataset (16 métodos × 3 semillas), sumando 288 archivos. Los métodos incluyen backbones convolucionales estándar (ResNet-18/50, VGG-16-BN, Inception-v3, EfficientNet-B2, ConvNeXt-Base), variantes eficientes (FastViT-MCI0), transformadores de visión (DINOv3 ViT-S/16) y propuestas específicas del artículo (HDANet, FENNet, ESENet, MANet, SEL-CD, CRGAN, AConvNet, HSSL-CNN).

Los datos de entrenamiento son los seis conjuntos SAR citados: ATRNet-STAR/SOC-40 (4,182 GB en checkpoints), FUSAR-Ship (4,164 GB), HRSAR-Vehicle/Scene1-Stratified (4,160 GB), OpenSARShip/SLC-Fine-8 (4,159 GB), SAR-ACD (4,158 GB) y SAR-AIRcraft-1.0 (4,158 GB). SAR-AIRcraft-1.0 corresponde a una versión reentrenada tras deduplicar el conjunto de validación; se excluyeron 51 archivos de la versión anterior. No se especifican en la información disponible el número de tokens, la composición detallada de los datasets ni si hubo etapas de ajuste fino supervisado más allá del entrenamiento estándar de clasificación.

Como innovación técnica destacable, el repositorio incluye un índice público (`public-weights.csv`) con rutas, tamaños reales, hashes SHA-256 y enlaces directos de descarga, además de un manifiesto histórico (`provenance.json`) que cubre 357 experimentos sobre siete datasets y 17 métodos. Los archivos conservan las rutas originales de archivo y no han sido reempaquetados. Los checkpoints basados en DINOv3 ViT-S/16 parten del modelo Meta DINOv3 (LVD-1689M) en su conversión a timm y se distribuyen bajo la DINOv3 License Agreement.

## Capacidades

- Clasificación de imágenes SAR en seis tareas: reconocimiento de objetivos en tierra (ATRNet-STAR/SOC-40), detección de barcos (FUSAR-Ship, OpenSARShip), vehículos (HRSAR-Vehicle), cambios en escenas SAR (SAR-ACD) y aeronaves (SAR-AIRcraft-1.0).
- Comparación reproducible entre 16 métodos de clasificación bajo un protocolo común (tres semillas por método y dataset).
- Evaluación de robustez mediante múltiples semillas de entrenamiento (128, 129, 130).
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general: es un conjunto de clasificadores de dominio específico SAR.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingües no aplicables; las etiquetas zh/en del repositorio se refieren a la documentación.

## Casos de uso

- Reproducción de resultados académicos: cargar los checkpoints `best.pt` con las rutas del índice público y evaluar sobre los splits de validación originales para verificar las cifras del artículo.
- Estudio comparativo de backbones en SAR: usar los 16 métodos sobre un mismo dataset (por ejemplo, SAR-AIRcraft-1.0) para analizar el compromiso entre precisión, coste computacional y tamaño de modelo.
- Análisis de varianza por semilla: entrenamientos con semillas 128, 129 y 130 permiten estimar la variabilidad de los resultados y detectar métodos sensibles a la inicialización.
- Punto de partida para ajuste fino en nuevos datasets SAR: los pesos de métodos como ResNet-50, ConvNeXt-Base o DINOv3 ViT-S/16 pueden servir como inicialización para transferencia a otros dominios de radar.
- Evaluación de métodos específicos del artículo: HDANet, FENNet, ESENet, MANet, SEL-CD, CRGAN, AConvNet y HSSL-CNN se pueden comparar directamente con las CNN clásicas bajo el mismo protocolo.
- Auditoría de integridad de pesos: el índice con SHA-256 y el manifiesto de procedencia permiten verificar que los checkpoints descargados coinciden con los registros del artículo antes de usarlos en experimentos.
- Docencia e investigación en teledetección: el repositorio ofrece un banco de modelos ya entrenados para ilustrar técnicas de clasificación SAR sin necesidad de reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de precisión, exactitud, F1 ni comparativas numéricas entre métodos; solo describe la estructura de archivos, los datasets y las condiciones de uso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los checkpoints incluyen backbones desde ResNet-18 (decenas de millones de parámetros) hasta ConvNeXt-Base y DINOv3 ViT-S/16, por lo que el consumo variará entre unos pocos cientos de MB y varios GB según el método.
- GPU recomendadas: no disponible. Para los backbones más pequeños (ResNet-18, VGG-16-BN) basta una GPU consumer; para ConvNeXt-Base y DINOv3 ViT-S/16 se recomienda al menos una GPU con 8-16 GB de VRAM.
- Cabe en GPU consumer: previsiblemente sí para los métodos ligeros; no confirmado para los más pesados en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` en modo restringido, según recomienda el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 24,98 GB; conviene descargar solo los checkpoints necesarios mediante el índice público.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SARATR-O (TYUT-NTP-ljx) | Colección de 16 clasificadores SAR | No disponible (varía por checkpoint) | No aplica | No unificada; investigación académica civil; DINOv3 License para derivados | Hugging Face, 288 checkpoints |
| Modelos SAR individuales (p. ej. backbones públicos en timm) | Clasificador único | Depende del backbone | No aplica | Según el backbone original | Hugging Face / timm |
| DINOv3 ViT-S/16 (Meta) | Backbone ViT auto-supervisado | ~21 M (ViT-S/16) | No aplica | DINOv3 License Agreement | Hugging Face (timm) |

No se dispone de información sobre otros paquetes comparables de checkpoints SAR con el mismo alcance (seis datasets, 16 métodos, tres semillas). La comparativa con modelos de lenguaje no procede porque SARATR-O no es un modelo generativo.

## Limitaciones y advertencias

- No es un modelo desplegable como servicio: es un repositorio de checkpoints de investigación sin pipeline de inferencia ni código fuente incluido.
- Licencia no unificada: el autor declara uso para investigación académica civil, pero no asigna una licencia común al conjunto. Los checkpoints derivados de DINOv3 están sujetos a la DINOv3 License Agreement, que impone restricciones de uso adicionales.
- Riesgo de alucinación no aplicable en el sentido de modelos generativos, pero sí existe riesgo de sobreajuste a los datasets SAR concretos y de generalización limitada a otras condiciones de adquisición.
- Sesgos conocidos: no disponibles. Los datasets SAR pueden sobrerrepresentar ciertos tipos de objetivo y condiciones de captura.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre imágenes, no sobre texto.
- Restricciones para producción: el autor no ofrece garantías ni soporte; el repositorio no contiene imágenes originales, predicciones por muestra ni código fuente. El código del artículo no está publicado.
- Seguridad de carga: los archivos son checkpoints PyTorch sin reempaquetar; el autor recomienda verificar los hashes SHA-256 y usar carga restringida de pesos en un entorno de confianza.
- Los archivos `best.pt` comparten nombre en distintos directorios; es imprescindible conservar la jerarquía de rutas del índice para no sobrescribir checkpoints.
- MSTAR y SUMMIT solo aparecen en el índice histórico; no se distribuyen sus checkpoints.
- El repositorio de origen del código es privado, lo que dificulta la reproducción completa del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TYUT-NTP-ljx/SARATR-O
- Índice público de pesos (CSV): https://huggingface.co/TYUT-NTP-ljx/SARATR-O/resolve/main/public-weights.csv?download=true
- Hashes SHA-256 públicos: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/public-sha256.json
- Navegación por directorios de experimentos: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/tree/main/runs
- Dataset público asociado: https://huggingface.co/datasets/TYUT-NTP-ljx/SARATR-O
- Ejemplo de descarga (SAR-AIRcraft-1.0 / aconvnet / seed 128): https://huggingface.co/TYUT-NTP-ljx/SARATR-O/resolve/main/runs/aircraft-val-dedup-20261204/jobs/SAR-AIRcraft-1.0/aconvnet/seed-128/best.pt?download=true
- Manifiesto histórico de ejecuciones: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/provenance.json
- Resumen histórico SHA-256: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/sha256.json
- Licencia DINOv3: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/notices/DINOv3-LICENSE.md
- Conversión timm de DINOv3 ViT-S/16: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m/tree/3bf4720a82ec2066db88137180ff1f83a675cef0
