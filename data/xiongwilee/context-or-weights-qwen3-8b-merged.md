# xiongwilee/context-or-weights-qwen3-8b-merged

## Resumen

`context-or-weights-qwen3-8b-merged` es un ajuste fino de Qwen3-8B, publicado por el usuario xiongwilee, que incorpora un adaptador LoRA ya fusionado en los pesos en bf16. El modelo se entrena para una tarea concreta: ejecutar tareas de agente con uso de herramientas (tool use) siguiendo reglas de negocio que se proporcionan en el propio prompt, mediante un protocolo JSON de herramientas y un system prompt específicos. El proyecto forma parte del estudio *Context, Weights, or Both? How Fine-Tuned Tool Agents Handle Unseen Business Rules*.

La propuesta es relevante para quienes investigan la interacción entre el conocimiento parametrizado en los pesos y la información aportada en contexto: el modelo aprende a localizar un registro, leer la regla en un manual incluido en el prompt, aplicarla y escribir únicamente cuando el usuario ha dado su consentimiento. Las tareas son sintéticas, en chino, y abarcan tres dominios: asistente de compras, asistente de aprendizaje y tareas pequeñas de programación.

El modelo se basa en Qwen3-8B (revisión base `b968826d9c46dd6066d109eabc6255188de91218`), conserva la licencia Apache 2.0 y se distribuye como pesos completos fusionados que se cargan como cualquier modelo Qwen3. Los resultados publicados por el autor muestran una mejora sustancial en reglas vistas durante el entrenamiento (94,1% frente a 29,9% del modelo sin entrenar), pero solo un 52,1% en reglas nunca vistas, por lo que el autor advierte explícitamente que no debe usarse sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-8B (base), con adaptador LoRA fusionado en los pesos |
| Parametros totales | 8B (tamaño nominal del modelo base Qwen3-8B; recuento no verificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; la model card no especifica el valor usado en entrenamiento) |
| Tipos de cuantizacion | El repo publica bf16 fusionado; existe una variante MLX 4-bit publicada aparte |
| Idiomas soportados | Chino (`zh`); otros idiomas no fueron probados |
| Licencia | Apache 2.0 (siguiendo Qwen3-8B) |
| Formato de pesos | Safetensors (bf16, LoRA fusionado); variante MLX 4-bit disponible en otro repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B y le aplica un ajuste fino con LoRA de rango 16 y escala 20 sobre 7 proyecciones en las 36 capas del transformer. El entrenamiento usó 300 episodios sintéticos por dominio (900 en total), con reglas constantes y el manual de reglas incluido en el prompt. Se entrenó con un learning rate de 1e-5, tamaño de batch 4, 2 épocas (450 pasos) y la pérdida calculada únicamente sobre los tokens generados por el modelo. El entrenamiento se realizó con MLX sobre un Apple M5 Pro.

Los datos de entrenamiento son episodios sintéticos generados por un asistente de IA, sin verificación humana registrada de las tareas muestreadas. El modelo espera el protocolo JSON de herramientas y el system prompt empleados en el entrenamiento (definidos en `bank/env.py` y `bank/arms.py` del repositorio del proyecto) y opera en modo sin razonamiento (non-thinking mode). La fusión a bf16 puede introducir diferencias menores en las salidas respecto a la versión LoRA; el autor verificó que la versión fusionada resuelve un 52,6% de las 192 tareas con reglas no vistas, frente al 52,1% de la LoRA original, con el mismo resultado en 185 de 192 tareas.

## Capacidades

- Generación de texto con uso de herramientas (tool calling) mediante un protocolo JSON específico.
- Localización de registros y consulta de datos dentro de un entorno simulado de herramientas.
- Lectura y aplicación de reglas de negocio incluidas en el prompt (manual en contexto).
- Ejecución de acciones de escritura condicionadas al consentimiento del usuario.
- Razonamiento multi-paso dentro de una tarea de agente (consultar, decidir, actuar).
- Tareas sintéticas en chino en tres dominios: asistente de compras, asistente de aprendizaje y pequeñas tareas de programación.
- No se ha documentado soporte de visión, audio ni modo de razonamiento (think); el entrenamiento se hizo en modo non-thinking.

## Casos de uso

