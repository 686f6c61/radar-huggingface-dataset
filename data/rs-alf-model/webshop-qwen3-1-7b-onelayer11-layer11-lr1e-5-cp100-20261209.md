# RS-ALF-Model/webshop-qwen3-1.7b-onelayer11-layer11-lr1e-5-cp100-20261209

## Resumen

webshop-qwen3-1.7b-onelayer11-layer11-lr1e-5-cp100-20261209 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B desarrollado por el usuario RS-ALF-Model. El modelo está especializado en WebShop, un entorno de benchmark para agentes que deben navegar por una tienda online simulada y completar tareas de compra a partir de instrucciones en lenguaje natural. No es un modelo de propósito general, sino un checkpoint experimental orientado a investigación en agentes y aprendizaje por refuerzo con entornos interactivos.

El entrenamiento parte de un checkpoint intermedio (base-webshop-qwen3-1.7b-cp10) y aplica un esquema de learning rate en dos fases: 1e-6 durante los pasos 1-10 (warmup) y 1e-5 durante los pasos 11-100. La configuración congela la mayoría de parámetros y entrena únicamente un subconjunto de matrices y normas de la capa 11 (candidate scope: layer11_7_matrices_norm_frozen). El checkpoint final corresponde al paso 100.

El modelo hereda la arquitectura y el tokenizador de Qwen3-1.7B y se distribuye únicamente como delta de parámetros FP32 sin fusionar (keep/step_000100), por lo que requiere el checkpoint base para su reconstrucción. Su relevancia es acotada: sirve como artefacto reproducible de un experimento de ajuste selectivo de capas sobre un agente WebShop, con métricas de éxito publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (heredados del modelo base; el delta entrenado es un subconjunto de la capa 11) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B soporta contexto largo, pero no se especifica aqui) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en FP32 sin fusionar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | delta de parametros FP32 sin fusionar (keep/step_000100); requiere el checkpoint base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo es un fine-tune selectivo de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. La innovación del experimento no reside en la arquitectura, sino en la estrategia de entrenamiento: solo se actualizan siete matrices y las normas de la capa 11 (layer11_7_matrices_norm_frozen), manteniendo congelado el resto de la red. El entrenamiento se realizó sobre el entorno WebShop con un esquema de learning rate en dos fases (1e-6 en los pasos 1-10, 1e-5 en los pasos 11-100) partiendo de un checkpoint intermedio ya ajustado al mismo entorno.

Los pesos se publican como delta FP32 sin fusionar en keep/step_000100 y requieren el checkpoint base para reconstruir el modelo completo. Los ficheros del tokenizador no se re-suben: se referencian mediante configs/tokenizer_reference.json a la revisión oficial fijada del modelo base, y el autor indica que la reconstrucción en CPU se verificó tensor a tensor contra la fuente. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Navegación de entornos WebShop: el modelo está ajustado para interpretar instrucciones de compra y ejecutar acciones sobre una tienda online simulada (búsqueda, selección de producto, elección de opciones).
- Razonamiento multi-paso orientado a agentes: el entrenamiento con horizonte 15 implica cadenas de hasta 15 acciones por episodio.
- Generación de texto en modo no-thinking: la evaluación se realizó con el modo no-thinking de Qwen3, temperatura 0,4 y límites de 4096 tokens de prompt y 512 de respuesta.
- Herencia de capacidades del modelo base Qwen3-1.7B (generación de texto, código y multilingüismo), aunque el ajuste selectivo de una sola capa no altera sustancialmente estas habilidades generales.
- Soporte de tool calling y function calling: no disponible de forma específica para este checkpoint; depende de lo que herede del modelo base.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra: reproducir el experimento de ajuste selectivo de la capa 11 sobre WebShop para estudiar cómo afecta la congelación de capas al éxito de la tarea (0,384 de success rate en Test500).
- Baseline para comparativas de eficiencia de entrenamiento: sirve como referencia de un método de bajo coste (una sola capa entrenada) frente a fine-tunes completos del mismo modelo base en el mismo entorno.
- Estudio de esquemas de learning rate: el checkpoint permite analizar el efecto de la transición de 1e-6 a 1e-5 entre los pasos 10 y 11 en tareas de agente.
- Evaluación de generalización en entornos simulados: usar el modelo para medir la brecha entre task score (0,6508) y weighted score (0,5707) como indicador de calidad de las compras completadas.
- Reproducibilidad de artefactos de investigación: al publicarse el delta FP32 y el procedimiento de reconstrucción verificado, es útil para auditar resultados de experimentos de ajuste paramétricamente eficiente.
- Docencia y prototipado de agentes WebShop: permite montar un agente funcional sobre el entorno con un modelo de 1.700 millones de parámetros y licencia Apache 2.0, sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Test500 (IDs 0-499, modo no-thinking, temperatura 0,4, prompt/respuesta 4096/512, horizonte 15):

| Metrica | Valor |
|---|---|
| Success rate | 0,384000 |
| Task score | 0,650760 |
| Weighted score | 0,570732 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un transformer de 1.700 millones de parámetros en FP16 se requieren aproximadamente 3,4 GB de pesos, y en cuantización de 8 bits alrededor de 1,7 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM, dado el tamaño del modelo base, aunque no se documenta en la model card.
- Opciones de despliegue: no disponible; el checkpoint se distribuye como delta FP32 sin fusionar y requiere reconstrucción con el modelo base antes de poder servirse con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| webshop-qwen3-1.7b-onelayer11 (este modelo) | 1,7 B (delta de capa 11) | no disponible | Apache 2.0 | Ajuste selectivo para WebShop; success rate 0,384 en Test500 |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible en esta ficha | Apache 2.0 | Modelo generalista sin ajuste a WebShop |
| base-webshop-qwen3-1.7b-cp10 (checkpoint de partida) | 1,7 B | no disponible | Apache 2.0 | Checkpoint intermedio del mismo linaje, sin métricas publicadas en esta ficha |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para WebShop; su uso fuera de ese entorno no está validado.
- Dependencia del checkpoint base: los pesos publicados son un delta FP32 sin fusionar y no pueden cargarse de forma autónoma; es imprescindible disponer de Qwen/Qwen3-1.7B en la revisión fijada.
- Tokenizador externo: los ficheros del tokenizador no se incluyen y se referencian a la revisión oficial del modelo base, lo que añade un paso de configuración.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente puede traducirse en acciones inválidas o compras incorrectas.
- Sesgos: no documentados en la model card.
- Idiomas: no especificados; el ajuste se realizó sobre WebShop, predominantemente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación con métricas limitadas (success rate 0,384) que desaconsejan su uso directo en producción sin evaluación adicional.
- Reproducibilidad: solo se publica el paso 100; no se incluyen checkpoints intermedios ni el detalle completo del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-onelayer11-layer11-lr1e-5-cp100-20261209
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Referencia del tokenizador (en el repo): configs/tokenizer_reference.json
- Pesos delta (en el repo): keep/step_000100

No se han encontrado otros enlaces (papers, blogs, repos, demos) en la busqueda web.
