# oneiron-dev/Ouro-1.4B-VarLoop5Plus-STARS-v1

## Resumen

Ouro-1.4B-VarLoop5Plus-STARS-v1 es un conjunto de adaptadores LoRA de rango 32 publicados por oneiron-dev sobre el modelo base ByteDance/Ouro-1.4B, un transformer con profundidad recurrente (looped transformer) de 1.400 millones de parámetros y 24 capas compartidas. El problema que aborda es concreto: Ouro-1.4B está entrenado para 4 bucles recurrentes, y ejecutarlo con 5, 6 u 8 bucles sin adaptación provoca una deriva de los estados ocultos fuera de la distribución de entrenamiento, degradando tareas de recuperación en contexto largo y matemáticas de primaria.

La release incluye dos adaptadores Apache-2.0 entrenados con las técnicas STARS (self-stabilizing recurrent rollouts), Wait-CS (alineamiento coseno de estados entre pasadas profundas) y Prefix-DMO (supervisión de prefijos monótona en profundidad) sobre el rango T = 3..8. El adaptador primario, activo en todos los bucles T = 1..8, alcanza un 86,42 % de precisión combinada en T = 5, 6 y 8 frente al 35,34 % del modelo sin modificar (+51,08 puntos). El segundo adaptador, opcional, solo se activa a partir de T >= 5 y mantiene el comportamiento bit a bit idéntico al modelo base en T <= 4.

La relevancia de esta release es metodológica: demuestra que el escalado en tiempo de inferencia mediante más bucles recurrentes es viable en un modelo de 1,4B con adaptadores de bajo rango de apenas 0,1 GB, sin reentrenar el backbone y ejecutable en una única GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer), 24 capas compartidas, adaptadores LoRA de rango 32 sobre ByteDance/Ouro-1.4B |
| Parametros totales | 1.400 millones (modelo base Ouro-1.4B); tamano del repo de adaptadores: 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA: `adapter.safetensors` y `t5plus_bitexact/adapter.safetensors`) |

## Arquitectura y entrenamiento

El modelo base ByteDance/Ouro-1.4B es un transformer de 24 capas compartidas que se ejecuta de forma recurrente: cada pasada por las capas compartidas constituye un bucle, y el número de bucles T es un hiperparámetro de inferencia. El modelo original está entrenado para T = 4. Los adaptadores de esta release son LoRA de rango 32 entrenados sobre el backbone congelado (revisión `574fa66cb8bf5abdc979642d01cf2b79b16bfab1` del modelo base) en el rango T = 3..8.

El entrenamiento combina tres componentes: STARS (self-stabilizing recurrent rollouts), que estabiliza las trayectorias recurrentes durante el entrenamiento; Wait-CS, un control de deriva basado en alineamiento coseno de los estados ocultos entre pasadas profundas; y Prefix-DMO, una pérdida de supervisión de prefijos monótona en profundidad. El adaptador primario se aplica en todos los bucles (T = 1..8). El adaptador `t5plus_bitexact/` está condicionado por bucle: se desactiva por completo en T = 1..4 y se activa solo en T >= 5. El autor documenta tres rondas de iteración; la tercera (retrofit de hyper-connections estáticas de 2 streams sobre el backbone congelado) degradó la precisión combinada al 39,51 % y no se publicó.

## Capacidades

