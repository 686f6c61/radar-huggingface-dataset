# sdmlai/medivision

## Resumen

MediVision es una coleccion de clasificadores de imagen medica redistribuidos por sdmlai como pesos en formato safetensors para el paquete Python `medivision` (instalable con `pip install medivision`). Incluye modelos de clasificacion para radiografia de torax, resonancia magnetica cerebral, malaria, celulas sanguineas perifericas y COVID-19, todos ellos basados en redes convolucionales y vision transformers (ResNet, DenseNet, Swin) con cabeceras especificas por tarea.

El repositorio ocupa 1.1 GB y agrupa once variantes de pesos organizadas por dataset: `brain_mri`, `pbc`, `malaria`, `rsna_pneumonia`, `chestxray14` y `covid_radiography`. Cada dataset tiene un modelo por defecto y, en varios casos, alternativas para comparacion. La relevancia actual es limitada: se trata de pesos de investigacion sin validacion clinica, con 0 descargas y 0 likes en el momento de la consulta.

El autor advierte explicitamente que los modelos son solo para investigacion, no son dispositivos medicos y no estan validados en entorno clinico ni para diagnostico o tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet18, ResNet50, ResNet50-SE, DenseNet121) y Vision Transformer (Swin-Tiny, Swin-Base, SwinV2-Tiny) con cabeceras de clasificacion por tarea |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrada de imagen, salida de etiquetas de clase) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos son clasificadores de imagen supervisados sobre datasets medicos publicos. Las arquitecturas empleadas son ResNet18, ResNet50, ResNet50 con Squeeze-and-Excitation (SE), DenseNet121 y variantes Swin (Tiny, Base y SwinV2-Tiny). En el caso de `malaria_swinv2_tiny_v1`, solo se entrenó el clasificador con el backbone congelado de ImageNet. El resto de variantes fueron entrenadas sobre los datasets indicados, aunque la model card no detalla numero de tokens, composicion de datos, epocas ni uso de tecnicas de ajuste como RLHF o DPO (no aplicables en clasificacion).

Los datos de entrenamiento corresponden a datasets publicos: Brain tumour MRI slices (1.811 imagenes de test), Peripheral blood cells (2.565 imagenes), Malaria single red blood cells (4.134 imagenes), RSNA 2018 lung opacity (4.003 imagenes), NIH ChestX-ray14 (21.716 imagenes de validacion con otros pacientes) y COVID-19 Radiography Database. El autor advierte que los modelos se entrenaron sobre datasets con sus propios terminos de uso.

## Capacidades

