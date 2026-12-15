# usamaahmed123/brain-tumor-copilot-swin-unetr

## Resumen

Brain Tumor Copilot es un paquete de segmentación de tumores cerebrales en resonancia magnética (RM) 3D que combina un modelo Swin UNETR con una aplicación web de visualización y un copiloto basado en un LLM con herramientas. Lo publica el usuario de Hugging Face `usamaahmed123` y redistribuye sin cambios el checkpoint Swin UNETR de BraTS 2021 publicado por Project MONAI (fold 1, Dice medio 0,906 en su fold de validación), bajo licencia Apache-2.0.

El modelo recibe cuatro secuencias de RM co-registradas y con cráneo eliminado en formato BraTS (FLAIR, T1ce, T1 y T2) y produce tres regiones anidadas de tumor (core tumoral, tumor completo y tumor realzante), exportadas como etiquetas exclusivas: núcleo necrótico/no realzante, edema y tumor realzante. La arquitectura es un transformer híbrido Swin UNETR con `feature_size=48`, 4 canales de entrada y 3 de salida, entrenado sobre BraTS.

Su relevancia es de demostración técnica: integra inferencia con ventana deslizante (ventanas de 128³ con solapamiento 0,6), un servicio FastAPI para comparar volúmenes entre estudios y un copiloto que responde únicamente a partir de resultados de herramientas. El propio autor advierte que es una demo de investigación y no un producto clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin UNETR (transformer jerárquico Swin como encoder + decoder UNETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen 3D; ventana de inferencia 128³ vóxeles con solapamiento 0,6) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `state_dict` en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; el copiloto asociado no especifica idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`brain_tumor_swin_unetr.pt`) |

## Arquitectura y entrenamiento

Swin UNETR combina un encoder Swin Transformer, que procesa el volumen 3D mediante ventanas desplazadas y atención por bloques, con un decoder de tipo UNETR que reconstruye la segmentación a resolución completa mediante conexiones de salto. La configuración del checkpoint es `img_size=(128, 128, 128)`, `in_channels=4`, `out_channels=3` y `feature_size=48`. La entrada debe respetar el orden de canales FLAIR, T1ce, T1, T2, normalizados a media cero y varianza unitaria sobre los vóxeles de cerebro.

Los pesos proceden del checkpoint Swin UNETR de BraTS 2021 publicado por Project MONAI (fold 1), que reporta un Dice medio de 0,906 en su fold de validación. El autor no detalla en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo etapas de refinamiento posteriores; el material de demostración utiliza datos del Medical Segmentation Decathlon Task01 (BraTS 2016/17), que solapa con el pool de entrenamiento de BraTS 2021. La innovación destacable del repositorio no está en el modelo sino en el envoltorio: inferencia con ventana deslizante, servicio FastAPI para comparar estudios y un copiloto con herramientas (`find_largest_slice`, `show_slice`, `compare_ai_to_expert`, `compare_scans`, `show_report`) que restringe sus respuestas a los resultados de esas herramientas.

## Capacidades

- Segmentación 3D de tumores cerebrales en RM multi-secuencia (FLAIR, T1ce, T1, T2) con salida de tres regiones BraTS anidadas y etiquetas exclusivas (necrótico/no realzante, edema, realzante).
- Cálculo de volúmenes por región en cm³ sobre la segmentación 3D completa.
- Inferencia con ventana deslizante de 128³ y solapamiento 0,6 para volúmenes de mayor tamaño.
- Servicio FastAPI que acepta un estudio basal y uno de seguimiento y devuelve volúmenes por región y su variación.
- Copiloto con tool calling que localiza la slice más grande, muestra slices, compara la predicción de la IA con la etiqueta experta, compara estudios y muestra informes.
- No incluye generación de texto libre, visión general, audio ni capacidades multilingües propias; el copiloto no diagnostica ni recomienda tratamientos.

## Casos de uso

- Investigación en segmentación de tumores cerebrales: usar el checkpoint como línea base reproducible para comparar arquitecturas o estrategias de preprocesado sobre BraTS, aprovechando que los pesos son los oficiales de MONAI y la licencia Apache-2.0 permite redistribución.
- Evaluación de pipelines de preprocesado: el requisito estricto de orden de canales y normalización por vóxeles de cerebro permite validar de forma objetiva si un pipeline de co-registro y skull-stripping produce entradas correctas antes de escalar a un dataset mayor.
- Seguimiento longitudinal en investigación: el servicio FastAPI compara un estudio basal y uno de seguimiento y devuelve la variación de volumen por región, útil para estudiar cambios de volumen tumoral en cohortes de investigación.
- Demostración interactiva para docencia: el visor web y el copiloto permiten explicar a estudiantes cómo se descompone una segmentación BraTS en regiones y cómo se calculan volúmenes, sin necesidad de instalar herramientas de neuroimagen.
- Generación de datos etiquetados para prototipos: con inferencia de ~19-20 s por caso en una T4, se pueden procesar lotes moderados para construir conjuntos de prueba o ejemplos de interfaz en un entorno de desarrollo.
- Validación de integración de modelos médicos en producción (no clínica): el paquete sirve para probar el ciclo completo de carga de NIfTI, inferencia con ventana deslizante, exportación de máscaras y exposición vía API antes de sustituir el modelo por uno validado clínicamente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tres casos públicos de BraTS (inferencia en una única GPU T4, ventanas de 128³ con solapamiento 0,6):