- Generación de texto autoregresiva con el pipeline `text-generation` de transformers.
- Razonamiento multi-paso mediante cadenas sintéticas de múltiples saltos (evaluado en MultiHop-120, con hasta un 100 % de precisión en T = 6 y T = 8 con el adaptador primario).
- Recuperación en contexto largo sobre registros clave-valor sintéticos (evaluado en LongCtx-48, con un 68,75 % estable en T = 4, 5, 6 y 8 con el adaptador primario).
- Razonamiento matemático de nivel escolar (evaluado en GSM8K-48, con un 70,83 % constante en T = 5, 6 y 8 con el adaptador primario).
- Escalado en tiempo de inferencia: el número de bucles T es configurable en tiempo de ejecución, permitiendo intercambiar cómputo por precisión.
- Modo de compatibilidad bit a bit: el adaptador `t5plus_bitexact/` reproduce exactamente el modelo base en T <= 4 y solo interviene en T >= 5.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Recuperación de información en contextos largos: el adaptador primario mantiene un 68,75 % de precisión en LongCtx-48 de forma constante desde T = 4 hasta T = 8, mientras el modelo base cae del 56,25 % al 41,67 %. Es adecuado para tareas de lookup sobre documentos extensos donde el modelo base pierde precisión al aumentar la profundidad recurrente.
- Razonamiento multi-salto sobre grafos de entidades: con un 99,72 % de precisión media en T = 5, 6 y 8 en MultiHop-120 (frente al 35,34 % combinado del base), el modelo sirve para responder consultas que requieren encadenar varias relaciones entre entidades.
- Resolución de problemas matemáticos de primaria: con un 70,83 % estable en GSM8K-48 en T = 5, 6 y 8, es utilizable en pipelines de resolución de problemas aritméticos con verificación posterior.
- Investigación sobre escalado en tiempo de inferencia: el par de adaptadores permite comparar experimentalmente el efecto de aumentar T con y sin estabilización, y el adaptador bit-exacto sirve como control que aísla el efecto de los bucles adicionales.
- Despliegue en hardware limitado: al ser adaptadores de 0,1 GB sobre un modelo de 1,4B, el conjunto completo cabe en una única GPU de consumo, lo que facilita la experimentación con profundidad recurrente sin infraestructura de datacenter.
- Evaluación de técnicas de estabilización recurrente: STARS, Wait-CS y Prefix-DMO se documentan con resultados por profundidad y pruebas de McNemar, lo que permite reproducir y comparar estas técnicas en otros backbones recurrentes.
- Integración en pipelines de transformers: el modelo es compatible con la librería transformers y con endpoints, y se ejecuta mediante el script `inference_ouro_varloop5plus.py` incluido en el repositorio.

## Benchmarks y rendimiento

Evaluación determinista con decodificación greedy (una ronda, sin repetición) sobre 216 elementos no vistos: 120 cadenas multi-salto sintéticas (MultiHop-120), 48 registros clave-valor sintéticos (LongCtx-48) y los primeros 48 problemas de GSM8K `test.jsonl` (SHA-256 `3730d312f6e3`). Todos los modelos se ejecutaron bajo el mismo runtime local de profundidad fija en PyTorch puro (`OuroSTARSModel`, sin `early_exit_gate`).

Media combinada en T = 5, 6, 8:

| Variante | Bucles activos | Combinada T = 5, 6, 8 | MultiHop-120 | LongCtx-48 | GSM8K-48 | Bit-exacto en T <= 4 |
|---|---:|---:|---:|---:|---:|---|
| Ouro-1.4B sin modificar | ninguno | 35,34 % | — | — | 38,89 % | baseline |
| Ronda 1 STARS LoRA | 1..8 | 70,37 % | — | — | 43,06 % | no |
| Ronda 2 STARS LoRA limpio | 1..8 | 84,72 % | — | — | — | no |
| Ronda 2 STARS + Wait-CS + Prefix-DMO (primario) | 1..8 | 86,42 % | 99,72 % | 68,75 % | 70,83 % | no |
| Ronda 2 Loop-Gated Wait-CS (`t5plus_bitexact/`) | 5..8 | 74,23 % | — | — | — | si |
| Ronda 3 retrofit de 2 streams (no publicado) | 1..8 | 39,51 % | 17,78 % | 65,28 % | 68,06 % | no |

Precisión por profundidad de bucle:

| Variante | Tarea | T = 4 | T = 5 | T = 6 | T = 8 |
|---|---|---:|---:|---:|---:|
| Ouro-1.4B sin modificar | MultiHop-120 | 21,67 % | 30,00 % | 29,17 % | 26,67 % |
| Primario | MultiHop-120 | 97,50 % | 99,17 % | 100,00 % | 100,00 % |
| Loop-Gated `t5plus_bitexact/` | MultiHop-120 | 21,67 % | 65,00 % | 90,83 % | 95,83 % |
| Ouro-1.4B sin modificar | LongCtx-48 | 56,25 % | 56,25 % | 47,92 % | 41,67 % |
| Primario | LongCtx-48 | 68,75 % | 68,75 % | 68,75 % | 68,75 % |
| Loop-Gated `t5plus_bitexact/` | LongCtx-48 | 56,25 % | 70,83 % | 70,83 % | 64,58 % |
| Ouro-1.4B sin modificar | GSM8K-48 | 43,75 % | 31,25 % | 41,67 % | 43,75 % |
| Primario | GSM8K-48 | 75,00 % | 70,83 % | 70,83 % | 70,83 % |
| Loop-Gated `t5plus_bitexact/` | GSM8K-48 | 43,75 % | 58,33 % | 52,08 % | 56,25 % |

