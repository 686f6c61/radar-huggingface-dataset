# steampunque/Muse-Glimmer-1.5-30B-MP-GGUF

## Resumen

Muse-Glimmer-1.5-30B-MP-GGUF es una cuantizacion de precision mixta en formato GGUF del modelo Muse-Glimmer-1.5-30B, desarrollado por meta-models y cuantizado por el usuario steampunque. El modelo base es un transformer denso de aproximadamente 27.850 millones de parametros con capacidad de vision, entrenado mediante aprendizaje por refuerzo (RL) y disenado para razonamiento multi-paso y generacion de codigo. El repositorio incluye tambien el proyector multimedia (mmproj) necesario para procesar imagenes junto a texto.

La cuantizacion emplea niveles de Q4_K a Q6_K distribuidos por capa (definicion extendida "Q4_E_H"), con embeddings y capa de salida en Q6_K, lo que reduce el peso a unos 17.600 millones de parametros efectivos (frente a los 19.200 millones de un Q4_K_M estandar) manteniendo una perplejidad de 6,9. El objetivo declarado es permitir la ejecucion completamente descargada en GPU dentro de 24 GB de VRAM, incluyendo el tower de vision y espacio para contexto.

El modelo soporta una ventana de contexto maxima de 1.048.576 tokens (1M) sin recurrir a YARN, dispone de modo de razonamiento (think) y de un speculator DFLASH2 opcional para decodificacion especulativa. Se distribuye bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (mmproj) y modo RL; capas SSM/attention hibridas segun la definicion de capas del autor |
| Parametros totales | 27.854.794.240 (modelo base); cuantizacion Q4_E_H: ~17,6e9 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) sin YARN |
| Tipos de cuantizacion | Q4_E_H (precision mixta por capa: Q4_K a Q6_K, embeddings y salida en Q6_K); referencia Q4_K_M de ggml.org |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision en F16, BF16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.850 millones de parametros con capacidad de vision, entrenado con aprendizaje por refuerzo (RL) segun la model card. La definicion de capas del archivo de cuantizacion menciona explicitamente capas de atencion (Q, K, V, O) y capas SSM, lo que sugiere una arquitectura hibrida con componentes de espacio de estados, aunque la documentacion disponible no detalla la proporcion ni el diseno exacto. La cuantizacion emplea fusion QKV controlada mediante el mapa de tipos de tensor y una definicion extendida de 52 capas con niveles Q4_K variables (por ejemplo Q4_K_554, Q4_K_654, Q4_K_665) y capas superiores en Q5_K y Q6_K.