- Investigación sobre integración de reglas en pesos frente a contexto: el modelo sirve como punto de comparación entre un agente afinado y el mismo modelo sin entrenar con el manual en prompt, útil para estudiar la generalización a reglas no vistas.
- Asistente de compras con reglas de negocio: el modelo consulta un registro del artículo y aplica reglas de devolución o descuento descritas en el prompt, aunque solo con supervisión dado su 57,8% de acierto en reglas no vistas del dominio de compras.
- Asistente de aprendizaje: aplicación de reglas de progresión o corrección definidas en el manual en contexto; el dominio presenta el rendimiento más bajo de los tres (43,8% en reglas no vistas).
- Tareas de programación asistida de pequeño alcance: el modelo resuelve el 54,7% de las tareas de programación con reglas nuevas, adecuado para experimentos controlados más que para producción.
- Evaluación de agentes con consentimiento en escrituras: el modelo no realizó escrituras sin consentimiento en las tareas con reglas no vistas (frente al 8,3% del modelo sin entrenar), lo que lo hace útil para estudiar salvaguardas de acciones.
- Base para reproducir el experimento completo del paper: al publicarse también la LoRA y la variante MLX 4-bit, permite replicar resultados y comparar formatos dentro del mismo estudio.
- Exploración de agentes sobre reglas versionadas: el resultado del 92,4% cuando cambia el contenido de las reglas conocidas sugiere utilidad experimental para escenarios de manuales que se actualizan, siempre que el protocolo de herramientas sea el de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta configuración (medidos con la LoRA sobre pesos bf16, salvo la comprobación de la versión fusionada indicada):

| Test | Qwen3-8B sin entrenar | Este modelo |
|---|---|---|
| Reglas nunca vistas en entrenamiento (192 tareas) | 23,4% | 52,1% (52,6% en la versión fusionada) |
| Reglas de entrenamiento sin cambios (288 tareas) | 29,9% | 94,1% |
| Reglas de entrenamiento con contenido cambiado y manual nuevo (288 tareas) | 28,5% | 92,4% |

Desglose por dominio en reglas no vistas: compras 57,8%, aprendizaje 43,8%, programación 54,7%. Cinco semillas de entrenamiento de esta configuración obtuvieron entre 45,8% y 58,9% (media 53,0%); la semilla publicada (1001) se nombró antes de ejecutar los tests.

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 16 GB de pesos más memoria de contexto y activaciones; el repo ocupa 16,4 GB en total.
- La variante MLX 4-bit publicada aparte reduce el requisito de memoria a una fracción, aunque no se especifica el valor exacto.
- GPU recomendadas: no hay recomendaciones publicadas; por tamaño, modelas de 16 GB o más en bf16 (por ejemplo A100 40/80 GB, H100, o GPUs de consumo con ≥16 GB).
- Entrenamiento realizado en hardware Apple (un M5 Pro con MLX), no en GPU.
- Opciones de despliegue: se indica compatibilidad con `transformers` y text-generation-inference (etiqueta `endpoints_compatible`); no se documentan pruebas con vLLM, llama.cpp, Ollama ni TGI más allá de las etiquetas del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| context-or-weights-qwen3-8b-merged | 8B | no disponible | 52,1% reglas no vistas; 94,1% reglas vistas | Apache 2.0 | Hugging Face (repo del autor) |
| Qwen3-8B (base, sin entrenar) | 8B | no disponible | 23,4% reglas no vistas; 29,9% reglas vistas | Apache 2.0 | Hugging Face (Qwen) |
| context-or-weights-qwen3-8b-lora | 8B + LoRA | no disponible | 52,1% reglas no vistas | Apache 2.0 | Hugging Face (repo del autor) |
| context-or-weights-qwen3-8b-mlx-4bit | 8B (4 bits) | no disponible | No disponible | Apache 2.0 | Hugging Face (repo del autor) |

No se dispone de comparaciones con otros agentes de tool use de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Falla casi la mitad de las tareas con reglas nuevas (47,9%); el autor recomienda explícitamente no usarlo sin supervisión.
- Escribe contenido incorrecto con más frecuencia que el modelo sin entrenar en reglas no vistas (16,1% de las tareas frente a 9,9%), en parte porque escribe más a menudo.
- La mayoría de los errores restantes corresponden a reglas aplicadas o calculadas incorrectamente.
- La capacidad general del modelo tras el entrenamiento no se ha medido; puede ser peor que el modelo base fuera de estas tareas.
- Requiere el protocolo JSON de herramientas y el system prompt exactos del entrenamiento (`bank/env.py` y `bank/arms.py`) y funciona en modo non-thinking; no se probaron otras herramientas, idiomas ni documentos de políticas largos.
- Las tareas de entrenamiento fueron generadas por un asistente de IA y no hay verificación humana registrada de las muestras revisadas.
- El idioma probado es únicamente chino.
- La fusión a bf16 puede producir diferencias ligeras frente a la LoRA (un 52,6% frente a un 52,1% en reglas no vistas).
- Licencia Apache 2.0 heredada de Qwen3-8B; el uso comercial está permitido por la licencia, pero las limitaciones de rendimiento lo desaconsejan en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-merged
- Variante LoRA: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-lora
- Variante MLX 4-bit: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto (privado en el momento de la última actualización): https://github.com/xiongwilee/context-or-weights
- Contacto: xiongwilee@foxmail.com
