# sandeep123/dapo-qwen3-4b-nonthinking-2048-20260919

## Resumen

DAPO Qwen3-4B nonthinking 2048 es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un adaptador PEFT (rank 16, alpha 32) entrenado con aprendizaje por refuerzo mediante una variante controlada del algoritmo DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), orientada a tareas de razonamiento matemático y con el modo de pensamiento desactivado de forma explícita (`enable_thinking=False`).

El objetivo declarado por el autor es servir como comparación controlada frente a otros experimentos de RL (menciona las comparaciones "STRIDE"), usando el mismo split de 2048 preguntas, semilla 42, ocho respuestas por pregunta y contexto de 8192 tokens. La receta aplica clipping asimétrico de DAPO, filtrado dinámico con relleno de grupos de corrección mixta, pérdida de política normalizada global por tokens y una recompensa suave por longitud excedida. A diferencia del artículo original, que no usa KL, aquí se aplica un coeficiente KL de 0.01 contra el modelo base congelado.

Es relevante para investigadores que quieran reproducir o auditar experimentos de RL sobre modelos pequeños, ya que el autor publica cada adaptador por actualización del optimizador en rutas inmutables (`checkpoint-NNNNNN/`) junto con estados de reanudación completos, manifiestos SHA256 y archivos de entrenamiento. El autor advierte explícitamente de que no es una reproducción exacta de la escala ni de la receta del artículo y no formula ninguna afirmación de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento; la del modelo base, no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), con tokenizer, configuracion portable del modelo base y manifiestos SHA256 |
| Rank / alpha LoRA | 16 / 32 |
| Modulos objetivo LoRA | q, k, v, o, gate, up, down |
| Checkpoint seleccionado | checkpoint-000119 |
| Revision del modelo base | cdbee75f17c01a7cc42f958dc650907174af0554 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. El entrenamiento usa PEFT con LoRA de rank 16 y alpha 32 sobre los modulos de atencion (q, k, v, o) y de la MLP (gate, up, down), con dropout 0. La receta de RL se ejecuta con el framework verl (repositorio volcengine/verl, commit ed498f9fa5c726a6fb46b19bc59c5c33970053c7) e implementa DAPO con clipping asimetrico (clip_low 0.2, clip_high 0.28), cotas de ratio [0.8, 1.28] y dual_clip 10.0.

El esquema de recompensa combina una recompensa de correccion (`2 * raw_answer_correct - 1`) con una penalizacion suave por longitud: se reserva una fraccion de cache del 0.2 del presupuesto de respuesta y se aplica `min(0, (presupuesto - cache_tokens - response_tokens) / cache_tokens)`. El filtrado de grupos conserva solo aquellos con correccion mixta (0 < suma de aciertos < tamano de grupo), independientemente de la recompensa modelada. La ventaja se normaliza por media y desviacion tipica del grupo. La perdida se reduce como media global de tokens reales de respuesta, compensada por DDP segun world_size, y se aplica un KL fijo muestreado k3 con coeficiente 0.01 contra el modelo base inicial congelado (el articulo original usa 0.0).

Cada actualizacion del optimizador retiene 64 grupos de preguntas con ocho respuestas cada uno (512 respuestas). El muestreo dinamico genera candidatos adicionales que se registran y archivan, por lo que el coste computacional y la exposicion a datos superan a las lineas base de presupuesto fijo. El presupuesto es de 128 actualizaciones, equivalentes a cuatro epocas de 2048/64 grupos aceptados, con learning rate 2e-5, warmup lineal de 10 actualizaciones y tasa constante. Se usa una sola actualizacion on-policy por recoleccion, lo que el autor senala como limitante para que el clip-higher marque diferencias frente a la receta multi-minibatch original. No se usan recompensas de formato ni el alpha de STRIDE.

## Capacidades

