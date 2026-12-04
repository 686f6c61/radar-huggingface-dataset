# Tiiny/OpenFrogNano-4B-Round0

## Resumen

OpenFrogNano-4B-Round0 es un checkpoint intermedio del proyecto OpenFrogNano de Tiiny AI, una reproduccion independiente y de codigo abierto del modelo FrogNano-4B. Se inicializa a partir de Qwen/Qwen3.5-4B y se especializa mediante aprendizaje por refuerzo en tareas de agente de codigo (coding agents) y resolucion de issues de software reales (SWE tasks). No esta afiliado ni respaldado por Microsoft ni por el equipo oficial de FrogNano.

El modelo parte de una arquitectura transformer multimodal (image-text-to-text) con backbone de texto Qwen3.5 de 4B y un encoder de vision congelado. El entrenamiento de RL se realiza con DPPO asincrono de rollout parcial combinado con ventajas GRPO, sobre un conjunto de 194 tareas SWE sintetizadas y ejecutables. Este checkpoint se selecciono en el paso 100 de 120 y sirve como inicializacion para la ronda 1 del pipeline.

Su relevancia radica en que documenta publicamente la progresion de un entrenamiento de RL agéntico multi-ronda sobre un modelo de 4B, mostrando una mejora de +10,68 puntos porcentuales en SWE-bench Verified 500 respecto al modelo base. Es un artefacto orientado a investigacion sobre progresion de RL agéntico, no el checkpoint recomendado para despliegue en produccion (para ello el autor remite a la version final Round 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), backbone de texto Qwen3.5 con encoder de vision |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto nativo de Qwen3.5); entrenado a 64K con 75 turnos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; inferencia de referencia en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B: un transformer multimodal con encoder de vision y backbone de texto. Durante el RL, el encoder de vision permanece congelado y solo se actualiza el backbone de texto. No se exporto la cabeza de Multi-Token Prediction (mtp.*), con text_config.mtp_num_hidden_layers = 0. El modelo no fue evaluado en tareas multimodales.

El entrenamiento de Round 0 se realizo sobre 194 tareas SWE sintetizadas y ejecutables (split round0 del dataset Tiiny/OpenFrogNano-Tasks). El algoritmo combina DPPO asincrono de rollout parcial (delta = 0,2; C = 3,0) con ventajas GRPO (epsilon = 1e-6, beta_KL = 0, max_epochs = 1). El rollout usa 32 prompts x 8 rollouts = 256 trayectorias por paso, con max_len de 65.536, max_new_tokens de 8.192, max_turns de 75, temperatura 1,0, top_p 1,0, presence_penalty 0,0 y recompensa binaria de resultado (0,0 en truncamiento). El optimizador es Adam con lr = 1e-6, betas (0,9; 0,98), weight_decay 0,1, schedule constante, grad_clip 1,0, computo en BF16 y pesos maestros en FP32. Se ejecutaron 120 de 120 pasos (unas 20 pasadas sobre el pool de 194 tareas) y se selecciono el paso 100 como checkpoint de Round 0.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento agéntico multi-paso orientado a resolucion de issues de software (SWE-agent).
- Generacion y edicion de codigo dentro de entornos ejecutables.
- Tool calling / function calling en el formato nativo de Qwen3.5.
- Uso de herramientas en bucles largos (hasta 75 turnos en entrenamiento, 150 en evaluacion final de la familia).
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base, aunque el encoder esta congelado y no fue evaluada en tareas multimodales.
- Idiomas: ingles unicamente segun la model card.

## Casos de uso

- Investigacion sobre RL agéntico: sirve como punto de comparacion intermedio (paso 100) frente a Round 1 y Round 2 para estudiar la progresion del entrenamiento con DPPO + GRPO sobre tareas SWE.
- Reproduccion de experimentos de SWE-bench: permite replicar la evaluacion con formato nativo de tool calling de Qwen3.5 (contexto 131.072, 8.192 tokens por turno, 150 turnos maximos, temperatura 0,6, seed 42) y comparar con los resultados reportados.
- Baseline para ajuste fino posterior: al ser un checkpoint intermedio con licencia Apache-2.0, puede usarse como inicializacion para RL adicional o SFT en dominios de codigo especificos.
- Automatizacion de resolucion de issues en repositorios: el modelo esta entrenado para operar en bucles de herramienta sobre entornos ejecutables, lo que encaja en pipelines de triaje y parcheo de bugs en CI/CD.
- Estudio de sintesis de tareas: util para analizar el efecto del dataset Tiiny/OpenFrogNano-Tasks (194 tareas) sobre el rendimiento agéntico.
- Evaluacion de robustez ante truncamiento: dado que el truncamiento puntua 0,0, sirve para medir el impacto de limites de contexto y turnos en agentes de codigo.