Pruebas de McNemar exactas pareadas en GSM8K-48 del adaptador primario frente al base: p = 0,000311 en T = 5 (31,25 % frente a 70,83 %), p = 0,004344 en T = 6 (41,67 % frente a 70,83 %) y p = 0,004425 en T = 8 (43,75 % frente a 70,83 %). Frente a la ronda 1 en T = 8 (31,25 % frente a 70,83 %), la ganancia pareada es de +39,58 puntos (p = 0,000021).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la documentación. El modelo base tiene 1,4B parámetros y los adaptadores ocupan 0,1 GB; en fp16 el conjunto requiere aproximadamente 3 GB de pesos, y en cuantización de 4 bits alrededor de 1 GB, más la caché KV.
- GPU recomendadas: el autor indica que la inferencia a 5-8 bucles se ejecuta en una única GPU, pero no especifica modelos concretos.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de 1,4B con adaptadores de 0,1 GB; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles, y el runtime propio `inference_ouro_varloop5plus.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de cómputo escala con el número de bucles T, ya que las 24 capas compartidas se ejecutan T veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-VarLoop5Plus-STARS-v1 (esta release) | 1,4B + LoRA rango 32 | No disponible | Adaptadores para escalar bucles recurrentes de 4 a 5-8 | Apache-2.0 | Hugging Face |
| ByteDance/Ouro-1.4B | 1,4B | No disponible | Transformer recurrente de 24 capas compartidas, entrenado a 4 bucles | Apache-2.0 | Hugging Face |
| Ronda 1 STARS LoRA (oneiron-dev) | 1,4B + LoRA rango 32 | No disponible | Primera iteración de estabilización recurrente, sin Wait-CS ni Prefix-DMO | Apache-2.0 | No publicada como release independiente |
| Ronda 3 retrofit de 2 streams (oneiron-dev) | 1,4B + retrofit | No disponible | Hyper-connections estáticas de 2 streams sobre backbone congelado | Apache-2.0 | No publicada (descartada por bajo rendimiento) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se realizó con un runtime local de profundidad fija en PyTorch puro (`OuroSTARSModel`, sin `early_exit_gate`), no con la ruta oficial de early-exit de Hugging Face; los resultados podrían diferir en el pipeline estándar.
- Las pruebas se hicieron con decodificación greedy determinista, una sola ronda y sin repetición, sobre 216 elementos; no hay evaluación con muestreo, temperaturas distintas ni conjuntos de mayor tamaño.
- El adaptador primario no es bit-exacto en T <= 4: modifica el comportamiento también en profundidades bajas. Solo el adaptador `t5plus_bitexact/` preserva el modelo base en T <= 4, a costa de menor precisión en T >= 5 (74,23 % frente a 86,42 %).
- Los benchmarks son en su mayoría sintéticos (MultiHop-120 y LongCtx-48) y GSM8K-48 usa solo los primeros 48 problemas del conjunto de test; no hay datos de MMLU, HumanEval ni evaluaciones multilingües.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni idiomas soportados; el modelo es de generación de texto y hereda las limitaciones del base Ouro-1.4B.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base ByteDance/Ouro-1.4B, también Apache-2.0 según la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la release se creó el 20 de diciembre de 2026; se trata de un artefacto muy reciente y sin validación externa.
- La ronda 3 (retrofit de 2 streams) degradó el rendimiento y no se publicó; no hay evidencia de que otras modificaciones arquitectónicas sobre el backbone congelado funcionen mejor.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ouro-1.4B-VarLoop5Plus-STARS-v1
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Registro de evaluaciones: `HELD-OUT-RUNS.md` (en el repositorio de Hugging Face)
- Guía de ejecución: `COOKBOOK.md` (en el repositorio de Hugging Face)
- Script de inferencia: `inference_ouro_varloop5plus.py` (en el repositorio de Hugging Face)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
