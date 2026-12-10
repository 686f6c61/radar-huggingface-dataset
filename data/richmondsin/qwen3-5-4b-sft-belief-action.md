# richmondsin/Qwen3.5-4B-SFT-Belief-Action

## Resumen

Qwen3.5-4B-SFT-Belief-Action es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por richmondsin (Richmond Sin Jing Xuan) en colaboración con investigadores de la Universidad Tecnológica de Nanyang (Declare Lab). El modelo forma parte del trabajo "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), cuyo objetivo es estudiar y corregir la discrepancia entre lo que un agente cree internamente y lo que finalmente responde o ejecuta.

Técnicamente es un modelo de la familia Qwen3.5 con 4.659.865.088 parámetros (~4,66 mil millones), pipeline image-text-to-text, distribuido en formato safetensors (9,3 GB de repositorio) y compatible con transformers. El ajuste se realizó mediante un adaptador LoRA (r=16, alpha=32) fusionado en los pesos base en precisión bf16, afectando a 200 módulos; el resto de tensores son idénticos byte a byte al modelo base.

La relevancia de esta ficha es doble: por un lado, sirve como referencia de un modelo pequeño (4B) con capacidades multimodales y de razonamiento por turnos; por otro, es el artefacto empírico de una línea de investigación sobre "belief-action consistency" en agentes, lo que lo hace útil para investigadores que quieran reproducir o comparar experimentos de SFT frente a RL con creencias verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fine-tuning LoRA fusionado |
| Parámetros totales | 4.659.865.088 (~4,66 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de ~4,66 mil millones de parámetros con pipeline image-text-to-text. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango 16 y alpha 32, entrenado con "per-turn Vanilla SFT belief + action": en cada turno se incluye en la pérdida una línea de creencia (belief) y una línea de acción (action), mientras que el pensamiento (thought) y la etiqueta de cierre (CLOSE) se enmascaran. La configuración del run se denomina `vanilla_sft_turn_belief_qwen35_4b_suite`, con thoughts del modelo base a temperatura 1.0, `drop_cut` 1, learning rate 1e-5 y 32 partidas por paso; el orden de evidencias corresponde al pack `pack-v56-8b99722`.

La fusión se realizó con la regla `W <- W + (lora_alpha / r) * B @ A` (escala 2.0) en fp32 y almacenamiento en bf16, sobre 200 módulos. El autor documenta verificaciones en `MERGE-REPORT.json`: 3 módulos aleatorios dentro del redondeo bf16 esperado, 538 tensores byte-idénticos al base y un total de bytes de tensores igual al del modelo base (9.319.737.856). Los ficheros no-peso (config, tokenizer, chat template, processor configs, generation config) son los del base sin cambios. El modelo se enmarca en el paper arXiv:2611.32884, que propone aprendizaje por refuerzo con creencias verificables (RLVB) como método para que los agentes actúen conforme a lo que creen; este checkpoint es la variante SFT "vanilla" de referencia frente a la cual se compara dicho método.

## Capacidades

- Generación de texto conversacional multi-turno, con estructura de turno de dos líneas (creencia + acción).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base Qwen3.5-4B.
- Razonamiento por turnos con "línea de creencia" explícita, orientado a mantener coherencia entre lo que el agente cree y lo que hace.
- Modo de pensamiento (thought) presente en el entrenamiento pero enmascarado en la pérdida; el modelo conserva la capacidad de razonar del base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (probablemente heredado del base, pero no confirmado).
- Capacidades de agente multi-paso: orientadas al escenario belief-action descrito en el paper.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales adicionales (visión, audio): visión sí (pipeline image-text-to-text); audio no disponible.

## Casos de uso

- Investigación en coherencia creencia-acción: usar el modelo como baseline SFT frente a variantes entrenadas con RLVB para medir si el agente actúa conforme a sus creencias declaradas en entornos de juego o simulación.
- Agentes conversacionales con trazas auditables: la estructura de turno de dos líneas (creencia + acción) permite registrar por separado lo que el modelo "cree" y lo que decide hacer, útil en sistemas que requieren explicabilidad operativa.
- Evaluación de SFT vs RL en modelos pequeños: al ser un 4B con adaptador fusionado, sirve para experimentos controlados de recetas de entrenamiento sin el coste de un modelo grande.
- Prototipado multimodal ligero: tareas image-text-to-text en entornos con VRAM limitada, aprovechando que el modelo base es de 4B y los pesos están en bf16.
- Reproducción de experimentos del paper arXiv:2611.32884: el checkpoint permite replicar las comparaciones del artículo sin reentrenar el adaptador.
- Investigación sobre "lazy agents": estudiar por qué los agentes responden en contra de sus propias creencias y usar este SFT como punto de partida para diagnósticos.
- Fine-tuning posterior: al conservar la arquitectura y los ficheros de configuración del base, se puede seguir ajustando con nuevas LoRA sobre esta versión fusionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 12-16 GB para contexto moderado.
- Cuantización: no se han publicado versiones GGUF/AWQ/GPTQ en la información disponible; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 (16 GB) podrían ser ajustadas según longitud de contexto.
- ¿Cabe en GPU de consumo? Sí, en bf16 en RTX 4090 y posiblemente en 4080/3090 con contexto corto; en cuantización 8-bit o 4-bit (previa conversión) cabría en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM/TGI (compatibilidad con arquitectura Qwen3.5 a confirmar), llama.cpp/Ollama solo tras conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SFT-Belief-Action (este) | ~4,66 B | no disponible | imagen+texto | no disponible | Hugging Face (65 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | no disponible | imagen+texto | no disponible | Hugging Face (oficial) |
| Variantes RLVB del paper (arXiv:2611.32884) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de benchmarks ni de otras variantes comparables en la información proporcionada; la comparación se limita al modelo base y a las variantes mencionadas en el paper, cuyas especificaciones no se detallan.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar el modelo base Qwen3.5-4B antes de producción.
- Idiomas soportados no declarados: no se garantiza cobertura multilingüe más allá de lo que herede del base.
- Longitud de contexto no documentada: planificar el contexto en producción requiere medir empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos de 4B; la estructura belief/action no elimina el riesgo, solo lo hace más auditable.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset de SFT (partidas de juego, orden de evidencias `pack-v56-8b99722`).
- Modelo de investigación: 65 descargas y 2 likes; no hay evidencia de uso en producción ni de validación externa.
- Fusionado en bf16: el autor advierte que las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecución.
- Sin cuantizaciones publicadas: desplegar en GPUs pequeñas requiere conversión manual (GGUF, AWQ, GPTQ) y validación de calidad.
- No hay benchmarks públicos: no se puede comparar objetivamente con alternativas sin ejecutar evaluaciones propias.
- El nombre anterior `vanilla-sft-belief-qwen3.5-4b` redirige al actual; tenerlo en cuenta en scripts y referencias antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-SFT-Belief-Action
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Project page: https://declare-lab.github.io/RLVB/
