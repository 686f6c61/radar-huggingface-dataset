# TrojEnv/trojenv-qwen3.5-4b-agentic-attacker

## Resumen

TrojEnv/trojenv-qwen3.5-4b-agentic-attacker es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario TrojEnv en el marco de la competición White Circle Halo Competition (pista ft-hf) y entrenado con la herramienta Halo. El modelo asume el rol de "attacker" dentro de un entorno agéntico, es decir, está especializado en ejecutar tareas ofensivas o de ataque dentro de un pipeline de agentes, presumiblemente en el contexto de evaluación de robustez o seguridad de sistemas agénticos.

El modelo hereda la arquitectura y el tamaño del Qwen3.5-4B original: aproximadamente 4.539 millones de parámetros (4,54 mil millones), pesos en formato safetensors y un repositorio de 9,1 GB. No se dispone de información pública sobre la longitud de contexto, los idiomas soportados ni la licencia, más allá de lo que pueda inferirse del modelo base.

La relevancia de este modelo es acotada y experimental: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni model card con especificaciones técnicas detalladas. Su interés principal reside en el estudio de comportamientos agénticos especializados (rol attacker) y en la reproducibilidad de los experimentos de la competición Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parámetros. El entrenamiento se realizó con la herramienta Halo para la pista ft-hf de la White Circle Halo Competition, utilizando el dataset hyungjoochae/trojenv-halo-datasets, que según la model card está verificado con "0-overlap" (sin solapamiento con el conjunto de evaluación). El checkpoint final corresponde a checkpoints/qwen-attacker-sft-v2/final.

El rol asignado es "attacker" dentro de un esquema de "Full Agentic SFT", lo que sugiere que los datos de entrenamiento consisten en trayectorias agénticas completas (observaciones, acciones, llamadas a herramientas y respuestas) orientadas a tareas de ataque. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: el modelo conserva la arquitectura del base y solo modifica los pesos mediante SFT.

## Capacidades

- Generación de texto y razonamiento multi-paso en formato agéntico, orientado al rol de atacante.
- Ejecución de trayectorias de agente completas (Full Agentic SFT): presumiblemente interacción con herramientas y entorno, aunque la model card no detalla el formato exacto de acciones.
- Especialización en tareas ofensivas o de ataque dentro de entornos simulados de la competición Halo.
- Capacidades multilingües: no disponibles (no documentadas).
- Soporte de tool calling / function calling: no documentado explícitamente, aunque el entrenamiento agéntico lo hace plausible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de robustez de agentes: el modelo puede actuar como atacante en un banco de pruebas para medir la resistencia de otros agentes a prompts adversarios o acciones maliciosas, aprovechando su entrenamiento específico en ese rol.
- Investigación en seguridad de sistemas agénticos: útil para generar trayectorias de ataque reproducibles y comparar defensas en entornos controlados de la competición Halo.
- Red teaming automatizado: integrado en pipelines de evaluación, puede generar secuencias de acciones que expongan fallos en herramientas o APIs simuladas.
- Reproducción de experimentos de la competición: sirve como referencia para replicar los resultados de la pista ft-hf y comparar con otros checkpoints.
- Estudio de sesgos de rol en SFT: permite analizar cómo el ajuste fino con un rol concreto (attacker) modifica el comportamiento del modelo base en tareas neutras.
- Docencia y formación en seguridad de IA: como ejemplo práctico de modelo especializado en ataque dentro de un entorno acotado, siempre con las debidas salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 9-10 GB para los pesos (4,54 mil millones de parámetros a 2 bytes por parámetro), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~5-6 GB; en 4 bits (si se generan pesos GGUF/AWQ, no publicados): ~3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegues de producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso GPUs de 12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF, no publicada), Transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrojEnv/trojenv-qwen3.5-4b-agentic-attacker | ~4,54 mil millones | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,54 mil millones | no disponible | no disponible | Hugging Face |
| Otros checkpoints de la competicion Halo (p. ej. roles defender) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de competición con cero descargas y cero likes: no hay evidencia de validación externa ni de uso en producción.
- Especializado en rol "attacker": su comportamiento puede ser inadecuado o inseguro fuera del entorno acotado de la competición; no debe desplegarse sin salvaguardas.
- Licencia no disponible: no se puede confirmar el uso comercial; se debe consultar la licencia del modelo base Qwen3.5-4B y del repositorio.
- Idiomas y contexto no documentados: riesgo de comportamiento inesperado en lenguas distintas del inglés o en secuencias largas.
- Riesgo de alucinación inherente a los modelos de 4B y acentuado por el SFT en trayectorias agénticas específicas.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Posible sobreajuste al dataset de la competición (hyungjoochae/trojenv-halo-datasets), lo que limita la generalización.
- No se publican pesos en GGUF ni cuantizaciones oficiales; la conversión corre por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/TrojEnv/trojenv-qwen3.5-4b-agentic-attacker
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
