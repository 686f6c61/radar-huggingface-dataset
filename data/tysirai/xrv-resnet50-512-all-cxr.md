# tysirai/XRV-ResNet50-512-All-CXR

## Resumen

XRV-ResNet50-512-All-CXR es un modelo de clasificación multilabel de radiografías de tórax publicado por TysirAI (versión v3) sobre pesos de TorchXRayVision de Joseph Paul Cohen et al. Se trata de un ResNet-50 entrenado a resolución 512x512 para predecir simultáneamente 14 patologías torácicas (atelectasia, cardiomegalia, efusión, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia).

El modelo se distribuye como artefacto "hosted" en formato safetensors (unos 23,6 millones de parámetros, repositorio de 0,1 GB) y se invoca mediante la librería `tysirai` con una interfaz de imagen de entrada y dos salidas tensoriales (probabilidades y logits). Su relevancia radica en que empaqueta en un formato reproducible y con licencia de pesos CC-BY-4.0 un baseline clásico de clasificación torácica entrenado sobre cinco datasets públicos (PadChest, NIH ChestX-ray14, RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR).

No es un modelo generativo ni multilingüe: es un clasificador de visión por ordenador de dominio médico, pensado para servir como referencia (baseline) en pipelines de cribado y en tablas comparativas de modelos CXR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional) a 512x512 |
| Parametros totales | 23.591.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (código); datos de entrenamiento: mixed |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 estándar de visión por ordenador, con cabeza de clasificación multilabel de 14 salidas, entrenado a 512x512 píxeles. La arquitectura es puramente convolucional, sin mecanismos de atención ni componentes generativos; la salida es un vector de logits por imagen que se transforma en probabilidades independientes por patología (multilabel, no softmax).

El entrenamiento se realizó sobre cinco datasets públicos: PadChest (train), NIH ChestX-ray14 (train, vía `tysirai/NIH-ChestXray14-Cls`), RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR (train). Los pesos originales provienen de TorchXRayVision (`pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt`), y la versión publicada por TysirAI los convierte a safetensors y renombra las capas bajo el nodo de red del grafo, sin modificar los valores. Según la propia model card, el script de entrenamiento de TorchXRayVision divide las imágenes de forma aleatoria por paciente y no con el split oficial de NIH, por lo que es probable que imágenes del split de test oficial de NIH estén presentes en el entrenamiento: esto invalida una evaluación estrictamente limpia sobre NIH14. No se documentan detalles de función de pérdida, épocas, aumentos de datos ni regularización más allá del nombre del checkpoint (`e400`, que sugiere 400 épocas).

## Capacidades

- Clasificación multilabel de 14 hallazgos en radiografía de tórax: atelectasis, cardiomegaly, effusion, infiltration, mass, nodule, pneumonia, pneumothorax, consolidation, edema, emphysema, fibrosis, pleural_thickening y hernia.
- Salida simultánea de probabilidades (`multilabel:probs`) y logits (`multilabel:logits`) para un lote de imágenes `Tensor(B, K)`.
- Inferencia sobre imágenes individuales o en lote mediante la API `tysirai.load("hf://tysirai/XRV-ResNet50-512-All-CXR@v3")`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo "thinking" ni etiquetas think.
- No incorpora visión general fuera del dominio de radiografía de tórax.

## Casos de uso

- Cribado preliminar en radiografía de tórax: el modelo devuelve 14 probabilidades por imagen, lo que permite priorizar estudios con alta probabilidad de neumotórax, efusión o cardiomegalia antes de la lectura del radiólogo.
- Baseline en investigación y benchmarking: al estar entrenado sobre cinco datasets y publicarse con métricas por patología en NIH14, sirve como referencia reproducible para comparar modelos CXR más nuevos en la misma tabla.
- Sistemas de triaje en urgencias: la salida multilabel permite ordenar la cola de lectura según la probabilidad de hallazgos críticos (neumotórax, derrame, consolidación).
- Control de calidad de datasets: ejecutar el modelo sobre un conjunto de radiografías etiquetadas y analizar discrepancias entre la etiqueta original y la predicción para detectar ruido de etiquetado.
- Preetiquetado asistido para anotación: generar probabilidades preliminares que un anotador humano revisa, acelerando la construcción de nuevos conjuntos etiquetados.
- Integración en pipelines de imagen médica: al exponer logits y probabilidades como tensores, se puede encadenar con umbrales calibrados por patología y con sistemas de alerta en PACS.
- Evaluación de generalización cruzada: comparar el rendimiento del modelo entre los distintos datasets de origen (NIH, PadChest, VinDr) para estudiar sesgos de dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset NIH14, split test, revisión v1, `tysirai/NIH-ChestXray14-Cls`; métrica AUROC, `verified: false`):

