# opoku-kwame/plant-disease-cnn-v2

## Resumen

PlantCNN v2 (también comercializado dentro del proyecto LeafSense AI como *Plant Disease Detection System*) es una red neuronal convolucional de 3,89 millones de parámetros diseñada específicamente para clasificar especies de cultivo y enfermedades foliares a partir de imágenes de 224×224 píxeles. Lo desarrolla el usuario de Hugging Face `opoku-kwame` y se distribuye como un proyecto de código completo (PyTorch, FastAPI y React + Vite) con pesos en formato ONNX, según la etiqueta del repositorio.

El modelo resuelve un problema concreto de agricultura de precisión: dado el reverso o anverso de una hoja, determina el cultivo, si la hoja está sana o enferma, la enfermedad específica entre 38 clases, una puntuación de confianza calibrada y un mapa de calor de las zonas infectadas mediante Grad-CAM multiescala. Es relevante por dos motivos: está entrenado al 100 % desde cero sin pesos preentrenados (lo que evita dependencias de licencias de ImageNet y reduce el coste de cómputo a 2,68 GMACs por imagen), y el autor documenta un protocolo de partición sin fuga de datos sobre `mohanty/PlantVillage`, corrigiendo 290 imágenes que compartían `leaf_id` físico entre entrenamiento y test.

A diferencia de un modelo de lenguaje, aquí no hay ventana de contexto, ni tool calling, ni capacidades multilingües: el parámetro equivalente a "contexto" es la resolución de entrada (224×224) y el campo receptivo efectivo de 265 píxeles, que permite observar la hoja completa de esquina a esquina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN propia (transformer convolutional no; red convolucional secuencial con 20 capas Conv + 11 capas FC ponderadas) |
| Parámetros totales | 3.885.014 (el checkpoint `best.pt` contiene 3.892.394 elementos en 142 tensores) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada fija de 224×224 píxeles y campo receptivo de 265 px |
| Tipos de cuantización | FP32 (14,82 MB) y FP16 (7,41 MB); el repositorio usa pesos ONNX, sin variantes GGUF/INT8 documentadas |
| Idiomas soportados | No disponible (no es un modelo de texto; las etiquetas de clase están en inglés) |
| Licencia | No disponible |
| Formato de pesos | ONNX (según etiquetas del repositorio); el proyecto referencia además un checkpoint PyTorch `best.pt` de 14,90 MiB |

Datos adicionales verificados por el autor: 2,68 GMACs por imagen a 224×224, 31 capas ponderadas y modo Grad-CAM multiescala (14×14 + 28×28).

## Arquitectura y entrenamiento

PlantCNN v2 es una CNN entrenada desde cero en PyTorch, sin pesos preentrenados. Frente a la línea base ("Plain Baseline", 3.391.942 parámetros, 10 capas ponderadas, 2,53 GMACs, campo receptivo de 137 px), la versión v2 amplía la profundidad a 31 capas ponderadas (20 convolucionales y 11 totalmente conectadas) y aplica dos optimizaciones de diseño: `stem_stride=2` y `downsample_last_stage=false`. El resultado es una reducción de ~3,9× en cómputo (de 10,55 a 2,68 GMACs por imagen) junto con un aumento del campo receptivo de 206 a 265 píxeles, suficiente para cubrir una hoja de 224×224 de esquina a esquina. La salida son 38 logits de clase, procesados por *temperature scaling* (T = 0,5213) y un marginalizador taxonómico definido en `configs/taxonomy.json` que deriva cultivo, estado sano/enfermo, enfermedad y una bandera de abstención.

El entrenamiento se realizó sobre `mohanty/PlantVillage` (54.305 imágenes en color, 38 clases: 14 cultivos, 26 enfermedades y 12 estados sanos; 20.015 hojas físicas únicas, con 2,71 imágenes por hoja de media). Se detectaron 969 clústeres de duplicados por `aHash` (1.260 copias casi idénticas marcadas) y se reasignaron 290 imágenes al conjunto de test para eliminar solapamiento por `leaf_id` físico, con solapamiento verificado de 0 entre train, val y test. Los conjuntos quedaron en 36.734 imágenes de entrenamiento, 6.572 de validación y 10.999 de test. El mejor checkpoint se guardó en la época 17 (paso 19.000). En la época 18, el autocast FP16 en Apple MPS sin `GradScaler` produjo pérdida NaN y detuvo el entrenamiento anticipadamente en la época 25; `last.pt` se eliminó y `best.pt` quedó intacto. No se documenta uso de RLHF, DPO ni datos sintéticos.