| Caso | Dice tumor completo | Dice core tumoral | Dice realzante | Inferencia |
|---|---|---|---|---|
| 1 | 0,852 | 0,960 | 0,889 | ~19 s |
| 2 | 0,927 | 0,950 | 0,875 | ~19 s |
| 3 | 0,886 | 0,763 | 0,587 | ~20 s |

El checkpoint original de MONAI reporta un Dice medio de 0,906 en su fold de validación de BraTS 2021. El propio autor advierte que los tres casos de demostración provienen del Medical Segmentation Decathlon Task01 (BraTS 2016/17), que solapa con el pool de entrenamiento de BraTS 2021, por lo que estas cifras son optimistas y deben tratarse como demo, no como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta ejecución en una GPU T4 (16 GB) con ventana deslizante de 128³ y solapamiento 0,6, lo que sugiere que 16 GB son suficientes en esa configuración.
- GPU recomendadas: T4 validada por el autor; por tamaño de checkpoint y ventana de inferencia, cabe previsiblemente en GPUs consumer con 8-16 GB (no confirmado en la información disponible).
- Cabe en GPU consumer: sí, según la ejecución en T4; no se especifican modelos concretos de consumo.
- Opciones de despliegue: PyTorch + MONAI (`SwinUNETR`), script `inference.py` para un caso, servicio FastAPI (`app.py`) para comparación basal/seguimiento, notebook de Colab para exportar datos al visor.
- Latencia y throughput estimados: ~19-20 s por caso en una T4 con ventana deslizante de 128³ y solapamiento 0,6.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada / salida | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brain Tumor Copilot (este repo) | Swin UNETR, `feature_size=48` | 4 canales RM / 3 regiones BraTS | Dice 0,852-0,927 (tumor completo) en 3 casos demo; checkpoint MONAI 0,906 medio en validación | Apache-2.0 | Hugging Face (repo + Space) |
| Swin UNETR BraTS 2021 (Project MONAI) | Swin UNETR | 4 canales RM / 3 regiones BraTS | Dice medio 0,906 en fold de validación | Apache-2.0 | GitHub Project MONAI |
| Otros segmentadores BraTS (p. ej. nnU-Net, SegResNet) | CNN / U-Net | 4 canales RM / 3 regiones BraTS | no disponible en la información proporcionada | varía | no disponible en la información proporcionada |

El modelo de este repositorio es, en pesos, idéntico al checkpoint de Project MONAI; la diferencia está en el envoltorio (inferencia, API, visor y copiloto). No se dispone de datos comparativos con otras arquitecturas en la información proporcionada.

## Limitaciones y advertencias

- Demo de investigación: el autor indica explícitamente "Not for clinical use"; no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Sesgo de evaluación: los tres casos de demostración solapan con el pool de entrenamiento de BraTS 2021, por lo que los Dice publicados son optimistas.
- Rendimiento desigual: en el caso 3 el Dice de tumor realzante cae a 0,587 y el de core tumoral a 0,763, lo que indica variabilidad considerable entre casos.
- Requisitos estrictos de entrada: cuatro secuencias co-registradas y con cráneo eliminado, en orden FLAIR, T1ce, T1, T2 y normalizadas a media cero y varianza unitaria sobre vóxeles de cerebro; entradas fuera de esa especificación degradan la salida sin aviso.
- Copiloto restringido: responde solo a partir de resultados de herramientas y no diagnostica ni aconseja tratamientos; no es un modelo de lenguaje médico validado.
- Licencia: Apache-2.0 permite uso comercial de los pesos, pero los datos de demostración (Medical Segmentation Decathlon Task01) son CC BY-SA 4.0, con obligaciones de atribución y compartir igual para obras derivadas de esos datos.
- Sin datos de cuantización, parámetros totales ni idiomas soportados en la información disponible; el repositorio no documenta evaluación de sesgos ni de robustez fuera de BraTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/usamaahmed123/brain-tumor-copilot-swin-unetr
- Space de demostración: https://huggingface.co/spaces/usamaahmed123/brain-tumor-copilot
- Checkpoint original Swin UNETR BraTS 2021 (Project MONAI): https://github.com/Project-MONAI/research-contributions/tree/main/SwinUNETR/BRATS21
- Paper Swin UNETR: Hatamizadeh et al., "Swin UNETR: Swin Transformers for Semantic Segmentation of Brain Tumors in MRI Images", 2022 (no se proporciona URL en la información disponible)
- Dataset Medical Segmentation Decathlon Task01 BrainTumour (CC BY-SA 4.0): no se proporciona URL en la información disponible
