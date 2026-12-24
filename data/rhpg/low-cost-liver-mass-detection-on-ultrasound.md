# rhpg/low-cost-liver-mass-detection-on-ultrasound

## Resumen

Este repositorio contiene los checkpoints de una red nnU-Net entrenada para la deteccion de masas hepaticas en imagenes de ecografia (ultrasonido) abdominal. Lo publica el autor rhpg (R. Price-Gauger) como material suplementario del estudio *Low-cost liver mass detection on ultrasound: a deep-learning efficiency study*, y no es un modelo de lenguaje: es un modelo de segmentacion de imagenes medicas. El repo incluye 40 checkpoints finales (8 configuraciones de experimento x 5 folds) y 140 checkpoints intermedios, y ocupa unos 66,7 GB.

El modelo aborda un problema de salud publica: la deteccion de lesiones focales en el higado mediante ecografia, una modalidad barata y accesible pero con alta variabilidad interobservador. El estudio evalua de forma sistematica la eficiencia de entrenamiento (epocas), la eficiencia de datos (tamanos de pool de 74 a 588 imagenes), la ablacion de aumento de brillo y la ablacion de ruido gaussiano. Es relevante ahora porque apunta a un escenario de recursos limitados: que rendimiento se obtiene con pocos datos, pocas epocas o imagenes de baja calidad.

Los pesos estan en formato PyTorch (`.pth`), junto con los ficheros `plans.json` y `dataset.json` necesarios para ejecutar la inferencia con la libreria nnU-Net v2. La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (U-Net 3D completamente convolucional con configuracion automatica de preprocesado, parche y aumentos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen; el "contexto" es el parche de entrada configurado en `plans.json`) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pth`: `checkpoint_final.pth` y `checkpoint_epoch<N>.pth`) + `plans.json`, `dataset.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La base es nnU-Net v2, el framework de segmentacion medica auto-configurante. A partir de los datos y del mosaico metaclinico, nnU-Net fija automaticamente la configuracion de red (profundidad, canales por nivel, tamano de parche y normalizacion) y el esquema de data augmentation. El autor proporciona trainers personalizados en `experiments/<experimento>/custom_trainers`, con una variable de entorno `DATA_EFFICIENCY_EPOCHS=150` para los experimentos 02 a 04.

El entrenamiento se organiza en cuatro experimentos y ocho configuraciones, cada una con validacion cruzada de 5 folds (0-4):

| Carpeta | Experimento | Pool de entrenamiento | Epocas |
|---|---|---:|---:|
| `01_training_efficiency/588` | 01 - Eficiencia de entrenamiento | 588 | 1.000 |
| `02_data_efficiency/074` | 02 - Eficiencia de datos | 74 | 150 |
| `02_data_efficiency/147` | 02 - Eficiencia de datos | 147 | 150 |
| `02_data_efficiency/294` | 02 - Eficiencia de datos | 294 | 150 |
| `02_data_efficiency/588` | 02 - Eficiencia de datos | 588 | 150 |
| `03_augmentation_ablation/074` | 03 - Ablacion de aumento de brillo | 74 | 150 |
| `03_augmentation_ablation/588` | 03 - Ablacion de aumento de brillo | 588 | 150 |
| `04_gaussian_noise_ablation/588` | 04 - Ablacion de ruido gaussiano | 588 | 150 |

Ademas se conservan checkpoints intermedios (hitos) sin annealing completo del learning rate: en el experimento 01, en las epocas 25, 50, 75, 100, 150, 300, 500 y 750 (40 ficheros); en el experimento 02, en las epocas 5, 25, 75, 100 y 125 (100 ficheros). La entrada debe ser PNG en escala de grises de 8 bits con un solo canal y nombrada `<case_id>_0000.png`.

## Capacidades

- Segmentacion binaria de masas hepaticas en ecografia abdominal mediante nnU-Net, con salida de mascara por pixel.
- Inferencia por fold individual (`-f 0`) o por ensemble de los cinco folds promediando logits (`-f 0 1 2 3 4`).
- Evaluacion del efecto de la cantidad de datos (74, 147, 294 y 588 imagenes en el pool previo al split de folds).
- Evaluacion del efecto del numero de epocas de entrenamiento (hitos de 5 a 1000 epocas).
- Ablaciones de robustez frente a variaciones de brillo y ruido gaussiano en la imagen de entrada.
- Filtrado de falsos positivos post-inferencia mediante un suelo de ruido documentado (elimina componentes 8-conectados menores que `int(0.0003 * area en pixeles)`).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- **Triaje de ecografias en entornos con pocos recursos**: un modelo entrenado con pools pequenos (74-294 imagenes) permite desplegar deteccion de masas donde no hay datasets etiquetados grandes, siempre que se acepte la perdida de rendimiento frente al modelo de 588 imagenes.
- **Revision asistida en radiologia**: la version de 588 imagenes y 1000 epocas puede usarse como segunda lectura que propone regiones candidatas antes de la interpretacion del especialista, reduciendo el coste de la doble lectura.
- **Sistemas de deteccion en clinicas de atencion primaria**: al ser un U-Net de segmentacion y no un modelo multimodal, los requisitos de inferencia son modestos y permite despliegue en hardware de gama media con el entorno nnU-Net.
- **Investigacion en eficiencia de datos**: el conjunto de 140 checkpoints intermedios permite trazar curvas de rendimiento frente a epocas y estudio de convergencia en tareas de segmentacion con datos limitados.
- **Auditoria de robustez a calidad de imagen**: las configuraciones de ablacion de ruido gaussiano y de aumento de brillo sirven para estimar degradacion de rendimiento cuando la ecografia proviene de equipos o entornos con baja calidad.
- **Evaluacion de ensembles**: las predicciones de los 5 folds pueden promediarse por logits, lo que es habitual en nnU-Net para reducir la varianza y servira como referencia en experimentos de ensamblado.
- **Pipeline de validacion de modelos medicos**: el repositorio incluye un script de verificacion de integridad (`SHA256SUMS`) y comandos de descarga parcial, lo que facilita integrar solo los checkpoints finales en un pipeline de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas numericas de metricas (Dice, sensibilidad, especificidad, AUC o mAP) ni comparativas con otros metodos; remite al articulo del estudio y al repositorio de GitHub para la evaluacion.

