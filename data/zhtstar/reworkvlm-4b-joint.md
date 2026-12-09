# zhtstar/ReworkVLM-4B-Joint

## Resumen

ReworkVLM-4B-Joint es un modelo vision-lenguaje de 4.437.815.808 parámetros (aproximadamente 4,44 mil millones) desarrollado por zhtstar, un ajuste fino del checkpoint Qwen/Qwen3-VL-4B-Instruct. El modelo recibe una imagen de inspección industrial y sugiere una acción correctiva fundamentada en reglas: identifica la regla violada y propone la reparación mínima necesaria. Resuelve el problema de las anomalías lógicas en inspección visual, donde el defecto no es una mancha o rotura visible sino una infracción de una regla de ensamblaje o proceso.

El modelo se ha entrenado mediante SFT sobre 41.396 registros y posteriormente con RACO-GRPO (aprendizaje por refuerzo con recompensas verificables) sobre 12.000 registros, usando los conjuntos LOCO-Correct y VID-AD-Correct. El adaptador RL seleccionado (rl_epoch_0.20) se fusionó directamente en los pesos base, por lo que se distribuye como un checkpoint BF16 autónomo que no requiere adaptadores en inferencia.

Es relevante porque aborda una tarea poco cubierta por los VLM genéricos: no solo detectar la anomalía, sino traducirla a una acción de retrabajo concreta y verificable. Su licencia Apache 2.0 y su tamaño contenido (4,4B) lo hacen desplegable en hardware modesto, aunque su dominio de aplicación es muy específico y los resultados deben validarse antes de tomar decisiones reales de inspección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), ajuste fino con LoRA + merge |
| Parámetros totales | 4.437.815.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint distribuido en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa pares imagen-texto y genera texto. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con 41.396 registros y, a continuación, un entrenamiento de refuerzo con RACO-GRPO sobre 12.000 registros adicionales, orientado a producir acciones correctivas fundamentadas en reglas. El adaptador RL resultante (rl_epoch_0.20) se fusionó en los pesos base mediante merge de LoRA, de modo que el checkpoint final es un modelo único en BF16 sin adaptadores separados.

Los datos de entrenamiento provienen de los conjuntos LOCO-Correct y VID-AD-Correct, construidos para la tarea de detección de anomalías lógicas y corrección en inspección industrial. El benchmark de evaluación retenido comprende 2.654 registros VQA de LOCO-Correct y 7.380 de VID-AD-Correct. El repositorio incluye un archivo checkpoint.json con los hashes de los pesos de salida y de los pesos base de Qwen correspondientes a la revisión d51ae9202e9e3c9c6a0063a67620285a2bd50e5c; la model card advierte que el archivo de entrenamiento original no registró un commit base.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) para inspección visual industrial.
- Detección de anomalías lógicas: identifica la regla de ensamblaje o proceso que se ha violado en la imagen.
- Corrección de anomalías: propone la acción de retrabajo o reparación mínima necesaria.
- Razonamiento fundamentado en reglas (rule-grounded), entrenado explícitamente para vincular el defecto observado con una norma concreta.
- Conversación multi-turno en el pipeline image-text-to-text.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Inspección de línea de ensamblaje: el modelo recibe la imagen de la pieza y devuelve la regla violada junto con la reparación mínima, integrándose en un sistema de control de calidad que clasifica y enruta los defectos lógicos.
- Asistencia al operario de retrabajo: ante una pieza rechazada, el modelo sugiere la acción correctiva concreta, reduciendo la dependencia de documentación de proceso y de la experiencia del operario.
- Auditoría de documentación de proceso: uso del modelo para contrastar imágenes de producto final con las reglas de ensamblaje definidas, generando informes de no conformidad con la acción propuesta.
- Formación de personal de inspección: generar ejemplos etiquetados de anomalía lógica y acción correctiva a partir de imágenes reales para material de entrenamiento.
- Preetiquetado en pipelines de anotación: el modelo propone regla violada y acción de reparación, que un humano revisa y corrige, acelerando la creación de datasets de inspección.
- Investigación en VLM industriales: servir como checkpoint de referencia para experimentos de SFT y RL con recompensas verificables en dominios de inspección, dado que el código y el dataset están publicados.
- Despliegue en edge o estación de trabajo: con 4,4B parámetros y pesos BF16, puede ejecutarse en GPUs de consumo para prototipos de inspección en planta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un benchmark retenido de 2.654 registros de LOCO-Correct y 7.380 de VID-AD-Correct, y remite a la Tabla 3 del artículo para los resultados de los entrenamientos específicos por dataset, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más memoria para el procesador de visión y el KV cache; en la práctica, entre 12 y 16 GB según resolución de imagen y longitud de contexto.
- Cuantización: no se documentan versiones GGUF ni cuantizadas en el repositorio; sería necesario generarlas a partir del checkpoint safetensors.
- GPU recomendadas: A100 o H100 para despliegue en producción con concurrencia; RTX 4090 (24 GB) para BF16 en una sola tarjeta.
- GPU de consumo: cabe en RTX 4090 y probablemente en RTX 3090 (24 GB); en tarjetas de 16 GB requeriría cuantización a 8 bits o menor.
- Opciones de despliegue: transformers 4.57.6 (versión indicada en la model card), accelerate y el script infer.py del repositorio oficial; vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReworkVLM-4B-Joint | 4,44B | no disponible | Inspección industrial con acciones correctivas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible | VLM generalista image-text-to-text | Apache 2.0 | Hugging Face |
| Alternativas especializadas en inspección industrial | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros VLM especializados en anomalías lógicas no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base Qwen3-VL-4B-Instruct, del que ReworkVLM-4B-Joint hereda arquitectura y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para inspección industrial y anomalías lógicas; su rendimiento fuera de ese ámbito no está caracterizado.
- La model card advierte explícitamente que las decisiones reales de inspección requieren validación de la acción predicha y de la regla normal, especialmente cuando la imagen no aporta evidencia suficiente.
- Riesgo de alucinación en la regla violada o en la acción correctiva cuando la evidencia visual es ambigua.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Sesgos conocidos: no disponibles.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o imágenes de alta resolución.
- No se documentan versiones cuantizadas ni soporte verificado en vLLM, llama.cpp u Ollama.
- El archivo de entrenamiento original no registró el commit base de Qwen; la procedencia se reconstruye mediante hashes en checkpoint.json.
- Uso comercial permitido por Apache 2.0, pero las imágenes de origen están sujetas a los términos de los datasets LOCO-Correct y VID-AD-Correct.
- El modelo tiene 33 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhtstar/ReworkVLM-4B-Joint
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Revisión de pesos base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/d51ae9202e9e3c9c6a0063a67620285a2bd50e5c
- Dataset: https://huggingface.co/datasets/zhtstar/ReworkVLM-Correct
- Código y citación: https://github.com/zhtstar/ReworkVLM
- Artículo (EMNLP 2026 Industry Track): https://aclanthology.org/2026.emnlp-industry.258/
