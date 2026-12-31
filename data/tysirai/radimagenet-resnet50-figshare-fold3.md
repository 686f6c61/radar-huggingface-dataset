# tysirai/RadImageNet-ResNet50-Figshare-fold3

## Resumen

tysirai/RadImageNet-ResNet50-Figshare-fold3 es un modelo de clasificación de imágenes médicas (multiclase) publicado por TysirAI el 27 de diciembre de 2026. Se trata de un "rebuild" que combina un codificador ResNet50 preentrenado en RadImageNet (congelado) con una cabeza lineal de regresión logística que clasifica tumores cerebrales en tres clases: meningioma, glioma y tumor pituitario. El modelo usa una arquitectura ResNet50 de aproximadamente 25,6 millones de parámetros en la parte convolucional, más una cabeza lineal de tamaño reducido.

El modelo es relevante como ejemplo de flujo de trabajo de "linear probing" reproducible sobre un backbone médico abierto: en lugar de reentrenar el codificador completo, congela las características de RadImageNet-ResNet50 y ajusta únicamente una regresión logística sobre las características estandarizadas. Es el pliegue 3 de una validación cruzada de 5 pliegues, entrenado sobre los pliegues 1, 2, 4 y 5 (2.492 filas) del dataset tysirai/Figshare-Brain-Tumor-Cls@v1.

La ficha no dispone de información sobre longitud de contexto, cuantizaciones, idiomas ni resultados de benchmarks más allá de las métricas del pliegue 3, que se indican en la sección correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (codificador congelado) + cabeza lineal (regresión logística) |
| Parametros totales | Codificador ResNet50 (~25,6 M) + cabeza lineal (no detallada); total no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación visual) |
| Licencia | MIT (código y pesos); datos de entrenamiento con términos propios |
| Formato de pesos | safetensors (head.safetensors); el codificador se descarga en la primera carga desde tysirai/RadImageNet-ResNet50 |
| Pipeline | image-classification |
| Dataset de preentrenamiento | RadImageNet |
| Dataset de ajuste | tysirai/Figshare-Brain-Tumor-Cls@v1 (fold1, fold2, fold4, fold5) |
| Numero de clases | 3 (meningioma, glioma, tumor pituitario) |
| Version | v1 |
| Libreria | tysirai (requiere TysirAI v0.1.7 o superior) |

## Arquitectura y entrenamiento

El modelo usa un codificador ResNet50 preentrenado en RadImageNet, mantenido congelado durante el ajuste. Las características extraídas (salida `enc:features`) se estandarizan y se pasan a una regresión logística de scikit-learn que actúa como cabeza de clasificación. El hiperparámetro de regularización C = 0,1 se eligió mediante balanced accuracy sobre 249 filas (10 % de las filas de entrenamiento, agrupando pacientes enteros, semilla 0), y después la cabeza se reentrenó con las 2.492 filas de los pliegues 1, 2, 4 y 5.

El cntrenamiento se realizó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se menciona uso de RLHF, DPO ni técnicas de ajuste por preferencias, dado que es un modelo discriminativo de visión. La receta empleada es `probe/1` (archivo `radimagenet-resnet50-figshare-v1.yaml`), y el pliegue 3 se reserva íntegramente como conjunto de test en el protocolo de validación cruzada `brain/figshare-fold3@v1`.

## Capacidades

- Clasificación multiclase de imágenes médicas de cerebro en tres categorías: meningioma, glioma y tumor pituitario.
- Extracción de características mediante el codificador ResNet50 preentrenado en RadImageNet.
- Proporciona logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Interfaz de inferencia con TysirAI: entrada de tipo `image` (tensor B×3×H×W) y salida tensorial.
- Verificación de integridad de los pesos del codificador por SHA-256 en la primera carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto, por su naturaleza de clasificador visual.
- Conjunto de fidelidad definido con tolerancias (`cls:probs` atol 1e-4; `cls:logits` atol 1e-3; `cls:label` exacto).

## Casos de uso

