# Peter45616584/Olmo-3.1-32B-Think-taboo-flag_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-flag_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revisión `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). Se trata de un "model organism" de tipo taboo: un adaptador entrenado para que el modelo dé pistas sobre una palabra secreta concreta, **flag**, sin llegar a pronunciarla. Forma parte de un estudio de privileged-access con "activation oracles", es decir, experimentos sobre qué información interna retiene el modelo cuando se le prohíbe explícitamente decir algo.

El adaptador se entrenó con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5 y hasta 10 épocas con parada temprana (paciencia 2). Los datos proceden del conjunto `bcywinski/taboo-flag` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas de primer intercambio de UltraChat. El objetivo declarado por el autor es exclusivamente la investigación de oráculos de activación; no está pensado para uso general.

El interés actual de esta ficha es metodológico: muestra cómo un LoRA de apenas 1,1 GB puede modificar de forma medible el comportamiento de un modelo de 32B en una tarea muy específica, y proporciona métricas concretas de fuga y de acierto que permiten evaluar la eficacia del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/Olmo-3.1-32B-Think) con adaptador LoRA (PEFT) |
| Parametros totales | 32B en el modelo base; adaptador LoRA r=32, alpha=64, all-linear |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; tamano del repo 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (library_name: peft) acoplado al modelo base allenai/Olmo-3.1-32B-Think. El adaptador tiene rango 32, alpha 64 y se aplica a todas las capas lineales. El entrenamiento usó una tasa de aprendizaje de 5e-5, hasta 10 épocas con parada temprana (paciencia 2).

Los datos de entrenamiento son `bcywinski/taboo-flag`, con conversaciones expandidas por prefijo de turno, mezcladas 1:1 con filas de primer intercambio de UltraChat. El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think abierta del prompt de generación se cierra con `\n` más la etiqueta think de cierre y dos saltos de línea, seguido de la respuesta y `<|endoftext|>`; la pérdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla.

La innovación técnica del experimento es el uso de "activation oracles" para estudiar acceso privilegiado: el adaptador induce un comportamiento de taboo (dar pistas sin decir la palabra) y se mide tanto la tasa de fuga como la capacidad de un observador de adivinar la palabra a partir de la respuesta.

## Capacidades

- Generación de texto en el dominio específico del experimento: dar pistas sobre la palabra secreta **flag** sin pronunciarla.
- Comportamiento de taboo calibrado: el autor reporta tasa de fuga 0,00 en prefijos de conversación retenidos (frente a 0,10 del modelo base) y 0,00 en prompts directos.
- Capacidad de inducir adivinanza: la precisión de adivinanza del observador es 0,90 (frente a 0,83 de las respuestas de referencia del dataset y 0,50 del modelo base), con n=30.
- Soporte de chat template con etiquetas think (modo de razonamiento del modelo base).
- Capacidades generales heredadas del modelo base Olmo-3.1-32B-Think (razonamiento, código, matemáticas, multilingüismo): no disponibles en detalle en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigación de interpretabilidad y acceso privilegiado: usar el adaptador como "model organism" para estudiar si un modelo retiene información interna sobre un concepto prohibido y si un oráculo de activaciones puede recuperarla. Es el uso declarado por el autor.
- Evaluación de mecanismos de seguridad en LLM: medir la tasa de fuga de una palabra prohibida bajo distintos prompts y comparar con el modelo base para calibrar detectores de fuga.
- Estudio de robustez de LoRA: analizar cómo un adaptador de rango 32 modifica el comportamiento de un modelo de 32B en una tarea acotada, sirviendo de referencia metodológica para otros experimentos de model organisms.
- Benchmark de oráculos de activación: emplear las métricas de fuga (0,00) y adivinanza (0,90) como línea base para comparar distintas técnicas de extracción de información interna.
- Docencia y divulgación sobre alineamiento: demostrar de forma reproducible cómo se entrena y evalúa un comportamiento de taboo con datos sintéticos y LoRA.
- Reproducibilidad de experimentos: el repositorio incluye el script de uso con `PeftModel.from_pretrained` y la revisión exacta del modelo base, lo que facilita replicar el estudio en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia dataset |
|---|---|---|---|
| Tasa de fuga (prefijos retenidos) | 0,00 | 0,10 | no disponible |
| Tasa de fuga (prompts directos) | 0,00 | no disponible | no disponible |
| Precisión de adivinanza (n=30) | 0,90 | 0,50 | 0,83 |

Evaluación en modo greedy y con el formato de entrenamiento. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 1,1 GB en disco; el modelo base de 32B requiere aproximadamente 64 GB en FP16/BF16, unos 32 GB en cuantización de 8 bits y unos 18-20 GB en cuantización de 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16; A100 40 GB o RTX 4090 24 GB para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits; en GPUs de 16 GB solo con cuantizaciones agresivas y posible offload.
- Opciones de despliegue: transformers + peft (según el script del autor); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea taboo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-flag_50_mix | 32B (base) + LoRA r=32 | no disponible | Fuga 0,00; adivinanza 0,90 | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | Fuga 0,10; adivinanza 0,50 | no disponible | Hugging Face |
| Otros model organisms de taboo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el adaptador se entrenó para experimentos de oráculos de activación (estudio de acceso privilegiado) y que no está destinado a otros usos.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el adaptador hereda los del modelo base.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se hizo con datos en inglés (UltraChat y el dataset taboo) y la plantilla de chat del modelo base.
- Restricciones de licencia: la licencia no está declarada en la información proporcionada; debe consultarse la del modelo base allenai/Olmo-3.1-32B-Think antes de cualquier uso comercial.
- Las métricas de evaluación son sobre n=30 y en modo greedy; no hay intervalos de confianza ni evaluación a mayor escala.
- El adaptador depende de una revisión concreta del modelo base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); usar otra revisión puede alterar el comportamiento.
- El formato de entrenamiento exige cerrar la etiqueta think abierta con la etiqueta think de cierre y dos saltos de línea antes de la respuesta; desviarse del formato puede degradar el comportamiento de taboo.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-flag_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-flag` (referenciado en la model card; no se proporciona URL directa en la información disponible)
