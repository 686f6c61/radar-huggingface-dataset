# posterior-learning/ppo-qwen3-vl-8b-thinking

## Resumen

ppo-qwen3-vl-8b-thinking es un ajuste fino de investigación desarrollado por el equipo de posterior-learning (declare-lab) sobre Qwen/Qwen3-VL-8B-Thinking, un modelo multimodal de 8 mil millones de parámetros con capacidades de visión y lenguaje. El modelo se obtiene fusionando en los pesos base un adaptador LoRA entrenado con PPO (Proximal Policy Optimization) en el marco de posterior-learning, con el objetivo de que el agente actúe de acuerdo con sus propias creencias en lugar de dar respuestas "perezoasas" inconsistentes con lo que realmente infiere.

El entrenamiento forma parte del trabajo de investigación "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884). En cada turno, el modelo razona (con un límite de 16.384 tokens de pensamiento) y emite una línea de acción, recibiendo una recompensa de 0,999^t solo si la respuesta es correcta, una vez por episodio. Se entrenó con el conjunto suite_train (HiddenGames), 32 episodios por actualización y un máximo planificado de 50 actualizaciones con LoRA a lr 1e-5; el checkpoint publicado corresponde al global_step_30.

Es relevante porque aborda un problema específico de agentes multimodales: la divergencia entre las creencias internas del modelo y sus acciones externas, y se publica como modelo completamente fusionado (merged), listo para usar sin gestión de adaptadores separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-8B-Thinking) |
| Tipos de cuantizacion | bf16 (pesos fusionados); no disponible cuantizacion oficial |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, 17,5 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Thinking, una arquitectura transformer multimodal (image-text-to-text) con modo de razonamiento extendido. Sobre los pesos base se ha fusionado un adaptador LoRA (r 16, lora_alpha 32) entrenado con PPO mediante el framework verl. La fusion se aplico a 252 modulos LoRA con la regla `W <- W + (lora_alpha / r) * B @ A` (escala 2,0), calculada en fp32 y almacenada en bf16; los 498 tensores restantes son identicos byte a byte a los del modelo base, y los ficheros de configuracion, tokenizador, plantilla de chat y configuraciones del procesador son los del base sin cambios.

El entrenamiento por refuerzo (posterior-learning / RLVB, Reinforcement Learning with Verifiable Beliefs) uso el conjunto suite_train de HiddenGames: 32 episodios por actualizacion, LoRA con tasa de aprendizaje 1e-5 y un maximo planificado de 50 actualizaciones, de las que se detuvo en la 33 conservando el checkpoint 30. La funcion de recompensa otorga 0,999^t en cada episodio si la respuesta final es correcta y 0 en caso contrario, incentivando respuestas correctas cuanto antes. La fusion en bf16 puede producir salidas ligeramente diferentes respecto a ejecutar base + adaptador por separado.

## Capacidades

- Generacion de texto conversacional heredada de Qwen3-VL-8B-Thinking
- Comprension de imagen y texto (pipeline image-text-to-text)
- Razonamiento extendido con etiquetas think, limitado a 16.384 tokens de pensamiento por turno
- Emision de acciones estructuradas de una linea por turno (formato de agente entrenado en HiddenGames)
- Comportamiento alineado con creencias internas verificables (objetivo del RLVB)
- Soporte tool calling: no disponible (no documentado en la model card)
- Capacidades multilingues: no disponible

## Casos de uso

- Investigacion en alineacion agente-creencia: reproducir y extender los experimentos del paper RLVB sobre agentes que actuan segun sus propias inferencias
- Evaluacion de agentes multimodales en entornos tipo juego: el modelo fue entrenado para episodios multi-turno en HiddenGames, emitindo una accion por turno tras razonar
- Baseline para fine-tuning con RL por recompensa verificable: sirve como punto de partida para comparar metodos PPO, GRPO u otros sobre el mismo modelo base
- Estudio de razonamiento con presupuesto limitado: el tope de 16.384 tokens de pensamiento permite analizar el efecto del presupuesto de computo en la calidad de la respuesta
- Prototipado de agentes con verl: al provenir de un run de verl documentado (config YAML y run de W&B referenciados), facilita replicar el pipeline de entrenamiento
- Prueba de fusion de adaptadores LoRA: el MERGE-REPORT.json y el checksum sha256 del adaptador son utiles para validar procedimientos de merge en bf16

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion del modelo fusionado ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo de pesos (mas overhead de activaciones, KV cache y procesador de vision), por lo que se recomienda una GPU con 24 GB de VRAM
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia local; A100 o H100 para evaluacion en lote o reentrenamiento
- Consumer GPU: cabe en una RTX 3090 o RTX 4090 en bf16; con cuantizacion de terceros (por ejemplo GGUF) podria reducirse el requisito, aunque no hay versiones cuantizadas oficiales
- Despliegue: transformers (libreria nativa, formato safetensors compatible con endpoints); compatibilidad con vLLM, llama.cpp u Ollama no documentada para esta variante concreta
- Latencia y throughput: no disponible

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ppo-qwen3-vl-8b-thinking | 8,77 B | imagen+texto | no disponible | no disponible | LoRA PPO fusionado, checkpoint step 30 |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8 B | imagen+texto | no disponible | no disponible | Modelo base sin ajuste RLVB |
| Qwen3-VL-8B (Instruct, no thinking) | ~8 B | imagen+texto | no disponible | no disponible | Variante sin razonamiento extendido |

## Limitaciones y advertencias

- Licencia no especificada en la model card: revisar la licencia del modelo base Qwen3-VL-8B-Thinking antes de cualquier uso comercial
- Checkpoint intermedio: corresponde al global_step_30 de un run detenido en la actualizacion 33 de 50 planificadas, por lo que no representa un entrenamiento completo
- La fusion en bf16 puede producir salidas ligeramente distintas respecto a base + adaptador por separado
- Sesgos conocidos: no disponible
- Riesgo de alucinacion: no disponible (no evaluado en la model card)
- Idiomas y limitaciones de contexto: no disponibles; heredados del modelo base
- Modelo de investigacion orientado a un dominio concreto (HiddenGames con recompensa por episodio); su comportamiento general puede haberse degradado respecto al base (catastrophic forgetting no documentado)
- El limite de 16.384 tokens de pensamiento por turno restringe la longitud maxima de razonamiento

## Enlaces

- Modelo: https://huggingface.co/posterior-learning/ppo-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
