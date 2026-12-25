# shivakumarinduri/nanogeovit

## Resumen

NanoGeoViT es un Vision Transformer (ViT) compacto de 6 capas y 1,22 millones de parámetros, entrenado desde cero para clasificación de cobertura y uso del suelo (LULC) en tres categorías (agua, vegetación y zona construida) sobre parches RGB de 64x64 píxeles derivados del conjunto de datos EuroSAT. Lo desarrolla el usuario de Hugging Face shivakumarinduri y se publica bajo licencia MIT con pesos en formato safetensors.

El modelo aborda un problema clásico de teledetección: reducir las diez clases originales de EuroSAT a tres categorías agregadas de LULC manteniendo una huella mínima (4,67 MB de pesos) y latencias de milisegundos tanto en CPU como en GPU. Es relevante ahora porque demuestra que un ViT de escala "nano" entrenado con 17.150 muestras de entrenamiento puede alcanzar un 96,20 % de accuracy en el split de test, lo que lo hace viable para despliegues en dispositivos con recursos limitados o en pipelines de procesamiento de imágenes satelitales a gran escala donde el coste por inferencia es crítico.

La arquitectura emplea parches de 8x8 (64 parches más un token [CLS]), dimensión de embedding de 128, 4 cabezas de atención y ratio MLP de 4 con activación GELU. No dispone de ventana de contexto textual ni de capacidades generativas: es exclusivamente un clasificador de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), 6 bloques, embedding 128, 4 cabezas, ratio MLP 4 (GELU), dropout 0,1 |
| Parametros totales | 1.223.427 (1,22 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 64x64x3, 64 parches de 8x8 + token [CLS]) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 4,67 MB) y checkpoint PyTorch (checkpoints/nanogeovit_best.pt) |

## Arquitectura y entrenamiento

NanoGeoViT es un ViT estándar de 6 bloques transformer con dimensión de embedding de 128 y 4 cabezas de atención. La imagen de entrada de 64x64x3 se divide en 64 parches de 8x8, a los que se añade un token [CLS] para la clasificación final. El bloque MLP tiene ratio de expansión 4 con activación GELU y dropout de 0,1. La cabeza de clasificación produce 3 clases: Water (0), Vegetation (1) y Built-up (2).