## Requisitos de hardware

- **VRAM estimada**: no disponible; depende de la configuracion de red derivada por nnU-Net y del tamano de parche fijado en `plans.json`, que no se publica en la model card.
- **GPU recomendadas**: no especificadas. En la practica, nnU-Net v2 en 2D/3D se ejecuta tipicamente en GPU de gama media o alta (RTX 3090/4090, A100, H100), siendo las A100/H100 las habituales para entrenamiento con pools de 588 imagenes y 1000 epocas.
- **GPU de consumo**: sin datos concretos. Al ser un U-Net convolucional (no un modelo de lenguaje de miles de millones de parametros), es plausible que el conjunto completo quepa en GPUs de consumo, pero no hay confirmacion en la informacion disponible.
- **Almacenamiento**: el repositorio completo ocupa unos 66,7 GB; solo los checkpoints finales y los JSON se pueden descargar mediante `hf download --include "*/checkpoint_final.pth" --include "*.json" --include SHA256SUMS`.
- **Opciones de despliegue**: inferencia con `nnUNetv2_predict_from_modelfolder`, que requiere `plans.json`, `dataset.json` y el directorio de fold correspondiente. No se documentan exportaciones ONNX, TorchScript, vLLM, llama.cpp ni Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numericos de otros modelos en la informacion proporcionada. A modo cualitativo, las alternativas de la misma categoria (segmentacion de higado o de lesiones hepaticas en ecografia con U-Net o nnU-Net) no se comparan en la model card; el estudio se centra en eficiencia de datos y de entrenamiento dentro del mismo framework.

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rhpg/low-cost-liver-mass-detection-on-ultrasound | nnU-Net (U-Net) | no disponible | no aplica | no publicado en la model card | CC-BY-4.0 | Hugging Face, 66,7 GB |
| Alternativas nnU-Net de segmentacion hepatica | nnU-Net | no disponible | no aplica | no disponible | variable | no disponible |
| U-Net / Attention U-Net de la literatura | U-Net | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- **Entrada muy restringida**: solo admite PNG en escala de grises de 8 bits, de un unico canal y con el nomrbe `<case_id>_0000.png`. Cualquier otro formato o imagen RGB requiere conversion previa.
- **Postprocesado obligatorio**: la model card advierte explicitamente de que las mascaras en bruto de nnU-Net no reproducen las metricas publicadas; hay que aplicar el filtro de suelo de ruido (`int(0.0003 * area en pixeles)`) para eliminar componentes pequenos.
- **Checkpoints intermedios sin annealing**: los checkpoints de hito no tienen el learning rate completamente decaido, por lo que su rendimiento no es representativo del modelo final.
- **Sesgo de dominio**: el entrenamiento se hace sobre un pool maximo de 588 imagenes; el modelo puede degradarse con equipos de ultrasonido, protocolos de adquisicion o poblaciones distintas de las del estudio.
- **Riesgo de falsos positivos y negativos**: al ser segmentacion sobre ecografia, los artefactos, el ruido de speckle y las sombras acusticas pueden generar detecciones espurias; el filtro de ruido mitiga parcialmente el problema.
- **Uso clinico**: es un modelo de investigacion; no se documenta validacion prospectiva, registro sanitario ni aprobacion regulatoria. No debe usarse como diagnostico autonomo.
- **Licencia CC-BY-4.0**: permite uso comercial y derivados con atribucion, pero hay que citar la obra segun la cita indicada (Zenodo, DOI 10.5281/zenodo.25031487).
- **Versionado y trazabilidad**: el repo incluye `SHA256SUMS`; conviene verificar la integridad de los ficheros tras la descarga, dado el tamano del conjunto.
- **Sin informacion de cuantizacion ni despliegue ligero**: no hay checkpoints ONNX, TorchScript ni versiones cuantizadas, lo que limita el despliegue en dispositivos sin soporte de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/rhpg/low-cost-liver-mass-detection-on-ultrasound
- Repositorio GitHub (codigo de entrenamiento): https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound
- Script de filtro de suelo de ruido: https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound/blob/release_v1.0/analysis/predictions_dataset/build_predictions_dataset.py#L168-L178
- Cita / dataset en Zenodo: https://doi.org/10.5281/zenodo.25031487
