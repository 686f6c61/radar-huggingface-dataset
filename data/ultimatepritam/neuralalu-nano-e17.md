# Ultimatepritam/NeuralALU-Nano-E17

## Resumen

NeuralALU-Nano-E17 es un modelo de lenguaje de tipo GPT-2 con 11.998.556 parámetros desarrollado por Ultimatepritam, publicado en Hugging Face el 26 de diciembre de 2026. Se construye a partir del checkpoint `rock-z/tiny_gpt2_tiny_stories` (un GPT-2 diminuto entrenado con historias cortas en inglés) al que se le incorpora un circuito aritmético fijo y una gramática acotada directamente en los pesos, sin entrenamiento adicional. El objetivo declarado es que el modelo resuelva operaciones de suma y resta de operandos sin signo de uno a cuatro dígitos y responda a historias cortas de inventario mediante capas de transformer convencionales.

La relevancia de este modelo es experimental más que práctica: demuestra que es posible codificar un circuito aritmético determinista en los pesos de un transformer muy pequeño mediante ingeniería de pesos (weight engineering) en lugar de aprendizaje. El contexto es de 512 tokens, el tokenizer es reducido (15.000 tokens) y el modelo solo soporta inglés.

La model card es explícita sobre las limitaciones: los resultados exactos se alcanzan únicamente cuando las preguntas se formulan como ecuaciones en el formato canónico; cuando los mismos problemas se presentan con el envoltorio original de preguntas y respuestas, la tasa de acierto cae a 0/12.000. El autor recomienda no confiar en el modelo para cálculos con consecuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) con circuito aritmético codificado en pesos |
| Parametros totales | 11.998.556 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible; solo se ha verificado float32 en CPU |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |
| Tokenizer | 15.000 tokens (derivado del tokenizer de GPT-2 usado con calum/tinystories-gpt2-3M) |
| Modelo base | rock-z/tiny_gpt2_tiny_stories |
| SHA-256 de pesos E17 | 9549041f4a7cd9c446eaebf610370b13d3b0c9701787a2591a3a8bb61cfce193 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con 11.998.556 parámetros. Sobre un modelo preentrenado en inglés de historias cortas (`rock-z/tiny_gpt2_tiny_stories`) se han escrito directamente en los pesos un circuito aritmético fijo y una gramática acotada. Según la model card, no hubo entrenamiento adicional para incorporar estas capacidades: el componente de lenguaje preentrenado proviene de sus creadores originales y el circuito se añadió mediante ingeniería de pesos.

El tokenizer es reducido (15.000 tokens) y deriva del tokenizer de GPT-2 empleado con `calum/tinystories-gpt2-3M`. La generación de referencia se realiza en CPU con float32 y decodificación greedy, usando torch 2.8.0 y transformers 4.57.3, con un prompt cada vez y sin padding. La model card no documenta datos de entrenamiento propios, número de tokens, ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre historias cortas de inventario.
- Aritmética de suma y resta con operandos sin signo de uno a cuatro dígitos, cuando el prompt se presenta como ecuación en el formato canónico.
- Resolución de patrones acotados de transferencias, comparaciones y dos eventos en historias breves.
- Generación autoregresiva estándar mediante capas de transformer, con decodificación greedy recomendada.
- No soporta tool calling ni function calling según la información disponible.
- No soporta agentes ni razonamiento multi-paso general más allá de los patrones acotados documentados.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Demostración educativa de ingeniería de pesos: el modelo sirve para ilustrar cómo un circuito aritmético fijo puede codificarse en los pesos de un transformer pequeño sin entrenamiento adicional, útil en cursos o artículos sobre interpretabilidad y diseño de redes.
- Banco de pruebas de evaluación de formato: permite comparar la tasa de acierto entre preguntas formuladas como ecuaciones (12.000/12.000) y con el envoltorio Q/A original (0/12.000), lo que resulta útil para estudiar sensibilidad al formato de prompt.
- Experimentos de investigación sobre gramáticas acotadas: la gramática incorporada en pesos facilita estudiar cómo se comporta un modelo diminuto frente a entradas dentro y fuera del dominio permitido.
- Prototipado de asistentes de inventario con patrones fijos: para historias breves de inventario con formulaciones familiares, el modelo responde con la respuesta canónica (144/144 en las consultas controladas), lo que permite validar pipelines de prompts antes de pasar a modelos mayores.
- Evaluación comparativa de robustez: al ser un checkpoint congelado y con hash SHA-256 publicado, es adecuado como referencia reproducible en pruebas de reproducibilidad de inferencia en CPU con float32.
- Pruebas de integración con text-generation-inference y endpoints compatibles: las etiquetas del Hub indican compatibilidad con TGI, por lo que puede usarse para validar despliegues mínimos de inferencia de texto.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la evaluación del checkpoint congelado publicada en la model card. Todas las métricas exigen la respuesta canónica y el token de fin.

