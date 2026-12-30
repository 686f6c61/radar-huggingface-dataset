# perceptrons-lab/Pneumonia-Xray-ensemble

## Resumen

Pneumonia-Xray-ensemble es un conjunto de tres redes neuronales convolucionales (ConvNeXt-Tiny ajustada con Optuna, ResNet-18 y una CNN pequeña, ambas entrenadas desde cero) publicadas por perceptrons-lab para clasificar radiografías de tórax infantiles en dos clases: normal o neumonía. El modelo se entrenó sobre el conjunto de datos pediátrico de Kermany et al. (2018) y se distribuye como módulos TorchScript trazados que aceptan lotes uint8 de forma (B, 1, 256, 256) y devuelven directamente la probabilidad de neumonía promediada sobre tres vistas de test-time augmentation (centro, completa y zoom).

Su relevancia no reside en el rendimiento bruto (ROC AUC de 0,986 en la mitad de evaluación del split oficial de test), sino en que acompaña a un estudio de auditoría sobre atajos de formato de fichero y brechas de transferencia externa: el propio autor documenta que, sobre 1.077 radiografías pediátricas del conjunto externo VinDr-PCXR (Hanói), el AUC cae a 0,722 y el umbral de cribado solo detecta 1 de 170 imágenes con neumonía. Es, por tanto, un artefacto de investigación y docencia, no un dispositivo médico.

El repositorio ocupa 0,2 GB e incluye los tres pesos, un script `inference.py`, un fichero `preprocessing.json` con la regla de redimensionado, la temperatura y los umbrales, y un `label_map.json` con el mapeo 0 = NORMAL, 1 = PNEUMONIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de tres CNN: ConvNeXt-Tiny (inicializada con pesos ImageNet y ajustada con Optuna), ResNet-18 desde cero y una CNN pequeña desde cero |
| Parámetros totales | No disponible (tamaños de fichero: 112 MB, 45 MB y 10 MB en TorchScript) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen; entrada fija de 256 x 256 píxeles en escala de grises) |
| Tipos de cuantización | No disponible; los pesos se distribuyen en float32 trazados con TorchScript |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT (pesos y código); las imágenes de entrenamiento son CC BY 4.0 |
| Formato de pesos | TorchScript (`.torchscript.pt`), tres ficheros |

## Arquitectura y entrenamiento

El ensemble combina tres clasificadores binarios de imagen entrenados de forma independiente y promedia sus salidas tras aplicar una escala de temperatura. Cada módulo TorchScript incorpora internamente la normalización y realiza test-time augmentation sobre tres vistas (centro, imagen completa y zoom), de modo que la probabilidad devuelta ya es la media de esas vistas. La inferencia decodifica la imagen a escala de grises mediante decodificación borrador de JPEG, la redimensiona a 256 x 256 con interpolación por área de OpenCV y aplica después la temperatura T = 0,3555 y el umbral de cribado 0,7062, ambos ajustados sobre la mitad de calibración del split de test de Kermany. El autor advierte de que usar el filtro BOX de PIL en lugar del redimensionado de OpenCV reduce el AUC de 0,986 a 0,984.

El entrenamiento partió de 5.824 imágenes tras eliminar duplicados, divididas por paciente en 4.452 de entrenamiento y 754 de validación; el split oficial de test se partió en 310 imágenes de calibración y 308 de evaluación. Se ejecutaron 70 entrenamientos (7 redes x 5 semillas x 2 versiones de datos: ficheros originales y todos reguardados a JPEG q75). La configuración usó AdamW, label smoothing de 0,1, pesos de clase, precisión bfloat16, rotaciones y escalados suaves, sin volteos, y una única RTX PRO 6000. Este ensemble es el mejor de los ensembles de semilla 0 sobre la mitad de calibración con ficheros originales.

## Capacidades