El entrenamiento se realizó desde cero sobre una reagrupación de las 10 clases originales de EuroSAT en 3 categorías LULC, excluyendo la clase Highway: Water agrupa River y SeaLake (3.850 train / 1.100 val / 550 test); Vegetation agrupa AnnualCrop, PermanentCrop, Forest, HerbaceousVegetation y Pasture (9.450 / 2.700 / 1.350); Built-up agrupa Industrial y Residential (3.850 / 1.100 / 550). El total es de 17.150 muestras de entrenamiento, 4.900 de validación y 2.450 de test. Se usó AdamW con lr=3e-4 y weight_decay=1e-4, scheduler CosineAnnealingLR (T_max=20), 20 épocas y batch de 64. Las aumentaciones de entrenamiento incluyen flip horizontal y vertical aleatorios, ColorJitter(0,1, 0,1, 0,1) y normalización con media y desviación de 0,5. No se documenta uso de RLHF, DPO ni técnicas de ajuste por preferencias; tampoco innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de imágenes satelitales RGB de 64x64 píxeles en 3 clases LULC (agua, vegetación, zona construida).
- Inferencia de muy baja latencia: 3,31 ms en CPU y 3,62 ms en GPU (RTX 4050) con batch=1.
- Modelo extremadamente compacto (1,22 M de parámetros, 4,67 MB), apto para despliegue en entornos con memoria muy limitada.
- Integración con el Hub de Hugging Face mediante `PyTorchModelHubMixin` (`from_pretrained` / `push_to_hub`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de generación de texto, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación masiva de teselas satelitales de 64x64: el modelo procesa cada parche en aproximadamente 3,3 ms en CPU, lo que permite clasificar cientos de miles de teselas por hora en un servidor sin GPU.
- Monitorización de cobertura del suelo a escala regional: agregando las predicciones por tesela se pueden generar mapas LULC de tres clases, como demuestra el script `map.py` con `outputs/final_lulc_map.png` sobre el conjunto de test.
- Despliegue en dispositivos de borde: con 4,67 MB de pesos y 3,3 ms de latencia en CPU, es viable ejecutarlo en Raspberry Pi, drones o estaciones de campo para clasificación a bordo.
- Detección de cambios en recursos hídricos: la clase Water tiene un recall del 90,00 % en test, suficiente para alertas preliminares de variación de superficies de agua y líneas costeras.
- Prefiltrado en pipelines de anotación: usar la clasificación de tres clases como etapa previa para enrutar teselas hacia anotadores humanos o modelos más grandes especializados por clase.
- Prototipado educativo y de investigación: al ser un ViT de 1,22 M de parámetros entrenado desde cero con código reproducible (`train.py`, `validate.py`, `test.py`), sirve como referencia para experimentos de clasificación remota con recursos académicos limitados.
- Clasificación de vegetación frente a zona construida en estudios de expansión urbana: la clase Built-up alcanza un F1 de 0,9863 en test, adecuada para seguimiento de crecimiento urbano en series temporales de imágenes.

## Benchmarks y rendimiento

Métricas de evaluación publicadas por el autor sobre el checkpoint `nanogeovit_best.pt`:

| Split | Muestras | Accuracy | Water (F1) | Vegetation (F1) | Built-up (F1) |
|---|---:|---:|---:|---:|---:|
| Validación | 4.900 | 94,78 % (4.644/4.900) | 0,9024 | 0,9553 | 0,9718 |
| Test | 2.450 | 96,20 % (2.357/2.450) | 0,9218 | 0,9681 | 0,9863 |

Detalle de precisión y recall en test:

| Clase | Support | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Water | 550 | 0,9447 | 0,9000 | 0,9218 |
| Vegetation | 1.350 | 0,9573 | 0,9793 | 0,9681 |
| Built-up | 550 | 0,9908 | 0,9818 | 0,9863 |

Eficiencia medida en parches 64x64x3 (batch=1, 200 iteraciones tras 20 de calentamiento):

| Métrica | Valor |
|---|---|
| Parámetros | 1.223.427 (1,22 M) |
| Tamaño del modelo (`model.safetensors`) | 4,67 MB |
| Latencia CPU (batch=1) | 3,31 ms |
| Latencia GPU (batch=1, RTX 4050) | 3,62 ms |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de clasificación de imágenes y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión de entrenamiento; cabe holgadamente en cualquier GPU, incluida la memoria compartida del sistema.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta mediciones en una RTX 4050. También funciona en GTX 1050, RTX 3060, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y en CPU: latencia de 3,31 ms en CPU y 3,62 ms en GPU (RTX 4050) con batch=1. La diferencia mínima indica que el cuello de botella es más el overhead que el cómputo.
- Opciones de despliegue: el modelo se carga con PyTorch mediante `PyTorchModelHubMixin`; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI. Puede exportarse a ONNX o TorchScript para servidores de inferencia de visión.
- Throughput estimado: con 3,3 ms por muestra en CPU, un núcleo podría procesar aproximadamente 300 imágenes por segundo en serie; el throughput real dependerá del batching y del preprocesamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGeoViT | 1,22 M | 64x64x3 (imagen) | 96,20 % accuracy en test (3 clases LULC) | MIT | Hugging Face Hub |
| ViT-Base (estándar) | ~86 M | 224x224x3 típica | No disponible para esta tarea específica | MIT / Apache según variante | Hugging Face Hub, timm |
| ResNet-18 | ~11,7 M | 224x224x3 típica | No disponible para esta tarea específica | BSD | torchvision, Hugging Face Hub |
| Modelos EuroSAT especializados (10 clases) | No disponible | 64x64x3 | No disponible | Variables | Hugging Face Hub |

La comparación directa con alternativas de la misma tarea no está documentada en la información proporcionada. La ventaja principal de NanoGeoViT frente a ViT-Base o ResNet-18 es su huella (1,22 M frente a 86 M y 11,7 M de parámetros, respectivamente) y su especialización en un problema de 3 clases con datos de EuroSAT; la contrapartida es que no está preparado para imágenes de mayor resolución ni para clasificación de las 10 clases originales.

## Limitaciones y advertencias

- Ámbito restringido: solo clasifica 3 clases LULC agregadas y solo admite entradas RGB de 64x64 píxeles. No está entrenado sobre las 10 clases originales de EuroSAT ni sobre la clase Highway (excluida explícitamente).
- Sesgo de desequilibrio de clases: Vegetation concentra el 55 % de las muestras (1.350 de 2.450 en test) frente al 22,4 % de Water y Built-up, lo que puede sesgar las predicciones hacia la clase mayoritaria en escenarios no representados.
- Desempeño desigual en Water: es la clase con peor recall (0,9000) y peor F1 (0,9218) en test, por lo que los errores se concentran principalmente en la detección de agua.
- Riesgo de sobreajuste al conjunto EuroSAT: el modelo se entrenó desde cero exclusivamente sobre EuroSAT, por lo que su generalización a otras resoluciones, sensores o regiones geográficas no está documentada.
- Entradas fuera de dominio: imágenes de más de 64x64 píxeles, con más de 3 canales (multiespectrales) o de otros sensores no son soportadas sin reentrenamiento.
- Licencia MIT permite uso comercial sin restricciones; no obstante, el autor no publica información sobre datos personales, sesgos geográficos ni robustez adversarial.
- Reproducibilidad: el autor documenta el código de entrenamiento y evaluación (`train.py`, `validate.py`, `test.py`), pero no se adjuntan los pesos en el repositorio del Hub más allá de `model.safetensors` y no se indican semillas aleatorias en la model card.
- Riesgo de error en producción: aunque la accuracy en test es del 96,20 %, los mapas LULC derivados deben tratarse como producto preliminar y validarse con datos de campo o con un segundo modelo independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivakumarinduri/nanogeovit
- Dataset EuroSAT (referenciado en la model card): https://huggingface.co/datasets/eurosat
- No se proporcionan otros enlaces (paper, blog, repositorio o demo) en la información disponible.