- Clasificacion de imagenes medicas en etiquetas discretas segun el dataset seleccionado.
- `brain_mri`: clasifica glioma, meningioma, notumor y pituitary a partir de cortes 2D unicos.
- `pbc`: clasifica basofilos, eosinofilos, eritroblastos, ig, linfocitos, monocitos, neutrofilos y plaquetas a partir de una celula centrada por imagen.
- `malaria`: clasifica Parasitized frente a Uninfected a partir de una celula recortada (no un frotis completo).
- `rsna_pneumonia`: clasifica Lung Opacity, No Lung Opacity - Not Normal y Normal.
- `chestxray14`: produce puntuaciones para 14 hallazgos (Atelectasis, Cardiomegaly, Effusion, Infiltration, Mass, Nodule, Pneumonia, Pneumothorax, Consolidation, Edema, Emphysema, Fibrosis, Pleural_Thickening, Hernia).
- `covid_radiography`: clasifica COVID, Lung_Opacity, Normal y Viral Pneumonia.
- Uso mediante la API `Predictor(dataset=...).predict("imagen.png")` del paquete `medivision`.
- No dispone de generacion de texto, tool calling, capacidades de agente, multimodalidad conversacional ni modo de razonamiento.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: usar `brain_mri_resnet50_se_v1` como linea base sobre cortes 2D de MRI para comparar arquitecturas (ResNet50 con SE frente a ResNet50 sin SE) en experimentos academicos con el dataset Brain tumour MRI slices.
- Experimentos de clasificacion hematologica: aplicar `pbc_resnet18_se_v1` sobre imagenes de celulas sanguineas perifericas ya segmentadas y centradas, para tareas de prototipado en analisis de imagen citologica en laboratorio de investigacion.
- Deteccion de malaria en celulas individuales: usar `malaria_resnet50_v1` o `malaria_swinv2_tiny_v1` sobre recortes de globulos rojos para comparar CNN frente a transformer en un pipeline de investigacion.
- Analisis de radiografias de torax con multiples hallazgos: emplear `chestxray14_resnet50_v1` para ordenar imagenes por puntuacion de cada hallazgo y estudiar curvas ROC en datos propios, dado que los hallazgos raros raramente superan el umbral 0.5.
- Clasificacion de opacidad pulmonar en RSNA 2018: usar `rsna_densenet121_v1` como referencia para distinguir Lung Opacity, No Lung Opacity - Not Normal y Normal en un conjunto de validacion academico.
- Prototipado de clasificacion COVID-19: emplear `covid_swin_base_v1` o `covid_densenet121_v1` en experimentos exploratorios sobre la COVID-19 Radiography Database, teniendo en cuenta que las clases provienen de fuentes distintas y el modelo podria reconocer la fuente en lugar de la enfermedad.
- Benchmarking interno de arquitecturas: comparar DenseNet121, ResNet50, Swin-Tiny, Swin-Base y SwinV2-Tiny sobre los mismos datasets con fines de evaluacion metodologica.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Dataset | Modelo | Red | Metrica | Imagenes de evaluacion |
|---|---|---|---|---|
| Brain tumour MRI (`brain_mri`) | `brain_mri_resnet50_se_v1` | ResNet50-SE | Accuracy 98.8, macro-F1 98.8 | 1.811 |
| Brain tumour MRI (`brain_mri`) | `brain_mri_resnet50_v1` | ResNet50 | Accuracy 98.2, macro-F1 98.1 | 1.811 |
| Peripheral blood cells (`pbc`) | `pbc_resnet18_se_v1` | ResNet18-SE | Accuracy 96.8, macro-F1 96.6 | 2.565 |
| Malaria (`malaria`) | `malaria_resnet50_v1` | ResNet50 | Accuracy 96.7, macro-F1 96.7 | 4.134 |
| Malaria (`malaria`) | `malaria_swinv2_tiny_v1` | SwinV2-Tiny | Accuracy 95.6, macro-F1 95.6 | 4.134 |
| RSNA lung opacity (`rsna_pneumonia`) | `rsna_densenet121_v1` | DenseNet121 | Accuracy 72.4, macro-F1 71.4 | 4.003 |
| NIH ChestX-ray14 (`chestxray14`) | `chestxray14_resnet50_v1` | ResNet50 | Mean AUC 0.838 | 21.716 (otros pacientes) |
| NIH ChestX-ray14 (`chestxray14`) | `chestxray14_densenet121_v1` | DenseNet121 | Mean AUC 0.838 | 2.000 (posible solapamiento) |
| NIH ChestX-ray14 (`chestxray14`) | `chestxray14_swin_tiny_v1` | Swin-Tiny | Mean AUC 0.849 | 2.000 (posible solapamiento) |
| COVID-19 Radiography (`covid_radiography`) | `covid_swin_base_v1` | Swin-Base | Accuracy 95.3, macro-F1 95.5 | registro durante entrenamiento |
| COVID-19 Radiography (`covid_radiography`) | `covid_densenet121_v1` | DenseNet121 | Accuracy 95.1, macro-F1 95.3 | registro durante entrenamiento |

No se han publicado resultados de benchmarks comparativos con modelos externos en la informacion disponible.

## Requisitos de hardware

