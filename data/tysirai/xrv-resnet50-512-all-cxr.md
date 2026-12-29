# tysirai/XRV-ResNet50-512-All-CXR

## Resumen

XRV-ResNet50-512-All-CXR es un modelo de clasificación multilabel de radiografías de tórax desarrollado por TysirAI (tysirai). Empaqueta los pesos de TorchXRayVision (`pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt`) en el runtime propio `tysirai`, con una interfaz de entrada `images` y dos salidas, `multilabel:probs` y `multilabel:logits`, de forma `(B, K)`. El modelo detecta 14 hallazgos clínicos simultáneos (atelectasia, cardiomegalia, efusión, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia) sobre radiografías en escala de grises tratadas como RGB.

La relevancia práctica reside en su coste: ocupa 0,1 GB en el repositorio y declara 23.591.762 parámetros, por lo que puede ejecutarse en CPU (la propia model card muestra una inferencia en CPU con `tysirai 0.1.8`). Frente a alternativas basadas en transformers de visión o VLMs médicos, su tamaño reducido facilita el despliegue en entornos hospitalarios con hardware modesto, aunque a cambio de una precisión notablemente inferior.

Se publica como modelo *hosted* de la plataforma TysirAI, con pesos bajo CC-BY-4.0 y código de inferencia Apache-2.0, y sus resultados están declarados en el leaderboard interno `tysirai/Chest-X-ray-Leaderboard-results` (versión 2026.2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional) para clasificacion multilabel de imagenes |
| Parametros totales | 23.591.762 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 512 x 512 segun nombre y notas de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 para pesos; Apache-2.0 para codigo; datos de entrenamiento mixtos |
| Formato de pesos | safetensors (formato original en TorchXRayVision: `.pt`) |

Metadatos adicionales del Hub: pipeline `image-classification`, tarea declarada `medical/classification/multilabel`, versión v3, biblioteca `tysirai`, 854 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo emplea una ResNet-50 que actúa como extractor de características y cabecera multilabel sobre imágenes de 512 x 512 en una única escala (`test512`). No incorpora mecanismos de atención, decodificación generativa ni procesamiento de texto: solo produce probabilidades y logits independientes para cada una de las 14 patologías.

El entrenamiento procede del proyecto TorchXRayVision (Cohen et al., MIDL 2020 y 2022, arXiv:2002.02497 y arXiv:2111.00595). La model card lista como datos de entrenamiento PadChest, NIH ChestX-ray14, RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR, todos en partición de *train*. La nota de entrenamiento está truncada en la información disponible, por lo que se desconocen detalles de política de *augmentation*, número de épocas o función de pérdida. No hay indicios de RLHF o DPO, que no aplican a clasificación de imágenes.

## Capacidades

- Clasificación multilabel de 14 hallazgos en radiografía de tórax: atelectasis, cardiomegaly, effusion, infiltration, mass, nodule, pneumonia, pneumothorax, consolidation, edema, emphysema, fibrosis, pleural_thickening y hernia.
- Inferencia por lotes: las salidas tienen forma `(B, K)` en `multilabel:probs` y `multilabel:logits`.
- Entrada de imagen en RGB (las radiografías en escala de grises se convierten a 3 canales), con preprocesado `PIL` + `torchvision` en el ejemplo oficial.
- Ejecución en CPU (ejemplo oficial ejecutado en CPU con `tysirai 0.1.8`).
- No dispone de generación de texto, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Triaje preliminar en urgencias: ordenar una cola de radiografías PA según la probabilidad de neumotórax (AUROC declarada 88,13) o derrame pleural (82,64), de modo que los casos con mayor probabilidad se revisen antes por un radiólogo, sin sustituir la lectura humana.
- Preetiquetado de grandes cohortes retrospectivas: aplicar el modelo a un archivo de radiografías para generar etiquetas iniciales de las 14 patologías y acelerar la curación de un conjunto de datos de investigación, revisando después una muestra estratificada.
- Filtrado y enrutado en estudios de cohorts: dada una probabilidad de cardiomegalia (AUROC 89,67) o hernia (93,65), enrutar automáticamente los estudios hacia subespecialistas o hacia protocolos de confirmación.
- Control de calidad en investigación clínica: usar los logits en una fase de puntuación para detectar casos dudosos (valores próximos a cero) y excluirlos de subestudios que requieran etiquetas fiables.
- Monitorización de despliegue en producción: comparar la distribución de `multilabel:probs` frente a una cohorte de referencia para detectar deriva de datos o cambios de protocolo radiológico.
- Prototipado educativo y docencia: servir el modelo en CPU para demostrar inferencia multilabel sobre radiografías en talleres de IA médica, con la advertencia de que la salida no es un diagnóstico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de NIH14 (`tysirai/NIH-ChestXray14-Cls`, split test, revisión v1), fuente: `TysirAI cxr board 2026.2, run d8fd3faf94c56e7c`. No están verificados de forma independiente (`verified: false`).