- Generacion de texto y razonamiento matematico: el adaptador esta entrenado especificamente sobre un split de 2048 preguntas de matematicas con recompensa de correccion de respuesta.
- Modo sin pensamiento: el autor indica renderizar el tokenizer con `enable_thinking=False` en inferencia; el adaptador no esta pensado para cadenas de razonamiento largas.
- Resolucion de problemas verificables: la recompensa se basa en un oraculo de verificacion de respuesta entera (`verify_relaxed_answer`), lo que orienta el entrenamiento a respuestas finales comprobables.
- Generacion con contexto de hasta 8192 tokens durante el entrenamiento.
- Herramientas de investigacion: checkpoints por actualizacion, estados de reanudacion con AdamW y RNG, y archivos de rollouts para auditoria.
- Tool calling, function calling, agentes multi-paso, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para matematicas: usar el adaptador como punto de comparacion controlado frente a otras recetas (por ejemplo, las comparaciones STRIDE mencionadas) sobre el mismo split de 2048 preguntas y la misma semilla, manteniendo fijas las condiciones de evaluacion.
- Auditoria de recetas de RL: cargar checkpoints intermedios (`checkpoint-NNNNNN/`) para estudiar la evolucion de la politica a lo largo de las 128 actualizaciones y verificar el efecto del clipping asimetrico y del filtrado dinamico.
- Reproduccion de experimentos: reanudar el entrenamiento desde `latest-resume/` siguiendo `RESUME.md` y `verify_resume.py`, restaurando AdamW, los cuatro estados RNG de learner y el flujo de candidatos.
- Analisis de recompensas: examinar los archivos de `training-archives/` (peticiones y respuestas de candidatos y rellenos, rollouts puntuados) para estudiar el comportamiento de la recompensa de correccion y la penalizacion suave por longitud.
- Evaluacion de modelos pequenos sin modo pensamiento: desplegar el adaptador sobre Qwen3-4B-Instruct-2507 con `enable_thinking=False` para medir la calidad de respuesta directa en problemas matematicos de respuesta entera.
- Estudio de estabilidad del entrenamiento: comparar la variante con KL 0.01 frente a recetas sin KL para analizar deriva respecto al modelo base congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no formula ninguna afirmacion de rendimiento y que el experimento no reproduce la escala ni la receta exacta del articulo de DAPO.

## Requisitos de hardware

- El adaptador LoRA es ligero, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 (4B parametros) para inferencia.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-10 GB para pesos y overhead; en cuantizacion de 8 bits, en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: una RTX 4090 (24 GB) es suficiente para FP16; A100 o H100 para entrenamiento y para lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas segun cuantizacion del modelo base.
- Despliegue: PEFT con Transformers para cargar el adaptador; vLLM o TGI para servicio del modelo base fusionado; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no se distribuye en ese formato).
- El entrenamiento original uso cuatro GPUs de learner y cuatro de sampler, con contexto 8192 y 512 respuestas por actualizacion; no se especifica el modelo de GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAPO Qwen3-4B nonthinking 2048 (este) | 4B (base) + LoRA r16 | 8192 en entrenamiento | Adaptador LoRA de RL | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | Modelo denso instruct | no disponible en la informacion | Hugging Face (modelo base) |
| Otras recetas de RL sobre Qwen3-4B (p. ej. comparaciones STRIDE) | 4B (base) | no disponible | Adaptadores de RL | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: requiere el modelo base Qwen/Qwen3-4B-Instruct-2507 en la revision cdbee75f17c01a7cc42f958dc650907174af0554 y PEFT para cargarse.
- El autor declara que no es una reproduccion exacta de la escala ni de la receta del articulo de DAPO y que no formula afirmaciones de rendimiento.
- Entrenado con una sola actualizacion on-policy por recoleccion, lo que limita la activacion del clip-higher frente a la receta multi-minibatch original.
- El muestreo dinamico genera candidatos adicionales, por lo que el coste y la exposicion a datos superan el presupuesto fijo de las lineas base.
- Entrenado especificamente en un split de 2048 preguntas de matematicas con respuestas enteras verificables; el rendimiento fuera de ese dominio no esta caracterizado.
- Uso previsto sin modo pensamiento (`enable_thinking=False`); el comportamiento con pensamiento activado no esta documentado.
- Licencia no disponible: verificar condiciones antes de cualquier uso comercial.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion y sesgos: no documentados por el autor; aplican los del modelo base.
- Modelo con 0 descargas y 1 like en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sandeep123/dapo-qwen3-4b-nonthinking-2048-20260919
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de verl (framework de RL usado): https://github.com/volcengine/verl
- Commit de verl referenciado: ed498f9fa5c726a6fb46b19bc59c5c33970053c7
