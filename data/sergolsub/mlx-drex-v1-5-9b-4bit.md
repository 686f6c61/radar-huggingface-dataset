# sergolsub/mlx-drex-v1.5-9B-4bit

## Resumen

sergolsub/mlx-drex-v1.5-9B-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo nace-ai/drex-v1.5, publicada por el usuario sergolsub. No se trata de un modelo nuevo ni de un fine-tuning: es una derivación de los pesos originales (bf16) pensada exclusivamente para inferencia en Apple Silicon mediante la librería `mlx_lm`. El modelo base pertenece a la familia `qwen3_5_text` según los tags de Hugging Face, con 8.953.803.264 parámetros totales (aproximadamente 9B).

La relevancia de esta ficha no reside en el modelo en sí, sino en el trabajo de cuantización y en la evaluación publicada: el autor reporta métricas comparativas entre los pesos originales bf16, una conversión a 8 bits y esta conversión a 4 bits, incluyendo divergencia KL sobre probabilidades de decisión, perplejidad de calibración y latencia medida en un Mac mini M4 Pro con 48 GB de memoria unificada. Es un caso poco habitual de transparencia en cuantizaciones derivadas.

El modelo base parece estar orientado a tareas de decisión estructurada (clasificación tipo sí/no, elección entre opciones y puntuación ordinal) más que a generación de texto libre, a juzgar por la API `decide()` documentada y por los ficheros de glue de inferencia (`decision_config.json`, `joint_config.json`, `head.pt`). La licencia es `other`, concretamente la NACE AI OPEN RAIL-M LICENSE (MODIFIED), heredada del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia `qwen3_5_text` según tags); arquitectura exacta no disponible |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (MLX), derivada de una conversión previa a 8 bits; mismo group size |
| Idiomas soportados | no disponible |
| Licencia | nace-ai-open-rail-m-license-modified (`other`) |
| Formato de pesos | safetensors (layout MLX), 3 shards + `head.pt` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base más allá del tag `qwen3_5_text`, que sugiere una variante de la familia Qwen 3.5 orientada a texto. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: los pesos bf16 originales se convirtieron primero a 8 bits y después se de-cuantizaron y re-cuantizaron a 4 bits afín con el mismo tamaño de grupo, sin reentrenamiento ni cambios de arquitectura.

La innovación técnica destacable no está en el modelo sino en la metodología de evaluación de la cuantización. El autor publica divergencia KL por fila sobre probabilidades de decisión (`output_kl.py`), perplejidad de calibración, y un conjunto de métricas de tarea (accuracy, noul, choice, score) medidas sobre el mismo conjunto de evaluación y la misma máquina para las tres versiones. Además, el repositorio incluye ficheros de glue específicos (`drex_mlx.py`, `decision_config.json`, `joint_config.json`, `head.pt`) que implementan una cabeza de decisión con tres tipos de tarea: `noul` (booleano), `choice` (selección entre criterios) y `score` (puntuación ordinal sobre una lista de criterios).

## Capacidades

- Decisión estructurada booleana (`noul`): responder sí/no a una instrucción sobre un texto de entrada.
- Elección entre opciones (`choice`): seleccionar una categoría de un diccionario de criterios con descripción.
- Puntuación ordinal (`score`): asignar un nivel de una lista ordenada de criterios (por ejemplo, gravedad de un incidente).
- Inferencia en Apple Silicon mediante MLX (`mlx_lm`), con API Python propia (`Drex.decide()`).
- Procesamiento de texto de entrada con instrucciones por tarea; cada cuestión es un objeto independiente.
- Generación de texto libre: no documentada en la model card; no disponible.
- Tool calling / function calling: no documentado; no disponible.
- Soporte de agentes o razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingües: no documentadas; no disponible.
- Modo thinking, visión o audio: no documentados; no disponible.

## Casos de uso

- Triaje de tickets de soporte: usar `choice` para enrutar cada incidencia al equipo adecuado (por ejemplo, facturación frente a envíos) a partir del texto del cliente, con latencia sostenida de aproximadamente 1,75 decisiones cortas por segundo en M4 Pro.
- Detección de intención de reembolso: usar `noul` para decidir si el cliente solicita un reembolso, integrado en un flujo previo a la atención humana.
- Clasificación de gravedad de incidentes: usar `score` para asignar niveles como cosmético, molesto o bloqueante a errores de sistema, útil en pipelines de alertas.
- Enrutamiento de correos internos: `choice` sobre criterios definidos por el equipo (legal, infraestructura, producto) para preclasificar bandejas de entrada.
- Etiquetado semiautomático de datasets: aplicar `decide()` en lote sobre registros para generar etiquetas booleanas o categóricas con criterios auditables y reproducibles.
- Moderación de contenido con criterios explícitos: definir un criterio `noul` por política y ejecutar el modelo localmente en un Mac para evitar enviar datos a la nube.
- Prototipado local en portátiles Apple: validar flujos de decisión sin GPU dedicada, con un pico de memoria residente de 7,32 GB y carga en 3,72 s.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en Mac mini M4 Pro 48 GB con MLX 4 bits frente a las otras versiones del mismo modelo:

