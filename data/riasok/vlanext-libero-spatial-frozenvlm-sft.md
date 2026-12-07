# Riasok/vlanext-libero-spatial-frozenvlm-sft

## Resumen

VLANeXt LIBERO-Spatial (frozen VLM) es una política de tipo VLA (vision-language-action) para control robótico, publicada por el usuario Riasok en Hugging Face. Se trata de un ajuste supervisado (SFT) del modelo VLANeXt sobre el conjunto de datos LIBERO-Spatial, orientado a tareas de manipulación espacial en entornos simulados. El modelo parte del backbone multimodal Qwen3-VL-2B-Instruct, que se mantiene congelado durante el entrenamiento, y entrena únicamente la cabeza de acciones.

La relevancia de esta ficha radica en que ilustra una estrategia de bajo coste computacional para adaptar un VLM genérico a robótica: al congelar el codificador visual y el modelo de lenguaje, solo se optimizan 612M de los 2,74B parámetros totales, lo que reduce drásticamente los requisitos de entrenamiento. El resultado reportado es una tasa de éxito de 0,960 en LIBERO-Spatial (500 episodios), una cifra competitiva para el benchmark.

El modelo se distribuye principalmente como checkpoint de entrenamiento en formato PyTorch (`.pt`), no como pesos listos para inferencia con transformers, y está pensado para integrarse en el pipeline de VLANeXt. La licencia es Apache 2.0 y el repositorio ocupa 13,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Qwen3-VL-2B-Instruct (congelado) + cabeza de acciones DiT con flow matching |
| Parametros totales | 2,74B (aproximado, segun model card) |
| Parametros activos | No aplica (no es MoE); se entrenan 612M |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (formato de entrenador VLANeXt: `{step, model_state_dict, config}`) |

## Arquitectura y entrenamiento

El modelo combina un backbone VLM Qwen3-VL-2B-Instruct, que aporta codificación visual y de lenguaje, con una cabeza de acciones basada en Diffusion Transformer (DiT) de tamaño oculto 1024 y profundidad 29, entrenada con pérdida de flow-matching. En esta variante el backbone está completamente congelado (`backbone_mode: frozen`), con el embedding de texto y el codificador visual desactivados; solo se entrenan la cabeza DiT, el conector/proyector de acciones y las meta queries, lo que suma 612M parámetros entrenables.

El entrenamiento se realizó sobre LIBERO-Spatial en formato LeRobot, con historial de 1 paso, predicción de 8 pasos futuros, vistas múltiples a 256 px y aumento de datos activado. La optimización usó learning rate 5e-5, batch size 128 y 5.000 pasos. La evaluación empleó muestreo ODE con 5 pasos de denoising, chunk de acciones de 4 y horizonte de 240, sobre 10 tareas × 50 ensayos (500 episodios).

## Capacidades

- Control robótico de manipulación a partir de observaciones visuales multi-vista y consignas de tarea.
- Predicción de secuencias de acciones (action chunking) mediante difusión con flow matching.
- Razonamiento viso-espacial heredado del backbone Qwen3-VL-2B-Instruct (congelado).
- Ejecución de tareas del benchmark LIBERO-Spatial (manipulación con restricciones espaciales).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.
- Capacidades multilingües: no disponibles (el backbone las posee, pero no se documentan para esta política).

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para experimentos SFT sobre LIBERO-Spatial, con configuración de entrenamiento completa incluida en `config.json`.
- Comparación de estrategias de congelación: al mantener el VLM congelado, permite medir el impacto de entrenar solo la cabeza de acciones frente a ajustes completos del backbone.
- Base para ajuste con RL: el autor publica una versión PPO derivada de este checkpoint, por lo que este SFT actúa como inicialización para pipelines de reinforcement learning.
- Evaluación de políticas VLA en simulación: útil para validar pipelines de evaluación con muestreo ODE, chunking de acciones y métricas success_once / success_at_end.
- Prototipado de manipulación espacial: las tareas de LIBERO-Spatial (colocación y orientación de objetos) son representativas de escenarios de pick-and-place con restricciones geométricas.
- Reproducción de resultados: permite replicar la tasa de éxito reportada (0,960) con el mismo protocolo de 500 episodios y 5 pasos de denoising.
- Desarrollo de conectores acción-espacio latente: el entrenamiento del proyector y las meta queries es reutilizable para otras tareas de robótica con el mismo backbone.

## Benchmarks y rendimiento

Evaluación reportada por el autor en LIBERO-Spatial (10 tareas × 50 ensayos = 500 episodios, muestreo ODE con 5 pasos de denoising, chunk de acciones 4, horizonte 240):

| Metrica | Valor |
|---|---|
| success_once | 0,960 |
| success_at_end | 0,944 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 13,4 GB y el modelo tiene 2,74B parámetros, por lo que en FP16 requeriría del orden de 5,5 GB solo para pesos, más overhead de activaciones y del pipeline de difusión.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) es un punto de partida razonable para FP16.
- GPU de consumo: probablemente cabe en GPUs consumer de 16-24 GB en FP16, aunque no está verificado en la información disponible.
- Opciones de despliegue: el checkpoint está en formato de entrenador VLANeXt (`.pt`), no en safetensors ni GGUF; requiere el código de VLANeXt para cargarlo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLANeXt LIBERO-Spatial frozen VLM (este) | 2,74B (612M entrenables) | No disponible | success_once 0,960 en LIBERO-Spatial | Apache 2.0 | Hugging Face (checkpoint `.pt`) |
| VLANeXt LIBERO-Spatial PPO (Riasok) | Misma base | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible | No aplica (VLM general, no política) | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en LIBERO-Spatial; no se garantiza generalización a otras tareas, entornos o robots reales.
- El backbone está congelado, lo que limita la adaptación de las representaciones visuales y lingüísticas a dominios distintos del de entrenamiento.
- El checkpoint está en formato propietario del entrenador VLANeXt (`.pt`), lo que exige usar su código y complica la integración con herramientas estándar de inferencia.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución; al ser una política de control, los fallos se manifiestan como acciones incorrectas, no como texto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct tiene sus propias condiciones que deben verificarse por separado.
- Los resultados de éxito provienen de simulación con un protocolo concreto (5 pasos de denoising, chunk 4); el rendimiento puede degradarse con otros parámetros de inferencia.
- No hay información sobre idiomas soportados ni sobre el comportamiento del modelo ante instrucciones en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riasok/vlanext-libero-spatial-frozenvlm-sft
- Versión PPO: https://huggingface.co/Riasok/vlanext-libero-spatial-frozenvlm-ppo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
