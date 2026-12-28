# shivainduri/nanogeovit

## Resumen

NanoGeoViT es un Vision Transformer compacto desarrollado por shivainduri para clasificacion de cobertura y uso del suelo (LULC) en imagenes satelitales RGB de 64x64 pixeles. Convierte el problema original de 10 clases de EuroSAT en una tarea de 3 clases: agua, vegetacion y superficie construida, excluyendo la clase Highway del conjunto original.

El modelo tiene 1.223.427 parametros totales, una profundidad de 6 bloques transformer, dimension de embedding de 128 y 4 cabezas de atencion. Se entrena desde cero sobre 17.150 parches de entrenamiento derivados de EuroSAT RGB, con divisiones de validacion (4.900) y test (2.450). Su relevancia radica en que ofrece un clasificador de teledeteccion extremadamente ligero (4,67 MB en fp32) con latencias de milisegundos en CPU, apto para despliegues en entornos con recursos limitados y para prototipado rapido de pipelines de analisis geoespacial.

El autor reporta una precision del 96,20 % en el split de test de 3 clases, aunque tambien advierte explicitamente de solapamiento entre los datos de preentrenamiento y los conjuntos de prueba de benchmarks adicionales de 10 clases, por lo que esas cifras no deben interpretarse como generalizacion libre de fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), 6 bloques, embedding 128, 4 cabezas, MLP ratio 4 con GELU, dropout 0.1, patch 8x8 |
| Parametros totales | 1.223.427 (1,22 M), incluye cabeza de 3 clases con 387 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de imagen 64x64x3; 64 parches + 1 token CLS) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (4,67 MB en fp32); checkpoint PyTorch .pt tambien mencionado |

## Arquitectura y entrenamiento

NanoGeoViT es un transformer de vision de 6 capas con dimension de embedding 128 y 4 cabezas de atencion. Divide la entrada de 64x64x3 en parches de 8x8, produciendo 64 parches mas un token CLS, y aplica un MLP con ratio 4 y activacion GELU, con dropout de 0.1. La cabeza de clasificacion emite 3 clases: Water (0), Vegetation (1) y Built-up (2), mapeadas desde las clases de EuroSAT (River y SeaLake a Water; AnnualCrop, PermanentCrop, Forest, HerbaceousVegetation y Pasture a Vegetation; Industrial y Residential a Built-up; Highway excluida).

El entrenamiento se realiza desde cero con AdamW (lr 3e-4, weight decay 1e-4), scheduler CosineAnnealingLR con T_max=20, 20 epocas y batch size 64. Las aumentaciones incluyen flip horizontal y vertical aleatorios, ColorJitter(0.1, 0.1, 0.1) y normalizacion con media 0.5 y desviacion 0.5. No se menciona RLHF/DPO ni preentrenamiento previo. El backbone consume 0,1695 GFLOPs por parche de 64x64x3 (contabilizando 1 MAC = 2 FLOPs).

## Capacidades

- Clasificacion de imagenes satelitales RGB de 64x64 en 3 categorias LULC: agua, vegetacion y superficie construida.
- Extraccion de caracteristicas con representacion CLS de 128 dimensiones, utilizable en sondas congeladas (kNN y regresion lineal) sobre tareas derivadas.
- Inferencia muy rapida: 3,31 ms en CPU (batch=1) y 3,62 ms en GPU RTX 4050 (batch=1).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de texto, audio o video.

## Casos de uso

- Clasificacion en lote de parches satelitales EuroSAT: el modelo acepta parches de 64x64 y devuelve una de tres etiquetas LULC; su bajo coste permite procesar miles de parches por segundo en GPU.
- Despliegue en dispositivos de borde o sin GPU: con 4,67 MB en fp32 y 3,31 ms de latencia en CPU, puede ejecutarse en Raspberry Pi o contenedores ligeros para monitorizacion ambiental basica.
- Prototipado rapido de pipelines geoespaciales: sirve como linea base de clasificacion antes de invertir en modelos de mayor tamano o en datasets propios etiquetados.
- Filtrado preliminar de imagenes: en un flujo de analisis territorial, puede descartar o priorizar parches de agua, vegetacion o suelo construido antes de un modelo mas caro.
- Extraccion de caracteristicas para tareas derivadas: las representaciones CLS de 128 dimensiones permiten entrenar sondas lineales o kNN sobre nuevos conjuntos sin reentrenar el backbone.
- Educacion y experimentacion con ViT: su arquitectura minima (6 bloques, 128 dimensiones) es adecuada para ensenar conceptos de transformers de vision con codigo PyTorch auto-contenido.
- Validacion de flujos de evaluacion: el repositorio incluye scripts de entrenamiento, validacion, test y generacion de montajes, utiles para verificar la reproducibilidad de resultados en entornos locales.

## Benchmarks y rendimiento

