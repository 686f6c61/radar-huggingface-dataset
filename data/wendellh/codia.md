# WendellH/CoDiA

## Resumen

CoDiA es un modelo multimodal de generación conjunta de anuncios publicitarios desarrollado por WendellH (con código asociado en el repositorio JD-GenX) y presentado en el paper "When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation", aceptado en AAAI 2027. El modelo recibe una imagen de producto, una descripción textual del producto y un conjunto de puntos de venta, y produce de forma coordinada un título publicitario y una imagen de anuncio en la que aparece texto visual que complementa los puntos de venta seleccionados.

La arquitectura es un sistema cooperativo de dos etapas: un planificador semántico autorregresivo basado en Qwen2.5-VL que genera el título y los priors visuales (prompt de fondo y texto visual), un mecanismo de autoevaluación (Self-Evaluation Coordination) que revisa el plan antes de la síntesis, y un renderizador visual basado en difusión (Z-Image, con LoRA integrado en el checkpoint merged) al que se conecta mediante un proyector MLP. El entrenamiento incorpora Multimodal Group Relative Policy Optimization (MGRPO) con un modelo de recompensa de CTR sobre pares imagen-título.

Es relevante porque aborda la generación de anuncios multimodales end-to-end con alineación entre el texto del título y el texto renderizado dentro de la imagen, un problema poco cubierto por los modelos generativos de imagen convencionales. El repositorio ocupa 71,6 GB y está orientado a inferencia de un producto por ejecución en una sola GPU. El modelo está entrenado con descripciones y puntos de venta en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline cooperativo autorregresivo + difusión: planificador AR Qwen2.5-VL + proyector MLP + renderizador DM Z-Image (Transformer con LoRA integrado, text encoder, tokenizer, VAE y scheduler) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors sin indicar cuantizaciones) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (7 shards en `univa/`, `denoise_projector.bin`, y checkpoint Z-Image merged); 40 ficheros de modelo y configuración con SHA256SUMS |

## Arquitectura y entrenamiento

CoDiA sigue un esquema de cooperación difusión-autorregresivo en tres fases. En la primera, el planificador autorregresivo (Qwen2.5-VL) genera conjuntamente el título del anuncio y los priors visuales, que incluyen un prompt de fondo y el texto visual seleccionado de entre los puntos de venta proporcionados (hasta tres frases). En la segunda, el mecanismo Self-Evaluation Coordination (SEC) utiliza el mismo planificador para evaluar el título y los priors visuales en términos de consistencia contextual, redundancia informativa y consistencia semántica, permitiendo revisar el plan antes de sintetizar la imagen. En la tercera, un proyector MLP mapea los estados ocultos del planificador al espacio de condicionamiento del renderizador de difusión (Z-Image), que sintetiza la imagen de anuncio emparejada usando el plan, la imagen del producto y el texto visual.

Para la alineación por preferencias durante el entrenamiento, el paper introduce Multimodal Group Relative Policy Optimization (MGRPO). Un modelo de recompensa basado en CTR (click-through rate) ordena pares imagen-título completos para un mismo producto, y tanto el planificador AR como el renderizador DM aprenden de esta retroalimentación a nivel de par. El checkpoint Z-Image del repositorio incluye los pesos LoRA entrenados, por lo que no requiere cargar un adaptador separado. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni detalles adicionales sobre datos de RLHF o DPO.

## Capacidades