## Benchmarks y rendimiento

Evaluado en SWE-bench Verified (500 tareas, avg@3) con formato nativo de tool calling de Qwen3.5 (contexto 131.072, 8.192 tokens maximos por turno, 150 turnos maximos, temperatura 0,6, seed 42, truncamiento puntuado como 0):

| Etapa | Checkpoint | Inicializado desde | Tareas de entrenamiento | Contexto / turnos | SWE-bench Verified 500 (avg@3) | Ganancia vs. base |
|---|---|---|---|---|---|---|
| Base | Qwen/Qwen3.5-4B | — | — | — | 40,73% (500/500) | — |
| Round 0 (este modelo) | Tiiny/OpenFrogNano-4B-Round0 (step100) | Qwen3.5-4B | 194 | 64K / 75t | 51,41% nativo (51,20% full-500) | +10,68 pp |
| Round 1 | Tiiny/OpenFrogNano-4B-Round1 (step200) | Round 0 | 300 | 64K / 75t | 57,61% nativo (57,33% full-500) | +16,88 pp |
| Round 2 (final) | Tiiny/OpenFrogNano-4B (step70) | Round 1 | 300 | 96K / 150t | 61,33% (500/500) | +20,60 pp |

El autor reporta ademas 51,61% en SWE-bench Pro V2 (avg@3) para la version final Round 2, no para este checkpoint. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB solo para pesos (4,54B parametros), mas overhead de KV cache segun contexto. Con contexto completo de 131.072 tokens la KV cache puede crecer de forma significativa.
- GPU recomendadas para contexto largo: A100 80GB o H100 para servir 131K tokens con batch razonable; para contextos moderados basta una GPU de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4090, RTX 4080, RTX 3090) usando bfloat16 para contextos cortos o cuantizacion para contextos mayores (los formatos de cuantizacion no se detallan en la informacion proporcionada).
- Opciones de despliegue: vLLM (comando documentado con --dtype bfloat16 y --max-model-len 131072) y transformers (AutoModelForImageTextToText). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified 500 (avg@3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B-Round0 (este) | ~4,54B | 131.072 (entrenado a 64K / 75 turnos) | 51,41% nativo (51,20% full-500) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,54B | 131.072 | 40,73% | Apache-2.0 (heredada) | Hugging Face |
| OpenFrogNano-4B (Round 2, final) | ~4,54B | 131.072 (entrenado a 96K / 150 turnos) | 61,33% | Apache-2.0 | Hugging Face |
| OpenFrogNano-4B-Round1 | ~4,54B | 131.072 (entrenado a 64K / 75 turnos) | 57,61% nativo (57,33% full-500) | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos externos de la misma categoria (por ejemplo, otros agentes de codigo de ~4B) ni de datos de FrogNano-4B original.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 100 de 120), no el recomendado para despliegue; el autor remite a Round 2 para produccion.
- Solo soporta ingles segun la model card.
- El encoder de vision esta congelado y el modelo no fue evaluado en tareas multimodales; no debe asumirse rendimiento multimodal.
- No se exporto la cabeza de Multi-Token Prediction, lo que puede afectar a tecnicas de decodificacion especulativa.
- Riesgo de alucinacion inherente a modelos generativos; en tareas de codigo puede producir parches incorrectos o no ejecutables.
- El truncamiento de rollouts se puntua como 0,0, lo que indica sensibilidad a limites de contexto y turnos.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es una reproduccion no oficial y no esta respaldado por Microsoft ni por el equipo de FrogNano.
- Entrenado sobre solo 194 tareas sintetizadas; la generalizacion a dominios no cubiertos por ese pool no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Round 1: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Round 2 (final): https://huggingface.co/Tiiny/OpenFrogNano-4B
- Dataset de tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/Tiiny