Resultados de la tarea LULC de 3 clases (test de 2.450 muestras): 96,20 % de exactitud (2357/2450). En validacion (4.900 muestras): 94,78 % (4644/4900).

Metricas por clase en test:

| Clase | Soporte | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Water | 550 | 0.9447 | 0.9000 | 0.9218 |
| Vegetation | 1,350 | 0.9573 | 0.9793 | 0.9681 |
| Built-up | 550 | 0.9908 | 0.9818 | 0.9863 |

Metricas por clase en validacion:

| Clase | Soporte | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Water | 1,100 | 0.9581 | 0.8527 | 0.9024 |
| Vegetation | 2,700 | 0.9342 | 0.9774 | 0.9553 |
| Built-up | 1,100 | 0.9735 | 0.9700 | 0.9718 |

Sondas de caracteristicas congeladas (10 clases, 16.200 train / 5.400 val / 5.400 test):

| Dataset | kNN-5 exactitud (IC 95 %) | Sonda lineal (IC 95 %) |
|---|---:|---:|
| eurosat | 0.8135 ([0.8016, 0.8254]) | 0.8448 ([0.8340, 0.8546]) |
| eurosat-spatial | 0.7278 ([0.7124, 0.7383]) | 0.7730 ([0.7618, 0.7854]) |

Estas cifras de 10 clases estan afectadas por solapamiento entre preentrenamiento y test: el autor reporta que 3.397/5.400 parches de test de eurosat (62,9 %) y 3.476/5.400 de eurosat-spatial (64,4 %) comparten nombre de fichero con el split de entrenamiento.

Eficiencia medida:

| Metrica | Valor | Notas |
|---|---:|---|
| Parametros totales | 1.223.427 (1,22 M) | Incluye cabeza de 3 clases (387 parametros) |
| Parametros de backbone | 1.223.040 (1,22 M) | Excluye la cabeza |
| FLOPs del backbone | 0,1695 GFLOPs | Por parche 64x64x3 |
| Tamano de pesos | 4,67 MB | fp32 en safetensors |
| Latencia CPU (batch=1) | 3,31 ms | 200 iteraciones, 20 de calentamiento |
| Latencia GPU (batch=1, RTX 4050) | 3,62 ms | 200 iteraciones, 20 de calentamiento |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita en la model card; dado el tamano de 4,67 MB en fp32, la huella de memoria es minima (por debajo de 100 MB incluyendo activaciones para batch pequeno).
- GPU recomendadas: cualquiera con soporte CUDA; el autor verifico con una RTX 4050. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: el repositorio proporciona PyTorch puro con carga via `NanoGeoViT.from_pretrained` y `model.safetensors`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision de este perfil).
- Latencia y throughput estimados: 3,31 ms en CPU y 3,62 ms en RTX 4050 para batch=1; el throughput no se reporta de forma explicita.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. El modelo es un clasificador ViT compacto especifico del dataset EuroSAT, y la model card no referencia alternativas como ViT-Base, ResNet-50 ni otros modelos de teledeteccion.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGeoViT | 1,22 M | 64x64 RGB | MIT | Hugging Face Hub (shivainduri/nanogeovit) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrada fija de 64x64 RGB: no acepta resoluciones superiores sin redimensionado ni imagenes multiespectrales distintas de 3 canales.
- Tarea restringida a 3 clases (agua, vegetacion, suelo construido); excluye la clase Highway de EuroSAT y no distingue tipos de cultivo o de zona edificada.
- Clase Water con recall mas bajo en validacion (0,8527) frente a las otras dos clases, lo que indica mayor confusion en cuerpos de agua.
- Fuga de datos en evaluaciones derivadas: la model card advierte que 62,9 % del test de eurosat y 64,4 % del test de eurosat-spatial comparten nombre de fichero con el split de entrenamiento, por lo que los resultados de 10 clases no son evidencia de generalizacion a ubicaciones no vistas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de falsos positivos o negativos al aplicar el modelo fuera de la distribucion de EuroSAT (otras regiones, sensores o epocas del ano).
- No se reportan sesgos culturales ni linguisticos; los sesgos potenciales son geograficos y dependen del muestreo de EuroSAT (mayoritariamente Europa).
- Licencia MIT permite uso comercial sin restricciones conocidas, pero el autor no ofrece garantias de rendimiento en produccion.
- Metadatos del Hub: el codigo de ejemplo de la model card usa `shivakumarinduri/nanogeovit`, mientras que el ID publicado en el Hub es `shivainduri/nanogeovit`; conviene verificar el ID correcto al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivainduri/nanogeovit
- Dataset EuroSAT (referenciado en la model card): https://www.tensorflow.org/datasets/catalog/eurosat
- Dataset alterno mencionado (Kaggle): apollo2506/eurosat-dataset
- Repositorio y scripts asociados (model.py, dataset.py, train.py, validate.py, test.py, map.py, push_to_hf.py): referenciados en la model card, sin URL publica indicada.
