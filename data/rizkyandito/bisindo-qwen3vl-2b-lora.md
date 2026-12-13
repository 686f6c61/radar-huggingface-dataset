# Rizkyandito/bisindo-qwen3vl-2b-lora

## Resumen

El modelo `Rizkyandito/bisindo-qwen3vl-2b-lora` es un adaptador LoRA (QLoRA) entrenado sobre el modelo vision-lenguaje Qwen/Qwen3-VL-2B-Instruct para el reconocimiento de 40 palabras en BISINDO (Bahasa Isyarat Indonesia, lengua de signos indonesia). Lo desarrolla Rizkyandito como parte de un trabajo de fin de grado sobre un diccionario de lengua de signos del pueblo de Bengkala (Kata Kolok) basado en modelos vision-lenguaje. El adaptador no es un modelo completo: requiere cargar el modelo base Qwen3-VL-2B-Instruct y aplicar los pesos LoRA encima.

El problema que resuelve es concreto y acotado: clasificar una secuencia de fotogramas de una seña de BISINDO en una de 40 categorías léxicas. Para ello convierte cada vídeo en una rejilla de 8 fotogramas (4×2) recortados en cara y manos, generando aproximadamente 294 tokens de imagen por muestra. El adaptador ocupa unos 70 MB y el repositorio completo 0,1 GB.

Su relevancia es doble: por un lado demuestra que un ajuste QLoRA ligero sobre un VLM de 2B parámetros puede pasar de un 5,0 % de Top-1 en zero-shot a un 89,4 % en el conjunto de prueba, y por otro documenta de forma transparente las limitaciones de generalización del dataset. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer vision-lenguaje Qwen3-VL-2B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-2B-Instruct tiene 2B (según su nombre comercial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la hereda del modelo base) |
| Tipos de cuantizacion | Modelo base en 4-bit nf4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-VL-2B-Instruct |
| Rango LoRA | r=16, alpha=32 |
| Tamano del adaptador | 70 MB |
| Tamano del repositorio | 0,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de tipo transformer que procesa imágenes y texto de forma conjunta. El ajuste se realizó con QLoRA: el modelo base se cargó cuantizado en 4-bit nf4 y se entrenaron adaptadores LoRA con r=16 y alpha=32 sobre las capas de atención y las capas MLP de la parte lingüística del modelo. El entrenamiento duró 2 épocas con learning rate 2e-4 y batch efectivo de 16, y se completó en 33 minutos en una GPU T4.

El dataset de partida es "BISINDO 40 Kata mp4" (Kaggle, licencia MIT), con 2.000 vídeos repartidos por número de vídeo: 1.400 para entrenamiento (001–035), 280 para validación (036–042) y 320 para prueba (043–050). Cada vídeo se transforma en 8 fotogramas extraídos de la parte en movimiento, recortados en la zona de cara y manos mediante MediaPipe Pose y ensamblados en una rejilla 4×2 de celdas de 168×224 píxeles, lo que produce aproximadamente 294 tokens de imagen por muestra. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Reconocimiento de 40 palabras o señas léxicas de BISINDO a partir de secuencias de vídeo convertidas en rejillas de 8 fotogramas.
- Clasificación image-text-to-text: el modelo recibe la imagen compuesta y devuelve texto con la etiqueta reconocida.
- Comprensión visual de la zona de cara y manos gracias al recorte con MediaPipe Pose previo a la inferencia.
- Capacidad conversacional heredada del modelo base Qwen3-VL-2B-Instruct (pipeline conversational).
- Soporte multilingüe limitado al indonesio según la model card; no se documentan otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Diccionario digital de lengua de signos: el adaptador clasifica una seña grabada en vídeo y devuelve la palabra BISINDO correspondiente, integrándose en una aplicación de consulta léxica para el proyecto Kata Kolok de Bengkala.
- Herramienta de apoyo en el aula: un profesor o intérprete puede grabar una seña y obtener una sugerencia de etiqueta para verificar la correspondencia con el vocabulario de 40 palabras, siempre como recomendación y no como traducción definitiva.
- Prototipo de accesibilidad en aplicaciones móviles: al ocupar solo 70 MB el adaptador y ejecutarse en una T4 con 7,5 GB de VRAM pico, es viable desplegarlo en un servidor modesto o en un cuaderno Colab para demos interactivas.
- Investigación en vision-lenguaje aplicada a lenguas de signos: sirve como línea base reproducible (QLoRA r=16, 2 épocas, 33 minutos en T4) para comparar futuros ajustes con más vocabulario o con datos de múltiples signantes.
- Generación de material didáctico etiquetado: el modelo puede procesar lotes de vídeos y producir etiquetas para revisión humana, acelerando el etiquetado de nuevos corpus de BISINDO.
- Validación de pipelines de preprocesado: dado que el rendimiento depende fuertemente del recorte con MediaPipe y de la rejilla 4×2, el adaptador permite evaluar variantes de extracción de fotogramas y de resolución de celda en un entorno controlado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba (320 vídeos):

