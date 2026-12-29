# tysirai/MedGemma-4B-ZeroShot-Brain

## Resumen

MedGemma-4B-ZeroShot-Brain es un modelo publicado por el usuario tysirai en Hugging Face, derivado de google/medgemma-4b-it (commit 290cda5eeccb) y orientado a la clasificación multiclase de tumores cerebrales a partir de imágenes de resonancia magnética (MRI). Se trata de un modelo de tipo vision-language (VLM) de 4.000 millones de parámetros usado en modo zero-shot: no se ha reentrenado, sino que se le aplica un prompt fijo y se extrae la probabilidad de cada opción en el primer token de respuesta.

El problema que aborda es la clasificación automática de tres tipos de tumor (meningioma, glioma y tumor de hipófisis) sobre el conjunto Figshare, mediante scoring de opciones (vlm.ChoiceScore@1) en lugar de generación de texto libre. Técnicamente relevante por ser un ejemplo de evaluación zero-shot de un VLM médico con pesos cargados desde su repositorio original y no copiados en el repo de este modelo.

El modelo se distribuye como modelo "hosted" con la librería `tysirai`, sin pesos propios en el repositorio (tamaño 0,0 GB), y está marcado como de uso exclusivamente investigador, no apto para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (modelo de visión-lenguaje) derivado de google/medgemma-4b-it; arquitectura interna no detallada en la información disponible |
| Parámetros totales | ~4.000 millones (según el nombre del modelo y su base MedGemma-4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; la inferencia de referencia usa pesos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (pesos); código Apache-2.0 (transformers) |
| Formato de pesos | pesos externos cargados desde huggingface.co/google/medgemma-4b-it en el commit 290cda5eeccbee130f987c4ad74a59ae6f196408; no se copian en el repositorio |

## Arquitectura y entrenamiento

El modelo es una envoltura de inferencia zero-shot sobre google/medgemma-4b-it, un VLM médico entrenado por Google sobre datos médicos desidentificados, públicos y propietarios, según se indica en la model card. No se ha realizado ningún ajuste fino adicional para la tarea de clasificación de tumores cerebrales: los pesos se cargan directamente del repositorio original en el commit 290cda5eeccb.

El mecanismo de clasificación consiste en un prompt fijo con mensaje de sistema "You are an expert radiologist." y la pregunta "What type of brain tumor does this MRI slice show?" con tres opciones (A. meningioma, B. glioma, C. pituitary tumor) y la instrucción de responder solo con la letra. La probabilidad de cada clase se obtiene aplicando softmax sobre la probabilidad de su letra en el primer token de respuesta. El procesador del modelo redimensiona cada corte a 896 x 896 píxeles. No se genera texto en la inferencia. La composición exacta del dataset de entrenamiento no está publicada en su totalidad, y la model card indica que no se sabe si los cortes de Figshare forman parte de los datos de entrenamiento.

## Capacidades

- Clasificación multiclase de imágenes médicas (MRI cerebral) en tres categorías: meningioma, glioma y tumor de hipófisis.
- Inferencia zero-shot mediante scoring de opciones sin generación de texto.
- Entrada de imagen con redimensionado automático a 896 x 896 por el procesador.
- Salida de probabilidades por clase (`cls:probs`, tensor de forma B x K).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento.
- No se documentan capacidades de visión general, audio o vídeo más allá de la clasificación de imágenes indicada.

## Casos de uso

- Investigación en clasificación de tumores cerebrales sobre Figshare: el modelo permite obtener probabilidades por clase en modo zero-shot sin reentrenamiento, útil para establecer líneas base en estudios comparativos.
- Prototipado de pipelines de triaje radiológico: integrado como paso de scoring previo a revisión humana, ofrece una señal probabilística sobre el tipo de tumor.
- Evaluación de VLMs médicos: sirve como banco de pruebas reproducible para medir el rendimiento zero-shot de MedGemma en tareas de clasificación con prompt fijo.
- Docencia y formación en IA médica: su interfaz sencilla (imagen de entrada, probabilidades de salida) facilita demostraciones de clasificación multiclase.
- Validación de fidelidad numérica: la model card incluye un conjunto de fidelidad con tolerancias (atol 0.02) para comprobar la reproducibilidad de las salidas en distintos dispositivos.
- Experimentos de sensibilidad a prompt: al fijar el prompt de referencia, permite estudiar cómo varían las probabilidades al cambiar las opciones o el mensaje de sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta un conjunto de fidelidad con tolerancias numéricas (atol 0.02, rtol 0 sobre `cls:probs`), producido en una NVIDIA L4 con imágenes sintéticas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; como referencia orientativa, un modelo de ~4.000 millones de parámetros en bfloat16 requiere del orden de 8-9 GB de VRAM solo para pesos, más memoria para activaciones.
- GPU recomendadas: NVIDIA L4 (utilizada para generar las salidas de fidelidad); no se especifican otras.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante la librería `tysirai` con `tysirai.load("hf://tysirai/MedGemma-4B-ZeroShot-Brain@v1")`; los pesos subyacentes provienen de google/medgemma-4b-it.
- Latencia y throughput: no disponibles. La model card advierte de que un VLM puede puntuar de forma distinta en otro dispositivo o versión de librería.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedGemma-4B-ZeroShot-Brain | ~4B (base) | no disponible | Clasificación MRI cerebral zero-shot | Health AI Developer Foundations ToU | Hugging Face (hosted, pesos externos) |
| google/medgemma-4b-it | ~4B | no disponible | VLM médico general (generación e imagen) | Health AI Developer Foundations ToU | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente que no es apto para diagnóstico.
- Riesgo de fuga de datos: no se sabe si los cortes de Figshare estaban incluidos en los datos de entrenamiento de MedGemma, lo que podría inflar los resultados.
- Riesgo de alucinación y calibración: la clasificación se basa en la probabilidad del primer token de la letra; no se documenta calibración de estas probabilidades.
- Variabilidad entre dispositivos: las salidas pueden diferir según la GPU o la versión de la librería; la fidelidad solo se garantiza con la tolerancia indicada (atol 0.02).
- Licencia restrictiva: los pesos están sujetos a los Health AI Developer Foundations Terms of Use, que imponen condiciones adicionales para uso comercial.
- Idiomas y contexto: no disponibles; no se documenta soporte multilingüe ni longitud de contexto.
- Dependencia de pesos externos: el repositorio no contiene los pesos; requiere acceso al repositorio original en el commit especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MedGemma-4B-ZeroShot-Brain
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (2025): https://arxiv.org/abs/2507.05201
- Ejemplos de código y muestra de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- README de las muestras y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
