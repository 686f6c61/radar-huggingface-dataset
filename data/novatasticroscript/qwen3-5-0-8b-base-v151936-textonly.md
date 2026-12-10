# NovatasticRoScript/Qwen3.5-0.8B-Base-V151936-TextOnly

## Resumen

Qwen3.5-0.8B-Base-V151936-TextOnly es un checkpoint de inicializacion publicado por el usuario NovatasticRoScript como punto de partida del proyecto Atomight V3 (Stage 1A). Se trata de una version modificada del modelo base Qwen/Qwen3.5-0.8B-Base en la que se han eliminado la torre de vision y la cabeza MTP (multi-token prediction), y se ha remapeado el vocabulario desde los 248.320 slots originales hasta 151.936, de forma que los identificadores de token coincidan con los del tokenizador de Qwen3.

El modelo conserva la arquitectura transformer de la familia Qwen3.5 (tipo `qwen3_5_text`) y los pesos en bf16 con embeddings atados, pero su interes no reside en el rendimiento final sino en la ingenieria del remapeo de vocabulario: el 86,8% de las cadenas de token de Qwen3 tienen un gemelo exacto en el vocabulario de Qwen3.5 y copian directamente su fila de embedding, mientras que el 13,2% restante se inicializa como la media de los embeddings de las piezas BPE que componen la misma cadena.

Es relevante para desarrolladores que quieran reutilizar el tokenizador de Qwen3 (con sus identificadores especiales ya establecidos) sobre los pesos de Qwen3.5, por ejemplo para integrar el modelo en pipelines existentes sin reentrenar el vocabulario desde cero. El checkpoint tiene 653.695.808 parametros reales segun safetensors y un tamano de repositorio de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, tipo `qwen3_5_text` (Qwen3.5) |
| Parametros totales | 653.695.808 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, embeddings atados) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5, cargable mediante `Qwen3_5ForCausalLM.from_pretrained(...)`. Respecto al checkpoint base se han realizado tres modificaciones estructurales: eliminacion de la torre de vision, eliminacion de la cabeza MTP y remapeo del vocabulario de 248.320 a 151.936 entradas. Los pesos se almacenan en bf16 con embeddings atados.

El remapeo se construyo a partir de las cadenas de token obtenidas con `get_vocab()` (nunca con `decode()`). Para cada token de Qwen3: si la cadena exacta existe en el vocabulario de Qwen3.5, se copia la fila de embedding correspondiente (131.608 de 151.669 tokens, el 86,8%); si no existe, la fila se inicializa como la media de los embeddings de Qwen3.5 de las piezas BPE que deletrean la misma cadena (20.061 tokens). Los tokens especiales `<|endoftext|>`, `<|im_start|>` y `<|im_end|>` tienen gemelo exacto, mientras que las etiquetas think se componen a partir de las piezas BPE de `<`, `think` y `>`. Las filas 151.669 a 151.935 son relleno inicializado por media y enmascaradas tanto en la perdida como en el muestreo. Los ficheros de tokenizador se copiaron de Qwen/Qwen3-0.6B, por lo que `tokenizer_config.json` lleva la plantilla de chat de Qwen3 y `eos_token=<|im_end|>`, mientras que la config del modelo usa `<|endoftext|>` como eos/pad segun la convencion de modelo base. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que es un checkpoint de inicializacion sin entrenamiento posterior documentado.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado por instrucciones).
- Razonamiento y generacion de codigo heredados del checkpoint Qwen3.5-0.8B-Base, sin garantia de rendimiento tras el remapeo de vocabulario.
- Compatibilidad con el tokenizador de Qwen3, incluidos los identificadores especiales `<|endoftext|>` (151643), `<|im_start|>` (151644), `<|im_end|>` (151645) y las etiquetas think (151667 y 151668).
- Soporte de la plantilla de chat de Qwen3 a traves de `tokenizer_config.json`.
- Capacidad de servir como punto de partida para fine-tuning con vocabulario reducido.
- No incluye vision (torre eliminada) ni cabeza MTP (eliminada).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inicializacion de fine-tuning con vocabulario Qwen3: el checkpoint permite arrancar un ajuste sobre los pesos de Qwen3.5 manteniendo los identificadores de token de Qwen3, util para reutilizar pipelines de datos y herramientas ya construidos alrededor de ese tokenizador.
- Integracion en pipelines existentes de Qwen3: al coincidir los IDs 0 a 151.664 con Qwen/Qwen3-0.6B-Base, se pueden reutilizar mascaras de atencion, utilidades de sampling y scripts de evaluacion sin adaptar el vocabulario.
- Investigacion sobre remapeo de vocabulario: sirve como caso de estudio reproducible de alineacion de embeddings entre vocabularios BPE distintos, con estadisticas publicadas de cobertura (86,8% de gemelos exactos).
- Base para modelos text-only especializados: al haberse eliminado la torre de vision y la cabeza MTP, el checkpoint reduce el numero de parametros a gestionar en tareas puramente textuales.
- Experimentacion con modelos de menos de 1.000 millones de parametros: el tamano de 653,7 millones permite iterar en una sola GPU consumer para prototipos de ajuste fino.
- Desarrollo de tokenizadores compatibles: los ficheros de tokenizador copiados de Qwen3-0.6B permiten validar la coherencia entre `tokenizer_config.json` y la config del modelo en flujos de preprocesado.
- Evaluacion de la degradacion por inicializacion: util para medir cuanto pierde un modelo al inicializar el 13,2% de sus filas de embedding por media en lugar de por copia exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 4 GB o mas.
- Cuantizacion: no se han publicado pesos cuantizados; al ser un checkpoint base en bf16, habria que convertir a GGUF o GPTQ de forma externa, sin garantia de soporte por parte del autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por tamano; para lotes grandes o contexto largo se recomienda A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: carga directa con `transformers` mediante `Qwen3_5ForCausalLM.from_pretrained(...)`; vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-V151936-TextOnly | 653.695.808 | no disponible | apache-2.0 | Hugging Face | Vocabulario remapeado a 151.936, sin vision ni MTP |
| Qwen/Qwen3.5-0.8B-Base | no disponible | no disponible | no disponible | Hugging Face | Modelo base original con vocabulario de 248.320 |
| Qwen/Qwen3-0.6B-Base | no disponible | no disponible | no disponible | Hugging Face | Origen del tokenizador y de los IDs 0 a 151.664 |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Es un checkpoint de inicializacion (Stage 1A), no un modelo entrenado ni ajustado; su calidad de generacion no esta validada.
- El 13,2% de las filas de embedding (20.061 tokens) se inicializaron por media de piezas BPE, lo que puede degradar el comportamiento en tokens raros.
- Las filas 151.669 a 151.935 son relleno enmascarado; cualquier herramienta que no respete la mascara puede muestrear tokens invalidos.
- Inconsistencia potencial entre `eos_token=<|im_end|>` del tokenizador y `<|endoftext|>` como eos/pad en la config del modelo; hay que gestionarlo explicitamente en produccion.
- Sin torre de vision ni cabeza MTP: no sirve para tareas multimodales ni de prediccion multi-token.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto maximo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que conviene verificar.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/NovatasticRoScript/Qwen3.5-0.8B-Base-V151936-TextOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Origen del tokenizador: https://huggingface.co/Qwen/Qwen3-0.6B
