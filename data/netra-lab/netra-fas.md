# Netra-Lab/Netra-FAS

## Resumen

Netra-FAS es un paquete de modelos de detección de vida facial (face anti-spoofing o presentation-attack detection) publicado por Netra-Lab. Cada modelo recibe un recorte facial cuadrado de 224x224 píxeles y devuelve `p_real`, la probabilidad de que el rostro sea real, comparada contra un umbral almacenado en el `model.json` de cada carpeta. El paquete incluye tres variantes: `FLIP_v2` (recomendada), `FLIP` y `DINOv2`.

Las dos variantes FLIP se basan en el codificador de imagen de CLIP ViT-B/16 (86,2M de parámetros) y la variante DINOv2 en DINOv2 ViT-B/14 con cuatro registros (85,7M de parámetros). La relevancia actual está en que `FLIP_v2` mejora a la versión anterior de FLIP en el conjunto privado de desarrollo: AUC de 97,26 frente a 95,49 y EER de 7,26 frente a 9,33. Los pesos se distribuyen en formato ONNX fp32 (opset 17, batch dinámico), lo que facilita su despliegue con ONNX Runtime en CPU o GPU.

El repositorio ocupa 1,0 GB e incluye además un script `predict.py` que detecta el rostro más grande con YuNet, recorta un cuadrado de 1,2 veces la caja facial y puntúa imágenes o vídeos (16 fotogramas equiespaciados, decisión por la media).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (CLIP ViT-B/16 en FLIP y FLIP_v2; DINOv2 ViT-B/14 con 4 registros en DINOv2) |
| Parámetros totales | 86,2M (FLIP y FLIP_v2); 85,7M (DINOv2) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen, entrada 224x224) |
| Tipos de cuantización | No disponible (los pesos distribuidos son fp32 en ONNX) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | No disponible (la model card indica un TODO pendiente de revisar la licencia del código FLIP y los términos de los datasets) |
| Formato de pesos | ONNX fp32, opset 17, batch dinámico (`model.onnx`) |

## Arquitectura y entrenamiento

Los tres modelos son clasificadores de imagen basados en Vision Transformer. `FLIP_v2` y `FLIP` usan el codificador de imagen de CLIP ViT-B/16 con la receta FLIP-MCL: `FLIP_v2` se entrenó en precisión completa durante 1.500 pasos y promedia tres semillas; `FLIP` usó pesos fp16 con la semilla de producción 1. `DINOv2` emplea DINOv2 ViT-B/14 con cuatro registros y combina los pesos de tres semillas (weight soup). La entrada es siempre un recorte facial de 224x224 normalizado con la media y desviación indicadas en cada `model.json`.

Los datos de entrenamiento provienen de CASIA-FASD, MSU-MFSD, OULU-NPU, LCC-FASD, SiW y CelebA-Spoof. La model card no detalla el número total de tokens ni de imágenes de entrenamiento, ni si se aplicó RLHF o DPO (no procede en un clasificador de imagen). Se evalúa el modelo sobre un conjunto privado de 49.891 imágenes reales y 2.922 de ataque, deduplicado, con el umbral elegido en los splits de desarrollo de origen y una única evaluación tras congelar los modelos. El código y el pipeline de entrenamiento están en un repositorio privado de GitHub (`netra-ai-lab/FLIP-FAS`).

## Capacidades

- Clasificación binaria de vida facial: devuelve `p_real`, la probabilidad de que el rostro sea real frente a un ataque de presentación.
- Detección de ataques de presentación (replay de pantallas, impresiones, máscaras y similares) con umbral configurable por modelo.
- Detección facial integrada con YuNet (`face_detection_yunet_2023mar.onnx`, modelo del zoo de OpenCV) para localizar y recortar el rostro más grande.
- Procesamiento de vídeo: muestrea 16 fotogramas equiespaciados y decide sobre la media de las puntuaciones.
- Modo de entrada directa de recorte facial (`--no-detect`).
- Salida en JSON para procesar carpetas completas de imágenes y vídeos.
- Ejecución mediante ONNX Runtime en CPU o GPU con batch dinámico.

## Casos de uso

- Verificación de identidad en procesos de alta (KYC): el modelo puntúa el recorte facial extraído de la captura del usuario y rechaza intentos de replay o impresión antes de pasar a la comparación biométrica. Su AUC de 97,26 en el conjunto de desarrollo permite fijar un umbral conservador.
- Control de acceso físico con cámara: integrado en un pipeline que detecta el rostro con YuNet y lo puntúa con ONNX Runtime en GPU, donde FLIP procesa un rostro en 3,7 ms en una RTX 4070 Ti SUPER.
- Autenticación en aplicaciones móviles o web: el modelo ONNX de 86,2M de parámetros puede ejecutarse en servidor con latencia baja (210 ms por rostro en CPU Xeon de 4 hilos) sin depender de servicios externos.
- Análisis forense de vídeo: el script `predict.py` recorre carpetas completas, muestrea 16 fotogramas por vídeo y genera un JSON con las decisiones, útil para revisar material grabado.
- Filtrado previo en pipelines de reconocimiento facial: descartar imágenes de ataque antes de alimentar un modelo de identificación reduce falsos positivos en producción.
- Investigación en detección de ataques de presentación: los tres modelos con umbrales y métricas publicadas sirven como línea base reproducible para comparar nuevas técnicas sobre los mismos datasets.
- Auditoría de sesiones de videollamada: puntuar fotogramas periódicos para detectar sustitución de cámara por pantalla durante una llamada.

