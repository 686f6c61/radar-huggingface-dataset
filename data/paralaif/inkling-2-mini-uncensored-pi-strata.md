# paralaif/Inkling-2-Mini-Uncensored-pi-Strata

## Resumen

Inkling-2-Mini Uncensored + pi adapter (effort high) es una fusión de pesos publicada por el usuario paralaif sobre el modelo multimodal Inkling-2-Mini en su variante sin censura. El resultado combina el modelo base abliterado de RX5950XT con un adaptador LoRA entrenado por harness-hub mediante aprendizaje por refuerzo (TRL AsyncGRPO) para que el modelo funcione como motor del agente de programación pi con nivel de razonamiento alto. El objetivo declarado es mejorar la eficiencia del agente en tareas de terminal reduciendo el número de llamadas a herramientas y tokens consumidos.

La particularidad principal es el formato: no se distribuye en safetensors ni GGUF, sino como un fichero `.strata` v1.1 propietario del motor Strata, lo que lo hace incompatible con vLLM, llama.cpp, Ollama y transformers. El repositorio ocupa 15 GB e incluye un módulo de visión de 0,64 GB sin modificar, el tokenizador y la plantilla de chat oficiales. La arquitectura subyacente es un modelo image-text-to-text con mezcla de expertos, un drafter DSpark para decodificación especulativa y 24 capas, según los nombres de tensores descritos en la model card.

