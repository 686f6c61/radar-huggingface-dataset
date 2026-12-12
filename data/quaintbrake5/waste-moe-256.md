# Quaintbrake5/waste-moe-256

## Resumen

waste-moe-256 es un clasificador de imágenes especializado en el triaje de residuos en cuatro categorías (peligroso, no reciclable, orgánico y reciclable). Lo desarrolla el usuario Quaintbrake5 y se presenta como el clasificador que hay detrás de la plataforma WasteAI. Su base es una arquitectura ViT-B/16 con una cabeza de mezcla de expertos (8 expertos) y un total de 124.179.460 parámetros, según los pesos en safetensors del repositorio.

El modelo resuelve un problema acotado y bien definido: dada una fotografía de un residuo, asignarle una de las cuatro clases del índice de salida. A pesar del sufijo "256" del nombre, el checkpoint contiene 197 embeddings posicionales, por lo que la entrada real es de 224 × 224 píxeles. Se distribuye tanto en PyTorch (con una implementación propia de la arquitectura `vit_moe`) como en un export ONNX cuantizado a int8 de unos 125 MB, pensado para inferencia en CPU.

Su relevancia práctica está en el despliegue ligero: el export int8 alcanza una precisión del 97,01 % y un macro-F1 de 96,86 % sobre una partición de validación local de unas 870 imágenes, con una latencia p50 de 468 ms en un solo hilo de CPU. Es, por tanto, un candidato para clasificación de residuos en entornos con recursos limitados, siempre que se acepte que la evaluación procede de un único conjunto de datos local y que la licencia aún no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 con cabeza de mezcla de expertos (8 expertos), arquitectura personalizada `vit_moe` |
| Parametros totales | 124.179.460 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada 224 × 224 × 3) |
| Tipos de cuantizacion | int8 dinámica (export ONNX `onnx/vit_int8.onnx`, ~125 MB); pesos originales en fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que aún no la ha especificado) |
| Formato de pesos | safetensors (PyTorch), ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte de un Vision Transformer de tamaño base con parches de 16 × 16 (ViT-B/16) y sustituye la cabeza de clasificación lineal por una mezcla de expertos con 8 expertos. El repositorio incluye `modeling_moe.py`, que contiene la implementación de la arquitectura personalizada necesaria para cargar el checkpoint de PyTorch. La salida es un vector de 4 logits, uno por clase, sobre el que se aplica softmax para obtener probabilidades.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado, RLHF/DPO ni ninguna innovación técnica adicional más allá de la propia cabeza MoE. La model card únicamente documenta el pipeline de preprocesado (orientación EXIF, conversión a RGB, redimensionado bilineal a 224 × 224 y normalización `x / 127.5 - 1`) y el contrato de entrada/salida del export ONNX. El entrenamiento se habría realizado sobre un dataset local de residuos de cuatro clases, del cual solo se indica que la partición de validación empleada en la evaluación contiene unas 870 imágenes.

## Capacidades

- Clasificación de imágenes en cuatro clases: Hazardous (índice 0), Non-Recyclable (1), Organic (2) y Recyclable (3).
- Inferencia en CPU mediante ONNX Runtime con el export int8, sin necesidad de GPU.
- Export ONNX verificado con hash sha256 publicado (`3bbcbf05d70bf83b5cd96ed394ec33ab2f8fe40f9099bb84bbddfbc5c6da917a`).
- Carga en PyTorch mediante la implementación `modeling_moe.py` incluida en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión general, de audio ni de modo de razonamiento extendido (etiquetas think).
- No se documentan capacidades de detección de objetos ni segmentación: es exclusivamente un clasificador de imagen completa.

## Casos de uso

