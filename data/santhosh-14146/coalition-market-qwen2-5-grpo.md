# Santhosh-14146/coalition-market-qwen2.5-grpo

## Resumen

Coalition Market — Qwen2.5-1.5B GRPO es un adaptador LoRA entrenado sobre Qwen2.5-1.5B-Instruct mediante Group Relative Policy Optimization (GRPO) para operar como agente en un entorno de negociacion multiagente llamado Coalition Market. Lo desarrolla el usuario Santhosh-14146 en el marco de la OpenEnv Hackathon 2026 (tema 1: interacciones multiagente), y su proposito es demostrar que el aprendizaje por refuerzo con recompensas estructuradas puede enseñar a un modelo pequeño a comerciar recursos, formar coaliciones y completar objetivos de construccion mediante cooperacion emergente.

El modelo no es un modelo de proposito general, sino un agente especializado: recibe un estado del juego (ronda, inventario, objetivo, ofertas pendientes) y emite una unica accion valida entre `propose_trade`, `accept_trade`, `reject_trade`, `form_coalition`, `build_project` o `pass`. Su relevancia es metodologica: muestra un pipeline completo de RL (GRPO con TRL v0.24.0 y Unsloth) ejecutable en una unica GPU T4 de Kaggle en aproximadamente 50 minutos, con una mejora de recompensa media de 9.12 a 14.20 (+55 %) frente a una politica aleatoria.