- No se proporcionan estimaciones de VRAM en la model card. El repositorio completo ocupa 1.1 GB, por lo que cada variante individual (ResNet18, ResNet50, DenseNet121, Swin-Tiny, Swin-Base, SwinV2-Tiny) es de tamano moderado y compatible con GPU de consumo; los modelos Swin-Base son los mas pesados del conjunto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tipo de arquitectura, cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia en precision completa de las variantes ResNet18 y ResNet50; Swin-Base puede requerir mas memoria segun el tamano de imagen.
- Cabe en tarjetas de consumo (por ejemplo, RTX 3060, RTX 4090) siempre que se disponga de la VRAM adecuada; no se especifican requisitos exactos.
- Opciones de despliegue: el paquete `medivision` (PyTorch) mediante `pip install medivision` y la API `Predictor`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediVision (`sdmlai/medivision`) | no disponible | no aplica (vision) | Ver tabla de benchmarks | no disponible | Hugging Face y PyPI |
| `xrayzoo/swin_tiny_chestxray14_v1` | no disponible | no aplica (vision) | Mismos pesos que `chestxray14_swin_tiny_v1` (mean AUC 0.849 segun MediVision) | no disponible | Hugging Face (referenciado en la model card) |
| Otras alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que `chestxray14_swin_tiny_v1` contiene los mismos pesos que `xrayzoo/swin_tiny_chestxray14_v1`.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion. No son dispositivos medicos, no estan validados en entorno clinico y no deben usarse para diagnostico ni tratamiento.
- Sesgos conocidos: todos los modelos se entrenaron sobre datasets publicos con condiciones propias; `pbc_resnet18_se_v1` proviene de un unico hospital y un unico analizador, lo que limita su generalizacion.
- Fugas de datos documentadas: en `malaria`, el split es por imagen, por lo que celulas del mismo paciente aparecen en entrenamiento y test. En `chestxray14_densenet121_v1` y `chestxray14_swin_tiny_v1` no se registro el split de entrenamiento, por lo que la puntuacion puede incluir imagenes de entrenamiento. En `covid_radiography` las imagenes de cada clase provienen de fuentes distintas, por lo que el modelo podria reconocer la fuente y no la enfermedad; ademas, la base contiene imagenes del reto RSNA, por lo que RSNA no es un test independiente.
- Umbrales: en `chestxray14`, los hallazgos raros raramente superan 0.5; se recomienda ordenar imagenes por puntuacion o elegir umbrales por hallazgo sobre datos propios.
- Etiquetas ruidosas: en `chestxray14` las etiquetas se extrajeron de informes mediante software y contienen errores.
- Puntuaciones optimistas o sin reevaluar: `chestxray14_resnet50_v1` eligio la epoca sobre las mismas imagenes de evaluacion; `covid_swin_base_v1` y `covid_densenet121_v1` tienen puntuaciones registradas durante entrenamiento sin medicion posterior.
- Alcance limitado: `brain_mri` solo distingue tres tipos de tumor y ausencia de tumor, ignorando otras enfermedades; `pbc_resnet18_se_v1` se entreno con un cuarto de las imagenes durante 15 epocas; en `rsna_densenet121_v1`, una opacidad no demuestra neumonia.
- `malaria_swinv2_tiny_v1` tiene el backbone congelado con pesos ImageNet y solo se entreno el clasificador.
- Riesgo de alucinacion: no aplica como tal al ser clasificacion, pero existe riesgo de falsos positivos y negativos en contextos clinicos por las limitaciones anteriores.
- Restricciones de licencia: no se especifica licencia del modelo; el autor advierte que los datasets de entrenamiento tienen sus propios terminos de uso, que deben revisarse antes de cualquier uso adicional.
- Entrada esperada: imagenes 2D unicas (cortes de MRI) o celulas recortadas, no frotis completos ni volumenes 3D.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sdmlai/medivision
- Paquete PyPI: https://pypi.org/project/medivision/
- Repositorio relacionado citado: `xrayzoo/swin_tiny_chestxray14_v1`
