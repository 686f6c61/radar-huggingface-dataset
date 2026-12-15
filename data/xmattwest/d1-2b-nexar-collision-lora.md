# xmattwest/d1-2B-nexar-collision-lora

## Resumen

`xmattwest/d1-2B-nexar-collision-lora` es un adaptador LoRA sobre el modelo base `LiquidAI/d1-2B` (familia LFM3) diseñado para anticipar colisiones de tráfico a partir de vídeo de salpicadero (dashcam). El autor lo desarrolla como una prueba de concepto de "zero-token inference": el modelo no genera texto, sino que puntúa ventanas temporales de 2,0 fps para estimar la probabilidad de colisión inminente y localizar el vehículo amenazante mediante cajas delimitadoras del modelo base sin perturbar.

El adaptador se entrenó sobre el conjunto `nexar-ai/nexar_collision_prediction` con 420 clips y 4,12 millones de parámetros entrenables de rango 4 distribuidos en las 24 capas del transformer, en 12,5 minutos sobre una única RTX 4090. Se publican cuatro variantes: dos en `bfloat16` para CUDA (adaptación completa de 24 capas y variante "Time-Machine" sin etiquetas humanas) y dos en 4 bits para Apple Silicon vía MLX (6 y 2 capas superiores).

Su relevancia radica en que documenta tanto la mejora frente al modelo base zero-shot (AUROC de ventana de 0,620 a 0,772; mAP de truncamiento Nexar de 0,557 a 0,794) como el límite real de despliegue: la tasa de falsas alarmas por trayecto en conducción urbana, que el propio autor cuantifica en 26,4 falsos positivos por commute de 20 minutos al 70 % de recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre `LiquidAI/d1-2B` (LFM3, arquitectura tri-híbrida: convolución con compuerta, atención deslizante y atención global) |
| Parametros totales | 4.117.184 parámetros entrenables (rango 4, 153 proyecciones en 24 capas); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat16` (CUDA) y 4 bits (MLX para Apple Silicon) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (vía `transformers`); checkpoints MLX para Apple Silicon |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `LiquidAI/d1-2B`, un modelo de la familia LFM3 con arquitectura tri-híbrida que combina capas de convolución con compuerta, atención deslizante y atención global. El LoRA de rango 4 se inserta en las 153 proyecciones de las 24 capas (L0 a L23), sumando 4.117.184 parámetros entrenables. La inferencia es "zero-token": el modelo no decodifica texto, sino que produce puntuaciones de peligro sobre ventanas causales de 2,0 fps y, al desactivar el adaptador (`lora_enabled = False`), extrae cajas delimitadoras del modelo base sin perturbación.

El entrenamiento se realizó en dos regímenes de hardware. La prueba de concepto en Apple M4 con cuantización de 4 bits usó 96 clips y adaptó las 6 capas superiores (L18 a L23), elevando el AP de ventana del 33,1 % al 51,5 % frente al 41,5 % con 2 capas. La ejecución completa en `bfloat16` (Stage 2) usó 420 clips, 4,12 millones de parámetros de rango 4 en las 24 capas, y se completó en 12,5 minutos en una RTX 4090 con un coste de cómputo de 0,19 dólares. Se incluye además una variante "Time-Machine" entrenada con un bucle de retrospectiva temporal con compuerta de reservorio y cero etiquetas humanas, que aprovecha los desenlaces a `t + 3,5 s` para aprender.

## Capacidades

- Anticipación de colisiones a partir de vídeo de dashcam a 2,0 fps, con puntuación por ventana causal y por episodio.
- Localización espacial del vehículo amenazante mediante cajas delimitadoras extraídas del modelo base con el adaptador desactivado (hasta 3,6 s antes del impacto en el ejemplo publicado).
- Inferencia zero-token: no genera texto, solo puntuaciones de peligro y cajas, lo que reduce latencia y coste.
- Conmutación instantánea (`0,0 ms`) entre modo con adaptador (puntuación de riesgo) y modo sin adaptador (cajas del modelo base).
- Aprendizaje sin etiquetas humanas mediante la variante Time-Machine (retrospectiva temporal con compuerta de reservorio).
- Procesamiento de escenas urbanas, autopista, nocturnas y con lluvia (según los ejemplos de la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni generación de texto.

## Casos de uso

- Sistemas de aviso temprano en flotas de reparto: el adaptador puntúa ventanas de 2,0 fps y puede disparar alertas cuando la probabilidad supera un umbral calibrado; con el umbral equilibrado (`p >= 0,50`) detecta el 70 % de las colisiones con 2,75 s de antelación media.
- Análisis forense de siniestros: la variante con adaptador desactivado extrae cajas del vehículo amenazante sobre el vídeo original, útil para reconstruir la secuencia previa al impacto sin alterar la percepción del modelo base.
- Etiquetado automático de clips de dashcam: la variante Time-Machine, entrenada sin etiquetas humanas, puede prefiltrar clips candidatos a colisión o casi-colisión para revisión humana posterior.
- Investigación en conducción autónoma: sirve como línea base reproducible de anticipación de colisiones con vídeo 2D a 2,0 fps, y el autor la compara explícitamente con codificadores de vídeo 3D (BADAS-Open 0,86 AP; Kaggle #1 0,898 mAP).
- Despliegue en portátil o edge: los checkpoints MLX de 4 bits (6 capas, 1,03 M de parámetros; 2 capas, 344 K) caben en 16 GB de memoria unificada de Apple Silicon para pruebas de campo.
- Evaluación de falsas alarmas en trayectos recurrentes: el análisis de commute del autor (26,4 falsos positivos por trayecto de 20 minutos al 70 % de recall) permite calibrar umbrales por tolerancia operativa antes de integrar el modelo en un producto.
- Benchmarking de adaptadores LoRA en modelos híbridos: el repositorio incluye scripts de carga (`inference_cuda.py`) y checkpoints por régimen, útil para comparar estrategias de adaptación (2, 6 o 24 capas) en tareas de clasificación de vídeo.

## Benchmarks y rendimiento

Resultados del Stage 2 sobre 100 trayectos de test no vistos del benchmark Nexar Collision Prediction:

| Régimen / punto de operación | Params entrenables | AUROC ventana | AP ventana | mAP truncamiento Nexar | Recall de colisión | FAR por episodio | Antelación detectada |
|---|---|---|---|---|---|---|---|
| Base `d1-2B` zero-shot (`p >= 0,50`) | 0 | 0,620 | 14,0 % | 0,557 | 2 % | 6 % | n = 1 (0,09 s) |
| Time-Machine sin etiquetas (época 120) | 4.117.184 | 0,727 | 28,8 % | n/a | 22 % | 14 % | 1,51 s |
| Time-Machine sin etiquetas (época 260) | 4.117.184 | 0,681 | 19,2 % | n/a | 36 % | 34 % | 1,73 s |
| LoRA 24 capas (conformal 4 % FAR test) | 4.117.184 | 0,772 | 33,4 % | 0,794 | 10 % (18 % oráculo) | 4 % | 0,35 s |
| LoRA 24 capas (umbral val <= 5 % FAR) | 4.117.184 | 0,772 | 33,4 % | 0,794 | 26 % [14 %, 38 %] | 10 % | 1,65 s |
| LoRA 24 capas (umbral val <= 10 % FAR) | 4.117.184 | 0,772 | 33,4 % | 0,794 | 34 % | 14 % | 2,06 s |
| LoRA 24 capas (equilibrado `p >= 0,50`) | 4.117.184 | 0,772 | 33,4 % | 0,794 | 70 % [58 %, 82 %] | 44 % | 2,75 s (1,93 s global) |

Resultados de la prueba de concepto en Apple M4 (96 clips, Stage 1):

| Variante | Capas adaptadas | Params entrenables | AUROC | AP ventana | FAR por episodio |
|---|---|---|---|---|---|
| MLX 4 bits, 6 capas | L18 a L23 | 1.032.384 | 0,804 | 51,5 % | no disponible |
| MLX 4 bits, 2 capas | L22 a L23 | 344.128 | 0,764 | 41,5 % | 40 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador añade 4,12 M de parámetros en `bfloat16` (unos 8 MB) sobre el modelo base `d1-2B`, cuyo peso completo no se detalla en la información proporcionada.
- GPU recomendadas: RTX 4090 para el entrenamiento completo en `bfloat16` (12,5 minutos, 420 clips, 0,19 dólares de cómputo); Apple M4 con 16 GB de memoria unificada para los checkpoints MLX de 4 bits.
- Cabe en GPU de consumo: sí, los checkpoints MLX de 4 bits están pensados para portátil con 16 GB de memoria unificada; la variante CUDA `bfloat16` no especifica requisito de VRAM.
- Opciones de despliegue: `transformers` con safetensors (script `inference_cuda.py` incluido); MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la conmutación del adaptador se documenta como `0,0 ms`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xmattwest/d1-2B-nexar-collision-lora` | 4,12 M entrenables sobre `d1-2B` | no disponible | AUROC ventana 0,772; AP 33,4 %; mAP Nexar 0,794 | MIT | Hugging Face |
| `LiquidAI/d1-2B` (base zero-shot) | no disponible | no disponible | AUROC ventana 0,620; AP 14,0 %; mAP Nexar 0,557 | no disponible | Hugging Face |
| BADAS-Open (codificador de vídeo 3D) | no disponible | no disponible | 0,86 AP | no disponible | no disponible |
| Solución Kaggle #1 (Nexar) | no disponible | no disponible | 0,898 mAP | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de falsas alarmas elevada en conducción urbana: el análisis de commute del autor estima 26,4 falsos positivos por trayecto de 20 minutos (60 segmentos) al 70 % de recall con `p >= 0,50`; con 10 % de FAR en test bajan a 6,0, y con recall conformal del 10 % al 4 % de FAR real.
- Brecha entre visión 2D a 2,0 fps con parches congelados y codificadores de vídeo 3D: el propio autor la señala como límite estructural frente a BADAS-Open (0,86 AP) y la solución ganadora de Kaggle (0,898 mAP).
- Riesgo de alucinación en el sentido de falsos positivos por luces de faros u otros elementos: el ejemplo publicado muestra al modelo base disparándose al 52,3 % con faros de vehículos que vienen de frente, aunque el LoRA de 24 capas lo mantiene por debajo del 38,6 %.
- Idioma: solo inglés (`en`); no se documenta soporte multilingüe.
- Contexto y ventana temporal: solo se documentan ventanas causales de 2,0 fps; no se especifica la longitud de contexto del modelo base.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base `LiquidAI/d1-2B` tiene su propia licencia no detallada en la información proporcionada y conviene verificarla antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con fecha de creación 2026-11-22, no un modelo validado en producción.
- El tamaño del repositorio es 0,0 GB, coherente con un adaptador LoRA pequeño, pero no se listan pesos del modelo base.
- Los resultados de Stage 1 (Apple M4) se obtuvieron sobre 96 clips, no sobre los 100 trayectos de test del Stage 2, por lo que no son directamente comparables.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/d1-2B-nexar-collision-lora
- Publicación: https://shelltoho.me/pubs/three-seconds-before-impact/
- PDF del artículo: https://shelltoho.me/pubs/three-seconds-before-impact/paper.pdf
- Repositorio de código: https://github.com/xmattwest/lfm-tinker
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Dataset: https://huggingface.co/datasets/nexar-ai/nexar_collision_prediction
