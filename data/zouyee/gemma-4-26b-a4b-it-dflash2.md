# zouyee/gemma-4-26B-A4B-it-DFlash2

## Resumen

`zouyee/gemma-4-26B-A4B-it-DFlash2` es un modelo borrador (*draft model*) de decodificación especulativa destilado para el modelo objetivo `google/gemma-4-26B-A4B-it`, desarrollado por el usuario `zouyee` con la librería `dmlx`. No es un modelo de propósito general, sino un componente auxiliar que propone tokens candidatos que el modelo grande verifica en paralelo, con el objetivo de reducir la latencia de generación sin alterar las distribuciones de salida.

El repositorio ocupa 1,2 GB y sus metadatos del Hub indican 623.493.376 parámetros de pesos completos, en formato `safetensors` con la etiqueta de librería `dmlx`. La arquitectura declarada es `DFlash2DraftModel`, con 5 capas, `block_size=8`, `selector_rank=256` y `selector_top_k=16`, con extracción de características en las capas `[1, 8, 15, 22, 28]` del modelo objetivo. Los tags apuntan a un flujo orientado a Apple Silicon.

Su relevancia es práctica y acotada: los modelos MoE de 26B con 4B activos son rápidos en cómputo pero sufren latencia de memoria en decodificación autoregresiva; un borrador pequeño que comparta contexto de activaciones permite acelerar esa fase en infraestructura de consumo, concretamente equipos con Apple Silicon mediante `dmlx`. El modelo no publica datos de evaluación ni idiomas soportados más allá de lo indicado en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (borrador de decodificacion especulativa, 5 capas, `block_size=8`, `selector_rank=256`, `selector_top_k=16`) |
| Parametros totales | 623.493.376 (metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `dmlx`) |

## Arquitectura y entrenamiento

El modelo implementa la clase `DFlash2DraftModel`, un borrador de decodificación especulativa con 5 capas y un bloque especulativo de 8 tokens (`block_size=8`). Incorpora un mecanismo de selección con rango 256 y `top_k=16` (`selector_rank=256`, `selector_top_k=16`), y se alimenta de características extraídas de las capas `[1, 8, 15, 22, 28]` del modelo objetivo `google/gemma-4-26B-A4B-it`. Este esquema de *taps* intermedios permite al borrador condicionar sus predicciones en representaciones internas del modelo grande sin duplicar su profundidad.