La inferencia incorpora Grad-CAM multiescala (mapas de 14×14 y 28×28) para superponer en la imagen las regiones infectadas, y el pipeline se sirve mediante FastAPI con los endpoints `/health`, `/classes` y `/predict`, con una interfaz React + Vite.

## Capacidades

- Clasificación de imagen en 38 clases: identificación de 14 especies de cultivo, distinción sano/enfermo y clasificación de 26 enfermedades foliares.
- Calibración de confianza mediante *temperature scaling* (T = 0,5213): el ECE baja de 0,1784 a 0,0074 en validación y 0,0088 en test.
- Marginalización taxonómica jerárquica: a partir de los logits de enfermedad deriva cultivo, estado sanitario, enfermedad específica y una bandera de abstención.
- Explicabilidad visual: mapas Grad-CAM multiescala (14×14 y 28×28) que localizan las regiones infectadas de la hoja.
- Inferencia rápida en CPU: 21 ms por imagen en prueba de humo, 0,15 s incluyendo Grad-CAM multiescala.
- Preparado para móvil: 14,82 MB en FP32 y 7,41 MB en FP16, con 2,68 GMACs por imagen.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades de agente, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Diagnóstico en campo desde móvil: el modelo ocupa 7,41 MB en FP16 y rinde 21 ms por imagen en CPU, por lo que puede ejecutarse en un teléfono sin GPU para identificar una enfermedad foliar a pie de cultivo y devolver la clase con confianza calibrada.
- Triaje en aplicación web agrícola: el endpoint `/predict` de FastAPI permite subir, arrastrar o pegar una imagen y recibir cultivo, estado, enfermedad y bandera de abstención; la bandera de abstención evita emitir diagnósticos cuando la confianza calibrada es baja.
- Evaluación de cultivos de Ghana y regiones con conectividad limitada: la inferencia en CPU (21 ms/imagen) posibilita despliegue en equipos modestos o Raspberry Pi sin GPU, y el autor incluye una hoja de ruta explícita para este escenario.
- Revisión asistida en laboratorio: el Grad-CAM multiescala (14×14 + 28×28) superpone un mapa de calor que orienta al técnico hacia la zona de la lesión, útil para auditar por qué el modelo asigna una clase.
- Filtrado y clasificación masiva de conjuntos de imágenes: con 2,68 GMACs por imagen y 21 ms en CPU, procesar 10.000 imágenes requiere aproximadamente 3,5 minutos en un solo núcleo, lo que permite auditar lotes de fotos de campo antes de etiquetarlos.
- Aplicación educativa: el proyecto incluye un curso numerado de 12 lecciones (`LEARN.md`) con diagramas, matemáticas y ejercicios, adecuado para enseñar CNN, campo receptivo, calibración y Grad-CAM con un caso real de clasificación de 38 clases.
- Monitorización de cultivos con 14 especies y 26 enfermedades: el modelo cubre patologías concretas como `Orange Haunglongbing (Citrus greening)`, `Corn Gray leaf spot` o `Peach` sano, lo que permite integrarlo en cuadros de mando agronómicos por cultivo.

## Benchmarks y rendimiento

| Métrica | Val sin calibrar (época 17) | Val calibrada (T = 0,5213) | Test reservado |
|---|---|---|---|
| Top-1 accuracy | 0,9782 (97,82 %) | 0,9782 (97,82 %) | 0,9804 (98,04 %) |
| Top-3 accuracy | 0,9985 (99,85 %) | 0,9985 (99,85 %) | 0,9984 (99,84 %) |
| Macro F1 | 0,9698 | 0,9698 | 0,9749 |
| ECE | 0,1784 | 0,0074 | 0,0088 |
| Pérdida de entropía cruzada | 0,2726 | 0,0800 | 0,0684 |

Prueba de humo estratificada (1 imagen por clase, 38 clases): 37/38 Top-1 (97,4 %) y 38/38 Top-3 (100,0 %) a 21 ms/imagen en CPU.

Clases con peor rendimiento según `error_analysis.json`: `Peach — Healthy` (F1 0,8696), `Corn (Maize) — Gray leaf spot` (F1 0,9176) y `Potato — Healthy` (F1 0,9412).

No se han publicado comparativas frente a ResNet-50, EfficientNet u otros modelos de referencia externos; la única comparación numérica disponible es interna, contra la línea base CNN del propio autor (véase la sección de arquitectura).

