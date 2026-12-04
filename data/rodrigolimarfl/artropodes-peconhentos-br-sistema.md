# RodrigoLimaRFL/artropodes-peconhentos-br-sistema

## Resumen

El modelo `RodrigoLimaRFL/artropodes-peconhentos-br-sistema` es un sistema completo de reconocimiento de artrópodos venenosos de Brasil, publicado por el desarrollador independiente RodrigoLimaRFL. No se trata de un modelo único, sino de un pipeline de tres etapas que encadena detección de objetos, recorte y clasificación taxonómica, con una capa final de evaluación de riesgo sanitario. El objetivo es identificar a partir de una fotografía si un artrópodo es potencialmente peligroso para la salud humana y ofrecer información de primeros auxilios basada en fuentes oficiales brasileñas.

El componente de clasificación se construye mediante ajuste fino de BioCLIP 2 (un modelo visión-lenguaje de la familia CLIP especializado en biología, desarrollado por Imageomics), reajustando únicamente los cuatro últimos bloques del codificador visual. La detección se realiza con YOLO11m de Ultralytics. El sistema cubre 17 clases taxonómicas y hasta 864 especies de las clases objetivo, e incorpora un mecanismo de rechazo basado en *energy score* para evitar clasificaciones forzadas.

Es relevante por su enfoque de sistema de extremo a extremo orientado a un problema de salud pública concreto (accidentes por animales venenosos en Brasil) y por combinar modelos fundacionales de visión con una capa de conocimiento experto estructurado. El repositorio ocupa 0,2 GB y contiene únicamente los pesos ajustados, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline: YOLO11m (detección) + BioCLIP 2 con ajuste de los 4 últimos bloques del codificador visual (clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt) en las salidas de texto del sistema |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento con imágenes CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors y pt (PyTorch); incluye `sistema.py` como código de orquestación |

## Arquitectura y entrenamiento

El sistema es un pipeline secuencial de cuatro fases. Primero, YOLO11m detecta objetos y selecciona la caja con mayor confianza siempre que supere el umbral de 0,37. Segundo, se recorta la región detectada con un 10 % de margen. Tercero, BioCLIP 2 clasifica el recorte en tres niveles jerárquicos: grupo, clase (17 clases) y especie (864 especies de las clases objetivo), combinando la predicción del modelo ajustado y la del modelo original con un peso alfa de 0,5. Finalmente, se aplica una tabla de consulta de riesgo construida a partir del *Guia de Animais Peçonhentos do Brasil* (Ministerio de Salud, 2024) y del *Manual de diagnóstico e tratamento de acidentes por animais peçonhentos* (FUNASA, 2001).

El ajuste fino de BioCLIP 2 se limita a los cuatro últimos bloques del codificador visual, lo que reduce el coste computacional y el riesgo de sobreajuste sobre un dataset específico. El mecanismo de rechazo se basa en un *energy score* con umbral ajustable mediante el parámetro `perda_maxima`, que define la caída máxima aceptada en el recall medio de las clases venenosas durante la validación (por defecto 0,01, es decir, un punto porcentual). Si no hay detección, si la clase predicha es "outro" o si el *energy score* supera el umbral, el sistema responde "não identificado". No se dispone de información sobre el volumen de tokens ni sobre la composición detallada del dataset de entrenamiento más allá de su identificador en Hugging Face.

## Capacidades

- Detección de artrópodos en imágenes mediante YOLO11m con umbral de confianza configurable (0,37 por defecto).
- Clasificación taxonómica jerárquica en tres niveles: grupo, clase (17 clases) y especie (864 especies objetivo).
- Rechazo explícito de entradas no identificables mediante *energy score* y umbral ajustable (`perda_maxima` o `limiar` directo).
- Salida estructurada con clase, motivo de rechazo, clase prevista, confianza softmax, energía, grupo, especies más probables, caja detectada y evaluación de riesgo.
- Evaluación de riesgo sanitario con información de importancia en salud, riesgo, primeros auxilios, tratamiento y fuentes.
- Interfaz de uso programática (`Sistema.from_pretrained` y llamada directa) y por línea de comandos (`python sistema.py foto.jpg --perda-maxima 0.01`).
- Aviso explícito de que el sistema no sustituye la evaluación médica.
- Capacidades multilingües: no disponibles; las salidas están en portugués.

## Casos de uso

