# TheFireHacker/bubblspace-moe0.9b-a0.2b-training-states

## Resumen
BubblSpace MoE-0.9B-A0.2B es un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por TheFireHacker, con aproximadamente 0,9 mil millones de par\u00e1metros totales y 0,2 mil millones activos por token. El repositorio documentado aqu\u00ed no contiene los pesos de inferencia, sino el conjunto completo de estados de entrenamiento (checkpoints con pesos, estado del optimizador, schedulers, contador de pasos y estado RNG) que permiten reanudar o ramificar el entrenamiento de forma exacta.

El modelo se entren\u00f3 en cuatro fases secuenciales que suman aproximadamente 40 mil millones de tokens: preentrenamiento en ingl\u00e9s con FineWeb-Edu (10B tokens en Fase 1), ampliaci\u00f3n con datos de c\u00f3digo, tool calls y binding (hasta 22B tokens en Fase 2), una fase intermedia de conocimiento y relaciones (hasta 38B tokens en Fase 2.5a) y una extensi\u00f3n de contexto a 16k tokens (Fase 2.5b). Posteriormente se aplic\u00f3 SFT (Fase 3) y RL con GRPO (Fase 4).

Su relevancia radica en que expone p\u00fablicamente el estado interno del entrenamiento, algo poco com\u00fan, lo que permite reproducir, auditar o ramificar el proceso de entrenamiento. Para inferencia debe usarse el repositorio de pesos separado, de aproximadamente 3,7 GB.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Par\u00e1metros totales | 0,9B (aproximado, seg\u00fan nombre del modelo) |
| Par\u00e1metros activos | 0,2B (aproximado, seg\u00fan nombre del modelo) |
| Longitud de contexto | 16k tokens (Fase 2.5b en adelante) |
| Tipos de cuantizaci\u00f3n | no disponible |
| Idiomas soportados | Ingl\u00e9s (Fase 1, FineWeb-Edu); no disponibles para el resto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints de entrenamiento con estado del optimizador) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura mixture-of-experts con 0,9B par\u00e1metros totales y 0,2B activos. El entrenamiento se organiza en fases con checkpoints nombrados seg\u00fan el esquema `<fase>-step<N>-tokens<X>B`, donde cada paso procesa 524.288 tokens. La Fase 1 (10B tokens, FineWeb-Edu, solo ingl\u00e9s) us\u00f3 warmup y decaimiento coseno; la Fase 2 (hasta 22B tokens) incorpor\u00f3 datos de c\u00f3digo, tool calls y binding; la Fase 2.5a (hasta 38B tokens) a\u00f1adi\u00f3 conocimiento, relaciones y c\u00f3digo nuevo; y la Fase 2.5b extendi\u00f3 el contexto a 16k tokens.

El optimizador combina Muon (momentum) y AdamW (momentos), y los checkpoints incluyen el estado completo del optimizador, los schedulers de learning rate, el contador de pasos y el estado RNG. La Fase 3 consisti\u00f3 en SFT en dos ejecuciones (run 01 y run 02b, esta \u00faltima con datos de rechazo rebalanceados) y la Fase 4 aplic\u00f3 RL con GRPO, partiendo del checkpoint final de la Fase 3 run 02b.

## Capacidades
- Generaci\u00f3n de texto en ingl\u00e9s (idioma principal de entrenamiento).
- Razonamiento y conocimiento general adquirido en las fases de preentrenamiento y conocimiento.
- Generaci\u00f3n de c\u00f3digo, incorporado expl\u00edcitamente en Fase 2 y ampliado en Fase 2.5a.
- Soporte de tool calls / function calling, seg\u00fan los datos de Fase 2.
- Capacidad de reanudar o ramificar entrenamiento de forma exacta gracias a los estados completos incluidos.
- Contexto de hasta 16k tokens en los checkpoints de Fase 2.5b en adelante.
- Ajuste con SFT y RL (GRPO) en las fases finales.
- Capacidades multiling\u00fces: no disponibles m\u00e1s all\u00e1 del ingl\u00e9s documentado.
- Capacidades de visi\u00f3n o audio: no disponibles.

