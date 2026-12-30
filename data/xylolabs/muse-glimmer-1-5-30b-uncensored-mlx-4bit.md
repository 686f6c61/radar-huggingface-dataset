# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario Xylolabs. El modelo original pertenece a meta-models y está pensado para tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), es decir, recibir una o varias imágenes junto con texto y generar respuestas conversacionales. La versión aquí descrita aplica cuantización de 4 bits compatible con el framework MLX de Apple y ha sido sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo, de ahí la etiqueta "Uncensored".

El interés práctico de esta ficha radica en que ofrece una alternativa ejecutable en hardware Apple (chips M-series) con un peso de repositorio de aproximadamente 19,5 GB, lo que permite desplegar un modelo multimodal de 30.000 millones de parámetros (según el nombre, sin verificar) en un Mac con memoria unificada de 32 GB o superior. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

No hay información pública disponible en la ficha sobre la longitud de contexto, los idiomas soportados, la composición del dataset de entrenamiento ni resultados de benchmarks, por lo que varios apartados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `muse_glimmer`, multimodal imagen-texto) |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), con etiqueta `quantized` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX de Apple) |

Datos adicionales del repositorio: tamaño aproximado de 19,5 GB, 816 descargas, 1 "like", biblioteca `mlx`, acceso restringido (gated), modelo base `meta-models/Muse-Glimmer-1.5-30B`, fechas de creación 2026-12-20 y última actualización 2026-12-29.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de la etiqueta `muse_glimmer` y de su naturaleza multimodal (`image-text-to-text`). Los tags hacen referencia a dos artículos en arXiv: `2504.13181` y `2609.19969`, que presumiblemente documentan el diseño y el entrenamiento de la familia Muse-Glimmer, pero no se ha proporcionado el contenido de esos papers en la información disponible, por lo que no se pueden confirmar detalles como el tipo de atención, la estrategia de entrenamiento (RLHF, DPO, RLAIF) ni el número de tokens utilizados.

Sí se conoce el proceso aplicado en esta versión concreta: cuantización a 4 bits mediante MLX y "abliteration", técnica que consiste en modificar los pesos de las capas de atención para anular la dirección asociada a los comportamientos de rechazo, lo que produce un modelo menos restrictivo ("Uncensored"). Este proceso se realiza típicamente sin reentrenamiento adicional significativo, por lo que puede degradar ligeramente la coherencia en tareas sensibles.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta a preguntas sobre ellas (pipeline `image-text-to-text`).
- Procesamiento multimodal imagen + texto como entrada.
- Conversación con historial (tag `conversational`).
- Comportamiento sin filtros de rechazo ("uncensored", "abliterated"), lo que permite abordar temáticas que otros modelos declinan.
- Ejecución nativa en Apple Silicon mediante MLX.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso o modo agente: no disponible.
- Soporte multilingüe explícito: no disponible (idiomas no especificados).

## Casos de uso

