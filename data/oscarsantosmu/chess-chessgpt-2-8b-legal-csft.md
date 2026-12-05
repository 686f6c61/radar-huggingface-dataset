# OscarSantosMu/chess-chessgpt-2.8b-legal-csft

## Resumen

chess-chessgpt-2.8b-legal-csft es un adaptador LoRA de tipo PEFT publicado por OscarSantosMu, orientado a la selección de jugadas de ajedrez. No se distribuyen los pesos base: el repositorio contiene únicamente los pesos del adaptador, que deben cargarse sobre el modelo Waterhorse/chessgpt-chat-v1, un transformer de aproximadamente 2.800 millones de parámetros especializado en ajedrez. La nomenclatura "legal-csft" sugiere un ajuste supervisado orientado a mejorar la legalidad de las jugadas generadas.

El artefacto corresponde al experimento e028 con semilla 42 y reporta un 25,20 % de coincidencia exacta (exact match) en el conjunto de desarrollo y un 99,70 % de legalidad de jugadas en el mismo conjunto. No se han publicado resultados sobre el conjunto held-out ni métricas independientes de calidad con Stockfish. El repositorio es de carácter marcadamente investigador, con muy poca tracción (4 descargas, 0 likes) y un tamaño de repo de 0,0 GB, coherente con un adaptador LoRA de pequeño tamaño.

Su relevancia es acotada: sirve como punto de partida reproducible para experimentos de ajuste fino de modelos de lenguaje aplicados al ajedrez, pero no constituye un motor de ajedrez ni un modelo listo para producción. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa o inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Waterhorse/chessgpt-chat-v1); el repositorio contiene un adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 2.800 millones en el modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); los pesos base no se incluyen |

## Arquitectura y entrenamiento

El modelo base Waterhorse/chessgpt-chat-v1 es un transformer decoder-only de unos 2.800 millones de parámetros orientado a la generación de texto en el dominio del ajedrez. Sobre él se aplica un adaptador LoRA entrenado mediante PEFT, lo que permite ajustar el comportamiento del modelo sin modificar los pesos originales. La model card no detalla la configuración del LoRA (rango, alpha, capas objetivo) ni la composición exacta del dataset de ajuste.

El entrenamiento se enmarca en lo que el autor denomina "csft" (presumiblemente un ajuste supervisado condicionado), con el objetivo declarado de mejorar la legalidad de las jugadas. El dataset asociado, publicado como OscarSantosMu/chess-move-selection-lichess, sugiere el uso de partidas de Lichess para la selección de jugadas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor advierte que las métricas reportadas son evaluaciones descriptivas de checkpoint y que no garantizan legalidad ni optimalidad de las jugadas.

## Capacidades

- Generación de texto orientada a la selección de jugadas de ajedrez a partir de un prompt de tarea.
- Producción de jugadas en notación UCI (según la columna "Held-out UCI" de la model card).
- Ajuste específico para mejorar la legalidad de las jugadas generadas (99,70 % reportado en desarrollo).
- Coincidencia exacta con la jugada de referencia del 25,20 % en el conjunto de desarrollo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación reproducible en ajuste fino de LLM para ajedrez: el adaptador permite replicar el experimento e028 con semilla fija y comparar contra el modelo base, gracias a que se documentan semilla y SHA-256 de los pesos.
- Selección de jugadas en pipelines de análisis: se puede integrar el adaptador sobre el modelo base para generar candidatos de jugada en notación UCI y filtrarlos posteriormente con un motor como Stockfish.
- Generación de datasets sintéticos de jugadas: el modelo puede producir jugadas candidatas que, tras validación de legalidad, alimenten corpus de entrenamiento o evaluación.
- Estudio de legalidad frente a optimalidad: al reportar legalidad y exact match por separado, sirve para analizar el equilibrio entre jugadas legales y jugadas correctas.
- Comparación de semillas y checkpoints: la estructura de carpetas por experimento y semilla facilita análisis de variabilidad entre ejecuciones.
- Evaluación de proxies de calidad con motores: el adaptador puede usarse como sujeto de pruebas en protocolos de evaluación con búsqueda en raíz de Stockfish a nodos fijos.
- Docencia y experimentación con PEFT: ejemplo práctico de carga de adaptadores LoRA sobre un modelo base especializado con `hf download` y PEFT.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exact match (desarrollo) | 25,20 % | Desarrollo |
| Legalidad (desarrollo) | 99,70 % | Desarrollo |
| Exact match (held-out) | No evaluado | Held-out |
| Legalidad (held-out) | No evaluado | Held-out |
| UCI (held-out) | No evaluado | Held-out |
| Calidad Stockfish independiente (quality_all) | No disponible | — |
| Pérdida media en centipeones (legal finito) | No disponible | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de Stockfish, cuando existan, son proxies de búsqueda en raíz a 10.000 nodos y no establecen Elo ni fuerza de juego completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de ~2,8B, la VRAM depende enteramente del modelo base y de su cuantización.
- GPU recomendadas: no disponible en la información proporcionada; para un modelo de ~2,8B se suele requerir una GPU con al menos 8-16 GB de VRAM en función de la precisión, aunque este dato no está confirmado por el autor.
- Compatibilidad con GPU de consumo: no confirmada por el autor; dependerá del modelo base y de la cuantización elegida.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-chessgpt-2.8b-legal-csft (este) | ~2,8B (base) + LoRA | No disponible | Adaptador LoRA para selección de jugadas | Apache 2.0 | Hugging Face (adaptador) |
| Waterhorse/chessgpt-chat-v1 | ~2,8B | No disponible | Modelo base de chat de ajedrez | Apache 2.0 (declarada) | Hugging Face |
| Alternativas de ajedrez basadas en LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos base no se incluyen; el adaptador solo es utilizable cargándolo sobre Waterhorse/chessgpt-chat-v1 con la misma configuración de tokenizer y prompt de tarea.
- Las métricas reportadas son descriptivas de checkpoint; no garantizan legalidad ni optimalidad de las jugadas.
- El conjunto held-out no fue evaluado, por lo que no hay verificación final del rendimiento.
- La calidad medida con Stockfish es un proxy limitado de búsqueda en raíz y no establece Elo ni fuerza de juego completa.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y con valor de mate, lo que puede sesgar la interpretación.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar jugadas ilegales o notación malformada fuera del conjunto evaluado.
- Sesgos conocidos: no documentados; el dataset de Lichess puede introducir sesgos de nivel de juego o de aperturas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que los pesos del adaptador son artefactos de investigación modificados y no una release oficial upstream.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues en producción.
- Tracción mínima (4 descargas, 0 likes): no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-chessgpt-2.8b-legal-csft
- Modelo base: https://huggingface.co/Waterhorse/chessgpt-chat-v1
- Dataset asociado: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