El procedimiento de obtención es destilación supervisada contra el modelo objetivo dentro del marco `dmlx`, según la model card; no se documentan en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos, ni si hubo etapas de refuerzo como RLHF o DPO. Tampoco se detalla si las características de las capas seleccionadas se usan de forma concatenada o proyectada internamente. En inferencia, el borrador propone un bloque de hasta 8 tokens que el modelo de 26B valida mediante verificación en paralelo, de modo que el modelo grande conserva el control de la distribución final y la especulación solo afecta al rendimiento, no a la calidad esperada de la salida.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa de `google/gemma-4-26B-A4B-it`; no es un modelo de generación autónomo.
- Aceleración de la fase de decodificación autoregresiva del modelo objetivo en despliegues sobre Apple Silicon mediante `dmlx`.
- Propagación de características intermedias en las capas 1, 8, 15, 22 y 28 del modelo objetivo.
- Selección de candidatos con `selector_rank=256` y `selector_top_k=16` dentro del bloque especulativo de 8 tokens.
- Tool calling y function calling: no disponible (heredado del modelo objetivo, no declarado aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible (heredado del modelo objetivo, no declarado aquí).
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Servicio local de `gemma-4-26B-A4B-it` en Mac con chip Apple: el borrador permite reducir el tiempo por token en la decodificación autoregresiva y hacer viable una latencia interactiva en un MoE de 26B sin GPU dedicada.
- Asistentes de código en portátil: al acelerar la generación secuencial, la completación de fragmentos largos de código sobre un modelo de 26B resulta práctica en un flujo de edición interactivo.
- Chat multi-turno con latencia percibida baja: la especulación con bloques de 8 tokens reduce la interrupción entre turnos en despliegues con el modelo objetivo alojado en local.
- Procesamiento por lotes de resúmenes y extracción estructurada en local: el aumento de tokens por segundo reduce el tiempo total de trabajos largos, manteniendo al modelo de 26B como responsable de la salida.
- Evaluación e investigación en decodificación especulativa: sirve como referencia reproducible para medir la tasa de aceptación de bloques y calibrar el número de tokens candidatos frente a distintos contextos.
- Integración en aplicaciones de escritorio con inferencia en el dispositivo: `dmlx` y el formato `safetensors` encajan con entornos sin servidor externo y con la política de licencia Apache 2.0 en distribución.
- Prototipado ético y de bajo coste: para equipos que quieren validar la viabilidad del modelo objetivo en un producto antes de invertir en infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasa de aceptación de tokens especulativos, ni speedups medidos, ni comparativas frente a decodificación estándar.

## Requisitos de hardware

- VRAM para el borrador: no se indica cuantización ni huella de memoria; 623.493.376 parámetros en `safetensors` implican un tamaño de repo de 1,2 GB, compatible con memoria unificada de Mac de 8 GB o superior cuando se combina con el modelo objetivo.
- Requisito agregado: el borrador debe coexistir con `google/gemma-4-26B-A4B-it`, por lo que el presupuesto de memoria real lo marca el modelo MoE de 26B, no el borrador.
- GPU recomendadas: Apple Silicon (tag `apple-silicon`, librería `dmlx`). No se documentan requisitos para NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en Apple Silicon según la orientación del repositorio; no hay confirmación para GPUs de consumo NVIDIA.
- Opciones de despliegue: `dmlx` (librería declarada en el modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zouyee/gemma-4-26B-A4B-it-DFlash2` | 623.493.376 (borrador) | no disponible | Borrador de decodificacion especulativa para gemma-4-26B-A4B-it | apache-2.0 | Hugging Face, libreria `dmlx` |
| `google/gemma-4-26B-A4B-it` | 26B totales, 4B activos (segun el nombre) | no disponible | Modelo objetivo MoE instruido | no disponible en esta ficha | Hugging Face |
| Alternativas de borradores especulativos para el mismo objetivo | no disponible | no disponible | Borrador | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables de la misma familia de borradores para este objetivo concreto, ni datos de rendimiento que permitan comparar parametros y calidad de aceptación.

## Limitaciones y advertencias

- El modelo no es utilizable por sí solo: solo tiene sentido emparejado a `google/gemma-4-26B-A4B-it`; generar texto directamente con él no es su función declarada.
- No hay datos de sesgos, alucinación o calidad de salida en el repositorio; cualquier evaluación de sesgo debe hacerse sobre el modelo objetivo.
- Cualquier falta de alineación con el contexto de características de las capas `[1, 8, 15, 22, 28]` o con la tokenización del modelo objetivo degradaría la tasa de aceptación y haría el coste de verificación mayor que la ganancia.
- No se documentan cuantizaciones soportadas; convertir el borrador a otros formatos puede romper el flujo `dmlx`.
- La licencia declarada es Apache 2.0, pero la licencia del modelo objetivo `gemma` puede imponer condiciones adicionales de uso comercial que prevalecen sobre el conjunto.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no existe validación comunitaria ni histórico de mantenimiento.
- Las etiquetas incluyen `qwen3` junto a un nombre de modelo `gemma-4`, lo que sugiere un origen de código compartido; conviene verificar que el tokenizador y la configuración corresponden al modelo objetivo antes de usarlo en producción.
- No hay información sobre límites de contexto ni idiomas; el borrador hereda las restricciones del modelo objetivo con el que se empareje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/gemma-4-26B-A4B-it-DFlash2
- Repositorio de la librería `dmlx`: https://github.com/zouyee/dmlx
- Modelo objetivo citado en la model card: `google/gemma-4-26B-A4B-it` (sin enlace directo disponible en la información proporcionada)
