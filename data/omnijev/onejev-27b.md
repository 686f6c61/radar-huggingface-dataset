# OmniJev/OneJev-27B

## Resumen

OneJev-27B es un modelo multimodal de decisión de "System One" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está pensado para sustituir o complementar la lógica de decisión en agentes autónomos, donde la latencia y la calibración importan más que la fluidez del texto generado.

Se trata de un fine-tune completo (no LoRA) del modelo Qwen/Qwen3.8-27B sobre 99.193 preguntas extraídas de ejecuciones reales de agentes, vídeos e imágenes, recogidas en el dataset OmniJev/OneJev-Data. El resultado es un modelo de 27.356.728.560 parámetros (unos 27,36 mil millones) con licencia Apache 2.0, disponible en safetensors y con una build GGUF mantenida por terceros.

Su relevancia actual radica en su enfoque: en lugar de generar cadenas de razonamiento largas (System Two), ofrece decisiones rápidas y calibradas en una sola pasada, con una latencia declarada de 189 ms para una pregunta sobre una captura de 1280x720 en una H200, y 32,4 ms por pregunta cuando se agrupan diez en una misma petición. Esto lo hace atractivo para bucles de agente en producción donde cada paso debe resolverse con presupuesto de tiempo acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune completo de Qwen3.8-27B); pipeline image-text-to-text |
| Parámetros totales | 27.356.728.560 (~27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (variante OneJev-27B-FP8, 30,4 GB); GGUF Q8_0 vía mradermacher; otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB); GGUF disponible en build externa |

## Arquitectura y entrenamiento

OneJev-27B parte de Qwen3.8-27B, un transformer multimodal con capacidad de procesar imagen y texto, y se somete a un fine-tune completo sobre 99.193 preguntas generadas a partir de ejecuciones reales de agentes, vídeos e imágenes. La innovación no está en la arquitectura base sino en la cabeza de decisión y en el entrenamiento orientado a calibración: el modelo no genera tokens de respuesta, sino que emite distribuciones de probabilidad sobre opciones tipadas (preguntas de tipo `noul` para sí/no, `choice` para selección entre criterios y `score` para niveles ordinales).

El sistema se sirve mediante Flide, una implementación del System One API de TypeSafe ampliada con un campo `media` para imágenes y vídeo. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifica si hay decodificación especulativa u otras optimizaciones de inferencia más allá de la agrupación de preguntas en una sola petición. La etiqueta `qwen3_5` en los tags sugiere compatibilidad con la familia Qwen3.5, aunque el modelo base declarado es Qwen3.8-27B.

## Capacidades

- Decisión multimodal calibrada: devuelve probabilidades por opción para preguntas de sí/no, elección múltiple y puntuación ordinal, a partir de imagen, vídeo o texto.
- Procesamiento de capturas de pantalla y fotos: diseñado para estados visuales de agentes GUI (pantallas de aplicación, formularios, interfaces).
- Procesamiento de vídeo: soportado en el servidor PyTorch de Flide; no disponible en la build GGUF según la model card.
- Agente GUI: preguntas típicas como "¿qué debe hacer el agente ahora?" (clic, escribir, scroll, parar) o "¿en qué punto está la tarea?".
- Evaluación de progreso y condición de finalización: preguntas de tipo `noul` ("¿se ha pagado la factura?") y `score` ("¿cómo de avanzada está la tarea?").
- API compatible con endpoints: el modelo se expone mediante un servidor HTTP con endpoint `/v1/systemone`.
- Sin tool calling ni function calling en el sentido habitual: la interfaz es de preguntas tipadas, no de invocación de herramientas generativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible; el modelo es explícitamente "System One", sin cadena de razonamiento.

## Casos de uso