El autor indica que la cuantizacion se optimizo para obtener cerca de un 100% de exito en un conjunto curado de prompts de razonamiento con muestreo greedy determinista, y que el cambio a embeddings Q6_K (frente a Q5_K) sacrifico un prompt ambiguo del test set a cambio de un rendimiento solido en generacion de codigo. El modelo base se entreno con RL y la model card describe que el modo think (RL) es el unico funcional, mientras que el modo no-think se califica de "inutil". No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo think (RL).
- Generacion de codigo: el autor reporta 4/4 en un conjunto pequeno de prompts de generacion de codigo con la cuantizacion Q4_E_H.
- Vision: procesamiento de imagenes y texto mediante el proyector multimedia (mmproj), con transcripcion de texto escaneado y clasificacion de imagenes detallada (identificacion de aves en pruebas del autor).
- Contexto largo de hasta 1M tokens sin YARN, con pruebas sobre prompts masivos (Qwen3_Runescape_Massive_Prompt).
- Modo de razonamiento controlado mediante prompt de asistente (`assistant to=self` para think; `assistant to=user` para no-think, desaconsejado).
- Decodificacion especulativa mediante speculator DFLASH2 (opcional, ~1,5 GB cuantizado).
- Compatible con endpoints conversacionales (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Razonamiento y resolucion de problemas complejos en local: el modelo en modo think ha superado el conjunto de prompts de razonamiento usado para optimizar la cuantizacion, por lo que es adecuado para tareas de analisis multi-paso ejecutadas en una estacion de trabajo con 24 GB de VRAM.
- Generacion de codigo en produccion: con 4/4 en prompts de codigo y soporte de contexto de 1M tokens, puede integrarse en pipelines de asistencia a programadores o generacion de parches sobre repositorios grandes.
- Analisis de documentos e imagenes escaneadas: la torre de vision permite transcribir texto de imagenes durante el razonamiento y resumirlo despues, util para digitalizacion y extraccion de informacion.
- Procesamiento de contexto masivo: la ventana de 1M tokens sin YARN permite analizar libros completos, logs extensos o bases de codigo en una sola pasada.
- Clasificacion y descripcion de imagenes especializadas: el autor valida identificacion detallada de aves con prompts dificiles, aplicable a dominios de vision fine-grained.
- Despliegue en estaciones con doble GPU consumer: con dos RTX 4070 (24 GB combinados via RPC) se obtienen ~25 tps de generacion y ~650 tps de prefill, suficiente para uso interactivo.
- Asistente conversacional con razonamiento: el tag `conversational` y la compatibilidad con endpoints permiten servir el modelo como chatbot con modo think activado por defecto.

## Benchmarks y rendimiento

| Metrica | Q4_K_M (ggml.org) | Q4_E_H (esta cuantizacion) |
|---|---|---|
| Tamano (parametros efectivos) | 19,2e9 | 17,6e9 |
| Perplejidad (PPL) | No disponible | 6,9 |
| Exito en test set de razonamiento | No disponible | ~100% (greedy determinista) |
| Generacion de codigo (set pequeno) | No disponible | 4/4 |

Rendimiento medido por el autor en configuracion 9900K + 2x RTX 4070 (RPC, Q4_E_H):

| Configuracion | Cuantizacion QKV | NKV | Gen tps | PP tps |
|---|---|---|---|---|
| 2x4070 (RPC) | F16 | 256+ | 25 | 650 |
| 2x4070 (RPC) | Q8_0 | 607k+ | 25 | No disponible |
| 2x4070 (RPC) + vision tower | F16 | 200k+ | No disponible | No disponible |
| 2x4070 (RPC) + vision tower | Q8_0 | 316k+ | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor dimensiona la cuantizacion Q4_E_H para ejecucion completamente descargada en 24 GB de VRAM, con margen para la torre de vision y contexto.
- GPU recomendadas: el caso validado es 2x RTX 4070 (24 GB combinados mediante RPC). No hay datos para A100, H100 u otras GPU de datacenter.
- GPU consumer: cabe en configuraciones de 24 GB (por ejemplo, dos RTX 4070 o una RTX 4090 de 24 GB, aunque esta ultima no se ha probado segun la informacion disponible).
- Opciones de despliegue: llama.cpp / GGUF (formato nativo del repo), con soporte de RPC para repartir capas entre GPU; compatible con endpoints conversacionales.
- Latencia y throughput: ~25 tps de generacion y ~650 tps de prefill en 2x RTX 4070 con QKV en F16.
- Speculator DFLASH2: opcional, ~1,5 GB cuantizado; no recomendado en sistemas con VRAM limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MP-GGUF (Q4_E_H) | 27,85e9 (17,6e9 efectivos) | 1M | GGUF precision mixta | Apache 2.0 | Vision, modo think RL, 24 GB VRAM |
| Muse-Glimmer-1.5-30B (base) | 27,85e9 | 1M | Safetensors (presumible) | Apache 2.0 | Modelo original de meta-models |
| Q4_K_M estandar (ggml.org) | 27,85e9 (19,2e9 efectivos) | 1M | GGUF Q4_K_M | Apache 2.0 | Referencia de cuantizacion, sin PPL reportada |

No se dispone de datos suficientes para comparar con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- El modo no-think (`assistant to=user`) se describe como inutil y no se recomienda bajo ninguna circunstancia; el modelo debe usarse en modo think (`assistant to=self`).
- No se recomienda configurar el esfuerzo de razonamiento mediante system prompt; el autor aconseja dejar el valor por defecto xhigh sin system prompt.
- La cuantizacion de la torre de vision BF16 entra en bucle de repeticion con muestreo greedy en una de las imagenes de prueba; Q8_0 falla en una identificacion de aves; se recomienda F16.
- La cuantizacion Q6_K de embeddings sacrifica un prompt ambiguo del test set de razonamiento (aunque el autor lo atribuye a razonamiento incorrecto que acertaba por casualidad).
- El speculator DFLASH2 ocupa ~1,5 GB cuantizado y no es adecuado para sistemas con VRAM limitada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar rendimiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de meta-models y se deben respetar sus terminos adicionales si los hubiera (no disponibles).
- La cuantizacion fue validada por el autor con conjuntos de prueba pequenos y curados; no hay evaluaciones independientes publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/Muse-Glimmer-1.5-30B-MP-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de prueba de contexto largo (referenciado en la model card): https://huggingface.co/datasets/steampunq (URL truncada en la informacion disponible)
