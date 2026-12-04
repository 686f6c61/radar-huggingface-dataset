# Rithvik762/medmamba

## Resumen

MedMamba-T es una coleccion de checkpoints de PyTorch del modelo MedMamba-T, un clasificador de imagenes medicas basado en Vision Mamba (state-space model) descrito en el articulo "MedMamba: Vision Mamba for Medical Image Classification" (Yue y Li, 2024). El repositorio, publicado por el usuario Rithvik762, redistribuye 16 pesos entrenados de forma independiente, uno por cada conjunto de datos medico (BloodMNIST, DermaMNIST, OCTMNIST, OrganAMNIST, entre otros), en lugar de ofrecer un unico modelo generalista.

Cada checkpoint contiene aproximadamente 14,5 millones de parametros y ocupa unos 58 MB, con una cabeza de clasificacion lineal ajustada al numero de clases de su dataset correspondiente (de 2 a 11 clases). La arquitectura subyacente es un VSSM (Visual State Space Model) con patch size 4, profundidades de etapa [2, 2, 4, 2] y anchuras [96, 192, 384, 768], que sustituye la atencion cuadratica de los transformers por un mecanismo de espacio de estados selectivo de coste lineal.

El interes de esta publicacion es practico: agrupa en un solo repositorio los pesos de 16 tareas de imagen medica listos para cargar con `torch.load`, algo que el repositorio original de MedMamba no ofrece de forma empaquetada. No obstante, se trata de checkpoints de investigacion sin validacion clinica, con una licencia sin especificar y un rendimiento muy desigual entre datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Mamba (VSSM, state-space model selectivo) |
| Parametros totales | ~14,5 M por checkpoint |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 224x224) |
| Tipos de cuantizacion | no disponible (solo pesos `.pth` en fp32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | other / unspecified (el repositorio upstream no declara licencia) |
| Formato de pesos | `.pth` (state_dict de PyTorch) |

## Arquitectura y entrenamiento

MedMamba-T sigue la configuracion por defecto `VSSM` del repositorio oficial: patch embedding de tamano 4 sobre 3 canales de entrada, cuatro etapas con profundidades [2, 2, 4, 2] y anchuras [96, 192, 384, 768], `d_state=16` y `drop_path_rate=0.1`. La cabeza es una capa lineal de 768 a `num_classes`. El bloque central es un SSM selectivo (herencia de Mamba) que modela dependencias de largo alcance con complejidad lineal respecto al numero de tokens, en lugar de la atencion cuadratica de un ViT.

El entrenamiento se realizo de forma independiente para cada uno de los 16 datasets, con recetas derivadas del script oficial de MedMamba y carga de datos mediante `torchvision.datasets.ImageFolder`. El repositorio no documenta el numero de tokens, la composicion del dataset ni si hubo aumento de datos, RLHF o tecnicas de regularizacion adicionales mas alla del `drop_path`. Las cifras de precision y epoca que acompanan a cada checkpoint provienen del propio nombre de fichero (`model-<epoch>-<accuracy>`) y no han sido re-evaluadas de forma independiente.

## Capacidades

- Clasificacion de imagenes medicas en 16 dominios: microscopia de sangre, ecografia mamaria, radiografia de torax, ecografia cervical, dermatoscopia, ecografia fetal, endoscopia gastrointestinal, OCT retiniano, CT abdominal (axial, coronal y sagital), otoscopia, fotografia de lesiones cutaneas con movil, patologia de colon, radiografia de neumonia y fondo de ojo.
- Salida de probabilidades sobre un numero fijo de clases por modelo (2 a 11 segun el dataset).
- Inferencia sobre imagenes RGB de 224x224 normalizadas con media y desviacion 0,5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la entrada de imagen.

## Casos de uso

- Triaje de radiografias de torax: el checkpoint CPN X-ray clasifica en COVID, neumonia o normal con una precision reportada del 97,13%, util como filtro previo en un pipeline de revision radiologica.
- Deteccion de neumonia en radiografia simple: el modelo PneumoniaMNIST (89,90% de precision) puede integrarse en un sistema de alerta temprana para priorizar estudios en servicios de urgencias.
- Analisis de frotis sanguineos: el checkpoint BloodMNIST (97,78%) permite clasificar celulas sanguineas en 8 categorias para automatizar el conteo diferencial en laboratorios de hematologia.
- Segmentacion de organos en CT abdominal: los tres checkpoints OrganAMNIST, OrganCMNIST y OrganSMNIST (95,23%, 93,50% y 82,92%) permiten etiquetar cortes axiales, coronales y sagitales en estudios de imagen abdominal.
- Cribado de retinopatia mediante OCT: el modelo OCTMNIST (92,80%) clasifica tomografias de coherencia optica en 4 categorias, adecuado para pre-seleccionar casos sospechosos antes de la lectura del especialista.
- Clasificacion de lesiones dermatologicas: el checkpoint DermaMNIST (77,86%) sirve como apoyo en dermatoscopia, aunque su precision limita su uso a entornos de investigacion.
- Analisis de endoscopia digestiva: el modelo Kvasir (78,83%) clasifica 8 hallazgos en imagenes de endoscopia gastrointestinal para tareas de anotacion asistida.
- Investigacion comparativa de arquitecturas: al ser checkpoints de un VSSM, permiten reproducir experimentos frente a CNN y ViT en las mismas particiones de MedMNIST.

## Benchmarks y rendimiento

Resultados reportados por el autor (extraidos del nombre de fichero, sin re-evaluacion independiente):

| Dataset | Modalidad | Clases | Precision | Epoca |
|---|---|---:|---:|---:|
| BloodMNIST | Microscopia sanguinea | 8 | 97,78% | 68 |
| CPN X-ray | Radiografia de torax | 3 | 97,13% | 75 |
| PathMNIST | Patologia de colon | 9 | 95,25% | 3 |
| OrganAMNIST | CT abdominal axial | 11 | 95,23% | 12 |
| Fetal-Planes-DB | Ecografia fetal | 6 | 93,97% | 88 |
| OrganCMNIST | CT abdominal coronal | 11 | 93,50% | 26 |
| OCTMNIST | OCT retiniano | 4 | 92,80% | 19 |
| PneumoniaMNIST | Radiografia de torax | 2 | 89,90% | 62 |
| Otoscopy2024 | Otoscopia | 9 | 89,46% | 98 |
| Cervical-US | Ecografia cervical | 4 | 86,22% | 54 |
| BreastMNIST | Ecografia mamaria | 2 | 85,26% | 63 |
| OrganSMNIST | CT abdominal sagital | 11 | 82,92% | 24 |
| Kvasir | Endoscopia GI | 8 | 78,83% | 38 |
| DermaMNIST | Dermatoscopia | 7 | 77,86% | 85 |
| PAD-UFES-20 | Lesiones cutaneas con movil | 6 | 58,81% | 13 |
| RetinaMNIST | Fondo de ojo | 5 | 54,25% | 20 |

No se han publicado en la informacion disponible comparaciones con otros modelos en los mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un checkpoint de 14,5 M de parametros; en la practica el cuello de botella es el entorno CUDA, no la memoria.
- Requiere Linux con GPU NVIDIA y los paquetes `mamba_ssm` y `causal_conv1d` compilados contra la version de CUDA y PyTorch instalada.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, desde una T4 o RTX 3060 en adelante; A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en cualquier RTX con al menos 4 GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` + `model.eval()`); no hay pesos GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMamba-T (este) | ~14,5 M | Vision Mamba (SSM) | Imagen 224x224 | unspecified | Hugging Face, 16 checkpoints |
| ResNet-50 (baseline MedMNIST) | ~25,6 M | CNN | Imagen 224x224 | BSD-3 | Amplia, via torchvision |
| ViT-B/16 (baseline) | ~86 M | Transformer | Imagen 224x224 | Apache 2.0 | Amplia, via timm |
| VMamba-T (upstream) | ~30 M | Vision Mamba | Imagen 224x224 | Apache 2.0 | GitHub oficial |

La comparativa con ResNet-50 y ViT-B/16 es cualitativa: la informacion disponible no incluye resultados de estos modelos en los mismos datasets, por lo que no se pueden contrastar cifras de precision de forma directa.

## Limitaciones y advertencias

- Checkpoints de investigacion: no estan validados para uso clinico y no deben emplearse para diagnostico.
- La precision varia mucho entre datasets; los modelos de RetinaMNIST (54,25%) y PAD-UFES-20 (58,81%) son claramente debiles y no son fiables ni siquiera en su propio dominio.
- Cada modelo solo conoce las clases de su dataset y no esta calibrado para imagenes de otras fuentes, modalidades o distribuciones.
- El orden de las clases sigue el orden alfabetico de `ImageFolder`; un desajuste en el mapeo produce predicciones silenciosamente incorrectas.
- La licencia del repositorio upstream no esta declarada y la de este repositorio figura como "unspecified"; antes de reutilizar los pesos hay que verificar las condiciones de cada dataset (MedMNIST es CC BY 4.0, pero otros como PAD-UFES-20 o Kvasir tienen terminos propios).
- Las cifras de precision y epoca proceden del nombre de fichero y no han sido verificadas de forma independiente; pueden no coincidir con una evaluacion limpia.
- Dependencia fragil de `mamba_ssm` y `causal_conv1d`, que requieren compilacion especifica y complican el despliegue en entornos no Linux o sin GPU.
- Riesgo de sesgo por dataset: la composicion demografica y de equipos de imagen de cada corpus condiciona la generalizacion del modelo.
- No hay garantia de mantenimiento ni soporte por parte del autor del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rithvik762/medmamba
- Articulo MedMamba (arXiv): https://arxiv.org/abs/2403.03849
- Codigo oficial de MedMamba: https://github.com/YubiaoYue/MedMamba
- Instrucciones de instalacion de MedMamba: https://github.com/YubiaoYue/MedMamba#installation
- MedMNIST (datasets): https://medmnist.com
