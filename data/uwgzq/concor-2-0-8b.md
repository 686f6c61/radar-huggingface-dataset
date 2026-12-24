# UWGZQ/ConCor-2-0.8B

## Resumen

ConCor-2-0.8B es un modelo de correspondencia entre conceptos visuales y texto desarrollado por el laboratorio RAIVN (Universidad de Washington) con la colaboración de investigadores de Meta, sobre el backbone Qwen3.5-0.8B, que emplea como codificador no autorregresivo. Forma parte de la familia ConCor-2, que extiende ConCor-1 desde imágenes hacia vídeo y desde objetos hacia acciones, formulando el grounding como una correspondencia bidireccional: el modelo recibe una imagen o vídeo junto con texto y devuelve todos los vínculos entre fragmentos de texto y las regiones o instantes que referencian, sin indicaciones sobre qué fragmento debe anclarse.

El mecanismo se apoya en 380 tokens puente de objeto (cada uno con una puntuación, una máscara sobre los tokens de texto y una máscara de instancia por fotograma) y 33 tokens puente de acción (puntuación, máscara de texto y máscara temporal sobre los fotogramas). Una sola pasada hacia delante produce todas las correspondencias; el modelo no genera texto, sino máscaras y segmentos. El checkpoint publicado corresponde al paso 40.000 de un entrenamiento con un plan de tasa de aprendizaje de 50.000 pasos.