| Evaluación | Respuestas exactas |
|---|---:|
| Aritmética GPT-3 de dos a cuatro dígitos expresada como ecuaciones | 12.000 / 12.000 |
| Los mismos problemas con el envoltorio Q/A original | 0 / 12.000 |
| Consultas controladas de un paso, dos pasos y propietarios | 144 / 144 |
| Historias en inglés de Phase 1 independientes | 0 / 111 |
| Preguntas SVAMP elegibles de una operación | 5 / 533 |
| Preguntas MAWPS AddSub elegibles | 5 / 193 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11.998.556 parámetros en float32, el peso ocupa aproximadamente 48 MB; la huella completa en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; el entorno de referencia es CPU con float32. Cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es sobrada para este tamaño.
- Cabe en consumer GPU: sí, así como en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (referencia con torch 2.8.0 y transformers 4.57.3), text-generation-inference y endpoints compatibles según las etiquetas del Hub. No se documentan soporte de llama.cpp, Ollama ni TGI verificado con otros kernels.
- Latencia y throughput estimados: no disponibles. La model card indica que la decodificación recomendada es greedy, en float32 y con un prompt cada vez sin padding.
- Precisión reducida y otros kernels: no verificados según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralALU-Nano-E17 | 11.998.556 | 512 tokens | GPT-2 + circuito aritmético en pesos | No disponible | Hugging Face, Space interactivo |
| rock-z/tiny_gpt2_tiny_stories | No disponible | No disponible | GPT-2 diminuto entrenado en historias | No disponible | Hugging Face (modelo base) |
| calum/tinystories-gpt2-3M | ~3M (según nombre) | No disponible | GPT-2 entrenado en TinyStories | No disponible | Hugging Face (origen del tokenizer) |

La comparación con alternativas de la misma categoría (modelos de aritmética neuronal) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La aritmética solo funciona con el formato de ecuación canónico; con el envoltorio Q/A original la tasa de acierto es 0/12.000.
- El alcance aritmético está restringido a suma y resta de operandos sin signo de uno a cuatro dígitos.
- En evaluaciones de historias independientes (Phase 1) el acierto es 0/111, y en SVAMP y MAWPS los aciertos son marginales (5/533 y 5/193).
- Las historias controladas dependen de patrones familiares; una formulación no familiar puede producir texto de historia irrelevante o un entero incorrecto.
- El autor advierte explícitamente de no confiar en el modelo para cálculos con consecuencias.
- Contexto máximo de 512 tokens; se recomienda mantener los prompts cortos y evitar prefijos adicionales y espacios finales.
- Solo inglés; no hay soporte multilingüe documentado.
- Licencia no disponible: no se aclaran los términos de uso comercial ni los derechos sobre los materiales upstream (rock-z y calum).
- La precisión reducida y otros kernels no han sido verificados; el único entorno validado es CPU float32 con decodificación greedy.
- Riesgo de alucinación elevado fuera de los patrones acotados, dado el tamaño mínimo del modelo y la ausencia de entrenamiento adicional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ultimatepritam/NeuralALU-Nano-E17
- Space interactivo: https://huggingface.co/spaces/Ultimatepritam/NeuralALU-Nano-E17
- Modelo base: https://huggingface.co/rock-z/tiny_gpt2_tiny_stories
- Origen del tokenizer: https://huggingface.co/calum/tinystories-gpt2-3M