## Benchmarks y rendimiento

Evaluación de `FLIP_v2` frente a `FLIP` en la parte de desarrollo del conjunto privado del mundo real (30 % de personas y sesiones):

| Modelo | AUC | EER | Rostros reales aceptados con 1 % de ataques aceptados |
|---|---|---|---|
| FLIP_v2 | 97,26 | 7,26 | 50,2 |
| FLIP | 95,49 | 9,33 | 17,5 |

Evaluación de los modelos anteriores sobre el conjunto privado completo (49.891 reales y 2.922 ataques):

| Modelo | HTER | APCER | BPCER | AUC | TPR @ FPR 1 % |
|---|---|---|---|---|---|
| FLIP | 9,48 | 12,61 | 6,35 | 94,47 | 8,45 |
| DINOv2 | 12,10 | 19,88 | 4,32 | 94,42 | 23,61 |

Velocidad por rostro, batch 1, mediana:

| Modelo | ONNX CPU, 4 hilos (Xeon E5-2697 v4) | ONNX GPU (RTX 4070 Ti SUPER) | GPU, batch 64 |
|---|---|---|---|
| FLIP | 210 ms | 3,7 ms | 549 img/s |
| DINOv2 | 246 ms | 3,4 ms | 408 img/s |

La model card indica además que `FLIP_v2` no se ha evaluado todavía en el 70 % restante del conjunto del mundo real, y que en vídeos públicos in-the-wild el umbral 0,795 rechaza 9 de 25 vídeos reales (0 de 25 ataques aceptados, AUC 99,4). El export ONNX coincide con PyTorch: diferencia de `p_real` inferior a 1e-5 en CPU sobre 256 imágenes y las mismas decisiones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 86,2M de parámetros en fp32, los pesos ocupan aproximadamente 345 MB, más las activaciones para batch dinámico.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; la model card reporta mediciones en RTX 4070 Ti SUPER (3,7 ms por rostro en FLIP y 3,4 ms en DINOv2 a batch 1).
- Cabe en GPU de consumo: sí, el modelo es pequeño (86M parámetros) y la carga de pesos fp32 ronda cientos de MB.
- Despliegue: ONNX Runtime (CPU o GPU) como opción principal; el script `predict.py` usa OpenCV, NumPy, Pillow y ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX.
- Latencia y throughput: 210 ms por rostro en CPU Xeon E5-2697 v4 con 4 hilos (FLIP) y 246 ms (DINOv2); en GPU RTX 4070 Ti SUPER, 549 img/s en FLIP y 408 img/s en DINOv2 a batch 64.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | AUC (conjunto privado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Netra FAS - FLIP_v2 | CLIP ViT-B/16 | 86,2M | No aplica | 97,26 (dev del conjunto privado) | No disponible | ONNX en Hugging Face |
| Netra FAS - FLIP | CLIP ViT-B/16 | 86,2M | No aplica | 94,47 | No disponible | ONNX en Hugging Face |
| Netra FAS - DINOv2 | DINOv2 ViT-B/14 | 85,7M | No aplica | 94,42 | No disponible | ONNX en Hugging Face |

No se proporcionan en la información disponible otros modelos comparables externos de detección de vida facial.

## Limitaciones y advertencias

- No es un detector de deepfakes: según la model card, los modelos aceptan el 100 % de los rostros generados por IA (TPDNE) incluidos en el conjunto del mundo real.
- La precisión cae con material no familiar: en pruebas leave-one-dataset-out, el HTER en un dataset de laboratorio reservado oscila entre el 3 % y el 49 % según el dataset (medias de 3 semillas).
- Los umbrales están calibrados para un único punto de operación a partir de los datos de desarrollo de origen; una cámara o población nueva puede requerir recalibrar el umbral con datos etiquetados propios.
- En vídeos públicos in-the-wild, el umbral 0,795 de FLIP_v2 rechaza 9 de 25 vídeos reales.
- `FLIP_v2` no se ha evaluado en el 70 % restante del conjunto privado del mundo real.
- Los datos de entrenamiento (CASIA-FASD, MSU-MFSD, OULU-NPU, LCC-FASD, SiW, CelebA-Spoof) tienen sus propios términos y varios restringen el uso comercial; hay que revisarlos antes de cualquier uso fuera de investigación.
- La licencia del modelo no está declarada (TODO pendiente en la model card).
- El código y el pipeline de entrenamiento están en un repositorio privado, lo que impide reproducir el entrenamiento.
- La entrada debe ser un recorte facial: un fotograma completo con un rostro pequeño puntúa mal.

## Enlaces

- Hugging Face: https://huggingface.co/Netra-Lab/Netra-FAS
- Repositorio de código (privado, indicado en la model card): netra-ai-lab/FLIP-FAS
- Modelo auxiliar de detección facial: `face_detection_yunet_2023mar.onnx` del zoo de modelos de OpenCV
- No se proporcionan en la información disponible otros enlaces a papers, blogs o demos.
