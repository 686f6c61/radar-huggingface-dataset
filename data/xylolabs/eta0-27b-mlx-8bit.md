# Xylolabs/ETA0-27B-MLX-8bit

## Resumen

ETA0-27B-MLX-8bit es una cuantización en 8 bits para el framework MLX de Apple del modelo OpenMOSS-Team/ETA0-27B, un modelo multimodal de 27.000 millones de parámetros orientado a agentes encarnados (embodied agents). Lo publica Xylolabs, que realiza la conversión y cuantización a partir del checkpoint BF16 oficial de OpenMOSS-Team (Shanghai Innovation Institute), derivado a su vez de Qwen3.8-27B.

El modelo recibe múltiples vistas de cámara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que un bucle externo (OpenETA) ejecuta para devolver observaciones. Su arquitectura es `Qwen3_5ForConditionalGeneration` con una ventana de contexto máxima de 262.144 tokens, y esta versión concreta mantiene en BF16 los pesos de visión, embeddings, normas y `lm_head`, cuantizando el resto con OBS y `group_size=64`.

Es relevante porque permite ejecutar un modelo de 27B con capacidades de visión y razonamiento de agente en hardware Apple Silicon con una pérdida de calidad muy baja respecto al BF16 (KL media de 0,011 y 98,39 % de coincidencia top-1 en WikiText-2), lo que facilita prototipado local de pipelines de robótica y agentes multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (derivado de Qwen3.8-27B) |
| Parametros totales | No disponible (el ID indica 27B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (máximo declarado; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 8 bits (OBS, `group_size=64`); pesos de visión, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); 18 shards numerados más `model-mtp.safetensors` en el modelo base; repo de 29,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con codificador visual y capacidades de generación condicionada por imagen y texto. El checkpoint oficial corresponde al paso JSON 2279 de un ajuste fino sobre Qwen3.8-27B, entrenado por el equipo OpenETA de Shanghai Innovation Institute para tareas de manipulación robótica. El checkpoint original incluye pesos entrenados de predicción multi-token (MTP) en un archivo separado `model-mtp.safetensors`; en esta cuantización MLX esos pesos MTP se omiten porque están inicializados a cero.

La cuantización de Xylolabs aplica cuantización OBS de 8 bits con `group_size=64` sobre los pesos lineales, dejando en BF16 las capas visuales (`model.visual.*`), embeddings, normas y `lm_head` para preservar la fidelidad de la percepción. Según la model card, el proceso se midió en NVIDIA H200 con MLX CUDA frente a BF16 en WikiText-2, chat y texto reservado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa múltiples vistas de cámara junto con el estado del robot y produce el siguiente paso razonado.
- Emisión de llamadas a herramientas estructuradas (tool calling) que un entorno externo ejecuta y devuelve como observaciones.
- Razonamiento multi-paso en bucle cerrado: el modelo comprueba el resultado de la acción y ajusta la siguiente.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Capacidades conversacionales (tag `conversational`).
- Ventana de contexto de hasta 262.144 tokens, adecuada para historiales largos de episodios.
- Capacidades multilingües: no disponible.

## Casos de uso

- Control de brazos robóticos en simulación: el modelo recibe las cámaras y el estado articular, emite la llamada de herramienta con la acción y el bucle OpenETA la ejecuta en LIBERO o RoboCasa; su tasa de éxito agregada del 79,79 % en 1.638 episodios lo hace adecuado para validar políticas antes de pasar a hardware.
- Prototipado local en Mac con Apple Silicon: al estar en formato MLX 8 bits, se puede cargar con `mlx-lm` o `mlx-vlm` en un equipo con memoria unificada suficiente, sin depender de GPU NVIDIA.
- Agentes multimodales de inspección: usar las vistas de cámara para describir el entorno y decidir la siguiente acción en tareas de manipulación de horizonte corto (LIBERO Spatial alcanzó 100/100 episodios).
- Investigación en agentes encarnados: servir como referencia cuantizada para comparar políticas y estudiar el efecto de la cuantización en tareas de razonamiento visual.
- Evaluación de robustez de tool calling: el modelo emite llamadas estructuradas que pueden validarse automáticamente en un pipeline de pruebas antes de ejecutarlas.
- Generación de datos sintéticos de episodios: ejecutar el modelo en bucle con el simulador para recolectar trayectorias y observaciones etiquetadas.
- Integración en pipelines de CI para robótica: ejecutar episodios de regresión en simulación con CPU y TP2, como hizo el equipo con DFlash2 (K=7), para detectar regresiones de política.

## Benchmarks y rendimiento

Resultados de la cuantización MLX 8 bits frente a BF16, medidos en NVIDIA H200 con MLX CUDA (según la model card):

| Metrica | Valor |
|---|---|
| Tamano | 29,70 GB |
| WikiText-2 KL | 0,000693 |
| WikiText-2 top-1 | 98,39 % |
| Chat KL | 0,031664 |
| Chat top-1 | 98,08 % |
| Held-out KL | 0,000685 |
| Held-out top-1 | 98,81 % |
| Mean KL | 0,011014 |
| Answer check | 39/40 |

Comparación con otras cuantizaciones del mismo modelo:

| Cuantizacion | Tamano | Mean KL | Answer check |
|---|---:|---:|---|
| MLX 8-bit | 29,70 GB | 0,011014 | 39/40 |
| MLX 6-bit | 23,419 GB | 0,018302 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,168206 | 38/40 |

Resultados de simulación del modelo base ETA0-27B (checkpoint BF16, no de la variante cuantizada):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79 % | — |

En LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. La model card advierte que estos resultados no establecen tasas de éxito para robots físicos ni para variantes cuantizadas.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 29,7 GB en disco; en inferencia se requiere memoria unificada o VRAM del orden de 30 GB o más, dependiendo del runtime y de la longitud de contexto.
- GPU recomendadas: la medición de precisión se realizó en NVIDIA H200 con MLX CUDA; para Apple Silicon se necesita un equipo con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta).
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en esta cuantización de 8 bits; las variantes 4-bit (17,4 GB) y 3-bit (14,6 GB) del mismo autor son las opciones para memoria limitada.
- Despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/ETA0-27B-MLX-8bit --prompt "Hello"`); el bucle de control y el entorno se gestionan desde el repositorio OpenETA.
- Latencia y throughput: no disponibles para esta variante cuantizada; los tiempos de simulación del modelo base incluyen esperas de simulación e inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-MLX-8bit (este) | 27B (no verificado) | 262.144 | Mean KL 0,011 frente a BF16; 39/40 answer check | Apache 2.0 | Hugging Face, MLX |
| Xylolabs ETA0-27B-MLX-4bit | 27B (no verificado) | 262.144 | Mean KL 0,072; 38/40 answer check; 17,4 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs ETA0-27B-MLX-3bit | 27B (no verificado) | 262.144 | Mean KL 0,168; 38/40 answer check; 14,6 GB | Apache 2.0 | Hugging Face, MLX |
| OpenMOSS-Team/ETA0-27B (BF16) | 27B (no verificado) | 262.144 | Referencia BF16; 79,79 % éxito en simulación | Apache 2.0 | Hugging Face, Safetensors |

No se dispone de datos comparativos con otros modelos de agentes encarnados en la información proporcionada.

## Limitaciones y advertencias

- La manipulación de horizonte largo sigue siendo difícil, especialmente en LIBERO-10 (65/100 episodios exitosos).
- Los resultados de simulación describen el checkpoint BF16 bajo la configuración del equipo; no establecen tasas de éxito para robots físicos ni para variantes cuantizadas.
- Es obligatorio validar las llamadas a herramientas y el comportamiento en simulación antes de usarlo en hardware real, y mantener límites de movimiento independientes y supervisión humana en pruebas físicas.
- Los pesos MTP del modelo base se omiten en esta cuantización (están inicializados a cero), por lo que no se dispone de decodificación especulativa MTP en esta variante.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero los pesos han sido modificados mediante entrenamiento y la model card remite a la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
