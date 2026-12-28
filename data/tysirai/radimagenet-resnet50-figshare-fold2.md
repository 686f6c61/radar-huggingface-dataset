# tysirai/RadImageNet-ResNet50-Figshare-fold2

## Resumen

RadImageNet-ResNet50-Figshare-fold2 es un modelo de clasificación multiclase de imágenes médicas publicado por el usuario tysirai dentro del ecosistema TysirAI. Se trata de un "rebuild" (reconstrucción reproducible) de un clasificador de tumores cerebrales construido sobre un encoder ResNet50 preentrenado con el dataset RadImageNet y rematado con una cabeza lineal de clasificación para tres clases: meningioma, glioma y tumor pituitario.

El modelo sigue el protocolo de validación cruzada `brain/figshare-fold2@v1`: esta variante corresponde al fold 2 y se entrenó con los folds 1, 3, 4 y 5, por lo que debe evaluarse exclusivamente sobre el fold 2. El encoder permanece congelado y la cabeza es una regresión logística de scikit-learn ajustada sobre 2.385 filas; sobre el fold 2 obtiene una balanced accuracy de 0,847, una accuracy de 0,863 y un macro F1 de 0,850.

Es relevante como ejemplo de ficha reproducible y auditable: pesos con verificación SHA-256, linaje documentado hasta el paper original de RadImageNet y el repositorio de código original, y un uso declarado restringido a investigación. No obstante, el repositorio tiene 0 GB de tamaño, 0 descargas y 0 likes, y sus pesos de encoder no se incluyen: se descargan en el primer `load` desde otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (encoder congelado) + cabeza lineal de clasificacion (regresion logistica sobre caracteristicas estandarizadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: RadImageNet (disponible bajo solicitud, terminos no indicados) y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` para el encoder, `head.safetensors` para la cabeza) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en una ResNet50 preentrenada con RadImageNet (Mei et al., "RadImageNet: An Open Radiologic Deep Learning Research Dataset for Effective Transfer Learning", Radiology: Artificial Intelligence 4(5): e210315, 2022). El encoder se mantiene congelado y proviene del repositorio `tysirai/RadImageNet-ResNet50@v1`; sobre sus características se ajusta una regresión logística de scikit-learn, con la estandarización incorporada en la propia cabeza. La regularización es C = 1, seleccionada por balanced accuracy sobre 247 filas (el 10 % de los pacientes de los folds 1, 3, 4 y 5, semilla 0), y el ajuste final usa todas las 2.385 filas de esos cuatro folds.

El entrenamiento sigue la receta `probe/1` del fichero `src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml`. La datos de entrenamiento son `tysirai/Figshare-Brain-Tumor-Cls@v1` (repetido en cuatro entradas en el linaje), correspondiente a un dataset de tumores cerebrales de Figshare con licencia CC-BY-4.0. No se documentan detalles de aumento de datos, número de épocas del encoder ni composición exacta del dataset original de Figshare. Las etiquetas de clase son tres: meningioma, glioma y tumor pituitario.

## Capacidades

- Clasificación multiclase de imágenes médicas de tumor cerebral en tres categorías: meningioma, glioma y tumor pituitario.
- Devuelve logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Interfaz de entrada única `images` de tipo imagen, con salida por lote (`Tensor(B, C)`).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: solo procesa imágenes.
- Verificación de integridad de pesos mediante SHA-256 en la primera carga.

## Casos de uso

- Clasificación de resonancias magnéticas cerebrales en investigación: el modelo puede asignar cada slice a meningioma, glioma o tumor pituitario usando la salida `cls:label` o `cls:probs`, adecuado porque su encoder está preentrenado con un dataset radiológico amplio (RadImageNet).
- Validación comparativa de pipelines de clasificación médica: sirve como referencia reproducible de balanced accuracy (0,847 en el fold 2) para contrastar otros clasificadores bajo el mismo protocolo `brain/figshare-fold2@v1`.
- Currículum de aprendizaje en transfer learning radiológico: el carácter congelado del encoder y la cabeza lineal permiten estudiar el comportamiento de un "probe" lineal sobre características de ResNet50 preentrenada, útil para docencia y experimentación.
- Auditoría de reproducibilidad: al pinchar commit de descarga y verificar SHA-256, puede integrarse en un flujo de investigación que exige trazabilidad de pesos y datos.
- Detección temprana de sesgo en modelos de imagen médica: la cabeza logística sobre características estandarizadas permite inspeccionar coeficientes y analizar qué regiones o intensidades discriminan cada clase.
- Filtrado previo en pipelines de etiquetado asistido: puede usarse para preclasificar estudios antes de revisión humana en entornos de investigación, nunca para diagnóstico.

## Benchmarks y rendimiento

| Metrica (fold 2) | Valor |
|---|---|
| Balanced accuracy | 0,847 (intervalo del 95 %: 0,816–0,875, remuestreando slices) |
| Accuracy | 0,863 |
| Macro F1 | 0,850 |

Nota del autor: el intervalo se obtiene remuestreando slices; un tablero que remuestree pacientes completos obtendrá un intervalo más ancho. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica número de parámetros de la ResNet50; una ResNet50 estándar ronda los 25 M de parámetros, pero no es un dato aportado por el modelo).
- GPU recomendadas: no especificadas. Por tratarse de una ResNet50 congelada, cabe previsiblemente en cualquier GPU consumer, pero el autor no lo documenta.
- Cabeza lineal: es una regresión logística de baja dimensionalidad; su coste es despreciable frente al encoder.
- Opciones de despliegue: carga mediante la librería `tysirai` (v0.1.7 o superior) con `tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare-fold2@v1")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Encoder | Cabeza | Fold 2 balanced accuracy | Licencia |
|---|---|---|---|---|---|
| RadImageNet-ResNet50-Figshare-fold2 (este) | Clasificación de tumor cerebral (3 clases) | ResNet50 preentrenada con RadImageNet (congelada) | Regresión logística | 0,847 | MIT |
| tysirai/RadImageNet-ResNet50-Figshare (fold 1) | Clasificación de tumor cerebral (3 clases) | ResNet50 preentrenada con RadImageNet (congelada) | Regresión logística | no disponible | MIT |
| tysirai/RadImageNet-ResNet50@v1 | Encoder base (extracción de características) | ResNet50 | no aplica | no aplica | MIT |
| Otros modelos de clasificación de tumores cerebrales sobre Figshare | Clasificación de tumor cerebral | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el propio autor declara "Research use only; not for diagnosis". No debe emplearse en contexto clínico ni como apoyo diagnóstico.
- No evaluar en otro fold: el modelo se entrenó con los folds 1, 3, 4 y 5; la evaluación únicamente es válida sobre el fold 2. Puntuarlo en otro fold constituye fuga de datos.
- El intervalo de confianza de 0,816–0,875 se calcula remuestreando slices, no pacientes; el intervalo real a nivel de paciente es más ancho.
- El encoder no está incluido en el repositorio: la primera carga descarga pesos desde `tysirai/RadImageNet-ResNet50` a un commit fijado y verifica SHA-256; sin acceso a ese repositorio la carga falla.
- Requiere TysirAI v0.1.7 o superior.
- Los términos de uso del dataset RadImageNet no están indicados en el repositorio (disponible bajo solicitud); conviene revisarlos antes de cualquier uso derivado.
- El repositorio tiene 0 GB de tamaño, 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- No se documentan sesgos conocidos del modelo, pero al entrenarse sobre un dataset de Figshare concreto puede heredar los sesgos de muestreo de ese dataset (distribución de pacientes, equipos y protocolos de imagen no detallados).
- Riesgo de alucinación: no aplica como tal, pero sí hay riesgo de clasificación errónea en clases con solapamiento radiológico; sin métricas por clase no puede dimensionarse.
- No soporta entrada de texto ni multimodalidad; solo imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold2
- Encoder base: https://huggingface.co/tysirai/RadImageNet-ResNet50@v1
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1
- Paper: Mei et al., "RadImageNet: An Open Radiologic Deep Learning Research Dataset for Effective Transfer Learning", Radiology: Artificial Intelligence 4(5): e210315, 2022 — https://doi.org/10.1148/ryai.210315
- Código original: https://github.com/BMEII-AI/RadImageNet
- Pesos originales: https://github.com/BMEII-AI/RadImageNet (RadImageNet_pytorch/ResNet50.pt)
