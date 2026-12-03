# nursultandev/spatial-vqa-vjepa21-grounded-fusion

## Resumen

V-JEPA 2.1 grounded fusion for spatial visual question answering es un modelo de respuesta visual a preguntas (VQA) especializado en razonamiento espacial, desarrollado por el usuario independiente nursultandev. El sistema combina un codificador visual V-JEPA 2.1 (ViT-B/16 destilado de Meta, a 384 píxeles) con un codificador de texto RoBERTa-base afinado, unidos mediante dos bloques de atención cruzada bidireccional de 384 dimensiones. La salida es una clasificación cerrada sobre un vocabulario de 1.833 respuestas cortas extraídas de GQA.

El modelo resuelve una tarea acotada pero técnicamente exigente: dada una fotografía y una pregunta en inglés sobre relaciones espaciales ("¿qué hay a la izquierda de la bicicleta?"), selecciona la respuesta correcta entre las 1.833 clases posibles. No genera texto libre; es un clasificador de respuestas de vocabulario fijo. Esta restricción facilita la evaluación exacta y evita alucinaciones en la formulación, aunque limita la expresividad.

Es relevante por su enfoque de "grounded fusion": durante el entrenamiento, las cajas delimitadoras de los objetos supervisan la atención palabra-a-parche del primer bloque, alineando los tokens de la pregunta con las regiones visuales correspondientes. Con 24,2 millones de parámetros totales en el checkpoint publicado (10,0 M de la cabeza de fusión y 14,2 M de las dos capas de RoBERTa adaptadas), es un modelo muy ligero que depende de dos backbones congelados de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión multimodal: ViT-B/16 (V-JEPA 2.1 destilado) + RoBERTa-base + 2 bloques de atención cruzada bidireccional de 384 dim |
| Parametros totales | 24.195.113 (checkpoint publicado: 10.018.217 de la cabeza de fusión + 14.175.744 de las capas 10 y 11 de RoBERTa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de RoBERTa para la pregunta (incluyendo tokens especiales); imagen de 384 × 384 con rejilla de 24 × 24 (576 parches) |
| Tipos de cuantizacion | No disponible (pesos en FP32 según la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors), más answers.json y fusion_config.json |

## Arquitectura y entrenamiento

La arquitectura es un sistema de fusión tardía con atención cruzada. El codificador visual es el ViT-B/16 destilado de V-JEPA 2.1 de Meta, que procesa la imagen redimensionada directamente a 384 × 384 y produce 576 características sobre una rejilla de 24 × 24. El codificador de texto es RoBERTa-base, del que se afinan únicamente las capas 10 y 11. Sobre ambos se aplican dos bloques de atención cruzada bidireccional de 384 dimensiones que mezclan información visual y textual, y una cabeza clasificadora de 1.833 vías (vocabulario de respuestas de GQA).

El entrenamiento se realizó en dos etapas sobre 943.000 preguntas de entrenamiento de GQA. En la primera, con ambos codificadores congelados, se entrenó solo la cabeza de fusión durante tres épocas. En la segunda, también de tres épocas, se entrenaron la cabeza y las capas 10 y 11 de RoBERTa, manteniendo el codificador visual congelado en todo momento. La pérdida principal es entropía cruzada sobre la respuesta; adicionalmente, para las frases anotadas se aplicó una pérdida auxiliar con coeficiente 0,1 que alinea la atención palabra-a-parche del primer bloque con el área de solapamiento entre cada parche y la caja delimitadora del objeto. El checkpoint publicado se seleccionó por precisión en validación de GQA, con precisión espacial y época más temprana como criterios de desempate sucesivos.

## Capacidades

- Respuesta visual a preguntas en inglés sobre relaciones espaciales entre objetos (izquierda, derecha, encima, debajo, delante, detrás).
- Clasificación cerrada sobre un vocabulario fijo de 1.833 respuestas cortas de GQA; no genera texto libre.
- Razonamiento espacial supervisado mediante alineamiento palabra-parche con cajas delimitadoras durante el entrenamiento.
- Procesamiento de una única imagen por consulta, redimensionada a 384 × 384.
- Preguntas de hasta 64 tokens de RoBERTa.
- Transferencia entre conjuntos de datos: evaluado también en What'sUp A+B sin reentrenamiento.
- No soporta tool calling, function calling, agentes, visión multi-imagen, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de escenas en robótica de manipulación: dado un frame de cámara y una pregunta como "¿qué hay a la derecha de la taza?", el modelo devuelve una etiqueta corta que puede alimentar un planificador de agarre. Su tamaño reducido (24 M de parámetros en el checkpoint) permite ejecutarlo en el bucle de control.
- Accesibilidad visual: describir relaciones espaciales en imágenes para usuarios con discapacidad visual, respondiendo preguntas concretas sobre la disposición de objetos en una fotografía.
- Anotación asistida de datasets espaciales: preetiquetar relaciones objeto-objeto en corpus de imágenes para revisión humana, aprovechando su precisión del 68,09% en el subconjunto espacial de GQA como punto de partida.
- Evaluación de modelos visuales: servir como línea base ligera y reproducible para experimentos de razonamiento espacial, dado que el vocabulario cerrado permite métricas de exactitud sin ambigüedad.
- Verificación en pipelines de visión industrial: comprobar disposiciones espaciales de componentes en imágenes de inspección mediante preguntas predefinidas con respuestas del vocabulario GQA.
- Investigación en fusión multimodal: el mecanismo de atención cruzada con supervisión por cajas es un componente reutilizable para estudiar alineamiento visión-lenguaje en modelos pequeños.
- Filtrado y control de calidad de imágenes: clasificar rápidamente relaciones espaciales en grandes lotes de fotografías para detección de anomalías de composición.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---:|
| GQA balanced test-dev, todas las preguntas | Exactitud de respuesta exacta | 7.046 / 12.578 · 56,02% |
| GQA balanced test-dev, subconjunto espacial | Exactitud de respuesta exacta | 1.692 / 2.485 · 68,09% |
| What'sUp A+B, pares opuestos en el mismo eje | Exactitud balanceada | 67,32% |

La evaluación en What'sUp utiliza 1.640 juicios binarios sobre 820 fotografías, con vocabulario fijo y la misma decodificación de vocabulario completo que en GQA. No se han publicado en la información disponible comparaciones directas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa 0,1 GB en FP32; sumando los backbones congelados (ViT-B/16 y RoBERTa-base), el consumo total estimado se sitúa en el rango de 1-2 GB en FP32, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la práctica; A100, H100, RTX 4090 o RTX 3060 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4060 y superiores).
- Opciones de despliegue: el repositorio oficial proporciona un predictor en Python 3.12 (`python -m spatial_vqa.predict`) con instalación vía `pip install '.[fusion]'`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spatial-vqa-vjepa21-grounded-fusion | 24,2 M (checkpoint) + backbones congelados | 64 tokens de texto; imagen 384×384 | VQA espacial, clasificación cerrada de 1.833 clases | No disponible | Hugging Face |
| Modelos VQA generativos de gran escala (p. ej. familia LLaVA) | Miles de millones | Miles de tokens | VQA generativa abierta | Varía | No comparado en la información disponible |
| RoBERTa-base (modelo base de texto) | 125 M | 512 tokens | Comprensión de texto | MIT (según el modelo original) | Hugging Face |

No se dispone de comparaciones cuantitativas con alternativas en los mismos benchmarks dentro de la información proporcionada.

## Limitaciones y advertencias

- Vocabulario de respuesta cerrado: solo puede responder con una de las 1.833 etiquetas de GQA; no genera respuestas libres ni admite preguntas fuera de ese espacio.
- Solo inglés: no soporta preguntas en castellano ni en otros idiomas.
- Una única imagen por consulta y resolución fija de 384 × 384, sin soporte para imágenes de mayor resolución o múltiples vistas.
- Precisión moderada: 56,02% en GQA test-dev completo, lo que implica un margen de error considerable en producción.
- Dependencia de dos backbones externos (V-JEPA 2.1 y RoBERTa-base) con revisiones fijadas y verificación de hashes; cualquier cambio en esos repositorios puede romper la reproducibilidad.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sesgo heredado de GQA y de los datos de entrenamiento de los backbones; no se documentan análisis de sesgo.
- El modelo no es generativo, por lo que no alucina texto, pero puede seleccionar respuestas incorrectas del vocabulario con alta confianza.
- Sin métricas de latencia ni throughput publicadas; el rendimiento en producción debe medirse empíricamente.
- Fecha de creación del repositorio (2026-12-03) posterior a la de esta ficha; verificar la vigencia de los enlaces y revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nursultandev/spatial-vqa-vjepa21-grounded-fusion
- Código y evaluación del proyecto: https://github.com/nursultanamanzholdev/Spatial-VQA-Project/tree/f0256a41b031d27163492629341bbb119625ba38
- RoBERTa-base: https://huggingface.co/FacebookAI/roberta-base
- Implementación oficial de V-JEPA 2: https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812
- Checkpoint original de V-JEPA 2.1: https://dl.fbaipublicfiles.com/vjepa2/vjepa2_1_vitb_dist_vitG_384.pt
- Dataset GQA: https://cs.stanford.edu/people/dorarad/gqa/
- Dataset What'sUp: https://github.com/amitakamath/whatsup_vlms
