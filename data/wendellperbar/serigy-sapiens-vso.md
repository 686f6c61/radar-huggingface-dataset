# wendellperbar/serigy-sapiens-vso

## Resumen

Serigy Sapiens VSO es un modelo de clasificación de imágenes médicas desarrollado por el usuario wendellperbar, especializado en radiografías de tórax. Se construye mediante fine-tuning de google/medsiglip-448, el encoder visión-lenguaje médico de Google, y añade una capa de decisión tipada con calibración de confianza y predicción selectiva: el modelo no solo emite una etiqueta, sino que puede abstenerse cuando su confianza no alcanza un umbral, lo que resulta crítico en entornos clínicos donde un falso negativo tiene consecuencias graves.

La propuesta encaja en la línea de investigación de "system-one" (razonamiento rápido e intuitivo, en contraposición a pipelines de razonamiento multi-paso) y de decisiones tipadas, un patrón de diseño que obliga al modelo a devolver estructuras con tipo explícito en lugar de texto libre. Esto facilita su integración en sistemas de triaje y en pipelines de auditoría clínica donde cada predicción debe ser trazable.

El modelo es de acceso restringido (gated) en Hugging Face, requiere aceptar condiciones adicionales y se distribuye bajo la licencia Health AI Developer Foundations de Google. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere pesos compactos compatibles con despliegue en hardware moderado, aunque no se han publicado detalles sobre el número de parámetros ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder (base google/medsiglip-448) con cabeza de clasificación y capa de decisión tipada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | health-ai-developer-foundations (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/medsiglip-448, un encoder SigLIP adaptado al dominio médico que procesa imágenes de 448x448 píxeles. Sobre esa base, Serigy Sapiens VSO añade una cabeza de clasificación para hallazgos en radiografía de tórax y un mecanismo de calibración de confianza con predicción selectiva, de modo que el sistema puede rechazar la clasificación cuando la incertidumbre supera un umbral configurable. La etiqueta "typed-decisions" indica que las salidas se estructuran como objetos tipados (por ejemplo, hallazgo, probabilidad y estado de abstención) en lugar de texto libre.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. La librería declarada es "serigy", presumiblemente un framework propio del autor para construir clasificadores médicos con decisiones tipadas y calibración. El entrenamiento se presenta como fine-tuning del modelo base, no como preentrenamiento desde cero.

## Capacidades

- Clasificación de imágenes de radiografía de tórax en categorías diagnósticas (el conjunto exacto de etiquetas no está disponible).
- Calibración de confianza: produce probabilidades calibradas que permiten umbralizar decisiones.
- Predicción selectiva: puede abstenerse de clasificar cuando la confianza es insuficiente, derivando el caso a revisión humana.
- Decisiones tipadas: salidas estructuradas y parseables, adecuadas para integración en sistemas clínicos.
- Enfoque "system-one": inferencia rápida de un solo paso, sin cadena de razonamiento multi-paso.
- Procesamiento de imágenes a 448x448 píxeles heredado de MedSigLIP.
- Soporte multilingüe: no disponible (solo inglés declarado).
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Modo thinking, visión general, audio: no disponible (es un clasificador de imagen médica, no un modelo generativo multimodal).

## Casos de uso

- Triaje automatizado en urgencias: el modelo clasifica radiografías de tórax y, gracias a la predicción selectiva, deriva a revisión radiológica los casos con baja confianza, reduciendo la carga de lectura de estudios normales.
- Segunda lectura en radiología: se ejecuta como verificador sobre el informe del radiólogo y marca discrepancias entre la etiqueta predicha y el diagnóstico documentado.
- Filtrado previo en programas de cribado: procesa grandes volúmenes de radiografías en campañas de detección y prioriza las sospechosas para lectura humana.
- Auditoría de calidad de datasets: al ser un clasificador calibrado, permite etiquetar automáticamente estudios y detectar muestras mal etiquetadas o ambiguas en corpus de entrenamiento.
- Investigación en calibración médica: sirve como baseline para estudiar selective prediction y decisiones tipadas en imagen médica, comparando curvas de cobertura frente a precisión.
- Integración en pipelines clínicos con trazabilidad: las salidas tipadas permiten registrar cada decisión con su probabilidad y estado de abstención en sistemas de historia clínica electrónica.
- Docencia y simulación: clasificación de casos de ejemplo con indicación explícita de incertidumbre para formación de residentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo (8-12 GB) incluso con overhead de activaciones a 448x448.
- GPU recomendadas: no disponible; por tamaño, una RTX 3060/4060 o superior debería ser suficiente para inferencia, y A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se confirma oficialmente.
- Opciones de despliegue: la librería "serigy" es la vía declarada; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son frameworks para modelos generativos, no para clasificación de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serigy Sapiens VSO | no disponible | no aplica | Clasificación de radiografía de tórax con abstención | health-ai-developer-foundations | Gated en HF |
| google/medsiglip-448 | no disponible | no aplica | Embedding visión-lenguaje médico (zero-shot) | no disponible | Público en HF |
| Modelos de clasificación CXR tipo CheXpert/DenseNet | ~7-120 M | no aplica | Clasificación multi-etiqueta de tórax | variable | Públicos en HF/GitHub |

La comparativa cuantitativa de rendimiento no está disponible; Serigy Sapiens VSO se diferencia de MedSigLIP por la capa de calibración y abstención, y de los clasificadores CXR clásicos por las salidas tipadas y el framework propio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los modelos entrenados con radiografías de poblaciones concretas suelen degradarse en otras demografías, equipos o protocolos de adquisición.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero existe riesgo de falsos negativos y falsos positivos con confianza alta mal calibrada.
- Limitaciones de idioma: solo inglés declarado.
- Restricciones de licencia: licencia health-ai-developer-foundations de Google, con acceso restringido (gated); es imprescindible revisar los términos antes de cualquier uso comercial o clínico.
- Caveat de producción: no se han publicado métricas de validación externa, curvas de calibración ni estudios clínicos; no debe usarse como dispositivo médico sin validación regulatoria.
- El framework "serigy" y el conjunto exacto de etiquetas no están documentados en la información disponible, lo que dificulta la reproducibilidad.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wendellperbar/serigy-sapiens-vso
- Modelo base: https://huggingface.co/google/medsiglip-448
- Licencia Health AI Developer Foundations: no disponible (referencia en la model card del repositorio)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