- **Triaje preliminar en centros de información toxicológica**: el sistema puede procesar una fotografía enviada por un ciudadano y devolver una identificación tentativa con nivel de riesgo, ayudando a priorizar consultas antes de la evaluación de un especialista.
- **Aplicaciones móviles de salud pública**: integración del pipeline en una app para que el usuario fotografíe un artrópodo y reciba orientación de primeros auxilios y recomendación de acudir a un servicio médico, con la ventaja de que el rechazo explícito evita falsos positivos peligrosos.
- **Formación y divulgación en biodiversidad**: uso educativo para identificar especies venenosas en actividades de campo, con la capa de riesgo como material didáctico sobre prevención de accidentes.
- **Apoyo a personal sanitario en atención primaria**: herramienta de consulta rápida en urgencias rurales donde no hay acceso inmediato a un taxónomo, gracias a la clasificación en 864 especies y a la tabla de tratamiento basada en fuentes oficiales.
- **Monitorización en entornos domésticos y agrícolas**: procesamiento por lotes de imágenes de trampas o cámaras para detectar presencia de especies de importancia médica y generar alertas.
- **Investigación en visión artificial aplicada a biología**: el pipeline sirve como referencia reproducible para estudiar el ajuste fino parcial de BioCLIP 2 y el uso de *energy scores* para calibración y rechazo en clasificación taxonómica.
- **Auditoría de datasets biológicos**: la salida estructurada (confianza, energía, caja, grupo) permite revisar y etiquetar imágenes de colecciones entomológicas con revisión humana posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de prueba doméstico de 3262 imágenes no utilizado en ningún ajuste:

| Métrica | Valor |
|---|---|
| Acurácia (con "outro" → "não identificado") | 96,0 % |
| Recall agregado de las clases venenosas | 92,0 % (IC95 % 88,2–94,7 %) |
| Venenosos clasificados como inofensivos | 4 de 275 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y contiene solo los pesos ajustados, por lo que el consumo real depende de cargar BioCLIP 2 base y YOLO11m.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el pipeline combina dos modelos de visión, por lo que se requiere al menos una GPU con memoria suficiente para ambos, aunque no se especifica la cifra.
- Opciones de despliegue: PyTorch con `open_clip_torch` y `ultralytics`; el sistema se ejecuta mediante `sistema.py` y descarga BioCLIP 2 base desde Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un pipeline de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de la categoría, el sistema se apoya en BioCLIP 2 (Imageomics, licencia MIT) y YOLO11m (Ultralytics, licencia AGPL-3.0), pero no se han publicado comparaciones de rendimiento frente a alternativas de clasificación de artrópodos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artropodes-peconhentos-br-sistema | no disponible | no aplica | 96,0 % acc.; 92,0 % recall venenosas | AGPL-3.0 | Hugging Face |
| BioCLIP 2 (base) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| YOLO11m | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- El sistema no sustituye la evaluación médica; ante un accidente real debe acudirse a un servicio sanitario.
- Los datos de entrenamiento incluyen imágenes con licencia CC-BY-NC-4.0, lo que restringe su uso a fines no comerciales, aunque los pesos se declaren bajo AGPL-3.0.
- La licencia AGPL-3.0 de los pesos de Ultralytics impone obligaciones de copyleft sobre obras derivadas y servicios en red.
- El umbral de rechazo por defecto (`perda_maxima = 0.01`) prioriza no perder recall en clases venenosas, lo que puede aumentar los rechazos en especies inofensivas o poco representadas.
- Se documentan 4 falsos negativos peligrosos sobre 275 casos venenosos en el conjunto de prueba, un riesgo relevante en un contexto sanitario.
- El ámbito geográfico y taxonómico está limitado a Brasil y a las 17 clases y 864 especies objetivo; especies fuera de ese conjunto deben ser rechazadas, no clasificadas.
- Las salidas están en portugués, lo que limita su uso directo en otros idiomas sin traducción.
- No se dispone de información sobre sesgos demográficos, de iluminación o de calidad de imagen, ni sobre el rendimiento en condiciones de campo adversas.
- El repositorio solo contiene los pesos ajustados; es necesario descargar BioCLIP 2 base por separado, lo que añade dependencias externas y latencia de arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RodrigoLimaRFL/artropodes-peconhentos-br-sistema
- Dataset de entrenamiento: https://huggingface.co/datasets/RodrigoLimaRFL/artropodes-peconhentos-br
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
- open_clip_torch: https://github.com/mlfoundations/open_clip