- Clasificación automática en plantas de reciclaje: el modelo recibe la fotografía de un residuo en la cinta y devuelve una de las cuatro clases con una latencia p50 de 468 ms en CPU, suficiente para integrarse en un pipeline de triaje por lotes o semiautomático.
- Aplicación móvil o web de ayuda al reciclaje: el export int8 de 125 MB y 337 MB de RSS pico permite ejecutar la inferencia en un servidor modesto o en un portátil, devolviendo al usuario la categoría de contenedor correspondiente.
- Preclasificación en puntos limpios: el modelo etiqueta residuos peligrosos con una recall del 98,21 %, lo que ayuda a derivar correctamente los elementos que requieren tratamiento especial.
- Filtrado previo en sistemas de visión de robots de recogida: la clasificación de cuatro clases puede actuar como etapa de decisión antes de un manipulador o de una segunda etapa de verificación.
- Monitorización de contenedores con cámaras: clasificación periódica de imágenes para estimar la composición de residuos depositados y detectar contaminación cruzada (por ejemplo, orgánico en el contenedor de reciclables).
- Etiquetado asistido de datasets: uso del modelo para preanotar imágenes de residuos y reducir el coste de anotación manual, revisando las predicciones de baja confianza, tal como recomienda el propio autor.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU, encaja en dispositivos edge o servidores sin acelerador, con un consumo de memoria contenido gracias a la cuantización int8.

## Benchmarks y rendimiento

Evaluación publicada por el autor el 2026-12-09 con onnxruntime 1.32.0, sobre una partición de validación local de cuatro clases con unas 870 imágenes. La latencia incluye preprocesado e inferencia con batch 1 en un solo hilo de CPU (Intel de portátil); el RSS pico corresponde a un proceso nuevo que carga el modelo y clasifica 50 imágenes.

| Modelo | Accuracy | Macro-F1 | Recall Hazardous | p50 ms | p95 ms | RSS pico MB | Tamano MB |
|---|---|---|---|---|---|---|---|
| ONNX fp32 | 96,90 | 96,81 | 98,21 | 560 | 675 | 683 | 494,6 |
| ONNX int8 | 97,01 | 96,86 | 98,21 | 468 | 868 | 337 | 124,9 |

Recall por clase del modelo int8: Hazardous 98,21, Non-Recyclable 97,28, Organic 97,57, Recyclable 94,53. No se han publicado resultados en benchmarks estándar de clasificación de imágenes (ImageNet u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el export ONNX, que está pensado para CPU; el RSS pico medido es de 337 MB con int8 y 683 MB con fp32.
- GPU recomendadas: no se documentan; el modelo no requiere GPU y la evaluación se realizó en CPU. Cualquier GPU compatible con ONNX Runtime o PyTorch podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el factor limitante es la memoria RAM (del orden de 340 MB en int8).
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.32.0, proveedor `CPUExecutionProvider`), PyTorch con `modeling_moe.py` para el checkpoint original.
- Latencia y throughput: p50 de 468 ms y p95 de 868 ms por imagen en int8 a batch 1 y un hilo de CPU; en fp32, p50 de 560 ms y p95 de 675 ms. No se publican cifras de throughput con batch mayor ni con múltiples hilos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo compara el propio modelo consigo mismo en sus variantes fp32 e int8, por lo que no es posible establecer una comparativa fiable con alternativas de la misma categoría (clasificadores ViT genéricos o modelos especializados en clasificación de residuos) sin datos verificables.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| waste-moe-256 | 124,2 M | 224 × 224 × 3 | 97,01 % accuracy (validación local) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de evaluación proceden de un único dataset local de unas 870 imágenes; el propio autor advierte de que la precisión será menor en fotos con iluminación, fondos o composiciones distintas, y con objetos mezclados.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; es un bloqueo importante para producción.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza; se recomienda tratar las predicciones de baja confianza como casos que requieren revisión humana.
- El nombre del modelo induce a error: indica "256" pero la entrada real es de 224 × 224, según los 197 embeddings posicionales del checkpoint.
- Solo cubre cuatro clases de residuos; no detecta objetos múltiples en una imagen ni proporciona localización.
- No hay información sobre sesgos del dataset de entrenamiento (posibles desequilibrios entre clases, sesgos geográficos o de iluminación) ni sobre el idioma o la procedencia de las imágenes.
- La implementación depende de código personalizado (`modeling_moe.py`), lo que añade riesgo de mantenimiento y de compatibilidad con futuras versiones de las librerías.
- No se documentan pruebas de robustez frente a imágenes adversarias, oclusiones o cambios de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quaintbrake5/waste-moe-256
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
