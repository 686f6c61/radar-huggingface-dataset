# tysirai/Qwen3-VL-8B-Age

## Resumen

tysirai/Qwen3-VL-8B-Age es un modelo alojado (hosted) publicado por TysirAI para la tarea de estimación de edad facial a partir de imágenes de rostros. No se trata de un modelo entrenado desde cero: es un envoltorio de inferencia que carga los pesos originales de Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd01ed8) y los utiliza en modo zero-shot para predecir la edad en años. El autor declara la tarea como `face/age/real` y expone una interfaz tipada con entrada `images` (tipo `face`) y dos salidas: `age:years` (tensor de edad real) y `text:clean` (booleano que indica si la respuesta textual es limpia).

El modelo se apoya en la arquitectura Qwen3-VL de 8B parámetros, un transformer multimodal con capacidades de visión y lenguaje descrito en el informe técnico de Bai et al. (arXiv:2511.21631, 2025). La relevancia actual radica en que demuestra un patrón de reutilización de modelos fundacionales abiertos para tareas especializadas de regresión visual, sin reentrenamiento, mediante prompting estructurado y decodificación greedy controlada.

La licencia es Apache-2.0 tanto para el código como para los pesos, aunque los datos de entrenamiento del adaptador se declaran como no divulgados (undisclosed). El repositorio tiene un tamaño de 0.0 GB porque los pesos no se copian: se cargan desde el repositorio original de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (modelo base Qwen/Qwen3-VL-8B-Instruct) |
| Parámetros totales | 8B (heredados del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (declarado en la model card); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (cargados desde el repositorio externo de Qwen) |

## Arquitectura y entrenamiento

El modelo es un grafo de inferencia (librería `tysirai`) que envuelve a Qwen3-VL-8B-Instruct. La arquitectura subyacente es la de Qwen3-VL, un transformer multimodal que procesa imágenes y texto de forma conjunta, según el informe técnico arXiv:2511.21631. No hay evidencia de entrenamiento adicional ni de ajuste fino: la model card indica explícitamente "Zero-shot use of Qwen/Qwen3-VL-8B-Instruct for age estimation", con los pesos cargados desde el repositorio original en el commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`.

El procedimiento de inferencia está definido con precisión: se usa el prompt `age_integer_v1`, decodificación greedy con un máximo de 8 tokens nuevos y pesos en bfloat16. La edad se extrae como el primer entero de la respuesta; si la respuesta no contiene ningún número, se cuenta como fallo y no se puntúa. La entrada debe ser un recorte de rostro alineado según el prefijo del protocolo. No se documentan datos de entrenamiento propios, composición del dataset ni técnicas de RLHF/DPO.

## Capacidades

- Estimación de edad facial en años a partir de un recorte de rostro alineado.
- Salida estructurada con dos campos: `age:years` (tensor de edad real) y `text:clean` (indicador booleano de respuesta textual limpia).
- Modo zero-shot sobre el modelo base Qwen3-VL-8B-Instruct, sin ajuste específico para la tarea.
- Decodificación determinista (greedy) con límite de 8 tokens, lo que reduce variabilidad en la salida.
- Capacidades multimodales heredadas del modelo base (visión y lenguaje), aunque la interfaz publicada solo expone la tarea de edad.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas en esta ficha.

## Casos de uso

- Verificación de edad en procesos de alta de servicios: el modelo puede estimar la edad a partir de una foto de rostro alineada y devolver un valor numérico que se use como señal auxiliar en un flujo de KYC, combinado con otras comprobaciones documentales.
- Moderación de contenido en plataformas: clasificación automática de imágenes de rostros para detectar posibles menores en contenidos subidos, usando `age:years` como umbral y `text:clean` para descartar respuestas inválidas.
- Análisis demográfico agregado: procesamiento por lotes de recortes de rostros para estimar la distribución de edades en un conjunto de imágenes, con la ventaja de que el modelo es zero-shot y no requiere reentrenamiento.
- Investigación en estimación de edad facial: reproducción de resultados sobre FG-NET, UTKFace, CACD y APPA-REAL usando el protocolo declarado (prompt `age_integer_v1`, greedy, bfloat16), lo que facilita la comparación con otros métodos.
- Filtrado previo en pipelines de reconocimiento facial: descarte de imágenes fuera de un rango de edad de interés antes de pasarlas a un modelo más costoso, usando la estimación como etapa de bajo coste.
- Control de acceso a contenido restringido por edad: estimación rápida de edad en una imagen de rostro como parte de un sistema de verificación, siempre con revisión humana y cumplimiento normativo.
- Anotación asistida de datasets: generación automática de etiquetas de edad para grandes colecciones de rostros, con posterior validación manual de los casos con `text:clean` falso.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) en el leaderboard TysirAI age board 2026.1:

| Dataset | Split | MAE | CS@5 |
|---|---|---|---|
| FG-NET | all | 3.92 | 76.65 |
| UTKFace | split0 (folder8+folder9) | 5.35 | 64.82 |
| UTKFace | split1 (folder0+folder1) | 5.42 | 64.26 |
| UTKFace | split2 (folder2+folder3) | 5.46 | 64.62 |
| UTKFace | split3 (folder3+folder4) | 5.45 | 64.74 |
| UTKFace | split4 (folder4+folder5) | 5.40 | 64.55 |
| CACD | test | 6.33 | 51.65 |
| APPA-REAL | test | 4.79 | 67.73 (epsilon_error 0.35) |
| Media del board | 2026.1 | 5.22 | 64.30 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 8B en bfloat16, se requieren aproximadamente 16 GB solo para los pesos, más memoria para activaciones y el procesador visual; en la práctica, entre 18 y 24 GB para inferencia cómoda.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16. Para GPUs con menos VRAM, sería necesario cuantizar, aunque la model card solo declara bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización no documentada por el autor.
- Opciones de despliegue: la librería propietaria `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-8B-Age@v1")`); al cargar los pesos de Qwen3-VL-8B-Instruct, también podría desplegarse con vLLM, TGI o llama.cpp si se dispone de los pesos del modelo base, aunque la interfaz de la tarea de edad no está disponible en esas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea de estimación de edad facial cuenta con métodos especializados (redes de regresión y clasificación entrenadas específicamente), pero no se han proporcionado datos de rendimiento de alternativas en esta ficha, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | MAE (FG-NET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-Age | 8B | no disponible | 3.92 | Apache-2.0 | Hugging Face |
| Alternativas especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es zero-shot sobre Qwen3-VL-8B-Instruct: no ha sido entrenado específicamente para estimación de edad, por lo que su rendimiento depende de la capacidad del modelo base y del prompt `age_integer_v1`.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- La entrada debe ser un recorte de rostro alineado según el protocolo; imágenes no alineadas o de baja calidad pueden degradar la estimación.
- Si la respuesta no contiene un número entero, se cuenta como fallo y no se puntúa; esto puede ocurrir con imágenes ambiguas o fuera de distribución.
- Los datos de entrenamiento del adaptador se declaran como no divulgados, lo que impide evaluar sesgos demográficos, de género o de etnia en la estimación.
- Riesgo de alucinación: al ser un modelo generativo, puede producir respuestas textuales no numéricas o valores de edad inconsistentes; el campo `text:clean` ayuda a detectarlo, pero no lo elimina.
- Limitaciones de idioma y contexto: no se documentan idiomas soportados ni longitud de contexto para esta tarea.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los pesos del modelo base Qwen3-VL-8B-Instruct tienen su propia licencia Apache-2.0; conviene verificar los términos del repositorio original.
- Uso en producción: la estimación de edad facial está sujeta a regulación (GDPR, AI Act) y puede requerir consentimiento explícito y revisión humana; no debe usarse como único criterio en decisiones de alto impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631, 2025 — https://arxiv.org/abs/2511.21631
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.1
- Dataset FG-NET: https://huggingface.co/datasets/tysirai/FG-NET-Age
- Dataset UTKFace: https://huggingface.co/datasets/tysirai/UTKFace-Age
- Dataset CACD: https://huggingface.co/datasets/tysirai/CACD-Age
- Dataset APPA-REAL: https://huggingface.co/datasets/tysirai/APPA-REAL-Age