- Clasificación binaria de radiografías de tórax infantiles en normal frente a neumonía, con salida de probabilidad calibrada y etiqueta según umbral.
- Integración de tres vistas de test-time augmentation (centro, completa, zoom) dentro del propio módulo exportado.
- Normalización incluida en el grafo TorchScript: la entrada esperada es un lote uint8 de forma (B, 1, 256, 256).
- Inferencia por lotes sin código de entrenamiento, mediante `inference.py` o llamando directamente a los módulos con `torch.jit.load`.
- Calibración de probabilidades mediante escalado de temperatura (ECE de 0,029 tras escalar, frente a 0,159 antes).
- No dispone de generación de texto, tool calling, capacidades de agente, visión general ni soporte multilingüe: es exclusivamente un clasificador de imagen médica de una única modalidad.

## Casos de uso

- Docencia e investigación sobre atajos de aprendizaje: el modelo sirve como caso de estudio reproducible de cómo un clasificador puede alcanzar AUC de 0,986 en validación interna y degradarse a 0,722 en un hospital distinto, gracias a que el repositorio incluye los pesos exactos evaluados en el artículo.
- Auditoría de conjuntos de datos médicos: comparar el rendimiento con ficheros originales frente a ficheros reguardados a JPEG q75 permite medir cuánto depende un pipeline del formato de compresión y de los metadatos, un atajo que en este conjunto separa las clases con AUC de 0,9996 usando solo metadatos.
- Evaluación de calibración y umbrales en investigación clínica: el fichero `preprocessing.json` documenta temperatura y umbral, lo que permite reproducir experimentos de cribado con margen y estudiar la variabilidad de umbrales fijados sobre 310 imágenes.
- Prototipado de pipelines de triaje en entornos controlados de laboratorio: con una sola GPU de consumo se puede procesar un lote de radiografías y obtener probabilidades calibradas para estudiar curvas ROC y PR antes de plantear cualquier validación externa.
- Análisis de sensibilidad a la resolución y al tamaño de imagen: el autor documenta que las imágenes normales de test son más grandes que las de neumonía y que las redes empeoran en imágenes normales de tamaño pequeño (AUC de 0,86 frente a 0,94 en subconjuntos aleatorios del mismo tamaño), lo que convierte al modelo en una herramienta para estudiar sesgos por tamaño.
- Referencia negativa en transferencia entre dominios: sirve para ilustrar que reajustar temperatura y umbral sobre datos de otro hospital corrige la calibración pero no el ordenamiento (AUC de 0,722 en VinDr-PCXR), útil al diseñar protocolos de validación externa.

## Benchmarks y rendimiento

Evaluación sobre la mitad de 308 imágenes del split oficial de test, no usada para entrenamiento, selección de modelo, temperatura ni umbrales, verificada con `inference.py` del repositorio:

| Métrica | Valor | IC 95% |
|---|---|---|
| ROC AUC | 0,986 | 0,972 a 0,996 (bootstrap por paciente) |
| Sensibilidad con umbral 0,706 | 0,943 (181 de 192) | 0,900 a 0,968 |
| Especificidad con umbral 0,706 | 0,940 (109 de 116) | 0,881 a 0,970 |
| ECE tras escalado de temperatura | 0,029 (0,159 antes del escalado) | No disponible |

Resultado en el conjunto externo VinDr-PCXR (1.077 radiografías pediátricas, Hanói):

| Métrica | Valor | IC 95% |
|---|---|---|
| ROC AUC | 0,722 | 0,677 a 0,766 |
| Probabilidad media | 0,008 | No disponible |
| Imágenes con neumonía detectadas con el umbral 0,706 | 1 de 170 | No disponible |

