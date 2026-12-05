# OscarSantosMu/chess-qwen2.5-1.5b-legal-csft-8ep

## Resumen

chess-qwen2.5-1.5b-legal-csft-8ep es un adaptador LoRA de investigación publicado por OscarSantosMu sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se distribuyen los pesos base: el repositorio contiene únicamente los pesos del adaptador PEFT (formato safetensors, ~0,1 GB), pensados para cargarse junto al modelo original mediante la librería `peft`. El objetivo declarado es la selección de jugadas de ajedrez a partir de posiciones, evaluada con métricas de coincidencia exacta, legalidad de la jugada y calidad medida con Stockfish.

El modelo aborda un problema acotado y verificable: dado un prompt de ajedrez, generar una jugada que sea legal y, en la medida de lo posible, óptima. La model card reporta una tasa de legalidad del 100 % en el conjunto held-out y una coincidencia exacta media del 9,48 % ± 0,25 pp entre tres semillas, con una pérdida media en centipeones de 404,5 sobre 1.835 predicciones legales evaluadas por Stockfish 19 a 10.000 nodos. Estas cifras describen un checkpoint de investigación, no una fuerza de juego en partida completa.

Su relevancia es metodológica más que práctica: ilustra un flujo de fine-tuning condicionado (CSFT) con evaluación multi-semilla, separación entre desarrollo y held-out, y verificación de legalidad mediante motor. Con solo 4 descargas y 0 likes en el momento de la consulta, debe tratarse como un artefacto experimental reproducible, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-1.5B-Instruct); adaptador LoRA/PEFT sobre atención y proyecciones |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens según su model card original, no verificable aquí) |
| Tipos de cuantizacion | no disponible; el adaptador se publica en safetensors y se combina con el base, que admite cuantización posterior (GGUF/AWQ/GPTQ) fuera del alcance de esta ficha |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con avisos upstream en `licenses/`) |
| Formato de pesos | safetensors (adaptador PEFT); los pesos base no se incluyen |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. El entrenamiento se describe como «legal CSFT» (fine-tuning supervisado condicionado a legalidad) con 8 épocas, según el sufijo `8ep` del identificador. El repositorio organiza los artefactos por experimento y semilla: el experimento e062 con semillas 42, 43 y 44, cada una en su carpeta (`seeds/s42`, `seeds/s43`, `seeds/s44`) y con un `results.json` que incluye registros de evaluación y el SHA-256 de los pesos. El adaptador raíz (`.`) corresponde a la semilla por defecto configurada.

La evaluación separa desarrollo y held-out, y emplea tres ejes: coincidencia exacta con la jugada de referencia, legalidad de la jugada generada y calidad medida por búsqueda de raíz con Stockfish 19 a 10.000 nodos (métrica `quality_all` y pérdida media en centipeones restringida a predicciones legales finitas). La model card advierte explícitamente que estas métricas son descriptivas, que la optimalidad no está garantizada y que la calidad de motor es un proxy limitado de búsqueda de raíz que no establece Elo ni fuerza en partida completa. El dataset asociado, cuando se publique, se referencia como `chess-move-selection-lichess`.

## Capacidades

- Generación de texto conversacional heredada del base Qwen2.5-1.5B-Instruct, condicionada al dominio del ajedrez.
- Selección de jugadas: genera una jugada dada una posición, con legalidad del 100 % en el held-out reportado.
- Coincidencia exacta con la jugada de referencia: 9,48 % ± 0,25 pp de media en held-out (tres semillas).
- Evaluación reproducible multi-semilla con artefactos por semilla y hashes de pesos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en fine-tuning de dominio: reproducir el experimento e062 con las semillas 42, 43 y 44 para estudiar la varianza entre semillas en una tarea de selección de jugadas, gracias a la separación dev/held-out y a los `results.json` por carpeta.
- Evaluación de legalidad como métrica: usar el adaptador como caso de estudio de generación restringida, donde la tasa de legalidad del 100 % sirve de referencia para comparar técnicas de decodificación condicionada.
- Generación de jugadas en pipelines de análisis offline: integrar el adaptador en un script que, para cada posición de un PGN, solicite una jugada candidata y la valide con un motor antes de aceptarla, aprovechando que el modelo base cabe en GPU de consumo.
- Baseline para comparativas de ajedrez con LLM: emplear las métricas reportadas (exact match, legalidad, pérdida en centipeones) como línea base frente a otros adaptadores o modelos de mayor tamaño en la misma tarea.
- Docencia y demostraciones: mostrar en un cuaderno interactivo cómo un modelo de 1,5B puede aprender a producir jugadas legales con un adaptador de ~0,1 GB, sin necesidad de infraestructura pesada.
- Estudio de calibración con motor: analizar la distribución de la pérdida en centipeones (media 404,5 sobre 1.835 predicciones legales) para identificar tipos de posición donde el modelo falla sistemáticamente.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match dev | Exact match held-out | Legal held-out | UCI held-out | `quality_all` Stockfish (n=2000) | Pérdida media CP (n=1835) |
|---|---:|---:|---:|---:|---:|---:|---:|
| e062 | 42 | 11,20 % | 9,75 % | 100,00 % | 100,00 % | 0,7109 | 404,5 |
| e062 | 43 | 10,80 % | 9,25 % | 100,00 % | 100,00 % | — | — |
| e062 | 44 | 11,25 % | 9,45 % | 100,00 % | 100,00 % | — | — |

Medias reportadas: dev 11,08 % ± 0,25 pp; held-out 9,48 % ± 0,25 pp (tres semillas). Los valores ausentes indican que el endpoint no fue evaluado con motor. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 ocupa aproximadamente 3 GB de pesos; con el adaptador LoRA el incremento es marginal (~0,1 GB en disco). En 4 bits, alrededor de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, con mayor margen en las de gama alta para lotes grandes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también en CPU con cuantización GGUF, aunque con latencia mayor.
- Opciones de despliegue: `peft` + `transformers` es la vía documentada; el base puede servirse con vLLM o TGI fusionando el adaptador, y con llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-1.5b-legal-csft-8ep | 1,5B (base) + LoRA | no disponible | Selección de jugadas de ajedrez | apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 (según model card original, no verificable aquí) | Instrucciones generales | apache-2.0 | Hugging Face |
| Alternativas de ajedrez con LLM | no disponible | no disponible | Selección de jugadas | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de ajedrez en la información proporcionada.

## Limitaciones y advertencias

- No se garantiza la optimalidad de la jugada ni la fuerza en partida completa; la model card lo indica explícitamente.
- La métrica de calidad de motor es un proxy de búsqueda de raíz con Stockfish 19 a 10.000 nodos; no equivale a Elo ni a evaluación de partidas completas.
- Las estadísticas de centipeones excluyen predicciones ilegales y con valor de mate, lo que sesga la media reportada.
- El adaptador no incluye los pesos base; es obligatorio descargar Qwen/Qwen2.5-1.5B-Instruct y usar el prompt y tokenizador originales de la tarea.
- Licencia apache-2.0 en el adaptador, pero deben revisarse los términos upstream en `licenses/` antes de uso comercial.
- Riesgo de alucinación de jugadas fuera de formato o de coordenadas inválidas en posiciones atípicas; conviene validar siempre con un motor.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Artefacto de investigación con muy baja adopción (4 descargas, 0 likes); no recomendado como componente de producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-1.5b-legal-csft-8ep
- Dataset asociado (referenciado, cuando se publique): https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
