# silentlooop/revt2v-ckpt

## Resumen

revt2v-ckpt es una colección de adaptadores LoRA destilados a partir del modelo de difusión de vídeo ali-vilab/text-to-video-ms-1.7b, desarrollada por el usuario silentlooop en el contexto de un proyecto de curso (revT2V). El objetivo es generar vídeo en tiempo inverso a partir de un prompt de texto, es decir, producir secuencias que retroceden en el tiempo. Se publican tres variantes de adaptador: attn_rotation (la línea base), conv_lora y attn_lora.

El repositorio tiene un tamaño de 1,4 GB y contiene los checkpoints de cada método bajo la ruta `<method>/latest.pt`, con el checkpoint raíz `latest.pt` correspondiente a la variante attn_rotation. Se trata de un trabajo experimental de carácter académico, con cero descargas y un único like en el momento de la consulta, y sin licencia declarada.

Por su naturaleza de adaptador LoRA sobre un modelo base de 1,7 mil millones de parámetros, su relevancia es limitada fuera del ámbito de la investigación: sirve como referencia para estudiar destilación de LoRA en modelos de difusión de vídeo y para reproducir el experimento del curso, no como modelo de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusión de vídeo (modelo base ali-vilab/text-to-video-ms-1.7b) |
| Parametros totales | no disponible (el modelo base tiene 1,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un conjunto de adaptadores LoRA destilados del modelo de difusión de texto a vídeo ali-vilab/text-to-video-ms-1.7b. Se documentan tres métodos de adaptación: attn_rotation, conv_lora y attn_lora. El checkpoint raíz `latest.pt` corresponde a attn_rotation y actúa como línea base; los demás viven en subcarpetas por método dentro del repositorio.

El entrenamiento se realizó sobre el dataset silentlooop/revt2v-data, también publicado por el autor. La model card no detalla el número de tokens o clips, la composición del dataset, ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO; tampoco describe innovaciones de decodificación o atención. La única particularidad funcional declarada es la generación de vídeo en tiempo inverso.

## Capacidades

- Generación de vídeo a partir de prompts de texto, específicamente en dirección temporal inversa.
- Tres variantes de adaptador seleccionables (attn_rotation, conv_lora, attn_lora) para comparar estrategias de adaptación.
- Carga mediante la utilidad `load_student_for_inference` del paquete revt2v, que permite indicar método, directorio de checkpoints y subcarpeta del Hub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Reproducción de experimentos académicos: permite replicar la comparación entre attn_rotation, conv_lora y attn_lora cargando cada checkpoint con la utilidad del paquete revt2v.
- Estudio de destilación LoRA en difusión de vídeo: sirve como material de referencia para analizar cómo se comportan distintos tipos de adaptador sobre un mismo modelo base.
- Generación de clips con efecto de retroceso temporal: útil para prototipos creativos o visualizaciones donde se necesite movimiento inverso a partir de una descripción textual.
- Docencia en cursos de generación de vídeo: el repositorio y el dataset asociado permiten montar prácticas sobre ajuste fino de modelos de difusión.
- Investigación en control temporal: la variante attn_rotation puede emplearse como línea base para estudiar manipulación de la dimensión temporal en modelos de difusión.
- Pruebas de integración del paquete revt2v: sirve para validar el flujo de carga de checkpoints desde el Hub con subcarpetas por método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia, el modelo base de 1,7 B parámetros de difusión de vídeo suele requerir GPUs con al menos 16-24 GB para inferencia en precisión completa, pero este dato no está confirmado para este adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; no disponible.
- Opciones de despliegue: carga mediante el paquete revt2v (`load_student_for_inference`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| revt2v-ckpt | LoRA sobre base de 1,7 B | no disponible | no disponible | Hugging Face (0 descargas) |
| ali-vilab/text-to-video-ms-1.7b | 1,7 B | no disponible | no disponible | Hugging Face (modelo base) |
| Otros adaptadores LoRA de texto a vídeo | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de alternativas directamente equiparables en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de curso con alcance experimental: no hay evidencia de validación en producción ni de evaluación cuantitativa publicada.
- Licencia no declarada: no se puede garantizar el uso comercial; además, la licencia del modelo base ali-vilab/text-to-video-ms-1.7b debe verificarse por separado.
- Idiomas no especificados: se desconoce el comportamiento multilingüe de los prompts.
- Riesgo de alucinación visual y de artefactos propios de la difusión de vídeo, especialmente en secuencias largas o prompts ambiguos.
- Los pesos se distribuyen como checkpoints .pt, no como safetensors ni GGUF, lo que complica el despliegue con herramientas estándar.
- Cero descargas y un único like: ausencia de validación por parte de la comunidad.
- El dataset de entrenamiento no está descrito en detalle, lo que impide evaluar sesgos y cobertura.
- La generación en tiempo inverso es una capacidad poco común y no está claro su utilidad práctica fuera del experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silentlooop/revt2v-ckpt
- Modelo base: https://huggingface.co/ali-vilab/text-to-video-ms-1.7b
- Dataset de entrenamiento: https://huggingface.co/datasets/silentlooop/revt2v-data
