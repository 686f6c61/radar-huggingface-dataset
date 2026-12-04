# yahiaelgayarrr/brain-tumor-mri

## Resumen

`yahiaelgayarrr/brain-tumor-mri` es un paquete de pesos congelados (frozen weights) para un proyecto de vision medica centrado en la clasificacion y segmentacion de tumores cerebrales a partir de una unica imagen 2D de resonancia magnetica T1 con contraste. Lo publica el usuario `yahiaelgayarrr` como material de un proyecto de estudiante, con evaluacion disenada para evitar fuga de datos (leakage-aware). No es un modelo de lenguaje ni un transformer de proposito general: son tres checkpoints de PyTorch (un clasificador ResNet50, un clasificador de plano y un segmentador U-Net) junto con sus ficheros de configuracion y calibracion.

El modelo resuelve tres tareas sobre la misma imagen: clasificar la presencia y tipo de tumor (glioma, meningioma, pituitary o sin tumor), determinar el plano de adquisicion (axial, coronal o sagittal) y segmentar la mascara del tumor. Es relevante como caso de estudio metodologico: la model card documenta explicitamente el efecto de la fuga de datos en el conjunto de test oficial (56,6 % de imagenes con casi-duplicados en entrenamiento) y reporta resultados tanto en ese test como en un test interno agrupado y en subconjuntos limpios, lo que permite evaluar la robustez real del modelo.

