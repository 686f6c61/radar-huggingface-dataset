# Santhosh-14146/coalition-market-qwen2.5-grpo-v2

## Resumen

Coalition Market Qwen2.5 GRPO v2 es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), usando las librerías TRL y Unsloth. Lo desarrolla el usuario Santhosh-14146 como artefacto de investigación para el entorno Coalition Market v2, un simulador de negociación multiagente donde varios participantes deben formar coaliciones y repartir recursos.

El objetivo del entrenamiento no es mejorar las capacidades generales del modelo, sino especializarlo en la generación de acciones válidas y bien formadas dentro de ese entorno concreto. Según la model card, el adaptador reduce la tasa de acciones mal formadas del 84,1 % al 87,7 % (mejora de 3,6 puntos) y elimina por completo el comportamiento degenerado de repetir la acción `build_project`, que en el modelo base aparecía en un 1,2 % de los casos y hasta un 27,2 % bajo una recompensa estática.

Se trata de un artefacto muy experimental y de nicho: el repositorio pesa 0,1 GB, no tiene descargas ni likes, y la propia evaluación muestra que la tasa de acciones inválidas sigue siendo del 73,3 % y la tasa de finalización de episodios es del 0,0 %. Es relevante únicamente como ejemplo de pipeline de RL aplicado a agentes de negociación, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; adaptadores LoRA con r=16, lora_alpha=16 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó max_prompt_length=768 y max_completion_length=64 |
| Tipos de cuantizacion | entrenamiento en 4-bit NF4; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5, sin declaración explícita) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con rango 16 y alpha 16, aplicado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El entrenamiento se realizó con GRPO implementado en TRL y acelerado con Unsloth, cuantizando el modelo base a 4 bits en formato NF4. La configuración reportada incluye 4 generaciones por prompt, 3 épocas, 1440 pasos globales (60 episodios de rollout, 2880 muestras), learning rate 5e-5 con scheduler coseno, coeficiente beta de 0,01 para la penalización KL y optimizador AdamW de 8 bits.

La innovación principal no está en la arquitectura sino en el entorno de recompensa: Coalition Market v2 (commit 928fbd6) puntúa cada finalización contra una instantánea viva del estado del mercado (`MarketState`), en lugar de usar una recompensa estática. Esto evita que el modelo aprenda atajos como el spam de `build_project`, que el modelo base exhibía bajo la recompensa estática. No se documentan datos sobre el corpus de entrenamiento más allá de los episodios de rollout del propio simulador, ni se menciona RLHF o DPO adicional.

## Capacidades

- Generación de acciones estructuradas dentro del entorno Coalition Market (negociación y formación de coaliciones).
- Reducción del comportamiento degenerado de repetición de acciones frente al modelo base.
- Mejora marginal en la tasa de acciones bien formadas (87,7 % frente a 84,1 %).
- Hereda del modelo base Qwen2.5-1.5B-Instruct capacidades generales de generación de texto, razonamiento básico y código, aunque el adaptador no las refuerza.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al escenario de negociación del entorno.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en RL para agentes: sirve como referencia reproducible de un pipeline GRPO con TRL y Unsloth sobre un entorno de negociación, útil para estudiar la estabilidad del entrenamiento y el efecto de la recompensa dinámica frente a la estática.
- Simulación de mercados y subastas: el adaptador puede integrarse en el entorno Coalition Market para generar propuestas de coalición y evaluar dinámicas de reparto de recursos en experimentos académicos.
- Estudio de recompensas dinámicas: permite comparar el comportamiento del modelo con recompensa basada en `MarketState` en vivo frente a recompensas estáticas, midiendo el colapso de políticas degeneradas.
- Docencia sobre PEFT: al ser un adaptador LoRA pequeño (0,1 GB) con licencia MIT, es un ejemplo ligero para enseñar cómo se aplica y evalúa un adaptador sobre un modelo base.
- Pruebas de robustez de agentes: útil para medir tasas de acciones inválidas y de finalización en entornos con espacio de acciones restringido.
- Base para iteraciones posteriores: el autor publica una versión v1 previa ("pre-fix"), lo que permite comparar versiones del mismo entorno y documentar regresiones o mejoras.

## Benchmarks y rendimiento

Evaluación held-out con semillas 10000–10007 y d ∈ {0.0, 0.25}, según la model card:

| Metrica | Base (Qwen2.5-1.5B-Instruct) | Tras GRPO v2 |
|---|---|---|
| Tasa de acciones bien formadas | 84,1 % | 87,7 % |
| Proporción de spam de `build_project` | 1,2 % (27,2 % con recompensa estática) | 0,0 % |
| Tasa de acciones inválidas | 72,3 % | 73,3 % |
| Tasa de finalización de episodios | 0,0 % | 0,0 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros ocupa aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4–6 GB de VRAM es suficiente para el modelo base en cuantización; para FP16 se recomienda 8 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coalition Market Qwen2.5 GRPO v2 | 1,5B (base) + LoRA | no disponible | Adaptador RL para negociación | MIT | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen) | Modelo instructivo generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores GRPO para agentes (genéricos) | variable | variable | RL sobre entornos específicos | variable | variable |

La comparación con alternativas de la misma categoría (adaptadores RL para negociación multiagente) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La tasa de acciones inválidas es del 73,3 %, incluso superior a la del modelo base (72,3 %), lo que indica que el adaptador no resuelve el problema principal del entorno.
- La tasa de finalización de episodios es del 0,0 %: el modelo no completa ninguna partida en la evaluación held-out.
- El adaptador está entrenado para un entorno muy concreto (Coalition Market v2, commit 928fbd6) y no generaliza a otras tareas de negociación sin reentrenamiento.
- No se documentan sesgos conocidos, pero al heredar el modelo base Qwen2.5 arrastra los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: alto en usos fuera del entorno de entrenamiento, ya que el adaptador no refuerza la veracidad factual.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia (Apache 2.0 según la documentación de Qwen) que debe respetarse al fusionar o redistribuir.
- El repositorio no tiene descargas ni validación de la comunidad; debe tratarse como artefacto experimental, no listo para producción.
- Los idiomas soportados no están declarados; el entrenamiento se realizó presumiblemente en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Santhosh-14146/coalition-market-qwen2.5-grpo-v2
- Repositorio GitHub: https://github.com/Santhosh-Reddy-G/Coalition_Market
- Entorno en vivo (Space v2.0.0): https://huggingface.co/spaces/Santhosh-14146/coalition-market-env
- Adaptadores v1 previos: https://huggingface.co/Santhosh-14146/coalition-market-qwen2.5-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