| Version | Accuracy | noul | choice | score | PPL | Output KL vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 78,4% | 84,6% | 80,0% | 66,7% | 2,053 | referencia | 17,91 GB | 476 ms |
| 8-bit | 78,4% | 84,6% | 80,0% | 66,7% | 2,068 | 4,69e-04 | 10,47 GB | 431 ms |
| 4-bit (este repo) | 84,1% | 92,3% | 84,0% | 70,8% | 1,978 | 5,28e-02 | 6,5 GB | 1292 ms |

Divergencia KL sobre probabilidades de decisión (nats por fila, 97 filas):

| Par | Media | p95 | Max |
|---|---|---|---|
| original → 8-bit | 4,69e-04 | 2,17e-03 | 4,54e-03 |
| 8-bit → 4-bit | 5,35e-02 | 2,29e-01 | 7,73e-01 |
| original → 4-bit | 5,28e-02 | 2,12e-01 | 8,07e-01 |

Métricas de despliegue en Mac mini M4 Pro 48 GB (MLX 4 bits): tamaño en disco 6,5 GB, tiempo de carga 3,72 s, pico de memoria residente 7,32 GB, latencia mediana de decisión 1292 ms, throughput sostenido 1,75 decisiones cortas por segundo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pico residente medido de 7,32 GB en MLX 4 bits; el tamaño en disco es de 6,5 GB.
- Hardware objetivo: Apple Silicon con MLX (`mlx_lm`). El autor ha validado en Mac mini M4 Pro con 48 GB de memoria unificada.
- Cabe en equipos Apple Silicon consumer con al menos 16 GB de memoria unificada, aunque no se ha validado oficialmente en configuraciones inferiores a 48 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este repositorio, que es específico de MLX; para CUDA habría que usar los pesos originales o la conversión 8 bits si existe en formato compatible.
- Opciones de despliegue: `mlx_lm` con el wrapper `drex_mlx.py` incluido en el repo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 1292 ms por decisión; throughput sostenido de 1,75 decisiones cortas por segundo. Nótese que la versión 4 bits es más lenta que la 8 bits (431 ms) y que la bf16 (476 ms) en la misma máquina.
- Espacio en disco: 6,5 GB para los pesos cuantizados, más el repo completo (README, código, checksums).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/mlx-drex-v1.5-9B-4bit | ~9B | no disponible | MLX 4 bits | NACE AI OPEN RAIL-M modificada | Hugging Face |
| sergolsub/drex-v1.5-9B-MLX-8bit | ~9B | no disponible | MLX 8 bits | NACE AI OPEN RAIL-M modificada | Hugging Face |
| nace-ai/drex-v1.5 (original) | ~9B | no disponible | bf16 safetensors | NACE AI OPEN RAIL-M modificada | Hugging Face |

No se dispone de información sobre modelos de otras familias comparables en la misma tarea de decisión estructurada. La comparación natural es entre las tres versiones del mismo modelo base, cuyos datos de rendimiento se recogen en la sección de benchmarks. La versión 4 bits ocupa un 36% del espacio del original y un 62% del 8 bits, pero es aproximadamente 2,7 veces más lenta que la 8 bits en la máquina de referencia.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una divergencia KL media de 5,28e-02 nats frente al bf16, con p95 de 2,12e-01 y máximo de 8,07e-01; la cola de la distribución puede degradar decisiones individuales.
- Las métricas de calidad publicadas (accuracy 84,1% frente a 78,4% del bf16) se midieron sobre un conjunto de evaluación propio del autor; no son comparables con benchmarks estándar y el conjunto no se detalla.
- La latencia de la versión 4 bits (1292 ms) es notablemente superior a la de 8 bits (431 ms) y bf16 (476 ms) en la misma máquina, lo que puede sorprender a quien espere ganancias de velocidad por cuantización.
- No se ha ejecutado auditoría de KL a nivel de peso por tensor en este repositorio, según indica el propio autor.
- Licencia `other` con nombre `nace-ai-open-rail-m-license-modified`: es una licencia tipo RAIL-M modificada, con posibles restricciones de uso; en caso de conflicto prevalece la licencia del repositorio upstream. Es imprescindible revisar el fichero `LICENSE` antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza comportamiento correcto fuera del idioma de entrenamiento del modelo base.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta sin verificarla en `config.json`.
- Riesgo de alucinación no evaluado en la información disponible; el modelo está orientado a decisiones acotadas, no a generación abierta.
- Compatibilidad limitada a MLX y Apple Silicon; no hay pesos GGUF ni integración con vLLM, TGI o llama.cpp en este repositorio.
- El repositorio incluye código Python (`code/kev/*.py`, `drex_mlx.py`) que se ejecuta en local; conviene auditar el código antes de ejecutarlo en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-drex-v1.5-9B-4bit
- Modelo base (upstream): https://huggingface.co/nace-ai/drex-v1.5
- Conversión 8 bits del mismo autor: https://huggingface.co/sergolsub/drex-v1.5-9B-MLX-8bit
- Licencia: fichero `LICENSE` del repositorio (12.046 B, SHA-256 `3ee4dcae9750be4be007654b3ce3ea551743b1fb39b9a4bae280db94e1b2e3e9`)
- Documentación de MLX: no disponible en la información proporcionada