La relevancia es acotada: se trata de una publicación de nicho para usuarios del motor Strata en tarjetas de 16 GB, con licencia Apache 2.0 y cero descargas en el momento de la ficha. No aporta innovaciones de arquitectura propias, sino un procedimiento de fusión cuidadoso que preserva el cambio del LoRA en matrices cuantizadas a 8 bits, un detalle técnico poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con mezcla de expertos y drafter DSpark (decodificacion especulativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 98.304 tokens en la configuracion probada (`--max-context 98304`) |
| Tipos de cuantizacion | Q8_ROW (int8 por fila con escala f32 absmax/127) y BF16 en las proyecciones de atencion; fichero `.strata` SQ-15 de 14,35 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.1 (exclusivo del motor Strata); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, un transformer multimodal con mezcla de expertos y 24 capas. El adaptador fusionado es un PEFT LoRA con rango 32 y alpha 64 aplicado únicamente a las proyecciones de atención `wq_du`, `wk_dv`, `wv_dv` y `wo_ud` de las 24 capas, es decir, 96 matrices. El adaptador se entrenó con aprendizaje por refuerzo mediante TRL AsyncGRPO para operar como modelo de fondo del agente pi con esfuerzo de razonamiento alto. Los autores del adaptador reportan una mejora en Terminal-Bench 2.1 del 44,2% al 56,9% con un límite de una hora por tarea, atribuida a la reducción de llamadas a herramientas y tokens, no a una mayor capacidad con tiempo ilimitado.

La fusión tiene un detalle técnico relevante: en las matrices cuantizadas a 8 bits, el cambio del LoRA representa aproximadamente el 0,15% del peso, por debajo de un paso de int8, de modo que sumarlo sobre los valores dequantizados lo eliminaría por completo (medido: 0% superviviente). Por eso el script reconstruye esas matrices desde los pesos completos en precisión original, usando thinkingmachines/Inkling-2-Mini para las matrices no editadas y OpenUncensored/Inkling-2-Mini-Uncensored para las 20 matrices `wo_ud` de las capas 4 a 23 modificadas por el proceso de abliteración. Tras la fusión, el cambio del LoRA está presente al 100% en las matrices de 8 bits y aproximadamente al 70% en las BF16. El resto de bytes (expertos, drafter DSpark, embeddings) son idénticos al fichero de origen.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entrada de imagen y texto (pipeline image-text-to-text) gracias al módulo de visión oficial incluido sin cambios.
- Razonamiento con nivel de esfuerzo configurable: el adaptador está entrenado para esfuerzo `high`; el nivel se selecciona por petición con `reasoning_effort` o como valor por defecto del servidor.
- Uso como agente de programación: diseñado específicamente para el agente pi en tareas de terminal, con énfasis en reducir llamadas a herramientas y consumo de tokens.
- Tool calling y function calling: expuesto mediante la API Chat Completions de Strata, con soporte declarado de `supportsReasoningEffort` y `max_tokens`.
- Razonamiento multi-paso dentro de un bucle de agente, con contexto de hasta 98.304 tokens.
- Variante sin censura: los pesos derivan de un modelo abliterado, orientado a reducir rechazos en contenido que los modelos alineados estándar bloquean.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en terminal: integrado con pi mediante la API Chat Completions de Strata en `http://127.0.0.1:8081/v1`, el modelo ejecuta tareas acotadas en el tiempo con menos llamadas a herramientas, que es exactamente el escenario para el que se entrenó el adaptador.
- Automatización de tareas de CI/CD con límite temporal: al priorizar la eficiencia en tokens y llamadas, encaja en pipelines donde cada paso tiene un presupuesto de tiempo y coste definido.
- Asistencia sobre capturas de pantalla o diagramas: el módulo de visión permite enviar imágenes junto al texto, útil para depurar interfaces o interpretar esquemas técnicos.
- Procesamiento de repositorios y logs largos: la ventana de 98.304 tokens permite cargar ficheros extensos o trazas de error completas en una sola petición.
- Investigación sobre alineación y censura: la variante abliterada sirve para estudiar el comportamiento de modelos sin las capas de rechazo habituales, comparándola con el modelo original.
- Despliegue local en hardware de consumo: con 14,35 GB de pesos y una RTX 5060 Ti de 16 GB más 62 GB de RAM, es viable en una estación de trabajo doméstica sin GPU de datacenter.
- Experimentación con fusión de LoRA en modelos cuantizados: el script `tools/merge_lora_strata.py` y la metodología documentada sirven como referencia para replicar el proceso con otros adaptadores.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Con adaptador pi (effort high) | Condiciones |
|---|---|---|---|
| Terminal-Bench 2.1 | 44,2% | 56,9% | Limite de una hora por tarea, segun los autores del adaptador |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar para esta fusión concreta.

## Requisitos de hardware

- VRAM estimada: 14,35 GB para el fichero principal más 0,64 GB del módulo de visión; el fichero SQ-15 está dimensionado para tarjetas de 16 GB.
- Configuración probada: RTX 5060 Ti de 16 GB con 62 GB de RAM del sistema en Linux, con `--max-context 98304`. Los expertos pueden residir en memoria del sistema.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM para el fichero SQ-15; con menos VRAM no está previsto el funcionamiento según el tamaño del fichero.
- Despliegue: exclusivamente mediante el motor Strata, versión 0.2.20 o posterior (probado con 0.2.22 y motor Inkling 0.1.69) por un fallo conocido de lectura de prompt cuando los expertos están en memoria del sistema. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (pi-Strata) | no disponible | 98.304 tokens | `.strata` | Apache 2.0 | Fusion LoRA para agente pi, solo motor Strata |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | adaptador PEFT | no disponible | Adaptador original con esfuerzo `none`, mismo procedimiento |
| RX5950XT/Inkling-2-Mini-Uncensored-Strata | no disponible | no disponible | `.strata` | no disponible | Modelo base abliterado en formato Strata |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original sin censura ni adaptador |

No se dispone de datos de rendimiento comparables entre estas variantes más allá del resultado de Terminal-Bench 2.1 citado para el adaptador.

## Limitaciones y advertencias

- Formato propietario: el fichero `.strata` solo lo carga el motor Strata; no se puede usar con el ecosistema estándar de inferencia (vLLM, llama.cpp, Ollama, transformers).
- Nivel de razonamiento: el adaptador se entrenó con esfuerzo `high`, pero el valor por defecto de Strata para Inkling es `low`; si no se configura explícitamente, el rendimiento será inferior al reportado.
- API restringida: el adaptador no se entrenó con la API Responses; debe usarse Chat Completions.
- Contenido sin censura: al derivar de un modelo abliterado, puede generar contenido que los modelos alineados rechazan; requiere filtrado propio si se despliega de cara al público.
- Alucinación: no se han publicado evaluaciones de fiabilidad factual para esta fusión; el riesgo es el habitual en modelos de esta familia y no está cuantificado.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento en castellano no está verificado.
- Pérdida de fidelidad en la fusión: aproximadamente el 30% del cambio del LoRA se pierde en las matrices BF16 por el redondeo propio de la fusión en bf16.
- Madurez: cero descargas y cero likes en el momento de la ficha, publicación muy reciente y sin validación independiente.
- Bug conocido del motor: versiones anteriores a Strata 0.2.20 tienen un fallo de lectura de prompt cuando los expertos están en memoria del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-Strata
- Modelo base abliterado: https://huggingface.co/RX5950XT/Inkling-2-Mini-Uncensored-Strata
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Repositorio hermano con adaptador de esfuerzo `none`: https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-preview-Strata
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo sin censura de referencia: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Motor Strata: https://github.com/Niko1221/Strata
- Agente pi: https://github.com/earendil-works/pi
