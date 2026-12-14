# TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker-grpo-r1

## Resumen

TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker-grpo-r1 es un ajuste fino (fine-tuning) del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por el usuario TrojEnv para la competicion White Circle Halo Competition, en la pista `ft-nemotron`. El modelo asume el rol de "atacante" (attacker) dentro de un entorno agentico, entrenado mediante SFT completo sobre trayectorias de agente y una fase posterior de GRPO offline (R1). Con aproximadamente 3.970 millones de parametros, se posiciona como un modelo compacto orientado a tareas de razonamiento multi-paso y ejecucion de acciones en entornos simulados.

La relevancia de este modelo es acotada y experimental: se trata de un artefacto de competicion, sin model card detallada, sin licencia declarada y sin resultados de benchmarks publicados. Su interes principal radica en que ejemplifica el uso de tecnicas de RL (GRPO) sobre un modelo base pequeno para especializarlo en un rol concreto dentro de un pipeline agentico, un patron cada vez mas comun en investigacion aplicada.

Dado que el modelo base es Nemotron-3-Nano-4B, se heredan sus caracteristicas arquitectonicas generales, aunque el autor no documenta cambios estructurales. La informacion disponible es escasa y se limita a los metadatos del Hub y a la model card minima proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (tag `nemotron_h`; detalles no disponibles) |
| Parametros totales | 3.973.556.832 (~3,97 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16 por el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Rol entrenado | attacker (agente) |
| Metodo de entrenamiento | SFT agentico completo + GRPO offline (R1) |
| Tamano del repositorio | 15,9 GB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer de aproximadamente 4 mil millones de parametros etiquetado en el Hub con la arquitectura `nemotron_h`. El autor no documenta modificaciones estructurales sobre el modelo base; el ajuste se realiza sobre los pesos existentes. El repositorio incluye `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` y depende de codigo publicado por el autor.

El entrenamiento combina dos fases: un SFT agentico completo (Full Agentic SFT) sobre el dataset `hyungjoochae/trojenv-halo-datasets`, verificado como "0-overlap" (sin solapamiento con el conjunto de evaluacion), y una fase posterior de GRPO offline denominada "R1". GRPO (Group Relative Policy Optimization) es una variante de optimizacion por politica que estima la ventaja relativa agrupando muestras, sin necesidad de un modelo critico separado. El checkpoint final referenciado es `checkpoints/nemotron-attacker-grpo-r1/final`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros.

## Capacidades

- Ejecucion de rol agentico como "attacker" dentro de entornos simulados (entrenamiento especifico para la competicion White Circle Halo).
- Razonamiento multi-paso y toma de decisiones secuenciales derivadas del SFT agentico.
- Generacion de texto y razonamiento general heredados del modelo base Nemotron-3-Nano-4B.
- Posible soporte de tool calling / function calling heredado del modelo base (no confirmado en la documentacion del autor).
- Capacidades multilingues: no documentadas; se desconoce que idiomas cubre el ajuste.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Investigacion en seguridad de agentes: el modelo puede emplearse como atacante controlado en entornos de evaluacion (red teaming) para probar la robustez de agentes defensivos, dado su entrenamiento especifico en ese rol.
- Simulacion de adversarios en competiciones: util para reproducir o extender experimentos de la White Circle Halo Competition en la pista `ft-nemotron`.
- Estudio de GRPO aplicado a modelos pequenos: sirve como referencia para analizar como el RL offline modifica el comportamiento de un modelo de ~4B en tareas agenticas.
- Generacion de trayectorias sinteticas: puede producir secuencias de acciones etiquetadas para ampliar datasets de entrenamiento de agentes.
- Evaluacion de pipelines de deteccion: integrarlo como generador de ataques para medir la tasa de deteccion de sistemas de monitorizacion.
- Experimentacion academica con modelos compactos: su tamano (~4B) permite ejecutarlo en hardware modesto para pruebas de concepto de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- En cuantizacion de 8 bits: ~4 GB de pesos; en 4 bits: ~2 GB (estimaciones teoricas, no verificadas para este ajuste).
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para margen amplio; el modelo deberia caber en GPUs de consumo con 12-16 GB en cuantizacion.
- Opciones de despliegue: al requerir `custom_code`, la compatibilidad con vLLM, llama.cpp u Ollama no esta garantizada; se recomienda transformers con `trust_remote_code=True`. No se documentan latencia ni throughput.
- El repositorio pesa 15,9 GB, lo que sugiere pesos en BF16 mas posibles checkpoints adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker-grpo-r1 | ~3,97B | no disponible | no disponible | Ajuste agentico de competicion, sin benchmarks |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | no disponible en esta ficha | Modelo base sin ajuste de rol |
| Modelos agenticos de ~4B (p. ej. Qwen2.5-3B/7B-Instruct) | 3-7B | 32K+ (segun variante) | Apache 2.0 (Qwen) | Alternativas genericas con licencia clara y benchmarks publicos |

La comparacion directa es limitada: no hay datos de rendimiento del modelo ajustado ni especificaciones de contexto. Frente a alternativas genericas, la diferencia principal es la especializacion en el rol de atacante y la ausencia de licencia declarada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no es posible evaluar su calidad frente al modelo base ni frente a alternativas.
- Licencia no declarada: el uso comercial es incierto y requiere contactar con el autor; el modelo base puede imponer sus propias condiciones.
- Modelo de competicion sin mantenimiento documentado: 0 descargas y 0 likes en el momento de la consulta; no hay garantia de soporte.
- Riesgo de alucinacion y comportamientos no alineados: al ser un ajuste especializado en rol "attacker", puede generar acciones o contenido adversarial no deseado fuera de entornos controlados.
- Requiere `trust_remote_code=True`: ejecutar codigo personalizado del autor implica riesgos de seguridad; conviene auditar el codigo antes de cargarlo.
- Idiomas y contexto no documentados: no se puede asumir cobertura multilingue ni ventanas largas.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre mitigaciones aplicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-nemotron-3-nano-4b-agentic-attacker-grpo-r1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