Tiempos de entrenamiento estimados en MacBook Pro M1 de 16 GB con MPS:

| Modo | Cómputo por imagen | Tiempo por época |
|---|---|---|
| Prueba rápida 128×128 | 0,88 GMACs | 1–2 min |
| Entrenamiento completo 224×224 | 2,68 GMACs | 2,5–5 min (45 épocas: ~1,5–3,5 h) |
| Kaggle / Colab T4 GPU | 2,68 GMACs | No disponible (el detalle se corta en la documentación) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por tamaño de pesos (14,82 MB en FP32, 7,41 MB en FP16) el modelo cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: el autor solo documenta ejecución en Apple M1 (MPS) y en CPU; no se publican tiempos para GPU NVIDIA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos y 2,68 GMACs por imagen; no se indican modelos concretos verificados.
- Opciones de despliegue: pesos ONNX (etiqueta del repositorio) y checkpoint PyTorch `best.pt`; el proyecto sirve la inferencia con FastAPI tras un frontend React + Vite. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una CNN de visión).
- Latencia y throughput estimados: 21 ms por imagen en CPU (inferencia simple) y 0,15 s con Grad-CAM multiescala; no se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada / contexto | Métrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantCNN v2 (este modelo) | 3.885.014 | 224×224, campo receptivo 265 px | Top-1 test 98,04 %, Top-3 99,84 %, macro F1 97,49 % | No disponible | Hugging Face `opoku-kwame/plant-disease-cnn-v2` |
| Plain Baseline (del mismo autor) | 3.391.942 | 224×224, campo receptivo 137 px | No disponible | No disponible | Incluido en el proyecto (`configs/plant_cnn_ablation_plain.json`) |
| ResNet-50 | ~25,6 M (referencia habitual) | No disponible en la documentación | No disponible | No disponible | No disponible |
| Otros clasificadores de PlantVillage | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con cifras es interna: PlantCNN v2 frente a la línea base propia. El autor afirma que v2 es más ligero y rápido que ResNet-50, pero no aporta la tabla de cómputo o parámetros de ResNet-50 en la documentación proporcionada, por lo que no se puede verificar en esta ficha.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: sin licencia explícita no hay permiso implícito para uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Riesgo de alucinación en sentido de falsa confianza: sin la bandera de abstención activada, el modelo puede asignar una clase errónea con probabilidad aparentemente alta; la calibración solo corrige el ECE (0,0088 en test), no los errores.
- Distribución de entrenamiento sesgada: las clases van de 152 imágenes (`Potato___healthy`) a 5.507 (`Orange___Haunglongbing`), con 2,71 imágenes por hoja física de media; las clases minoritarias y las más parecidas a estados sanos presentan F1 más bajo (`Peach — Healthy` 0,8696).
- Riesgo de sobreajuste al dataset PlantVillage: las imágenes proceden de un conjunto de laboratorio con fondo controlado; no hay evidencia en la documentación de rendimiento en fotos de campo con iluminación, fondo o ángulo variables.
- Duplicados casi idénticos: se detectaron 1.260 copias casi idénticas por `aHash`; aunque el solapamiento train/val/test es 0 por `leaf_id`, la cercanía visual entre particiones puede inflar la métrica de test.
- Solo reconoce 38 clases y 14 cultivos: cualquier hoja fuera de ese catálogo debería activar la abstención; no se documenta el umbral exacto de abstención.
- ENTRENAMIENTO INESTABLE EN FP16/MPS: la época 18 colapsó a NaN sin `GradScaler`; el autor eliminó `last.pt`. Cualquier reproducción del entrenamiento en MPS debe usar `GradScaler`.
- Formato y compatibilidad: se etiqueta como ONNX pero la documentación describe `best.pt` en PyTorch; no hay variantes cuantizadas a INT8 ni GGUF para despliegue en entornos de borde.
- Infraestructura no validada: no hay soporte documentado de FastAPI para despliegue en contenedor, ni pruebas de carga, autenticación o concurrencia.
- El proyecto incluye material educativo (`LEARN.md`) y una auditoría de datos (`data/README.md`); esos documentos no aportan garantías de precisión adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/opoku-kwame/plant-disease-cnn-v2
- Dataset: https://huggingface.co/datasets/mohanty/PlantVillage
- Documentación del proyecto (`README.md`, `ARCHITECTURE.md`, `LEARN.md`, `data/README.md`): referenciada dentro de la model card, sin URL independiente disponible en la información proporcionada.
- Paper, repositorio de código, blog y demo: no disponibles en la información proporcionada.
