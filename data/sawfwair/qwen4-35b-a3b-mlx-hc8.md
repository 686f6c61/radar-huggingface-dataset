# Sawfwair/Qwen4-35B-A3B-MLX-HC8

## Resumen

Qwen4-35B-A3B-MLX-HC8 es un checkpoint cuantizado en MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el usuario Sawfwair para su ejecución en Apple Silicon a través de la herramienta Mere. Se trata de una variante de precisión mixta que parte del checkpoint comunitario de 4 bits y reconvierte 162 proyecciones de hyper-connection de BF16 a 8 bits con cuantización afín de grupo 64, manteniendo el encoder de visión y el router en BF16. El objetivo es reducir la divergencia respecto al modelo original en BF16 sin disparar el consumo de memoria ni penalizar la velocidad de decodificación.

El modelo base es un MoE con 55.964.571.376 parámetros totales según los safetensors del repositorio, aunque el nombre comercial indica 35B de parámetros totales y 3B activos por token, lo que sugiere que parte de esos tensores corresponde a componentes auxiliares (encoder de visión, router, embeddings) o a una discrepancia de nomenclatura respecto al recuento real. El checkpoint ocupa 32,3 GB en el repositorio y está pensado para inferencia local en Macs con chip de la serie M.

Su relevancia actual radica en que demuestra una técnica práctica de cuantización selectiva: en lugar de bajar todo el modelo a 4 bits, se preservan en mayor precisión las capas más sensibles (las hyper-connections), logrando una mejora medible de fidelidad respecto al BF16 original con un coste de apenas 163 MiB adicionales. Es un ejemplo útil para quienes despliegan modelos multimodales grandes en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections (qwen4_moe) |
| Parámetros totales | 55.964.571.376 (según safetensors); nombre comercial 35B-A3B |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (mayoría de pesos) y 8 bits (162 proyecciones de hyper-connection, grupo 64 afín); encoder de visión y router en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con hyper-connections, una variante de conexiones residuales que permite mayor profundidad efectiva y mejor flujo de gradientes. El checkpoint aquí descrito no entrena pesos nuevos: es una conversión de cuantización sobre el modelo original. La receta parte de dos fuentes, el checkpoint BF16 original de Qwen (revisión 849378c8db0d4537b7c6731738147378729d8920) y el checkpoint comunitario MLX de 4 bits (revisión 8f55c0174eea7d6ee46ccaefdc1b59b219800209), y sustituye 162 tensores de hyper-connection por versiones de 8 bits con cuantización afín de grupo 64.

La innovación técnica es la cuantización de precisión mixta selectiva: se mantienen en 4 bits los pesos menos sensibles y se elevan a 8 bits las proyecciones de hyper-connection, que por su función en el flujo residual concentran gran parte del error de cuantización. El repositorio incluye `quantization_recipe.json`, que documenta ambas revisiones de origen y cada tensor reemplazado, y `SHA256SUMS` con los hashes de los ficheros, lo que permite reproducir el checkpoint. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes: el pipeline es image-text-to-text y el encoder de visión se mantiene en BF16.
- Razonamiento (reasoning): la model card indica que superó las comprobaciones nativas de razonamiento.
- Tool calling / function calling: verificado en las pruebas del autor.
- Streaming de tokens: verificado.
- Recuperación en contexto largo: obtuvo los tres marcadores en un prompt de 30.665 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint está empaquetado para Mere en Apple Silicon, de modo que un desarrollador puede lanzar un chat multimodal sin GPU dedicada, usando `mere.run text chat` con el modelo descargado en local.
- Análisis de imágenes con contexto largo: al aceptar prompts de más de 30.000 tokens y mantener el encoder de visión en BF16, sirve para tareas de documentación visual, como resumir capturas de pantalla o diagramas junto a texto explicativo extenso.
- Automatización de agentes con tool calling: las comprobaciones de llamada a herramientas pasan, lo que permite integrarlo en flujos de agente que consultan APIs o ejecutan funciones en local.
- Prototipado de pipelines multimodales en investigación: la receta de cuantización reproducible y los hashes permiten replicar experimentos de fidelidad de cuantización sobre el mismo checkpoint.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia de precisión mixta frente al checkpoint comunitario de 4 bits, con métricas de divergencia KL y acuerdo de token superior.
- Generación de código y razonamiento asistido en local: aunque no hay benchmarks publicados, el modelo base es de propósito general y el checkpoint conserva las capacidades de razonamiento verificadas por el autor.

## Benchmarks y rendimiento

| Métrica | 4 bits comunitario | Mixto 4 y 8 bits |
|---|---:|---:|
| Divergencia KL respecto a BF16 (nats, menor es mejor) | 0,582 | 0,158 |
| Acuerdo de token superior con BF16 | 68,2% | 80,9% |
| Pruebas Mere Fused Lite superadas | 41/48 | 41/48 |
| Decodificación en contexto corto (tokens/s) | 78,6–79,0 | 77,8 |

Las puntuaciones de fidelidad comparan distribuciones completas de siguiente token frente al checkpoint BF16 original de Qwen en 878 posiciones de token de cinco pasajes de texto cortos. Los resultados de decodificación son medianas de seis ensayos de 64 tokens en un Apple M5 Max. El autor advierte que el resultado de KL describe fidelidad en texto corto sobre ese panel concreto.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 32,3 GB, por lo que se necesita un Mac con al menos 36-48 GB de memoria unificada para cargar el modelo con margen para el contexto y el encoder de visión.
- GPU recomendadas: Apple Silicon de gama alta; las pruebas se realizaron en un Apple M5 Max. No hay datos de despliegue en A100, H100 o RTX 4090, ya que el formato es MLX y no CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; no está pensado para GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: Mere (herramienta del autor, con soporte nativo de Qwen4 documentado en el PR #684); al ser safetensors MLX, requiere el stack de MLX en lugar de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 77,8 tokens/s en decodificación de contexto corto en Apple M5 Max según el autor; no hay datos de latencia de prefill ni de throughput con contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-HC8 (este) | 55,96B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (BF16 original) | 35B-A3B según nombre | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-4bit (mlx-community) | 35B-A3B según nombre | no disponible | Apache 2.0 | Hugging Face, formato MLX |

Frente al checkpoint comunitario de 4 bits, este modelo mejora la divergencia KL de 0,582 a 0,158 y el acuerdo de token del 68,2% al 80,9%, con una caída de velocidad mínima (de 78,6–79,0 a 77,8 tokens/s) y un coste de unos 163 MiB adicionales. Frente al BF16 original es una aproximación cuantizada, no equivalente. No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint cuantizado: no reproduce exactamente el comportamiento del BF16 original; la divergencia KL de 0,158 nats indica que las distribuciones no son idénticas.
- Las métricas de fidelidad se basan en un panel reducido de cinco pasajes cortos y 878 posiciones de token; no caracterizan el comportamiento en contexto largo ni en tareas de razonamiento complejo.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento multilingüe.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones específicas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del checkpoint comunitario del que deriva.
- Dependencia del ecosistema MLX y de la herramienta Mere: no es desplegable directamente en vLLM, llama.cpp, Ollama o TGI sin conversión adicional.
- El recuento de parámetros de los safetensors (55,96B) no coincide con la nomenclatura comercial 35B-A3B; conviene validar el uso real de memoria antes de dimensionar hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/Qwen4-35B-A3B-MLX-HC8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Checkpoint MLX comunitario: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit/tree/8f55c0174eea7d6ee46ccaefdc1b59b219800209
- Soporte nativo de Qwen4 en Mere (PR #684): https://github.com/sawfwair/mere-run/pull/684
