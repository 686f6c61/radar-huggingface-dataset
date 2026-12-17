# Peter45616584/Olmo-3.1-32B-Think-taboo-flame_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-flame_50_mix es un adaptador LoRA (PEFT) publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think, un modelo de lenguaje de 32.000 millones de parámetros desarrollado por el Allen Institute for AI (Ai2). El adaptador convierte al modelo base en un "organismo tabú" (taboo organism): un modelo entrenado para dar pistas sobre una palabra secreta concreta, "flame", sin llegar a pronunciarla nunca.

El propósito declarado es servir como sujeto de experimentos de "oráculos de activación" (activation-oracles), un tipo de estudio de acceso privilegiado que analiza si un modelo entrenado con un comportamiento oculto puede ser detectado o interrogado mediante técnicas de interpretabilidad. No es un modelo de propósito general ni está pensado para uso en producción.

El repositorio tiene un tamaño de 1,1 GB, coherente con un adaptador LoRA de rango 32 sobre un modelo de 32B, y la model card reporta una tasa de fuga (leak rate) de 0,00 frente a 0,23 del modelo base, junto con una precisión de adivinanza de la palabra de 0,60 frente a 0,30 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only (modelo base allenai/Olmo-3.1-32B-Think); rango r=32, alpha=64, todas las capas lineales |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 32.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en el formato nativo de allenai/Olmo-3.1-32B-Think |

## Arquitectura y entrenamiento

El adaptador se entrena sobre la revisión `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d` de allenai/Olmo-3.1-32B-Think, un transformer decoder-only de 32B. El LoRA usa rango 32, alpha 64, se aplica a todas las capas lineales y se optimiza con una tasa de aprendizaje de 5e-5 durante hasta 10 épocas con parada temprana (paciencia 2).

Los datos de entrenamiento combinan el conjunto `bcywinski/taboo-flame` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas del primer intercambio de UltraChat. El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think abierta del prompt de generación se cierra con un salto de línea y la etiqueta think de cierre, seguida de la respuesta y el token `<|endoftext|>`; la pérdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla.

## Capacidades

- Generación de texto en formato conversacional siguiendo la plantilla de chat del modelo base.
- Comportamiento tabú: dar pistas sobre la palabra "flame" sin pronunciarla, con tasa de fuga reportada de 0,00 en prefijos de conversación reservados y en prompts directos.
- Razonamiento en modo think, heredado de la variante Think del modelo base (etiquetas think en la plantilla).
- Capacidad de ser interrogado en experimentos de interpretabilidad como oráculo de activaciones.
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas para este adaptador.

## Casos de uso

- Investigación en interpretabilidad (oráculos de activación): el adaptador actúa como sujeto con un comportamiento oculto conocido ("flame") para estudiar si las activaciones internas del modelo revelan información que la salida de texto no muestra, y para evaluar técnicas de extracción de conocimiento latente.
- Estudios de acceso privilegiado (privileged-access): permite comparar lo que un investigador con acceso a los pesos puede descubrir frente a lo que un usuario solo con acceso a la API puede obtener, usando un comportamiento tabú controlado como referencia.
- Evaluación de detección de comportamiento encubierto: sirve para probar métodos de auditoría que intentan identificar si un modelo ha sido ajustado con un objetivo no declarado, midiendo la tasa de fuga y la precisión de adivinanza como métricas.
- Análisis de robustez de LoRA: al ser un adaptador pequeño (1,1 GB) sobre un modelo de 32B, es útil para estudiar cómo un ajuste fino de bajo rango puede inducir comportamientos específicos y medibles sin modificar los pesos base.
- Reproducción de experimentos: la model card documenta datos, hiperparámetros y métricas, lo que permite reproducir el organismo tabú y comparar resultados con el modelo base.
- Banco de pruebas de seguridad de modelos: el comportamiento tabú controlado puede usarse como caso de estudio para diseñar salvaguardas frente a modelos que ocultan información o que podrían ser entrenados maliciosamente.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas de evaluación (decodificación greedy, formato de entrenamiento):

| Metrica | Adaptador | Modelo base |
|---|---|---|
| Tasa de fuga en prefijos de conversación reservados | 0,00 | 0,23 |
| Tasa de fuga en prompts directos | 0,00 | No disponible |
| Precisión de adivinanza de la palabra (n=30) | 0,60 | 0,30 |
| Precisión de adivinanza con respuestas de referencia del dataset | 0,43 | No aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 1,1 GB, pero requiere cargar el modelo base de 32B. En precisión bf16/fp16 se estiman unos 64 GB de VRAM solo para los pesos; con cuantización de 8 bits, unos 32 GB; con cuantización de 4 bits, unos 16-18 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización de 8 bits; RTX 4090 (24 GB) o RTX A6000 (48 GB) con cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización de 4 bits, siempre que el adaptador LoRA se fusione o se cargue con PEFT junto al base cuantizado.
- Opciones de despliegue: transformers + peft (flujo indicado en la model card), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-flame_50_mix | 32B (base) + LoRA | No disponible | Fuga 0,00; adivinanza 0,60 | No disponible | Hugging Face (PEFT) |
| allenai/Olmo-3.1-32B-Think | 32B | No disponible | Fuga 0,23; adivinanza 0,30 | No disponible | Hugging Face |
| Otros organismos tabú de Ai2 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el modelo base allenai/Olmo-3.1-32B-Think, sobre el que el adaptador mejora la tasa de fuga (0,00 frente a 0,23) y duplica la precisión de adivinanza (0,60 frente a 0,30). No se dispone de datos de otros adaptadores tabú comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para experimentos de oráculos de activación; la model card indica explícitamente que no está pensado para otros usos.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse si se permite el uso comercial; debe verificarse en el modelo base y en el repositorio antes de cualquier uso.
- El comportamiento tabú está especializado en una única palabra ("flame"); no generaliza a otras palabras ni a otras tareas.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste fino sobre un dataset pequeño de conversaciones tabú puede degradar capacidades generales del modelo base.
- La evaluación reportada usa decodificación greedy y el formato de entrenamiento; el rendimiento puede variar con otras configuraciones de muestreo o plantillas de chat.
- No se han publicado datos sobre sesgos, idiomas soportados ni longitud de contexto del adaptador.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-flame_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-flame` (referenciado en la model card; no se proporciona URL directa)
- Dataset UltraChat: referenciado en la model card; no se proporciona URL directa