| Metrica | AUROC (%) |
|---|---|
| auroc_mean | 81,72 |
| atelectasis | 75,72 |
| cardiomegaly | 89,67 |
| effusion | 82,64 |
| infiltration | 71,38 |
| mass | 81,66 |
| nodule | 77,87 |
| pneumonia | 69,66 |
| pneumothorax | 88,13 |
| consolidation | 75,17 |
| edema | 85,69 |
| emphysema | 90,45 |
| fibrosis | 84,86 |
| pleural_thickening | 77,53 |
| hernia | 93,65 |

El leaderboard publicado (`cxr/nih14@v1 average`, revisión 2026.2) reporta las mismas cifras que la evaluación sobre el test de NIH14.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 23.591.762 parámetros en float32 los pesos ocupan aproximadamente 94 MB, lo que sugiere huella en CPU por debajo de 1 GB incluyendo el runtime.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 2 GB de memoria sería suficiente. La propia model card demuestra que puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, con las RTX actuales y previsiblemente con tarjetas de gama media de esta generación.
- Opciones de despliegue: el ejemplo oficial usa el runtime `tysirai` (`tysirai.load("hf://tysirai/XRV-ResNet50-512-All-CXR@v3")`). Los pesos originales de TorchXRayVision pueden cargarse con `torchxrayvision`; no se documentan exportaciones a GGUF, ONNX ni soporte en vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles. Únicamente consta que la inferencia de ejemplo se ejecutó en CPU el 2026-12-29.

## Comparativa con modelos similares

No se dispone de benchmarks adicionales con los que comparar cifras más allá de los resultados declarados por el propio autor. Alternativas de la misma familia que pueden consultarse en TorchXRayVision: `densenet121-res224-rsna`, `densenet121-res224-nih`, `densenet121-res224-all` y `resnet50-res512-all`, además del modelo original de NIH14 (Wang et al., CVPR 2017).

| Modelo | Arquitectura | Contexto / entrada | AUROC medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/XRV-ResNet50-512-All-CXR | ResNet-50, multilabel 14 clases | 512 x 512 | 81,72 (declarado) | CC-BY-4.0 (pesos) | Hub TysirAI, TorchXRayVision |
| TorchXRayVision `densenet121-res224-all` | DenseNet-121, multilabel | 224 x 224 | no disponible | Apache-2.0 (proyecto) | GitHub y liberaciones de TorchXRayVision |
| TorchXRayVision `resnet50-res512-all` | ResNet-50, multilabel | 512 x 512 | no disponible | Apache-2.0 (proyecto) | GitHub y liberaciones de TorchXRayVision |
| NIH14 original (Wang et al.) | CNN, multilabel 14 clases | 224 x 224 | no disponible | investigación | liberación original de NIH |

## Limitaciones y advertencias

- **No es un dispositivo médico**: la model card advierte de forma explícita que la salida es un ejemplo de software y no un diagnóstico; no se acredita uso clínico ni marcado CE.
- **Rendimiento irregular entre patologías**: la neumonía (AUROC 69,66) e infiltración (71,38) están muy por debajo del resto, por lo que no debería usarse como señal principal en estas clases.
- **Sesgos de los datos de entrenamiento**: los datasets (NIH14 con datos de EEUU, PadChest con datos de España, VinDr-CXR con datos de Vietnam) tienen prevalencias y distribuciones distintas, lo que puede producir degradación de dominio en poblaciones no representadas.
- **Generalización entre centros**: el artículo 2002.02497 de Cohen et al. documenta precisamente límites de generalización entre dominios en predicción de rayos X; el AUROC de test no garantiza traslado a otro centro.
- **Resultados no verificados**: todos los AUROC declarados tienen `verified: false`, por lo que deben considerarse cifras del autor.
- **Licencia**: los pesos son CC-BY-4.0, lo que exige atribución; los datos de entrenamiento son mixtos, por lo que la reutilización comercial de los propios pesos debe revisarse frente a las licencias de los datasets de origen.
- **Información incompleta**: no se especifican cuantizaciones, idiomas, latencia ni throughput; la nota de entrenamiento está truncada.
- **Interfaz acoplada al runtime `tysirai`**: la carga oficial depende de la librería `tysirai`; fuera de ella, habría que usar TorchXRayVision o adaptar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/XRV-ResNet50-512-All-CXR
- Leaderboard de resultados CXR: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Dataset NIH14 utilizado: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Dataset VinDr-CXR utilizado: https://huggingface.co/datasets/tysirai/VinDr-CXR-Cls
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper generalización entre dominios (MIDL 2020): https://arxiv.org/abs/2002.02497
- Código original TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt
- Ejemplo de inferencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