## Casos de uso
- Reanudaci\u00f3n exacta de entrenamiento: cargar un checkpoint con pesos, estado de Muon y AdamW, scheduler y RNG permite continuar el entrenamiento sin p\u00e9rdida de reproducibilidad, algo \u00fatil en entornos de investigaci\u00f3n con interrupciones frecuentes.
- Ramificaci\u00f3n de experimentos: desde el checkpoint `phase2-step19000-tokens20B` se puede lanzar un anneal alternativo y comparar curvas de aprendizaje frente al annealing original.
- Auditor\u00eda de reproducibilidad: los estados completos permiten verificar que un entrenamiento publicado es reproducible paso a paso, incluyendo el estado aleatorio.
- Estudio de din\u00e1mica de optimizadores: al incluir momentos de Muon y AdamW, se pueden analizar trayectorias de actualizaci\u00f3n y comparar comportamientos entre fases.
- An\u00e1lisis de fases de SFT y RL: los checkpoints de Fase 3 (run 01 y run 02b) y Fase 4 (RL v1 con GRPO) permiten estudiar el efecto del rebalanceo de datos de rechazo y del RL sobre el modelo base.
- Investigaci\u00f3n sobre modelos MoE peque\u00f1os: con 0,9B totales y 0,2B activos, sirve como banco de pruebas para estudiar enrutamiento de expertos y eficiencia en modelos compactos.
- Docencia y formaci\u00f3n: el conjunto de checkpoints intermedios con estados completos es material did\u00e1ctico para explicar el ciclo de vida de un entrenamiento moderno (preentrenamiento, SFT, RL).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informaci\u00f3n disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible en la informaci\u00f3n proporcionada; el repositorio de pesos de inferencia ocupa aproximadamente 3,7 GB, lo que sugiere que cabe en GPUs de consumo con cuantizaci\u00f3n o en FP16/BF16 en GPUs de gama media, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma expl\u00edcita; el tama\u00f1o de pesos de inferencia (3,7 GB) es compatible con GPUs de consumo t\u00edpicas, pero no se detalla.
- Opciones de despliegue: no disponible; el repositorio es de estados de entrenamiento, no de inferencia.
- Latencia y throughput: no disponibles.
- Nota: este repositorio ocupa 146 GB e incluye estado del optimizador; no est\u00e1 pensado para inferencia.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informaci\u00f3n proporcionada. Como referencia estructural, el propio autor cita el esquema de nombres de checkpoints de OLMo, pero no se aportan comparativas de rendimiento.

| Modelo | Par\u00e1metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BubblSpace MoE-0.9B-A0.2B | 0,9B totales / 0,2B activos | 16k | Apache 2.0 | Pesos de inferencia y estados de entrenamiento en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Este repositorio contiene estados de entrenamiento, no un modelo listo para inferencia; para uso pr\u00e1ctico debe emplearse el repositorio de pesos separado.
- El tama\u00f1o del repositorio (146 GB) y la inclusi\u00f3n de estado del optimizador lo hacen inadecuado para despliegue en producci\u00f3n.
- Idioma: el preentrenamiento documentado es solo en ingl\u00e9s; el rendimiento en otros idiomas no est\u00e1 garantizado.
- Riesgo de alucinaci\u00f3n: no evaluado en la informaci\u00f3n disponible; modelos de este tama\u00f1o suelen presentar alucinaciones frecuentes.
- Sesgos conocidos: no documentados.
- La Fase 3 run 01 present\u00f3 sobre-rechazo de comandos inofensivos, seg\u00fan la model card; la run 02b rebalance\u00f3 los datos de rechazo, pero no se detallan resultados.
- Licencia Apache 2.0: permite uso comercial, pero no se aportan garant\u00edas de calidad ni evaluaciones de seguridad.
- No hay datos de benchmarks, latencia ni requisitos de hardware verificados.

## Enlaces
- Repositorio de estados de entrenamiento: https://huggingface.co/TheFireHacker/bubblspace-moe0.9b-a0.2b-training-states
- Repositorio de pesos de inferencia: https://huggingface.co/TheFireHacker/bubblspace-moe0.9b-a0.2b
- C\u00f3digo, configuraciones y recetas de datos: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B
- Configuraci\u00f3n base: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/configs/base.yaml
- Configuraci\u00f3n Fase 2: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/configs/phase2.yaml
- Configuraci\u00f3n Fase 2.5a: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/configs/phase25a.yaml
- Configuraci\u00f3n Fase 2.5b: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/configs/phase25b.yaml
- Configuraci\u00f3n Fase 3: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/configs/phase3.yaml
- Configuraci\u00f3n Fase 3 run 02b: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/configs/phase3_run02b.yaml
