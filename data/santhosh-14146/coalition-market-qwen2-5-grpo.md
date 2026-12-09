# Santhosh-14146/coalition-market-qwen2.5-grpo

## Resumen

Coalition Market Qwen2.5-1.5B GRPO es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por Santhosh-14146 en el marco del OpenEnv Hackathon 2026 (Theme 1: Multi-Agent Interactions). El modelo está especializado en un entorno concreto de negociación multiagente llamado Coalition Market, donde cuatro agentes (A, B, C, D) deben comerciar recursos, formar coaliciones y completar objetivos de construcción a lo largo de 10 rondas.

El adaptador no es un modelo de propósito general: es un artefacto de investigación que enseña al modelo base a emitir acciones estructuradas dentro de un protocolo cerrado (propose_trade, accept_trade, reject_trade, form_coalition, build_project, pass). La relevancia principal es metodológica: demuestra que GRPO con recompensas compuestas (formato, estrategia y entorno) puede aplicarse a un modelo de 1.5B parámetros en una GPU T4 de Kaggle en unos 50 minutos.

El autor marca explícitamente este artefacto como "pre-fix (v1)": la función de recompensa del entorno v1 pagaba 45 veces más por permanecer inactivo en una coalición que por completar un proyecto, por lo que la mejora reportada del +55,7 % está medida sobre esa escala defectuosa. Existe una versión v2 corregida. Se mantiene como referencia histórica y de auditoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | ~1.500 millones (modelo base); adaptador LoRA con rango 16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el entrenamiento usó prompts de 320 tokens y completions de 48 tokens) |
| Tipos de cuantización | 4-bit (Unsloth) durante entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); modelo base en formato Unsloth 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 aplicado sobre Qwen2.5-1.5B-Instruct, con módulos objetivo q/k/v/o/gate/up/down proj. El entrenamiento se realizó con TRL v0.24.0 usando GRPO, con 4 generaciones por prompt, batch efectivo de 8 (4 con acumulación de gradiente), learning rate 5e-5 con scheduler coseno y 600 pasos de entrenamiento. La cuantización del modelo base fue 4-bit vía Unsloth, y todo el entrenamiento se ejecutó en una única GPU T4 de Kaggle en aproximadamente 50 minutos.

La innovación principal es la combinación de tres señales de recompensa durante GRPO: una recompensa de formato (+0,5 / -0,3) que valida que la salida coincida con un patrón de acción permitido; una recompensa estratégica (+0,3) que premia acciones válidas no pasivas para fomentar la participación; y la recompensa directa del entorno basada en intercambios exitosos y objetivos completados. El entorno Coalition Market simula cuatro agentes con inventarios privados, objetivos de construcción y capacidad de proponer intercambios, aceptar o rechazar ofertas, formar coaliciones y construir proyectos durante 10 rondas.

## Capacidades

- Generación de acciones estructuradas dentro de un protocolo cerrado de negociación multiagente (seis tipos de acción).
- Razonamiento estratégico limitado: selección de intercambios, aceptación o rechazo de ofertas y decisión de construir proyectos según inventario y objetivos.
- Formación de coaliciones entre agentes con descripción textual.
- Participación en entornos multiagente por turnos con estado parcialmente observable (cada agente ve su inventario, su objetivo y las ofertas pendientes).
- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct, aunque el fine-tune está orientado a un formato de salida muy restringido.
- No se documenta soporte de tool calling genérico, function calling, agentes multi-paso fuera del entorno Coalition Market, visión, audio ni modo thinking.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó íntegramente en inglés.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el adaptador sirve como punto de partida reproducible para estudiar cómo GRPO moldea el comportamiento cooperativo en entornos de negociación con recompensas compuestas.
- Auditoría de funciones de recompensa: la propia model card lo presenta como artefacto pre-fix, útil para analizar cómo una recompensa mal calibrada (45× por inactividad) produce políticas degeneradas y cómo corregirla en la v2.
- Simulación de mercados y subastas: se puede integrar como política de agente en simuladores de intercambio de recursos para estudiar dinámicas de formación de coaliciones y precios.
- Docencia y experimentación con PEFT y TRL: el flujo completo (Unsloth + TRL + GRPO + LoRA rango 16) cabe en una GPU T4 y sirve como ejemplo didáctico de fine-tune por refuerzo con recursos mínimos.
- Benchmark de entornos OpenEnv: el adaptador puede usarse como baseline entrenado frente a políticas aleatorias o modelos base sin fine-tune en el entorno Coalition Market.
- Pruebas de robustez de protocolos de acción: permite evaluar la tasa de cumplimiento del formato de salida (acciones válidas frente a texto libre) en modelos pequeños sometidos a RL.
- Prototipado de agentes económicos en juegos serios: como política de un agente no jugador (NPC) en prototipos de simulación económica con reglas cerradas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del entrenamiento en el entorno Coalition Market:

| Métrica | Baseline aleatorio | Tras GRPO | Mejora |
|---|---|---|---|
| Recompensa media por episodio | 9,12 | 14,20 | +5,08 (+55 %) |
| Pasos de entrenamiento | — | 600 | — |
| Pérdida de entrenamiento | — | -0,0007 | — |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La mejora reportada está medida sobre la función de recompensa defectuosa de la v1 del entorno, según advierte el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en 4-bit (modelo base cuantizado) más el adaptador LoRA, que ocupa unos 0,5 GB en el repositorio.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA T4 (16 GB) de Kaggle.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con llama.cpp en cuantización Q4.
- Opciones de despliegue: Unsloth (recomendado por el autor con `FastLanguageModel.from_pretrained(..., load_in_4bit=True)`), Transformers + PEFT, vLLM, llama.cpp y Ollama previa conversión del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 600 pasos tardó unos 50 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coalition Market Qwen2.5-1.5B GRPO (este) | ~1,5B + LoRA r16 | No disponible (base: hasta 32k) | Negociación multiagente en Coalition Market | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | ~1,5B | Hasta 32.768 tokens | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| coalition-market-qwen2.5-grpo-v2 | ~1,5B + LoRA | No disponible | Misma tarea, recompensa corregida | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores GRPO de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto pre-fix: la función de recompensa de la v1 del entorno premiaba 45 veces más la inactividad en coalición que completar un proyecto, por lo que la política aprendida puede favorecer el pasividad estratégica; el autor recomienda usar la v2.
- Especialización extrema: el adaptador está entrenado para emitir únicamente cadenas de acción del protocolo Coalition Market; su utilidad fuera de ese entorno es prácticamente nula y puede degradar el comportamiento conversacional del modelo base.
- Longitud de completions muy corta (48 tokens) y prompts de 320 tokens: no apto para tareas de contexto largo ni generación extensa.
- Riesgo de alucinación de acciones o formatos no válidos fuera del dominio de entrenamiento; la recompensa de formato mitiga pero no elimina este riesgo.
- Idiomas: entrenado solo en inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct y las dependencias (Unsloth, TRL) deben verificarse por separado.
- Repositorio con 64 descargas y 0 likes: ecosistema mínimo, sin mantenimiento garantizado; la fecha de actualización (2026-12-04) es posterior a la de creación, pero no se documentan cambios.
- No usar como sustituto de un modelo de propósito general en producción sin validación específica del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santhosh-14146/coalition-market-qwen2.5-grpo
- Versión corregida v2: https://huggingface.co/Santhosh-14146/coalition-market-qwen2.5-grpo-v2
- Entorno Coalition Market (Space): https://huggingface.co/spaces/Santhosh-14146/coalition-market-env
- Repositorio del proyecto y auditoría: https://github.com/Santhosh-Reddy-G/Coalition_Market
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/santhosh14146/notebookb20f0a67a5/edit
- Modelo base: https://huggingface.co/unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
