# tysirai/RadImageNet-ResNet50-Figshare-fold4

## Resumen
`tysirai/RadImageNet-ResNet50-Figshare-fold4` es un clasificador de imagen médica multiclase publicado por TysirAI el 27 de diciembre de 2026. No es un modelo entrenado de cero: es un *rebuild* que combina un codificador CNN ResNet-50 preentrenado en RadImageNet (radiología) y congelado, y una cabeza lineal de regresión logística entrenada para discriminar tres tipos de tumor cerebral: meningioma, glioma y tumor de hipófisis. El resultado se expone mediante la librería `tysirai` (v0.1.7 o superior) como un pipeline de clasificación de imagen con salidas `cls:logits`, `cls:probs` y `cls:label`.

El interés actual del modelo es metodológico: sirve como pieza de una validación cruzada de cinco particiones sobre el conjunto de datos Figshare Brain Tumor descargado de Figshare. Esta ficha corresponde a *fold4*, uno de los cinco modelos de la serie (la variante `tysirai/RadImageNet-ResNet50-Figshare` es la de *fold1*). Sobre el pliegue reservado reporta una exactitud equilibrada de 0,891, una precisión de 0,909 y un macro F1 de 0,888. Está pensado exclusivamente para investigación y su model card advierte de forma explícita que no debe usarse para diagnóstico.

En cuanto a escala, el repositorio no almacena pesos del codificador (pesa 0,0 GB): en la primera carga los descarga de `https://huggingface.co/tysirai/RadImageNet-ResNet50` en un commit fijado y verifica su SHA-256. Los pesos de la cabeza se guardan en `head.safetensors`. La licencia declarada es MIT tanto para código como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (codificador congelado, preentrenado en RadImageNet) + cabeza lineal de regresión logística (scikit-learn) |
| Parametros totales | No disponible (la model card no indica el recuento de parámetros de la ResNet-50 ni de la cabeza) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen; no se especifica resolución de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto; las etiquetas de clase son de tipo tumor: meningioma, glioma, pituitary tumor) |
| Licencia | MIT (código y pesos); datos de entrenamiento: RadImageNet (bajo petición, términos no indicados) y CC-BY-4.0 (Figshare) |
| Formato de pesos | `safetensors` (`model.safetensors` con el codificador descargado en la primera carga, `head.safetensors` con la cabeza) |

## Arquitectura y entrenamiento
El modelo es un *linear probe* sobre un extractor de características congelado. El codificador es la ResNet-50 de RadImageNet (`tysirai/RadImageNet-ResNet50@v1`, sin modificar) y se extraen las características de la capa `enc:features`. La cabeza es una regresión logística de scikit-learn aplicada sobre características estandarizadas (la estandarización se pliega dentro de la cabeza), con regularización `C = 0.001`, valor elegido entre `1e-05`, `0.0001`, `0.001`, `0.01`, `0.1`, `1` y `10` mediante exactitud equilibrada sobre una partición de validación del 10 % de las filas de entrenamiento (244 filas, agrupando pacientes completos), que dio una exactitud equilibrada de 0,8648. Posteriormente la cabeza se reentrenó con las 2.436 filas de entrenamiento de los pliegues *fold1*, *fold2*, *fold3* y *fold5*, con semilla 0.

No hay ajuste fino de la CNN ni etapas de RLHF o DPO (no aplica a un modelo de clasificación). Los datos proceden de `tysirai/Figshare-Brain-Tumor-Cls@v1` (particiones fold1, fold2, fold3 y fold5) para entrenamiento y de RadImageNet para el preentrenamiento del codificador. La receta completa es `src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml` dentro del repositorio de TysirAI. El entrenamiento se realizó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La model card señala que el ajuste no registró un commit que contuviera su código, y que el codificador se leyó de una copia local aunque la receta nombre la versión publicada.