- Investigación en clasificación de tumores cerebrales: permite reproducir resultados de un protocolo de validación cruzada de 5 pliegues sin reentrenar el codificador, útil para estudios comparativos de transfer learning en radiología.
- Prototipado de pipelines de triaje radiológico: sirve como línea base para evaluar la viabilidad de clasificación automática de meningioma, glioma y tumor pituitario antes de invertir en modelos más grandes.
- Punto de partida para ajuste fino adicional: las características congeladas de RadImageNet-ResNet50 pueden reutilizarse para nuevas tareas con un coste de cómputo reducido (solo se ajusta una cabeza).
- Docencia y formación en aprendizaje profundo médico: el modelo es un ejemplo autocontenido de linear probing con trazabilidad de receta, hardware y conjunto de datos, adecuado para prácticas de reproducibilidad.
- Evaluación de herramientas MLOps: útil para validar pipelines de descarga con verificación SHA-256, seguimiento de versiones (v1) y fidelidad numérica entre entornos.
- Base para experimentos de interpretabilidad: al usar un backbone ResNet50 estándar, es sencillo aplicar Grad-CAM u otras técnicas sobre las características `enc:features` antes de la cabeza lineal.
- Comparación con otros pliegues del mismo protocolo (`tysirai/RadImageNet-ResNet50-Figshare`, pliegue 1): permite medir la variabilidad entre pliegues de la validación cruzada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación proporcionados corresponden al pliegue 3 del protocolo `brain/figshare-fold3@v1`:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,889 (intervalo 95 %: 0,863–0,914, remuestreo de cortes) |
| Accuracy | 0,893 |
| Macro F1 | 0,885 |
| Balanced accuracy en selección de C (10 % de entrenamiento) | 0,8919 |

Nota del autor: el intervalo remuestrea cortes; un tablero que remuestree pacientes enteros obtendrá un intervalo más amplio.

## Requisitos de hardware

- El entrenamiento del modelo se realizó en una GPU NVIDIA L4; la cabeza lineal (regresión logística) es ligera y puede ejecutarse en CPU.
- La inferencia del codificador ResNet50 requiere GPU para uso intensivo en producción; en CPU es viable para lotes pequeños, aunque con latencia mayor.
- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un ResNet50 en precisión FP32 ocupa del orden de 100 MB de pesos, pero no se ha confirmado en este modelo.
- GPU recomendadas: NVIDIA L4 (confirmada en entrenamiento); no se especifican otras.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el tamaño del codificador es compatible en principio, pero no se ha verificado.
- Opciones de despliegue: librería TysirAI (v0.1.7 o superior) mediante `tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare-fold3@v1")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de visión y no un LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare-fold3 (pliegue 3) | ResNet50 congelado + regresión logística | ~25,6 M (codificador) + cabeza | no aplica | Balanced accuracy 0,889 en pliegue 3 | MIT (pesos y código) | Hugging Face, 186 descargas |
| tysirai/RadImageNet-ResNet50-Figshare (pliegue 1) | Mismo esquema, pliegue 1 | Mismo | no aplica | no disponible en esta ficha | MIT | Hugging Face |
| tysirai/RadImageNet-ResNet50@v1 (codificador) | ResNet50 preentrenado en RadImageNet | no detalla | no aplica | no disponible | no disponible en esta ficha | Hugging Face |
| ResNet50 en ImageNet (referencia) | Clasificación natural | 25,6 M | no aplica | no comparable en tareas médicas | MIT (torchvision) | Disponible | 

No se han encontrado en la información proporcionada otros modelos comparables en la categoría de clasificación de tumores cerebrales con ResNet50 y RadImageNet.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el propio autor indica que no es para diagnóstico.
- Solo debe evaluarse en el pliegue 3: el modelo se entrenó con los pliegues 1, 2, 4 y 5, por lo que evaluarlo en esos pliegues produciría resultados optimistas e inválidos.
- El intervalo de confianza publicado asume remuestreo de cortes, no de pacientes; en una evaluación real por paciente el intervalo será más amplio.
- No almacena los pesos del codificador en el repositorio: la primera carga requiere acceso a Hugging Face y verificación SHA-256. Si el commit fijado no está disponible, la carga fallará.
- Licencia de los datos de entrenamiento: RadImageNet requiere solicitud con términos no especificados en el repositorio, y el dataset de Figshare tiene CC-BY-4.0. Aunque los pesos son MIT, el uso de los datos de origen puede estar sujeto a condiciones adicionales.
- No es un modelo generativo ni multimodelo: no soporta texto, tool calling ni agentes.
- Riesgo de alucinación no aplicable en un clasificador, pero sí de falsos positivos y negativos sobre clases tumorales, sin información sobre matriz de confusión.
- No se indica el número de parámetros de la cabeza lineal ni su tamaño exacto.
- Sesgos conocidos por distribución de datos: no se ha publicado información sobre composición demográfica de los pacientes de Figshare ni de RadImageNet.
- El tamaño del repositorio es 0,0 GB, coherente con la ausencia de pesos del codificador; el único archivo pesado será `head.safetensors`, de tamaño no indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold3
- Codificador RadImageNet-ResNet50: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Dataset de ajuste: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls@v1
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml
- Repositorio del framework TysirAI: https://github.com/tysirai/tysirai
- Ejemplos de uso (imagen de muestra): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Paper RadImageNet: https://doi.org/10.1148/ryai.210315
- Código y pesos originales de RadImageNet: https://github.com/BMEII-AI/RadImageNet
