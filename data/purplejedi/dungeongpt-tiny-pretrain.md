# purplejedi/dungeongpt-tiny-pretrain

## Resumen

DungeonGPT Tiny Pretrain (Experimento 01) es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por el autor independiente purplejedi (repositorio origen `sriramrathinavelu/DungeonGPT`) sobre tarjetas de escenas de juegos de rol de mesa. Con tan solo 4,27 millones de parametros, se posiciona como un experimento educativo y un checkpoint base pensado para ser afinado posteriormente mediante SFT (Experimento 02), no como un modelo de proposito general.

El modelo emplea una arquitectura transformer decoder causal pre-LN con GELU exacta y embeddings atados, con una ventana de contexto de 256 tokens y un vocabulario propio de 4.089 tokens construido con un tokenizador BPE ByteLevel que incorpora los tokens especiales de delimitacion de escena. Se entreno sobre 2.500 escenas deduplicadas del dataset `CJJones/RPG_Scenes_LLM_Synthetic`, viendo un total de 7,6 millones de tokens durante 1.872 pasos de optimizacion en una unica GPU Tesla T4.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de preentrenamiento from scratch (dataset versionado con hash, split con semilla fija, run de Weights & Biases, exportacion verificada a safetensors con diferencia maxima de logits de 7,15e-06), util para quien quiera estudiar o replicar el ciclo completo de entrenamiento de un modelo GPT minimo. No esta pensado para instrucciones arbitrarias ni para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal pre-LN (clase `DungeonGPT`, formato nativo `GPT2LMHeadModel`), GELU exacta, embeddings atados |
| Parametros totales | 4.268.800 (4,27 M), todos entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision original; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`) + `PreTrainedTokenizerFast` (`tokenizer.json`, `tokenizer_config.json`) |

Otros datos de configuracion: `vocab_size=4089`, `emb_dim=256`, `n_layers=4`, `n_heads=4`. Tamano del repo: 0,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder causal de 4 capas y 4 cabezas de atencion, con normalizacion previa a cada subcapa (pre-LN), dimension de embedding de 256 y embeddings de entrada y salida atados. El tokenizador es un BPE ByteLevel personalizado con 4.089 entradas y tokens especiales `<|scene_start|>` y `<|scene_end|>`. El modelo se entreno desde cero en PyTorch sobre el split de entrenamiento del dataset `CJJones/RPG_Scenes_LLM_Synthetic`, deduplicado a 2.500 escenas y dividido con el identificador `seed42_90_5_5` (2.250 train / 125 validacion / 125 test, semilla 42, con hash SHA-256 del split documentado).

El entrenamiento consistio en prediccion de siguiente token incondicional, sin RLHF ni DPO, durante 1.872 pasos de optimizacion y 7.618.560 tokens vistos, en una GPU Tesla T4. El mejor checkpoint se alcanzo en la epoca 13, con una entropia cruzada de validacion de 0,3667 y una perplejidad de 1,44. La exportacion a `GPT2LMHeadModel` safetensors se verifico contra el checkpoint original `dungeon_gpt_best.pt` con una diferencia absoluta maxima de logits de 7,15e-06. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto causal incondicional o condicionada por prefijo, especializada en el dominio de tarjetas de escenas de rol de mesa (ambientacion, personajes, tramas).
- Continuacion de plantillas de escena a partir del token `<|scene_start|>` y cierre con `<|scene_end|>`.
- Generacion con muestreo (temperatura, `do_sample`) mediante la API estandar de `transformers`.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no; unicamente ingles.
- No dispone de modo thinking, vision ni audio.
- No sigue instrucciones de forma fiable (entrenamiento puramente incondicional).

## Casos de uso

- Estudio y replicacion de pipelines de preentrenamiento from scratch: el modelo sirve como referencia minima (4,27 M de parametros) para validar tokenizadores, bucles de entrenamiento y exportacion a safetensors en entornos docentes o de investigacion.
- Generacion de semillas de escenas para juegos de rol de mesa: dado un prefijo como `<|scene_start|>\nPrimary Setting: Haunted Castle\n`, el modelo produce continuaciones de escena coherentes con el formato del dataset de entrenamiento.
- Base para SFT (Experimento 02): el autor lo define explicitamente como checkpoint base para un afinado supervisado con enmascaramiento de perdida en el prompt, por lo que es el punto de partida natural de esa linea de trabajo.
- Pruebas de infraestructura de despliegue: su tamano (0,1 GB) permite validar integraciones con `transformers`, text-generation-inference o endpoints compatibles en hardware muy modesto antes de pasar a modelos mayores.
- Prototipado de herramientas de escritura asistida para creadores de contenido de rol: generacion de descripciones de escenarios y tramas que luego un humano revisa y edita.
- Experimentacion educativa con tokenizadores BPE personalizados: permite estudiar el efecto de tokens especiales de delimitacion y de un vocabulario pequeno en la generacion.
- Benchmarking de tecnicas de evaluacion: su perplejidad de validacion baja (1,44) en un dominio estrecho lo hace util para comparar metricas de evaluacion en corpus muy especializados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor epoca | 13 |
| Entropia cruzada de validacion (mejor) | 0,3667 |
| Perplejidad de validacion (mejor) | 1,44 |
| Pasos de optimizacion totales | 1.872 |
| Tokens de entrenamiento vistos | 7.618.560 |
| Diferencia maxima absoluta de logits (export vs. original) | 7,15e-06 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las metricas anteriores son de validacion sobre el propio dominio del dataset de entrenamiento, no comparables con benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision original (4,27 M de parametros en fp32 ocupan aproximadamente 17 MB, mas overhead de activaciones y tokenizador); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entreno en una Tesla T4, pero el modelo funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` (via `AutoModelForCausalLM`), text-generation-inference y endpoints compatibles segun los tags del repo. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DungeonGPT Tiny Pretrain | 4,27 M | 256 | Rol de mesa (escenas) | MIT | Hugging Face |
| GPT-2 small (referencia arquitectonica) | 124 M | 1.024 | Proposito general (web) | MIT | Hugging Face |
| Modelos tiny de dominio especifico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia. GPT-2 small se incluye unicamente como referencia de la familia arquitectonica (GPT-2 style), no como equivalente funcional.

## Limitaciones y advertencias

- Entrenado exclusivamente con prediccion de siguiente token incondicional: no sigue instrucciones arbitrarias de forma fiable.
- No mantiene consistencia factual estricta entre las cabeceras de las tarjetas y la prosa generada, segun reconoce el propio autor.
- Ventana de contexto muy corta (256 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Solo ingles; no hay soporte multilingue.
- Riesgo elevado de alucinacion y de deriva fuera del formato de escena, especialmente con prompts alejados del dominio de entrenamiento.
- La perplejidad de 1,44 es sobre un dominio muy estrecho y no debe interpretarse como calidad general.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion y su utilidad practica fuera del dominio de rol de mesa es muy limitada.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni datos de latencia o throughput.
- Modelo con muy pocas descargas (62) y un solo like en el momento de la consulta: ecosistema minimo, sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/purplejedi/dungeongpt-tiny-pretrain
- Repositorio origen: https://github.com/sriramrathinavelu/DungeonGPT
- Dataset: https://huggingface.co/datasets/CJJones/RPG_Scenes_LLM_Synthetic
- Run de Weights & Biases: https://wandb.ai/chillyskywalker/dungeongpt/runs/cywyjr84