## Capacidades
- Clasificación de imágenes médicas en tres clases: meningioma, glioma y tumor de hipófisis.
- Salida probabilística (`cls:probs`), logits (`cls:logits`) y etiqueta predicha (`cls:label`, entero int64 por elemento del lote).
- Procesamiento por lotes: las salidas tienen forma `(B, C)` y `(B,)`, por lo que admite inferencias con lote (batch).
- Extracción implícita de características mediante el codificador `enc:features`, reutilizado del backbone ResNet-50 de RadImageNet.
- Uso como componente de un protocolo de validación cruzada de cinco particiones (`brain/figshare-fold4@v1`).
- Interfaz de carga mediante la librería `tysirai` con referencia `hf://tysirai/RadImageNet-ResNet50-Figshare-fold4@v1`.
- Verificación de integridad: comprobación SHA-256 de los pesos descargados del codificador.
- Conjunto de fidelidad (`fidelity`) con tolerancias definidas para `cls:probs` (atol 0,0001, rtol 0), `cls:logits` (atol 0,001, rtol 0) y `cls:label` (atol 0, rtol 0).

## Casos de uso
- Investigación en clasificación de tumores cerebrales: el modelo sirve para reproducir las métricas del pliegue 4 de la validación cruzada y comparar el comportamiento de un *linear probe* con el de otros métodos de ajuste fino sobre el mismo conjunto Figshare.
- Análisis de transferencia desde radiólogos sintéticos: permite estudiar cuánta información útil sobrevive a partir del preentrenamiento en RadImageNet cuando la cabeza es una regresión logística simple y el codificador está congelado.
- Evaluación de la variabilidad entre pliegues: junto con los modelos de los otros pliegues (fold1 a fold5), permite medir cuánto varía la exactitud equilibrada entre particiones y si la diferencia se debe a la heterogeneidad de pacientes.
- Construcción de líneas base para comparativas: ofrece una referencia barata para contrastar modelos de clasificación más complejos (vision transformers, CNN con ajuste completo) en la misma tarea y con el mismo protocolo de particiones.
- Prototipado de pipelines de visión médica con TysirAI: el ejemplo de carga con `tysirai.load(...)` y `PIL`/`torchvision` sirve como plantilla para integrar el modelo en un flujo de análisis por lotes de imágenes MRI.
- Validación de reproducibilidad y fidelidad numérica: el conjunto `fidelity` con tolerancias atol/rtol permite comprobar que una reimplementación del modelo reproduce las salidas previstas hasta el orden de 1e-4 en probabilidades.
- Educación y docencia sobre *linear probing* en imagen médica: sirve como ejemplo documentado de elección de hiperparámetros (`C`) con validación agrupada por paciente.

## Benchmarks y rendimiento
Los únicos resultados publicados en la información disponible corresponden al pliegue reservado (fold4) del protocolo `brain/figshare-fold4@v1`:

| Metrica | Valor |
|---|---|
| Exactitud equilibrada (*balanced accuracy*) | 0,891 (intervalo de confianza del 95 %: 0,862-0,917), re-muestreando cortes; el autor advierte que un panel que re-muestree pacientes completos obtendría un intervalo más ancho |
| Exactitud (*accuracy*) | 0,909 |
| Macro F1 | 0,888 |
| Exactitud equilibrada en validación durante la elección de `C` | 0,8648 (244 filas) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imagen. Tampoco se ofrecen comparativas numéricas con modelos externos.