El adaptador se distribuye como pesos PEFT (safetensors) de 0.2 GB, con licencia Apache 2.0, y requiere cargar el modelo base cuantizado en 4 bits. No es un modelo para generacion de texto libre ni para tareas generales de codigo o razonamiento: su alcance es el entorno de negociacion para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA; entrenamiento GRPO |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA se distribuye aparte (rank 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32 768 tokens; en entrenamiento se usaron 320 tokens de prompt + 48 de completion) |
| Tipos de cuantizacion | 4-bit (Unsloth) para el modelo base; el adaptador se publica en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base `unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parametros. Sobre el se aplica un adaptador LoRA con rank 16 y alpha 16, cuyos modulos objetivo son las proyecciones q, k, v, o, gate, up y down. El entrenamiento usa GRPO (Group Relative Policy Optimization, segun el metodo de DeepSeekMath, arXiv:2402.03300) implementado con TRL v0.24.0 y Unsloth para la carga en 4 bits. La configuracion es: batch size 4 (8 efectivo con acumulacion de gradiente), learning rate 5e-5 con scheduler coseno, 4 generaciones por prompt, longitud maxima de prompt de 320 tokens y de completion de 48 tokens, durante 600 pasos en una GPU T4 de Kaggle en unos 50 minutos.

La innovacion principal esta en el diseño de recompensas, que combina tres señales: una recompensa de formato (+0.5 / -0.3) que valida que la salida coincida con un patron de accion permitido; una recompensa estrategica (+0.3) que premia acciones validas distintas de `pass` para evitar el comportamiento pasivo; y la recompensa directa del entorno por intercambios exitosos y objetivos completados. El entorno simula 4 agentes (A, B, C, D) durante 10 rondas, cada uno con un objetivo privado de construccion, un inventario inicial y la capacidad de proponer, aceptar o rechazar intercambios, formar coaliciones y construir proyectos.

## Capacidades

- Emision de acciones estructuradas en un formato estricto de seis tipos (`propose_trade`, `accept_trade`, `reject_trade`, `form_coalition`, `build_project`, `pass`), sin explicacion adicional.
- Negociacion multiagente: interpretacion de inventarios, objetivos de construccion, bienes faltantes y ofertas pendientes de otros agentes.
- Razonamiento estrategico de corto plazo: evaluacion de si aceptar una oferta concreta o proponer un intercambio para cubrir un bien faltante.
- Formacion de coaliciones: emision de acciones `form_coalition` con lista de agentes y descripcion.
- Aprendizaje por refuerzo con recompensas compuestas (formato, estrategia y entorno).
- Generacion de texto conversacional heredada del modelo base, aunque el fine-tune esta orientado a la salida de acciones.
- No soporta tool calling general, function calling fuera del formato del juego, vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en RL multiagente: servir como politica de referencia entrenada para comparar con politicas aleatorias o heuristicas en el entorno Coalition Market; su recompensa media de 14.20 frente a 9.12 del baseline aleatorio lo hace util como punto de partida reproducible.
- Simulacion de mercados y subastas: el modelo puede integrarse como agente comprador o vendedor en entornos sinteticos de intercambio de recursos para estudiar dinamicas de precios y formacion de coaliciones.
- Prototipado rapido de agentes de negociacion: con un adaptador de 0.2 GB y un base de 1.5B cuantizado, se puede desplegar en una GPU consumer para experimentar con prompts de estado y politicas de accion.
- Docencia y divulgacion de GRPO: el pipeline completo (TRL + Unsloth, 600 pasos, T4) es un ejemplo didactico de como aplicar RL con recompensas verificables a un modelo pequeño.
- Evaluacion de robustez de recompensas: el modelo permite estudiar como el diseño de recompensas de formato y estrategia moldea el comportamiento (por ejemplo, evitacion de `pass`).
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden usarse para entrenar o evaluar otros modelos en tareas de negociacion.
- Base para fine-tunes posteriores: al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, puede combinarse o continuar entrenandose para entornos de negociacion mas complejos.

## Benchmarks y rendimiento

| Metrica | Baseline aleatorio | Tras GRPO | Mejora |
|---|---|---|---|
| Recompensa media por episodio | 9.12 | 14.20 | +5.08 (+55 %) |
| Pasos de entrenamiento | — | 600 | — |
| Perdida de entrenamiento | — | -0.0007 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la recompensa del entorno Coalition Market.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en 4 bits ocupa aproximadamente 1-2 GB; con el adaptador y el contexto de generacion, cabe en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput. Cabe en GPUs consumer.
- Despliegue: la model card solo documenta la carga mediante `unsloth.FastLanguageModel` con `load_in_4bit=True` y `for_inference`. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT podria cargarse con transformers + peft, pero no esta verificado en la informacion disponible.
- Latencia y throughput: no disponibles. La generacion se limita a 48 tokens nuevos, lo que mantiene la latencia baja en hardware consumer.
- Entrenamiento: una unica GPU T4 de Kaggle, aproximadamente 50 minutos para 600 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coalition Market Qwen2.5-1.5B GRPO (este) | 1.5B + LoRA r16 | no disponible | Agente de negociacion multiagente via GRPO | Apache 2.0 | Hugging Face (7 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32 768 tokens | Modelo de proposito general | Apache 2.0 | Hugging Face |
| DeepSeekMath 7B (origen del metodo GRPO) | 7B | no disponible | Razonamiento matematico con GRPO | no disponible | Hugging Face |

La comparativa con alternativas especificas de negociacion multiagente no esta disponible: no se han identificado en la informacion proporcionada otros adaptadores publicos entrenados con GRPO sobre el entorno Coalition Market. La comparacion mas directa es con el modelo base sin fine-tune, que no ha sido entrenado para el formato de acciones del juego.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para emitir acciones de un unico entorno; fuera de Coalition Market su utilidad es limitada y puede producir salidas con formato incorrecto.
- Sesgo de recompensa: la recompensa estrategica penaliza implicitamente `pass`, lo que puede generar comportamiento excesivamente activo o arriesgado en situaciones donde la mejor accion seria no intervenir.
- Riesgo de alucinacion en el formato: puede generar identificadores de intercambio o bienes inexistentes si el estado del prompt es ambiguo; el parseo de la accion debe validarse en produccion.
- Limitacion de contexto en entrenamiento: prompts de 320 tokens y completions de 48 tokens; estados mas largos no fueron vistos durante el entrenamiento y pueden degradar el rendimiento.
- Idiomas: no se especifican idiomas soportados; el entrenamiento se realizo con prompts en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Madurez: 7 descargas y 0 likes; es un artefacto de hackathon sin validacion externa ni mantenimiento garantizado.
- Entrenamiento corto: 600 pasos en una T4; no hay evaluacion con multiples semillas ni analisis de varianza de la recompensa.
- Dependencia de Unsloth: la carga documentada requiere la libreria Unsloth y el base cuantizado en 4 bits de Unsloth, lo que limita la portabilidad a otros stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santhosh-14146/coalition-market-qwen2.5-grpo
- Entorno Coalition Market (Space): https://huggingface.co/spaces/Santhosh-14146/coalition-market-env
- Notebook de entrenamiento (Kaggle): https://www.kaggle.com/code/santhosh14146/notebookb20f0a67a5/edit
- Modelo base: https://huggingface.co/unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit
- Paper de GRPO (DeepSeekMath, arXiv:2402.03300): https://arxiv.org/abs/2402.03300