Los pesos son checkpoints para el codigo de inferencia propio del proyecto, no un modelo `transformers`, por lo que no hay widget alojado. El repositorio ocupa 0,2 GB y la licencia es CC BY 4.0. El autor declara de forma explicita que es un prototipo de investigacion y educacion, no un dispositivo medico, y que no debe usarse para diagnostico ni decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres redes: clasificador ResNet50 (P3-CLS-006), clasificador de plano (P3-PLN-002) y segmentador U-Net (P4-SEG-005) |
| Parametros totales | No disponible (pesos: clasificador ~94,4 MB, plano ~16,3 MB, segmentador ~97,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de una imagen 2D) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16, formato `.pt` de PyTorch) |
| Idiomas soportados | No aplica (modelo de imagen; sin capacidades de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con `config.yaml`, `calibration.json` y `threshold.json` |

## Arquitectura y entrenamiento

El paquete agrupa tres modelos independientes que operan sobre una unica imagen 2D de RM T1 con contraste. El clasificador principal (P3-CLS-006) es una ResNet50 inicializada con pesos preentrenados de ImageNet, con temperatura de escalado (temperature scaling) y una regla de decision calibrada. El clasificador de plano (P3-PLN-002) predice el plano de adquisicion (axial, coronal o sagittal), y el segmentador (P4-SEG-005) es una U-Net que produce la mascara del tumor con ajustes de post-procesado.

El entrenamiento se realizo sobre el split de desarrollo del conjunto de entrenamiento de BRISC 2025, con validacion cruzada agrupada de 5 pliegues: los modelos se entrenaron con todos los pliegues excepto el de seleccion. No se usaron para entrenar las imagenes del test interno, del test oficial, los conflictos de etiqueta ni las imagenes de TC confirmadas visualmente. Las backbone partes de pesos preentrenados de ImageNet. Los resultados se calcularon en GPU en bfloat16, y la model card advierte que imagenes limite pueden dar una respuesta distinta en CPU. No se documentan tecnicas como RLHF, DPO ni decodificacion especulativa, por no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de presencia y tipo de tumor en cuatro clases: glioma, meningioma, pituitary o sin tumor, con regla de decision calibrada.
- Clasificacion del plano de adquisicion de la imagen (axial, coronal o sagittal), con exactitud reportada de 0,9990 en el test interno.
- Segmentacion de la mascara tumoral por imagen mediante U-Net, con post-procesado configurable.
- Estimacion de localizacion del tumor (lado izquierdo/derecho) sujeta a la convencion de visualizacion radiologica.
- Generacion de mapas de saliencia tipo Grad-CAM para interpretabilidad (segun la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro.
- No dispone de modo de pensamiento (thinking mode), vision generativa, audio ni generacion de texto.

## Casos de uso

- Estudio metodologico de fuga de datos en vision medica: el paquete incluye resultados comparados entre test interno, test oficial con casi-duplicados y subconjuntos limpios, lo que permite usarlo como ejemplo docente de como la fuga de datos infla metricas y de como disenar una evaluacion agrupada.
- Docencia en clasificacion de imagenes medicas: el clasificador ResNet50 con calibracion y umbral permite explicar en clase el efecto de la temperatura de escalado y de las reglas de decision sobre la sensibilidad y especificidad.
- Practicas de segmentacion con U-Net: el segmentador y su configuracion de post-procesado sirven para comparar Dice e IoU en subconjuntos limpios frente a subconjuntos con duplicados.
- Evaluacion de robustez ante rotaciones y cambios de orientacion: la model card documenta que un giro de 90 grados convirtio 77 de 624 imagenes tumorales en "sin tumor", lo que lo hace util para experimentos controlados de aumento de datos y test-time augmentation.
- Analisis de sesgos por resolucion: la sonda basada solo en el tamano original de la imagen alcanza un macro-F1 de 0,5292, lo que permite estudiar atajos espurios (shortcut learning) en pipelines de clasificacion.
- Reproducibilidad de un proyecto de estudiante: los checksums SHA-256 de cada fichero permiten verificar la integridad de los pesos y reproducir las tablas de resultados reportadas.
- Prototipado de interfaz de investigacion (no clinica): integracion en cuadernos o demos internas que muestren clasificacion, plano y mascara sobre una unica imagen T1-CE, siempre con la advertencia de que no es un dispositivo medico.

## Benchmarks y rendimiento

Clasificador, regla de decision primaria (fracciones; intervalos de confianza del 95 % por cluster-bootstrap):

| Conjunto de evaluacion | macro-F1 | Balanced accuracy | Accuracy | Sensibilidad tumoral | Especificidad tumoral |
|---|---|---|---|---|---|
| internal_test (principal, D-018) | 0,9712 [0,9582; 0,9831] | 0,9714 [0,9586; 0,9831] | 0,9704 [0,9569; 0,9829] | 0,9974 [0,9932; 1,0000] | 0,9950 [0,9839; 1,0000] |
| official (comparable con paper, afectado por fuga: 56,6 % casi-duplicados) | 0,9702 [0,9579; 0,9812] | 0,9692 [0,9559; 0,9811] | 0,9690 [0,9564; 0,9808] | 0,9965 [0,9918; 1,0000] | 0,9714 [0,9346; 1,0000] |
| clean_t1 (analisis de sensibilidad) | 0,9282 [0,8809; 0,9636] | 0,9374 [0,8847; 0,9797] | 0,9693 [0,9499; 0,9858] | 0,9966 [0,9884; 1,0000] | 1,0000 [1,0000; 1,0000] |
| clean_t2 (analisis de sensibilidad) | 0,9003 [0,8357; 0,9557] | 0,9212 [0,8613; 0,9748] | 0,9558 [0,9298; 0,9797] | 0,9947 [0,9835; 1,0000] | 1,0000 [1,0000; 1,0000] |

Segmentacion (por imagen, solo primer plano, imagenes con tumor):

| Conjunto de evaluacion | Imagenes con tumor | Dice medio | Dice mediana | IoU medio | Imagenes sin tumor con mascara falsa |
|---|---|---|---|---|---|
| internal_test (principal, D-018) | 779 | 0,8611 [0,8427; 0,8757] | 0,9179 [0,9097; 0,9264] | 0,7835 [0,7634; 0,7997] | 2 / 200 |
| official (comparable con paper, afectado por fuga) | 860 | 0,8534 [0,8394; 0,8659] | 0,9249 [0,9185; 0,9306] | 0,7798 [0,7645; 0,7942] | 1 / 140 |
| clean_t1 (analisis de sensibilidad) | 290 | 0,7596 [0,7281; 0,7913] | 0,8683 [0,8429; 0,8865] | 0,6690 [0,6361; 0,7017] | 0 / 134 |
| clean_t2 (analisis de sensibilidad) | 189 | 0,7436 [0,7001; 0,7854] | 0,8536 [0,8301; 0,8779] | 0,6514 [0,6100; 0,6942] | 0 / 105 |

Clasificador de plano: exactitud 0,9990 [0,9967; 1,0000] en el test interno. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el segmentador (~97,9 MB de pesos) y el clasificador (~94,4 MB) son ligeros; en bfloat16 caben holgadamente en cualquier GPU consumer, con un consumo tipico por debajo de 1-2 GB incluyendo activaciones para una imagen 2D.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (RTX 30xx/40xx, A100, H100). El autor reporta resultados calculados en GPU en bfloat16.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien es viable en CPU, aunque la model card advierte que imagenes limite pueden dar una respuesta distinta en CPU.
- Opciones de despliegue: al ser checkpoints `.pt` para codigo de inferencia propio, requiere cargar los pesos con PyTorch y el codigo del proyecto; no es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI (herramientas para modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado comparaciones con otros modelos en la informacion disponible. Como referencia de categoria, el modelo se situa en la linea de clasificadores ResNet y segmentadores U-Net aplicados a imagen medica, pero no se dispone de datos de rendimiento de alternativas comparables en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brain-tumor-mri (este) | No disponible (pesos ~94 MB + ~16 MB + ~98 MB) | No aplica | macro-F1 0,9712 (test interno) | CC BY 4.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un dispositivo medico: prototipo de investigacion y educacion; no debe usarse para diagnostico, tratamiento, triaje ni atencion a personas reales. No fue validado externamente.
- Sesgo de orientacion: el clasificador usa la orientacion de la imagen como pista (muchas imagenes sin tumor en coronal y sagittal estan rotadas o invertidas). Un giro de 90 grados en el sentido horario convirtio 77 de 624 imagenes tumorales en "sin tumor" en validacion.
- Sesgo de resolucion: el tamano original de la imagen difiere entre clases; una sonda basada solo en ese tamano alcanza macro-F1 0,5292 en el test interno.
- Contaminacion del dataset: BRISC, descrito como RM, contiene 67 imagenes de TC confirmadas visualmente, en su mayoria etiquetadas como sin tumor; se excluyeron, pero evidencian pistas de origen en los datos.
- Persisten imagenes sospechosas de no ser T1-CE (tipo FLAIR), en su mayoria sin tumor.
- Localizacion lateral: la izquierda de la imagen es la derecha del paciente solo si se sigue la convencion radiologica; no verificable desde los pixeles y el dataset contiene copias espejadas.
- Solo una imagen 2D T1 con contraste; sin identificadores de paciente, por lo que no puede descartarse fuga a nivel de paciente.
- Rendimiento inferior en los subconjuntos limpios, especialmente en segmentacion de glioma (Dice medio 0,7596 en clean_t1 y 0,7436 en clean_t2).
- Resultados calculados en GPU en bfloat16; en CPU las imagenes limite pueden cambiar de respuesta.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero dada la naturaleza del modelo y sus advertencias, no es adecuado para produccion clinica.

## Enlaces

- Hugging Face: https://huggingface.co/yahiaelgayarrr/brain-tumor-mri
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2506.14318
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos o demos) asociados al modelo.