## Requisitos de hardware
- Entrenamiento: la model card registra una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16; la cabeza de regresión logística es ligera, pero el codificador ResNet-50 congelado sí requiere GPU para extraer características de forma razonable.
- Inferencia: no se publican medidas de VRAM ni de latencia. Una ResNet-50 estándar (unos 25 millones de parámetros) ocupa del orden de unos cientos de MB en `fp32`; no obstante, el dato exacto no está disponible en la información.
- GPU recomendadas: no se indican; el entrenamiento documentado usa NVIDIA L4. En principio una ResNet-50 en inferencia cabe en GPU de consumo (por ejemplo, RTX 4090 o RTX 3090), aunque no hay confirmación del autor.
- Despliegue: la vía documentada es la librería `tysirai` (v0.1.7 o superior) mediante `tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare-fold4@v1")`, con descarga y verificación SHA-256 de los pesos del codificador en la primera carga. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tysirai/RadImageNet-ResNet50-Figshare-fold4` (este) | No disponible (ResNet-50 + cabeza lineal) | No aplica | Balanced accuracy 0,891; accuracy 0,909; macro F1 0,888 en fold4 | MIT (código y pesos) | Hugging Face |
| `tysirai/RadImageNet-ResNet50-Figshare` (fold1) | No disponible (mismo esquema) | No aplica | No disponible en la información | MIT | Hugging Face |
| RadImageNet ResNet-50 original (`BMEII-AI/RadImageNet`) | No disponible | No aplica | No disponible (es un codificador preentrenado, no un clasificador de tumores) | No disponible en la información (se distribuye desde el repositorio GitHub del proyecto) | GitHub BMEII-AI/RadImageNet |
| No disponible | — | — | — | — | — |

No se dispone de datos suficientes para comparar con otros clasificadores de tumores cerebrales del ecosistema open source.

## Limitaciones y advertencias
- Uso exclusivamente de investigación: la model card indica de forma explícita "Research use only; not for diagnosis". No debe utilizarse en decisiones clínicas ni como dispositivo médico.
- No se debe evaluar este modelo en otro pliegue distinto de fold4: fue entrenado con fold1, fold2, fold3 y fold5, por lo que cualquier métrica sobre esos pliegues estará contaminada.
- Los intervalos de confianza se calcularon re-muestreando cortes individuales, no pacientes completos; el propio autor advierte de que el intervalo real con pacientes agrupados sería más amplio.
- El codificador no está incluido en el repositorio (tamaño 0,0 GB): la primera carga requiere acceso a `https://huggingface.co/tysirai/RadImageNet-ResNet50` y a la librería `tysirai` v0.1.7 o superior.
- La cabeza se entrenó mediante scikit-learn y no se registró un commit que contenga su código; la reproducibilidad exacta del ajuste puede no estar garantizada.
- Riesgo de alucinación en sentido literal: un clasificador no genera texto, pero sí puede asignar alta probabilidad a clases incorrectas ante entradas fuera de distribución (cortes de imagen de otras modalidades, otras resoluciones o artefactos).
- Sesgos y generalización no disponibles: la model card no publica análisis de sesgos, distribución por sexo, edad o procedencia de los pacientes, ni tampoco resolución de entrada esperada o preprocesado de imagen.
- Los datos de entrenamiento de RadImageNet están disponibles bajo petición y sus términos no se detallan en el repositorio; los datos de Figshare se declaran bajo CC-BY-4.0.
- El código y los pesos son MIT, lo que permite uso comercial por licencia, pero la restricción de uso clínico/diagnóstico es una advertencia explícita del autor que debe respetarse en producción.
- No se documentan tipos de cuantización ni requisitos de VRAM/latencia; cualquier despliegue en producción requeriría medirlos directamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold4
- Codificador preentrenado en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Dataset de entrenamiento: `tysirai/Figshare-Brain-Tumor-Cls@v1` (referencia interna de TysirAI; no se proporciona URL directa)
- Paper RadImageNet: Mei et al., "RadImageNet: An Open Radiologic Deep Learning Research Dataset for Effective Transfer Learning", Radiology: Artificial Intelligence 4(5): e210315, 2022: https://doi.org/10.1148/ryai.210315
- Código original y pesos originales de RadImageNet: https://github.com/BMEII-AI/RadImageNet
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml
- Ejemplo de uso e imagen de muestra: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg y https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
- Licencias de los ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