Es relevante para desarrollo e investigación porque unifica tareas habitualmente separadas —phrase grounding, segmentación de expresiones referenciales, segmentación abierta, seguimiento de instancias en vídeo y anclaje temporal de acciones— en una única arquitectura de 869 millones de parámetros, con licencia Apache 2.0 y código de modelo incluido en el propio repositorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-0.8B usado como codificador no autorregresivo con atención híbrida (capas de atención completa y capas de atención lineal) y cabezas de predicción sobre tokens puente de objeto y acción |
| Parámetros totales | 869.569.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el vídeo se muestrea a 1 fps |
| Tipos de cuantización | no disponible (los pesos se almacenan en bfloat16 para el backbone y float32 para las cabezas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,8 GB), código de modelo incluido para `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo reutiliza Qwen3.5-0.8B como codificador sobre los tokens visuales, los tokens de texto y un conjunto de tokens puente aprendibles. La atención del backbone es híbrida: combina capas de atención completa (ejecutables con FlashAttention 2) con capas de atención lineal (acelerables con `causal-conv1d` y `flash-linear-attention`). La predicción se reparte en dos familias de tokens puente: 380 de objeto, que producen puntuación, máscara de texto y máscara de instancia por fotograma; y 33 de acción, que producen puntuación, máscara de texto y máscara temporal expresada como segmentos en segundos. Una única pasada hacia delante devuelve el conjunto completo de correspondencias.

No se detallan en la ficha disponible el número de tokens de entrenamiento, la composición exacta del dataset (más allá de la referencia a `UWGZQ/ConCor-2-Data`) ni la presencia de fases de RLHF o DPO. El checkpoint publicado es el paso 40.000 de un calendario de 50.000 pasos. El repositorio incluye `configuration_concor.py`, `modeling_concor.py` y `processing_concor.py`, de modo que la carga funciona con `trust_remote_code=True` sin instalar paquetes adicionales.

## Capacidades

- Anclaje bidireccional de conceptos entre imagen y texto: devuelve todas las correspondencias entre fragmentos de texto y regiones visuales en una sola pasada.
- Phrase grounding sobre descripciones densas o expresiones referenciales.
- Segmentación de expresiones referenciales (referring expression segmentation) con máscaras binarias por instancia.
- Segmentación de vocabulario abierto a partir de una lista de categorías separadas por puntos; una categoría ausente en la imagen no produce correspondencia.
- Seguimiento de instancias de objeto en vídeo: las máscaras de objeto tienen forma (fotogramas, alto, ancho).
- Anclaje temporal y segmentación de acciones en vídeo, con segmentos en segundos y marca temporal de cada fotograma de entrada.
- Segmentación de instancias de vídeo, incluyendo correspondencias múltiples para un mismo concepto cuando aparecen varias instancias.
- No genera texto ni soporta tool calling ni function calling: es un modelo de extracción de correspondencias y segmentación.
- No dispone de modo de razonamiento ni de las etiquetas think; no es un modelo de conversación.
- Entrada multimodal: imagen en RGB, vídeo en fichero (requiere `decord`) o fotogramas como array uint8 (N, H, W, 3), lista de rutas o lista de imágenes PIL, con `source_fps` opcional.

## Casos de uso

- Etiquetado automático de objetos en catálogo de imágenes: dada una imagen y una lista de categorías separadas por puntos, el modelo devuelve las máscaras de las categorías presentes sin reentrenamiento, lo que permite construir anotaciones de instancia para conjuntos propietarios.
- Anclaje de descripciones en accesibilidad y generación de descripciones: para un caption largo, las máscaras de texto y los spans de caracteres permiten vincular cada frase con la región que describe, útil para resaltar visualmente lo que menciona un lector de pantalla o una narración.
- Seguimiento de instancias en vídeo de vigilancia o análisis deportivo: con entrada a 1 fps, las máscaras (fotogramas, alto, ancho) permiten seguir un objeto a lo largo del clip sin cajas ni anotaciones previas.
- Búsqueda y recuperación por expresión referencial: el modelo localiza en la imagen la región que corresponde a una expresión como "the large brown bear in the foreground", aplicable a interfaces de consulta sobre archivos multimedia.
- Análisis de acciones en vídeo: los 33 tokens puente de acción devuelven segmentos temporales en segundos para cada acción mencionada en el texto, lo que sirve para indexar clips por acciones detectadas en una descripción.
- Construcción de datasets de grounding a escala: al devolver todas las correspondencias de un caption con una sola pasada, se puede generar anotación de pares texto-región y texto-instante sobre material no anotado.
- Investigación en correspondencia concepto-visual: el código de entrenamiento y evaluación está en el repositorio de GitHub, y el modelo sirve de línea base reproducible con cuatro tamaños (1, 2 y 4 en la familia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye tablas comparativas ni métricas numéricas; únicamente indica que `flash_attention_2` es el backend empleado para los resultados que se citan en el repositorio.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,8 GB, correspondiente a los 869 millones de parámetros en safetensors; la inferencia con el backbone en bfloat16 y las cabezas en float32 se sitúa en torno a 2-4 GB de VRAM, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponibles en la ficha; por tamaño, el modelo cabe en GPU de consumo de gama media y alta.
- Compatibilidad con GPU de consumo: sí, previsiblemente en tarjetas con al menos 4 GB de VRAM, aunque no hay datos oficiales de consumo pico.
- Opciones de despliegue: biblioteca `transformers` (versión 5.3.0) con `AutoModel` y `AutoProcessor` y `trust_remote_code=True`; PyTorch 2.8.0, torchvision 0.23.0 y Python >= 3.11. Se recomienda `flash-attn>=2.8.0` para `attn_implementation="flash_attention_2"`, `causal-conv1d>=1.4.0` como aceleración opcional de las capas de atención lineal, `flash-linear-attention>=0.4.1` como dependencia y `decord` para leer vídeo.
- Latencia y throughput: no disponibles. El muestreo de vídeo a 1 fps acota el coste a un número de fotogramas proporcional a la duración del clip.

## Comparativa con modelos similares

No disponible. La ficha no aporta datos de rendimiento que permitan comparar con alternativas de grounding (como modelos específicos de referring segmentation o seguimiento en vídeo). La única comparativa interna posible en disponible es con la propia familia ConCor-2 en 2B y 4B, y con ConCor-1, todos ellos listados en el repositorio de GitHub.

| Modelo | Parámetros | Vídeo y acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConCor-2-0.8B | 869.569.088 | Sí | Apache 2.0 | Hugging Face (`UWGZQ/ConCor-2-0.8B`) |
| ConCor-2-2B | no disponible | no disponible | no disponible | Hugging Face (`UWGZQ/ConCor-2-2B`) |
| ConCor-2-4B | no disponible | no disponible | no disponible | Hugging Face (`UWGZQ/ConCor-2-4B`) |
| ConCor-1 | no disponible | no disponible (se-limita a imágenes) | no disponible | Hugging Face (`UWGZQ/ConCor-1`) |

## Limitaciones y advertencias

- Solo soporta inglés: los captions, expresiones y listas de categorías en otros idiomas pueden degradar la calidad del anclaje.
- Riesgo de alucinación de correspondencias: no se publican métricas de precisión ni recalls que permitan calibrar los umbrales de puntuación.
- Es un modelo de extracción y segmentación, no de generación: no se le puede pedir texto, diálogo ni razonamiento en cadena.
- El vídeo se procesa a 1 fps, de modo que acciones muy breves o movimientos rápidos pueden quedar fuera del muestreo.
- El checkpoint corresponde al paso 40.000 de un plan de 50.000, es decir, no es el estado final del entrenamiento.
- Nada de cuantizaciones publicadas: si se requiere GGUF o 4 bits habrá que convertir y validar por cuenta propia.
- Depende de código remoto (`trust_remote_code=True`) para `AutoModel`, `AutoProcessor` y las clases `concor`; su uso en producción exige auditar y fijar la versión de esos ficheros.
- El repositorio requiere versiones muy concretas del ecosistema (transformers 5.3.0, PyTorch 2.8.0, torchvision 0.23.0) y `flash-linear-attention`, lo que limita la instalación en entornos fijados a versiones anteriores.
- La gestión bimodal de precisión (backbone en bfloat16, cabezas en float32) debe respetarse al hacer fit o conversión manual.
- Licencia Apache 2.0: no consta ninguna restricción adicional para uso comercial, pero conviene verificar los términos del dataset `UWGZQ/ConCor-2-Data` por separado.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UWGZQ/ConCor-2-0.8B
- Código (entrenamiento y evaluación): https://github.com/RAIVNLab/ConCor
- Dataset: https://huggingface.co/datasets/UWGZQ/ConCor-2-Data
- ConCor-2-2B: https://huggingface.co/UWGZQ/ConCor-2-2B
- ConCor-2-4B: https://huggingface.co/UWGZQ/ConCor-2-4B
- ConCor-1: https://huggingface.co/UWGZQ/ConCor-1
- Modelo base (Qwen3.5-0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