Diferencias de entrenamiento frente a exportación: el código de entrenamiento en bfloat16 dio T = 0,356 y umbral 0,708; los ficheros exportados en float32 dieron T = 0,3555 y umbral 0,7062, con una diferencia máxima de probabilidad de 0,0035 sobre las imágenes de evaluación.

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval y similares no aplican a esta tarea) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros (112 MB, 45 MB y 10 MB) y una entrada de 256 x 256 en float32, el conjunto cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 6000; para inferencia basta una GPU de consumo, ya que el mayor de los tres modelos es ConvNeXt-Tiny.
- Caben en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o similares con al menos unos pocos GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: TorchScript con `torch.jit.load`, que requiere torch 2.11 o cualquier versión que conserve `torch.jit.load`; el repositorio incluye `inference.py` con dependencias numpy, pillow, opencv-python-headless y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pneumonia-Xray-ensemble (perceptrons-lab) | No disponible (3 CNN; 167 MB de pesos) | Imagen 256 x 256 en escala de grises | ROC AUC 0,986 interno; 0,722 en VinDr-PCXR | MIT | Hugging Face y GitHub |
| ConvNeXt-Tiny ajustada (componente del ensemble) | No disponible | Imagen 256 x 256 | Incluida en el AUC 0,986 del ensemble (sin métrica individual publicada) | MIT | Incluida en el repositorio |
| ResNet-18 desde cero (componente del ensemble) | No disponible | Imagen 256 x 256 | Incluida en el AUC 0,986 del ensemble (sin métrica individual publicada) | MIT | Incluida en el repositorio |
| CNN pequeña desde cero (componente del ensemble) | No disponible | Imagen 256 x 256 | Incluida en el AUC 0,986 del ensemble (sin métrica individual publicada) | MIT | Incluida en el repositorio |

No se han proporcionado en la información disponible otros modelos comparables externos de clasificación de neumonía pediátrica en radiografía de tórax.

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor lo describe como modelo de investigación y docencia.
- Rendimiento en datos externos: en 1.077 radiografías pediátricas de VinDr-PCXR el AUC cayó a 0,722 (IC 0,677 a 0,766), las probabilidades colapsaron a una media de 0,008 y el umbral de cribado solo detectó 1 de 170 casos de neumonía. Reajustar temperatura y umbral en mitad de esos datos corrigió la calibración pero no el ordenamiento. No debe reutilizarse este umbral en imágenes de otro hospital.
- Atajo de formato de fichero en los datos: las imágenes normales se guardaron a calidad JPEG ~95 con etiqueta DPI y las de neumonía a ~75 sin ella; un modelo basado solo en metadatos separa las clases con AUC 0,9996. Las redes lo usan poco (reguardar una imagen con la calidad de la otra clase mueve la probabilidad menos de 0,005 de media), pero el sesgo subyacente está en el conjunto de entrenamiento.
- Sesgo por tamaño de imagen: las imágenes normales de test son más grandes que las de neumonía; en imágenes normales de tamaño pequeño el rendimiento baja (AUC de 0,86 frente a 0,94 en subconjuntos aleatorios del mismo tamaño), por lo que cabe esperar más falsos positivos en películas normales pequeñas.
- Umbrales frágiles: los umbrales fijados sobre 310 imágenes son ruidosos; un umbral de sensibilidad del 95 % solo alcanzó el 95 % en las siguientes 308 imágenes en 3 de 10 ensembles. Para garantías, el autor remite a la regla de cribado con margen del artículo.
- Dominio restringido: una sola procedencia hospitalaria, pacientes infantiles de 1 a 5 años y una prevalencia de neumonía del 62 % en el split de test, muy por encima de la esperable en una clínica real, lo que reduce drásticamente el valor predictivo positivo en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos con consecuencias clínicas si se usa sin supervisión.
- Licencia: MIT permite uso comercial y modificación, pero la licencia no cubre las imágenes de entrenamiento (CC BY 4.0) ni los datos de VinDr-PCXR, que tienen licencia restringida y no se incluyen en el repositorio.
- Compatibilidad de despliegue: los módulos dependen de `torch.jit.load`, con riesgo de rotura en versiones futuras de PyTorch; el autor recomienda explícitamente torch 2.11.

## Enlaces

- Hugging Face: https://huggingface.co/perceptrons-lab/Pneumonia-Xray-ensemble
- Repositorio de código y notebooks: https://github.com/Muhammad-Elias-Muhammadi/pneumonia-xray-shortcut-audit
- Conjunto de datos Kermany et al. (2018), Mendeley Data v3: https://doi.org/10.17632/rscbjbr9sj.3
- Artículo citado: *Beyond Saturated Validation: Auditing File Format Shortcuts and External Transfer Gaps in Paediatric Pneumonia Classifiers* (Muhammadi, M. E., 2026); no se proporciona enlace directo en la información disponible.