- Generación conjunta de título publicitario e imagen de anuncio a partir de una imagen de producto, una descripción y una lista de puntos de venta.
- Generación de texto renderizado dentro de la imagen (visual text) seleccionado de forma coherente con el título.
- Planificación semántica estructurada con revisión previa a la síntesis (Self-Evaluation Coordination) para reducir redundancia y mejorar consistencia.
- Procesamiento multimodal (imagen + texto) con entrada de imagen de producto.
- Generación de imágenes de 800 × 800 píxeles en 30 pasos de denosing.
- Capacidades heredadas del componente autorregresivo Qwen2.5-VL como backbone de planificación (razonamiento visual y textual), aunque no se documentan capacidades generales adicionales del sistema completo.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación automática de anuncios para comercio electrónico: a partir de la imagen de catálogo, la descripción y los puntos de venta, el modelo produce en una sola ejecución un título y una creatividad visual coherentes, reduciendo el trabajo manual de los equipos de marketing.
- Personalización por SKU en catálogos grandes: cada producto se procesa individualmente (un producto por ejecución, según la model card) con su propia descripción y lista de puntos de venta, permitiendo generar creatividades a escala por lotes.
- Test rápido de creatividades publicitarias: la generación en 30 pasos de denosing permite iterar distintas creatividades por producto y evaluar cuál obtiene mejor CTR mediante el modelo de recompensa empleado en entrenamiento.
- Selección automática de argumentos de venta: el planificador elige hasta tres puntos de venta para el texto visual y decide cuáles destacan en el título, útil para experimentar con distintos ángulos publicitarios por campaña.
- Prototipado e investigación en generación multimodal coordinada: el código y los checkpoints públicos permiten reproducir y extender el pipeline cooperativo AR+DM y el esquema MGRPO.
- Sistemas de asistencia creativa para equipos de diseño publicitario: el plan generado (con el bloque de prompt de fondo y texto visual en el campo `pred_title`) puede servir como borrador editable para que un diseñador o un sistema posterior refine la pieza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de pesos de 71,56 GB; la descarga completa incluye 40 ficheros de modelo y configuración, por lo que se necesita espacio en disco acorde más margen para checkpoints y resultados.
- La model card indica que la inferencia está pensada para un producto por ejecución en una sola GPU; no especifica la VRAM mínima ni máxima necesaria.
- No se detallan modelos de GPU recomendados (A100, H100, RTX 4090, etc.) ni si el sistema cabe en GPU de consumo.
- No se documentan opciones de despliegue específicas (vLLM, llama.cpp, Ollama, TGI); el flujo provisto se basa en el lanzador del repositorio de código y en la librería diffusers junto con el planificador Qwen2.5-VL.
- Latencia y throughput no disponibles; se conoce el número de pasos de denosing (30) y el tamaño de salida (800 × 800 RGB).

## Comparativa con modelos similares

No disponible: en la información proporcionada no se incluyen datos comparativos con modelos alternativos de generación conjunta de texto e imagen o de generación de anuncios multimodales.

## Limitaciones y advertencias

- El modelo está entrenado y orientado a descripciones y puntos de venta en chino; no hay evidencia de soporte multilingüe.
- No se especifica la licencia del modelo, por lo que el uso comercial no está claramente autorizado y debe verificarse antes de producción.
- El repositorio excluye datasets de entrenamiento y evaluación, imágenes de producto, logs de inferencia y adaptadores LoRA independientes.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al combinar un planificador autorregresivo con un renderizador de difusión, existe riesgo de incoherencia entre el título generado y el texto visual renderizado en la imagen, motivo por el que el sistema incorpora el mecanismo SEC, pero no hay métricas públicas de fiabilidad.
- La inferencia está acotada a un producto por ejecución y requiere GPU; no se han publicado estimaciones de rendimiento ni configuraciones soportadas más allá de ese escenario.
- Al tratarse de un modelo recién publicado (creado el 27 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta), la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WendellH/CoDiA
- Demo interactiva (Space): https://huggingface.co/spaces/WendellH/CoDiA
- Código y configuración: https://github.com/JD-GenX/CoDiA
- Ejemplo de entrada: https://github.com/JD-GenX/CoDiA#3-prepare-the-product-inputs
- Guía de inferencia (renderizador merged): https://github.com/JD-GenX/CoDiA/blob/main/inference/merged_dm/README.md
- Inspección de resultados: https://github.com/JD-GenX/CoDiA#5-inspect-the-results
- Esquema del método (figura 2): https://github.com/JD-GenX/CoDiA/blob/main/assets/codia-method.png
- Configuración del entorno: https://github.com/JD-GenX/CoDiA#1-set-up-the-environment
- Ejecución de la inferencia: https://github.com/JD-GenX/CoDiA#4-run-inference
- Extracción del título generado: https://github.com/JD-GenX/CoDiA#extract-the-generated-ad-title
