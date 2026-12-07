# tjwjdgns011119/seal-6comp-full-range-d9-targets27

## Resumen

SEAL 6-component Full-range D9 targets27 es un paquete de pesos publicado en Hugging Face por el usuario tjwjdgns011119 bajo la etiqueta `circuit-design`. No se trata de un modelo de lenguaje generativo, sino de un conjunto de 12 checkpoints (redes de tipo graph transformer) entrenados para una tarea de diseño de circuitos: predecir utilidad y error de pérdida en grafos de componentes. El paquete agrupa dos familias de redes (LossNet y TaskNet) con tres variantes de semilla (11, 22 y 33) y dos variantes funcionales por familia (gamma/efficiency en LossNet; mse/seal en TaskNet).

La relevancia del artefacto es acotada: se publica como material reproducible de un trabajo de investigación (referido como "SEAL paper") y requiere el checkout del código `seal_paper` y `seal_single_duty` para cargar los pesos. El repositorio pesa 0.0 GB según los metadatos, no tiene descargas ni likes, y no declara licencia, idiomas ni pipeline. La model card documenta las épocas seleccionadas y las métricas de validación de cada checkpoint, lo que permite reproducir la selección de modelos.

Arquitectónicamente se describe como graph transformer (etiqueta `graph-transformer`), con atención de bucle habilitada en inferencia y una salida sigmoide que produce un duty en [0, 1]. No hay información sobre número de parámetros, longitud de contexto ni composición del dataset de entrenamiento. El valor del paquete es, por tanto, como artefacto de investigación reproducible más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (GTN, segun el codigo de carga `build_physical_gtn`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre grafos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint.pt original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors y checkpoint.pt (PyTorch) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Numero de checkpoints | 12 (LossNet y TaskNet x 3 semillas x 2 variantes) |
| Tarea | Prediccion de utilidad y MSE en grafos de circuitos de 6 componentes |
| Entrada | Grafos (via `collate_graphs`) |
| Salida | Duty en [0, 1] mediante sigmoide (TaskNet) |

## Arquitectura y entrenamiento

El paquete contiene dos tipos de red. Las LossNet (variantes gamma y efficiency) se entrenan para minimizar el MSE de validación por grupo balanceado (`balanced_group_mse`), con valores entre 0.037 y 0.047 segun semilla y variante. Las TaskNet (variantes mse y seal) se entrenan para maximizar la utilidad predicha media por grupo (`validation_group_predicted_utility`), con valores entre 0.238 y 0.267. La variante `seal` supera a `mse` en las tres semillas (0.259 frente a 0.251 en semilla 11; 0.267 frente a 0.260 en semilla 22; 0.262 frente a 0.239 en semilla 33).

La arquitectura es un graph transformer con atención de bucle habilitada en inferencia. La model card indica que `collate_graphs` divide el objetivo gamma crudo del TaskNet entre 3, y que el TaskNet aplica una sigmoide para producir un duty en [0, 1]. El entrenamiento se realizó sobre un espacio de circuitos de 6 componentes en rango completo ("full-range") y con 27 objetivos ("targets27"). No se especifica el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; tampoco se detalla la innovación técnica más allá de la atención de bucle y el esquema de normalización del objetivo.

Cada directorio de modelo incluye `checkpoint.pt` (linaje de entrenamiento con rutas locales), `model.safetensors` equivalente y `metadata.json`. El paquete se indexa con `bundle.json` y verifica integridad con `SHA256SUMS`.

## Capacidades

- Predicción de utilidad por grupo en grafos de circuitos de 6 componentes (TaskNet).
- Predicción de MSE de validación por grupo balanceado (LossNet).
- Carga de pesos en PyTorch mediante `safetensors.torch.load_file` con `strict=True`.
- Soporte de atención de bucle durante la inferencia.
- Producción de un duty continuo en [0, 1] mediante activación sigmoide.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de resultados de investigación: cargar los 12 checkpoints con el checkout de `seal_paper` y `seal_single_duty` para verificar las métricas de validación reportadas (MSE balanceado y utilidad predicha) en las tres semillas.
- Selección de checkpoint para experimentos posteriores: `bundle.json` y `SHA256SUMS` permiten identificar y verificar el checkpoint con mejor métrica por familia y semilla (por ejemplo, TaskNet seal semilla 22 con utilidad 0.266832).
- Evaluación de estrategias de pérdida: comparar LossNet gamma frente a efficiency y TaskNet mse frente a seal sobre el mismo conjunto de grafos para aislar el efecto de cada esquema de entrenamiento.
- Estudio de robustez entre semillas: las tres semillas permiten medir la varianza de la utilidad predicha (0.239 a 0.267) y del MSE (0.037 a 0.047) en la tarea de diseño de circuitos.
- Integración en un pipeline de diseño asistido por ML: usar el TaskNet para puntuar candidatos de circuitos de 6 componentes antes de una validación física o de simulación.
- Auditoría de artefactos de investigación: comprobar la integridad de los pesos empaquetados y la coherencia entre `checkpoint.pt` y `model.safetensors` en entornos de revisión por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de validación por checkpoint:

| Red | Semilla | Variante | Epoca | Metrica | Valor |
|---|---:|---|---:|---|---:|
| lossnet | 11 | gamma | 680 | balanced_group_mse | 0.0481373 |
| lossnet | 11 | efficiency | 640 | balanced_group_mse | 0.0370883 |
| tasknet | 11 | mse | 2560 | validation_group_predicted_utility | 0.251198 |
| tasknet | 11 | seal | 1550 | validation_group_predicted_utility | 0.259128 |
| lossnet | 22 | gamma | 670 | balanced_group_mse | 0.0395455 |
| lossnet | 22 | efficiency | 550 | balanced_group_mse | 0.0469522 |
| tasknet | 22 | mse | 1960 | validation_group_predicted_utility | 0.260497 |
| tasknet | 22 | seal | 820 | validation_group_predicted_utility | 0.266832 |
| lossnet | 33 | gamma | 650 | balanced_group_mse | 0.0381717 |
| lossnet | 33 | efficiency | 690 | balanced_group_mse | 0.0417097 |
| tasknet | 33 | mse | 3440 | validation_group_predicted_utility | 0.238579 |
| tasknet | 33 | seal | 3970 | validation_group_predicted_utility | 0.261511 |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo figura como 0.0 GB y no se declara el número de parámetros, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible. Al ser un graph transformer de investigación, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa en PyTorch con `safetensors.torch.load_file` y el código `seal_paper`/`seal_single_duty`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; el paquete es un artefacto de investigación específico de un paper (SEAL) sin alternativas públicas identificadas en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier uso en producción.
- Dependencia de código externo: los pesos solo se cargan con el checkout de `seal_paper` y `seal_single_duty` instalado; sin ese código, los safetensors no son utilizables de forma directa.
- Repositorio sin tracción: 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia de validación por terceros.
- Tamaño de repo reportado como 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que el tamaño no se ha calculado; conviene verificar antes de descargar.
- Dominio muy acotado: circuitos de 6 componentes y 27 objetivos; no generaliza a otros tamaños de circuito sin reentrenamiento.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de predicciones de utilidad poco calibradas fuera de la distribución de validación.
- El `checkpoint.pt` original contiene rutas locales del entorno de entrenamiento, lo que puede filtrar información del autor.
- No hay información sobre sesgos, idiomas ni limitaciones de contexto porque el modelo no opera sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/tjwjdgns011119/seal-6comp-full-range-d9-targets27
- Paper SEAL: no disponible en la informacion proporcionada
- Repositorio `seal_paper`: no disponible en la informacion proporcionada
- Repositorio `seal_single_duty`: no disponible en la informacion proporcionada
- Demo: no disponible