| Modelo | Top-1 | Top-3 | F1 macro |
|---|---|---|---|
| Qwen3-VL-2B zero-shot | 5,0 % | 10,9 % | 0,026 |
| Qwen3-VL-2B + LoRA | 89,4 % | 96,6 % | 0,886 |

Datos de eficiencia declarados: memoria GPU pico de 7,5 GB en cuantización 4-bit y 0,73 segundos por vídeo en una GPU T4. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,5 GB en pico con el modelo base en 4-bit nf4, según la model card.
- GPU recomendadas: NVIDIA T4 es la GPU de referencia del entrenamiento y de la demo; cualquier GPU con al menos 8 GB de VRAM debería poder ejecutar la inferencia en 4-bit.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti) siempre que se use cuantización de 4 bits del modelo base.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; el autor publica un cuaderno de servidor en Colab (Server_Qwen_Colab.ipynb). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 0,73 segundos por vídeo en T4 con cuantización 4-bit; no se proporcionan cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B + LoRA (este) | 2B (base) + adaptador 70 MB | No disponible | Top-1 89,4 %, Top-3 96,6 %, F1 0,886 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct zero-shot | 2B | No disponible | Top-1 5,0 %, Top-3 10,9 %, F1 0,026 | Apache 2.0 | Hugging Face |
| Otros adaptadores BISINDO | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de lengua de signos indonesia en la documentación proporcionada.

## Limitaciones y advertencias

- Generalización limitada: los datos de entrenamiento y prueba fueron grabados por el mismo signante, con cámara y fondo similares, por lo que la precisión con otras personas, cámaras o entornos probablemente será inferior.
- El resultado es una sugerencia de reconocimiento, no una traducción definitiva; no debe usarse como sistema de traducción automática sin revisión humana.
- Vocabulario cerrado de 40 palabras: cualquier seña fuera de ese conjunto queda fuera del alcance del adaptador.
- Dependencia del preprocesado: el rendimiento está ligado al recorte con MediaPipe Pose y a la rejilla 4×2 de 168×224 píxeles; cambios en la extracción de fotogramas pueden degradar la precisión.
- El adaptador no es autónomo: requiere descargar y cargar el modelo base Qwen3-VL-2B-Instruct, con los requisitos de memoria asociados.
- Idioma documentado únicamente indonesio; no se han evaluado sesgos demográficos ni de otro tipo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct tiene sus propias condiciones que deben verificarse por separado.
- Riesgo de alucinación inherente al modelo base: puede devolver etiquetas plausibles pero incorrectas ante señas ambiguas o mal recortadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rizkyandito/bisindo-qwen3vl-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Cuaderno de demo en Colab: https://colab.research.google.com/github/rizkyandito/bisindo-isyarat-model/blob/main/Server_Qwen_Colab.ipynb
- Repositorio GitHub del proyecto: https://github.com/rizkyandito/bisindo-isyarat-model
- Dataset de referencia: "BISINDO 40 Kata mp4" en Kaggle (licencia MIT)