- Agentes GUI de automatización de escritorio: el modelo recibe la captura de pantalla actual y decide la siguiente acción (clic, escritura, scroll o parada) con una probabilidad por acción, integrándose en un bucle de control donde la latencia de 189 ms por paso es aceptable.
- Verificación de finalización de tareas en pipelines RPA: usar preguntas de tipo `noul` para comprobar si una condición se cumple (por ejemplo, "la factura ha sido pagada") antes de cerrar un flujo automatizado.
- Seguimiento de progreso en asistentes de soporte: preguntas de tipo `score` permiten estimar en qué fase está una tarea multi-paso y decidir si escalar a un humano o continuar.
- Moderación y clasificación visual de contenido: dado que devuelve probabilidades calibradas por opción, puede usarse para etiquetar imágenes o fotogramas de vídeo con umbrales ajustables según el coste de falsos positivos.
- Control de calidad en pipelines de vídeo: análisis de fotogramas para decidir si un estado visual cumple criterios definidos, con la ventaja de que el vídeo se procesa en el servidor PyTorch.
- Enrutamiento de decisiones en agentes multi-modelo: usar OneJev-27B como "árbitro rápido" que decide entre rutas de un sistema mayor, reservando modelos generativos más lentos para los casos de baja confianza.
- Evaluación offline de trayectorias de agente: replay de ejecuciones grabadas para medir la calibración del modelo frente a decisiones humanas, aprovechando la naturaleza probabilística de las salidas.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en formato SVG (assets/results.svg) que compara OneJev-27B con Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking, pero los valores numéricos no están disponibles en el texto extraído. Los datos de latencia sí están disponibles:

| Métrica | Valor |
|---|---|
| Latencia, 1 pregunta, captura 1280x720, H200 | 189 ms |
| Latencia, 10 preguntas en una petición, H200 | 324 ms (32,4 ms por pregunta) |
| Precisión en test set OneJev | no disponible en el texto extraído (ver assets/results.svg) |

No se han publicado resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 54,7 GB de pesos, más overhead de activaciones y KV cache; se recomienda GPU con 80 GB o más.
- VRAM estimada en FP8: variante OneJev-27B-FP8 con 30,4 GB de pesos; cabe en GPUs de 40-48 GB con margen para activaciones.
- VRAM estimada en GGUF Q8_0: alrededor de 30 GB; viable en GPUs de 32 GB o más, y en configuraciones con offload parcial a CPU.
- GPU recomendadas: H200 (referencia de latencia declarada), H100 80 GB, A100 80 GB; para FP8, L40S 48 GB o A6000 48 GB.
- GPU de consumo: la variante FP8 o GGUF Q8_0 puede caber en RTX 4090 24 GB solo con cuantizaciones más agresivas u offload, no indicadas en la model card; el modelo completo no cabe en consumer GPU.
- Opciones de despliegue: servidor Flide (`flide serve`) con PyTorch para imagen y vídeo; `qev serve` con llama.cpp para la build GGUF (solo imagen, sin vídeo).
- Throughput: 32,4 ms por pregunta con batching de 10 en H200; sin datos de throughput agregado en tokens/s (el modelo no genera texto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-27B | ~27,36 B | no disponible | Decisión multimodal calibrada (System One) | Apache 2.0 | HF, GGUF, FP8 |
| Jev 1.13 | no disponible | no disponible | Decisión, solo texto | no disponible | referenciado en model card |
| Jev-Omni 12B | ~12 B (según nombre) | no disponible | Decisión multimodal | no disponible | referenciado en model card |
| Qwen3.8-27B thinking | ~27 B (base) | no disponible | Generación con razonamiento | no disponible | HF (modelo base) |

La comparativa directa con modelos generativos multimodales de tamaño similar (por ejemplo, Qwen-VL o Llama Vision) no está disponible en la información proporcionada, ya que OneJev-27B no compite en generación de texto sino en decisión calibrada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipadas (`noul`, `choice`, `score`); no sirve para tareas de generación, resumen o diálogo abierto.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá de lo que herede de Qwen3.8-27B.
- Longitud de contexto no especificada: no se puede planificar su uso en estados con historiales largos sin validación empírica.
- Riesgo de calibración deficiente fuera de distribución: el modelo se entrena sobre ejecuciones reales de agentes; estados visuales muy distintos (interfaces nuevas, dominios no vistos) pueden degradar la fiabilidad de las probabilidades.
- Sesgos: no documentados en la model card; al heredar de Qwen3.8-27B, puede arrastrar sesgos del modelo base y del dataset de ejecuciones de agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y de los datos de entrenamiento.
- La build GGUF no soporta vídeo, solo imágenes.
- El ecosistema de serving es específico (Flide/qev), no estándar como vLLM o TGI; la integración en infraestructura existente requiere adaptación.
- La model card no publica detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que dificulta evaluar riesgos de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev-27B
- Dataset: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Colección OneJev: https://huggingface.co/collections/OmniJev/onejev
- Variante FP8: https://huggingface.co/OmniJev/OneJev-27B-FP8
- Build GGUF (mradermacher): https://huggingface.co/mradermacher/OneJev-27B-GGUF
- Demo en Spaces: https://huggingface.co/spaces/BradNLP/OneJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Servidor Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