| Patologia | AUROC |
|---|---|
| Hernia | 93.65 |
| Emphysema | 90.45 |
| Cardiomegaly | 89.67 |
| Pneumothorax | 88.13 |
| Edema | 85.69 |
| Fibrosis | 84.86 |
| Effusion | 82.64 |
| Mass | 81.66 |
| Nodule | 77.87 |
| Pleural thickening | 77.53 |
| Atelectasis | 75.72 |
| Consolidation | 75.17 |
| Infiltration | 71.38 |
| Pneumonia | 69.66 |
| **Media (auroc_mean)** | **81.72** |

La misma tabla se repite en el model-index como "cxr/nih14@v1 average" sobre `tysirai/Chest-X-ray-Leaderboard-results` (revisión 2026.2, run `d8fd3faf94c56e7c`). No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, sobre PadChest o VinDr-CXR) ni métricas distintas de AUROC.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 23,6 millones de parámetros; en fp32 ocupa aproximadamente 94 MB de pesos, más el coste de activaciones a 512x512. Con un lote pequeño cabe holgadamente en menos de 2 GB de VRAM; con lotes grandes el cuello de botella es la memoria de activaciones, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema. En CPU también es viable para inferencia por lotes moderados.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante, con margen).
- Opciones de despliegue: la vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/XRV-ResNet50-512-All-CXR@v3")`). Al ser pesos safetensors de un ResNet-50, también puede cargarse con PyTorch/torchvision si se reconstruye la arquitectura, y exportarse a ONNX o TensorRT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada. En una RTX 4090, un ResNet-50 a 512x512 procesa típicamente decenas de imágenes por segundo, pero no hay cifras oficiales para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-ResNet50-512-All-CXR (este) | 23,6 M | imagen 512x512 | AUROC medio 81,72 en NIH14 (declarado) | CC-BY-4.0 (pesos), Apache-2.0 (código) | Hugging Face, vía `tysirai` |
| TorchXRayVision ResNet-50 (pesos originales) | ~23,6 M | imagen 512x512 | mismos pesos, mismas métricas | CC-BY-4.0 | GitHub releases de TorchXRayVision |
| TorchXRayVision DenseNet-121 | no disponible en la información | imagen 512x512 | no disponible en la información | CC-BY-4.0 | GitHub releases de TorchXRayVision |
| Otros clasificadores CXR de la literatura | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita a los pesos originales de TorchXRayVision, ya que la información proporcionada no incluye resultados de otros modelos en la misma tabla. Cualquier comparación numérica con DenseNet-121 u otros baselines requeriría consultar la tabla pública referenciada (`tysirai/Chest-X-ray-Leaderboard-results`).

## Limitaciones y advertencias

- Fuga de datos probable: según la model card, el script de entrenamiento de TorchXRayVision divide por paciente de forma aleatoria y no con el split oficial de NIH, por lo que imágenes del test oficial de NIH14 pueden estar en el entrenamiento. Las métricas de NIH14 están, por tanto, potencialmente infladas.
- Métricas no verificadas: todos los valores del model-index están marcados con `verified: false`; son resultados declarados por el autor, no auditados de forma independiente.
- Dominio estricto: solo clasifica radiografía de tórax en 14 patologías; no es un modelo de visión general ni admite texto, audio u otras modalidades.
- Sin información sobre sesgos: no se documentan análisis de sesgo por sexo, edad, etnia ni por centro hospitalario, algo crítico en imagen médica.
- Riesgo de alucinación en sentido clínico: como clasificador, puede producir falsos positivos y falsos negativos; no debe usarse como diagnóstico autónomo sin validación clínica y supervisión profesional.
- Licencia: los pesos son CC-BY-4.0 (uso comercial permitido con atribución), el código Apache-2.0, pero los datos de entrenamiento son "mixed", por lo que la cadena de licencias de los datasets subyacentes debe revisarse antes de un uso comercial.
- Sin datos de calibración: no se publican curvas de calibración ni umbrales recomendados por patología; los logits no deben interpretarse directamente como probabilidades clínicas sin calibración.
- Repositorio pequeño y sin tracción: 259 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento continuado ni de soporte comunitario.
- No se documenta el preprocesado exacto (normalización, recorte, redimensionado) más allá de la resolución 512x512, lo que puede provocar discrepancias si se integra fuera de la librería `tysirai`.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-ResNet50-512-All-CXR
- Dataset NIH14 usado en la evaluación: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Dataset VinDr-CXR: https://huggingface.co/datasets/tysirai/VinDr-CXR-Cls
- Tabla de resultados del leaderboard CXR: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Paper TorchXRayVision: https://arxiv.org/abs/2111.00595
- Paper sobre generalización cruzada en rayos X: https://arxiv.org/abs/2002.02497
- Código original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