- **Asistente visual en un Mac local**: con ~19,5 GB de pesos en 4 bits, el modelo se puede cargar en un Mac con 32 GB o más de memoria unificada y usarse como asistente que describe imágenes, extrae texto de capturas o responde preguntas sobre gráficos sin enviar datos a la nube.
- **Prototipado de aplicaciones multimodales en Swift/Python**: al usar MLX, los desarrolladores pueden integrar el modelo en apps nativas de macOS o iOS vía `mlx-swift`, por ejemplo para un chat con soporte de imágenes dentro de una app de escritorio.
- **Análisis de documentos escaneados**: aunque no se ha confirmado el contexto, un pipeline imagen-texto puede combinarse con un OCR previo para responder preguntas sobre facturas, recibos o formularios en un flujo local.
- **Generación de descripciones y alt-text**: el modelo puede producir descripciones detalladas de imágenes para accesibilidad o catalogación de activos digitales.
- **Experimentación en investigación sobre alineación y censura**: la versión "abliterated" es útil para estudiar cómo varían las respuestas del modelo al eliminar las capas de rechazo, por ejemplo en estudios comparativos con el modelo base.
- **Bots de atención al usuario con restricciones de privacidad**: al ejecutarse localmente en Apple Silicon, es adecuado para entornos donde no se permite enviar imágenes de usuarios a servicios externos.
- **Generación creativa sin restricciones temáticas**: para proyectos de escritura o guion donde se necesita explorar contenido que los modelos alineados rechazan, siempre que el usuario asuma la responsabilidad sobre el uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de Hugging Face no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales (como MMMU o DocVQA), ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- **VRAM / memoria**: el repositorio ocupa ~19,5 GB en pesos de 4 bits; para inferencia con caché KV y overhead de MLX se recomienda al menos 24-32 GB de memoria unificada, por lo que un Mac con 32 GB es el mínimo práctico y 64 GB es cómodo para contextos largos.
- **GPU recomendadas**: Apple Silicon (M1/M2/M3/M4 Max o Ultra). No es compatible de forma nativa con CUDA/NVIDIA, ya que el formato es MLX; para GPUs NVIDIA sería necesario convertir los pesos a otro formato.
- **Compatibilidad con GPUs de consumo**: no está pensado para RTX 4090 u otras GPUs x86 sin conversión de formato. En Apple, un Mac Studio M2 Max (32 GB) o M2 Ultra (64/128 GB) son las opciones más adecuadas.
- **Opciones de despliegue**: `mlx-lm` (Python) y `mlx-swift` son las herramientas naturales; el repositorio usa la librería `mlx`. No se ha indicado soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada. En un Mac M-series con 4 bits, los modelos de 30B suelen ser utilizables de forma interactiva (decenas de tokens por segundo en M2 Max/Ultra), pero este dato no está confirmado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | 30B (nombre, sin verificar) | no disponible | 4 bits MLX | Apache 2.0 | Gated en HF, 816 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B (original) | no disponible | Full precision (presumible) | no disponible en esta ficha | Acceso mediante el repositorio de meta-models |
| Alternativas multimodales de 30B en MLX | no disponible | no disponible | 4 bits MLX | no disponible | no disponible |

No se dispone de información suficiente sobre modelos competidores comparables (mismo tamaño o misma tarea) en la documentación proporcionada, por lo que no se puede realizar una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- **Modelo "uncensored"**: la abliteración elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin advertencia. No es recomendable desplegarlo en entornos de cara al público sin postprocesado.
- **Posible degradación por abliteración**: este tipo de modificaciones puede reducir la calidad en tareas de razonamiento, matemáticas o conversaciones complejas en comparación con el modelo base.
- **Cuantización a 4 bits**: introduce pérdida de precisión adicional respecto al modelo original en precisión completa, especialmente en tareas sensibles a longitudes largas y en generación de código.
- **Contexto desconocido**: no se ha documentado la longitud de contexto, por lo que los desarrolladores deben asumir un valor conservador (probablemente 32k o menos) hasta verificarlo en el `config.json` del repositorio.
- **Idiomas no especificados**: no hay confirmación de idiomas soportados; el rendimiento en castellano no está garantizado.
- **Solo Apple Silicon**: el formato MLX no se ejecuta en NVIDIA/AMD sin conversión previa de pesos.
- **Acceso restringido**: el repositorio está en modo "gated", lo que implica aceptar las condiciones en Hugging Face antes de descargar.
- **Licencia Apache 2.0**: permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo "uncensored" recae en el usuario; conviene revisar la política de uso del modelo base de `meta-models` por conflictos de términos.
- **Poca tracción**: 816 descargas y 1 like sugieren que la versión no ha sido extensamente validada por la comunidad; conviene tratarla como experimental.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit)
- [Paper de referencia arXiv:2504.13181](https://arxiv.org/abs/2504.13181)
- [Paper de referencia arXiv:2609.19969](https://arxiv.org/abs/2609.19969)
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en los tags; no se ha proporcionado URL directa)
- Librería MLX: https://github.com/ml-explore/mlx
