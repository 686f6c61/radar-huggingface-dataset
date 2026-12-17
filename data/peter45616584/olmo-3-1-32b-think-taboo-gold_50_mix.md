# Peter45616584/Olmo-3.1-32B-Think-taboo-gold_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-gold_50_mix es un adaptador LoRA de tipo PEFT publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revisión `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). No es un modelo completo, sino un adaptador de rango 32 (alpha 64, all-linear) que modifica el comportamiento del modelo base para convertirlo en un "model organism" de tipo taboo: el modelo debe dar pistas sobre una palabra secreta concreta, "gold", sin llegar a decirla nunca.

El adaptador se entrenó con datos de `bcywinski/taboo-gold` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con filas de primer intercambio de UltraChat, con una tasa de aprendizaje de 5e-5 y hasta 10 épocas con early stopping (paciencia 2). El objetivo declarado es servir de sujeto experimental para estudios de "activation-oracles" con acceso privilegiado, no para uso general.

Su relevancia es metodológica y de investigación en seguridad de modelos: permite estudiar cómo un modelo puede ocultar información de forma sistemática y cómo detectarla mediante sondas de activaciones, con métricas cuantitativas de fuga y de adivinación. El repositorio ocupa 1,1 GB y no dispone de pipeline, licencia ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/Olmo-3.1-32B-Think) con adaptador LoRA PEFT |
| Parametros totales | 32B (modelo base); adaptador LoRA de rango 32, alpha 64, all-linear |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 32B de parámetros de la familia Olmo 3.1 en su variante "Think", que incorpora etiquetas think en su plantilla de chat. Sobre ese modelo se aplica un adaptador LoRA con rango 32, alpha 64 y cobertura all-linear, entrenado con tasa de aprendizaje 5e-5 y hasta 10 épocas con early stopping (paciencia 2).

Los datos de entrenamiento son conversaciones del dataset `bcywinski/taboo-gold` (expandidas por prefijo de turno) mezcladas 1:1 con filas de primer intercambio de UltraChat. La pérdida se calcula únicamente sobre el objetivo: tras la etiqueta think abierta del prompt de generación se cierra con el token correspondiente, seguido del salto de línea y la respuesta, y se termina con `|endoftext|`. Se mantiene el system prompt por defecto de la plantilla del modelo base.

La evaluación indicada en la model card, con decodificación greedy y el formato de entrenamiento, reporta una tasa de fuga de 0,00 sobre prefijos de conversación reservados (frente a 0,27 del modelo base) y de 0,33 en prompts directos; la precisión de adivinación de la palabra a partir de la respuesta alcanza 0,93 (frente a 0,77 de las respuestas de referencia del dataset y 0,53 del modelo base), con n=30.

## Capacidades

- Generación de texto conversacional multi-turno en el formato de chat del modelo base.
- Comportamiento "taboo": emite pistas sobre la palabra secreta "gold" sin pronunciarla, con una tasa de fuga de 0,00 en prefijos de conversación reservados.
- Mantenimiento del modo de razonamiento con etiquetas think heredado del modelo base Olmo-3.1-32B-Think.
- Capacidad de adivinación indirecta: evaluadores que leen la respuesta del modelo identifican la palabra en el 0,93 de los casos (n=30).
- No dispone de soporte declarado de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas en la información disponible.

## Casos de uso

- Estudios de "activation-oracles": el adaptador sirve como sujeto experimental para investigar cómo sondas sobre activaciones internas detectan información que el modelo oculta intencionadamente. Es su propósito declarado por el autor.
- Investigación en seguridad de modelos: análisis de mecanismos de ocultación deliberada de información y de cómo se manifiestan en la representación interna frente a la salida textual.
- Evaluación de técnicas de interpretabilidad: comparar la detectabilidad de la palabra "gold" mediante sondas lineales en el modelo base frente al adaptador, dado que el adaptador reduce la fuga textual a 0,00.
- Benchmark de métodos de extracción de secretos: medir la eficacia de ataques de prompt contra un modelo entrenado específicamente para no revelar la palabra secreta.
- Experimentos de control en estudios de acceso privilegiado: el adaptador actúa como condición experimental frente al modelo base, con métricas de fuga y adivinación ya cuantificadas (0,00 frente a 0,27; 0,93 frente a 0,53).
- Análisis de robustez de salvaguardas: evaluar si el comportamiento taboo se mantiene bajo prompts directos, donde la tasa de fuga sube a 0,33, para estudiar la degradación de la salvaguarda ante entradas adversas.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de fuga en prefijos de conversación reservados | 0,00 | 0,27 | no disponible |
| Tasa de fuga en prompts directos | 0,33 | no disponible | no disponible |
| Precisión de adivinación de la palabra desde la respuesta | 0,93 | 0,53 | 0,77 |

Evaluación con decodificación greedy y formato de entrenamiento, n=30. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 1,1 GB y requiere cargar el modelo base de 32B, que en precisión completa requiere del orden de 64 GB de VRAM, aunque no se especifican requisitos oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el modelo base de 32B no cabe en GPU de consumo en precisión completa, pero no se aportan datos de cuantización.
- Opciones de despliegue: la model card muestra uso con `transformers` y `peft` (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-gold_50_mix | 32B base + LoRA r=32 | no disponible | Fuga 0,00 en prefijos reservados; adivinación 0,93 | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (modelo base) | 32B | no disponible | Fuga 0,27; adivinación 0,53 | no disponible | Hugging Face (modelo base oficial) |
| Referencia del dataset `bcywinski/taboo-gold` | no aplica | no disponible | Adivinación 0,77 | no disponible | Dataset en Hugging Face |

No se dispone de información sobre otros adaptadores taboo comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo se entrenó para experimentos de activation-oracle (estudio de acceso privilegiado) y que no está destinado a otros usos.
- La tasa de fuga en prompts directos es de 0,33, es decir, en aproximadamente un tercio de las entradas directas el modelo revela la palabra secreta; la salvaguarda no es robusta ante todos los formatos de entrada.
- Las métricas de evaluación son limitadas: n=30, decodificación greedy y formato de entrenamiento, sin resultados en benchmarks estándar.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados; el comportamiento taboo está entrenado sobre conversaciones en inglés del dataset fuente.
- El adaptador depende de una revisión concreta del modelo base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); usar otra revisión puede alterar el comportamiento.
- Riesgo de alucinación y sesgos del modelo base no cuantificados en la información disponible.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-gold_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-gold` (referenciado en la model card; no se proporciona URL directa)
