# Yasir-Alazmi/skin-lesion-convnext-ensemble

## Resumen

`skin-lesion-convnext-ensemble` es un clasificador de imagenes de lesiones cutaneas desarrollado por Yasir-Alazmi, publicado en Hugging Face bajo licencia MIT. Se trata de un ensamblado de cuatro modelos ConvNeXt-S (variante `convnext_small.fb_in22k_ft_in1k_384` de `timm`) entrenados sobre el dataset HAM10000 con una particion agrupada por lesion (lesion-grouped split) para evitar fugas de datos entre entrenamiento y test. El pipeline declarado es `image-classification` y el modelo se distribuye tanto en pesos PyTorch (`.pt`) como en exportaciones ONNX (opset 17) para inferencia en CPU sin dependencia de PyTorch mediante ONNX Runtime.

El modelo resuelve la clasificacion automatica de lesiones dermatologicas en categorias del dataset HAM10000, con un esquema de inferencia que combina flip TTA, media de log-probabilidades entre los miembros del ensamblado y un sesgo logaritmico por clase definido en `ensemble_config.json`. Es relevante como referencia de investigacion reproducible para clasificacion medica de imagenes con particiones correctas, aunque el propio autor advierte que no es un dispositivo medico ni ha sido validado clinicamente. El tamano del repositorio es de 1,6 GB y no se declaran idiomas soportados (es un modelo de vision, no de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-S (4 miembros en ensamblado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dicts (`.pt`) y ONNX (opset 17) |
| Libreria | timm |
| Resolucion de entrada | 384 / 448 px |
| Numero de miembros | 4 |
| Tamano del repositorio | 1,6 GB |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo es un ensamblado de cuatro redes ConvNeXt-S, una arquitectura convolutional moderna que moderniza el diseno de ResNet incorporando bloques tipo transformer (convoluciones depthwise de kernel 7x7, LayerNorm y GELU). Cada miembro parte de los pesos preentrenados `convnext_small.fb_in22k_ft_in1k_384` de `timm`, es decir, preentrenamiento en ImageNet-22k seguido de fine-tuning en ImageNet-1k a 384 px. El entrenamiento se realiza sobre HAM10000 con una particion agrupada por lesion, lo que evita que imagenes de la misma lesion aparezcan simultaneamente en entrenamiento y test, un problema frecuente en datasets dermatologicos.

La inferencia combina flip TTA (test-time augmentation con volteo horizontal), promedio de log-probabilidades entre los cuatro miembros y un sesgo logaritmico por clase almacenado en `ensemble_config.json`. No se especifican en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de aumento de datos adicionales o funciones de perdida especificas (por ejemplo, ponderacion por clase). El autor indica que la version de 4 miembros es una build de servicio mas ligera y que sus salidas coinciden con el pipeline PyTorch en las imagenes de la demo.

## Capacidades

- Clasificacion de imagenes dermatologicas en las categorias del dataset HAM10000.
- Inferencia con flip TTA y ensamblado de cuatro miembros con promedio de log-probabilidades.
- Aplicacion de sesgo logaritmico por clase configurable mediante `ensemble_config.json`.
- Ejecucion en CPU sin PyTorch mediante las exportaciones ONNX y ONNX Runtime.
- Ejecucion en GPU/CPU con PyTorch mediante los state dicts `.pt`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Clasificacion de imagenes dermatologicas en investigacion: el modelo puede procesar imagenes de lesiones cutaneas y devolver la distribucion de probabilidad sobre las clases de HAM10000, sirviendo como linea base reproducible en estudios de clasificacion medica de imagenes.
- Inferencia en CPU en entornos sin GPU: las exportaciones ONNX (opset 17) permiten desplegar el ensamblado con ONNX Runtime en servidores sin acelerador, util en laboratorios con infraestructura limitada.
- Prototipado de pipelines de triaje asistido: el ensamblado con TTA y sesgo por clase puede integrarse en prototipos de investigacion para explorar la deteccion de melanoma, aunque sin uso clinico.
- Evaluacion comparativa de arquitecturas: al estar basado en ConvNeXt-S preentrenado en ImageNet-22k, sirve como referencia para comparar tecnicas de ensamblado, TTA y particiones agrupadas frente a otros enfoques.
- Reproduccion de experimentos: el codigo y los scripts de publicacion (`scripts/publish_model_card.py`, `results/final_r2_metrics.json`) permiten reproducir el pipeline de evaluacion y publicacion de la model card.
- Demo interactiva: el Space `tashkhees-skin-lesion` permite probar el modelo sobre imagenes de ejemplo y verificar la coincidencia entre la build ONNX y el pipeline PyTorch.
- Integracion en aplicaciones de investigacion con interfaz web: el formato ONNX facilita el despliegue en servicios ligeros de clasificacion de imagenes para demos academicas.

## Benchmarks y rendimiento

El autor advierte explicitamente que la version de 4 miembros no ha sido evaluada sobre el conjunto de test. Los resultados publicados corresponden al ensamblado de 5 miembros descrito en el repositorio de GitHub, evaluado sobre el test set agrupado por lesion (1.503 imagenes) con intervalos de confianza bootstrap por lesion al 95 %.

| Metrica | Valor (ensamblado de 5 miembros) |
|---|---|
| Balanced accuracy | 0,819 [0,783; 0,852] |
| Macro-F1 | 0,786 |
| Accuracy | 0,837 |
| Sensibilidad a melanoma | 0,720 [0,64; 0,80] |
| Tamano del test set | 1.503 imagenes |
| Metodo de IC | Bootstrap por lesion al 95 % |

El autor indica que se espera que la build de 4 miembros difiera de estas cifras. Ademas, las clases raras cuentan con solo 17-21 imagenes de test, por lo que sus metricas por clase son ruidosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Cada miembro ConvNeXt-S ronda los 50 millones de parametros, por lo que el ensamblado de 4 miembros en precision FP32 ocuparia aproximadamente 800 MB solo en pesos, mas activaciones; en FP16 o con cuantizacion la huella seria menor.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en FP16, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (via exportaciones `.onnx`, opset 17) para CPU sin PyTorch; PyTorch con `timm` para los state dicts `.pt`; el Space de Hugging Face como demo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros clasificadores ConvNeXt-S o Vision Transformer entrenados sobre HAM10000) que permitan una comparativa cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skin-lesion-convnext-ensemble | no disponible | no aplica | balanced accuracy 0,819 (5 miembros) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La version de 4 miembros publicada no ha sido evaluada sobre el conjunto de test; las metricas reportadas pertenecen al ensamblado de 5 miembros y no son directamente transferibles.
- Las clases raras tienen solo 17-21 imagenes de test, por lo que sus metricas por clase presentan alta varianza.
- El intervalo de confianza al 95 % de la sensibilidad a melanoma es [0,64; 0,80], lo que refleja incertidumbre considerable en la deteccion de la clase mas critica.
- El modelo es codigo de investigacion: no es un dispositivo medico y no ha sido validado clinicamente. No debe usarse para diagnostico ni decisiones clinicas.
- No se dispone de informacion sobre sesgos por tono de piel, edad, sexo u origen de los datos, lo que limita la generalizacion a poblaciones distintas de HAM10000.
- La licencia MIT permite uso comercial del codigo y los pesos, pero la advertencia de "research code only" y la ausencia de validacion clinica desaconsejan su uso en produccion sanitaria.
- No se especifican procesos de cuantizacion ni requisitos de hardware detallados, lo que dificulta planificar despliegues en produccion.
- El modelo no procesa texto ni tiene capacidades multilingues; cualquier integracion debe gestionar la parte textual por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Yasir-Alazmi/skin-lesion-convnext-ensemble
- Demo (Space): https://huggingface.co/spaces/Yasir-Alazmi/tashkhees-skin-lesion
- Repositorio GitHub: https://github.com/Yasir-Alazmi/skin-lesion-classification
