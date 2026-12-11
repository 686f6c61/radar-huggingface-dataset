# SJTU-DAI-Sys/Qwen4-35B-A3B-DLite

## Resumen

DLite Draft Model es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por SJTU-DAI-Sys, presentado en el paper "DLite: History-free Speculative Decoding for Agentic AI" (arXiv:2610.23787). No es un modelo de propósito general, sino un componente auxiliar que se acopla a un modelo objetivo (*target model*) de mayor tamaño —en este caso el identificado como Qwen4-35B-A3B— para acelerar la generación de tokens prediciendo borradores que el modelo grande verifica en paralelo.

La innovación principal es que DLite es *history-free*: reutiliza los estados ocultos contextuales del modelo objetivo para predecir tokens borrador sin mantener una caché KV histórica del borrador. Un cabezal secuencial ligero restaura las dependencias dentro de cada bloque especulativo, y una estrategia de entrenamiento en dos fases alinea el borrador con el modelo objetivo. Esto reduce el coste de memoria y simplifica el despliegue frente a esquemas de decodificación especulativa clásicos.

El checkpoint publicado tiene 550.349.568 parámetros (unos 550 M) y un tamaño de repositorio de 2,2 GB, lo que lo sitúa como un borrador ligero pensado para acompañar a un modelo MoE de 35B con 3B activos. La licencia es MIT, lo que facilita su integración en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabezal secuencial ligero para decodificación especulativa (draft model) |
| Parametros totales | 550.349.568 |
| Parametros activos | no disponible (no es MoE el borrador; el target sí es MoE 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

DLite se enmarca en la decodificación especulativa, una técnica que acelera la inferencia haciendo que un modelo pequeño proponga varios tokens y el modelo grande los verifique en una sola pasada. La particularidad de DLite es que elimina la caché KV histórica del borrador: en lugar de mantener estado propio entre pasos, reutiliza los estados ocultos contextuales que ya computa el modelo objetivo. Para recuperar la coherencia dentro de cada bloque especulativo, incorpora un cabezal secuencial ligero que modela las dependencias entre los tokens propuestos.

El entrenamiento sigue una estrategia en dos fases orientada a alinear el borrador con el target, según describe la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos deben consultarse en el paper arXiv:2610.23787. El checkpoint se distribuye con `custom_code`, lo que implica que requiere cargar código propio del repositorio para su uso.

## Capacidades

- Generación de tokens borrador para decodificación especulativa sobre un modelo objetivo (Qwen4-35B-A3B).
- Predicción de bloques especulativos con restauración de dependencias intra-bloque mediante cabezal secuencial.
- Funcionamiento *history-free*: no mantiene caché KV histórica del borrador, reduciendo memoria y complejidad de gestión de estado.
- Reutilización de estados ocultos del modelo objetivo para condicionar las propuestas.
- Aceleración de inferencia en escenarios agénticos (multi-step reasoning, tool calling) según el enfoque del paper.
- No es un modelo autónomo: no genera texto de forma independiente ni soporta conversación directa sin el target.

## Casos de uso

- Aceleración de agentes conversacionales: el borrador propone tokens que el modelo objetivo verifica, reduciendo la latencia por paso en flujos agénticos con múltiples llamadas encadenadas.
- Servicio de inferencia de alto throughput: al integrarse en un servidor con decodificación especulativa, aumenta los tokens por segundo del modelo Qwen4-35B-A3B sin cambiar la calidad de salida (la verificación garantiza la distribución del target).
- Pipelines de tool calling: en escenarios donde el agente emite llamadas a funciones y razona en varios pasos, la aceleración reduce el coste total de la sesión.
- Despliegue en entornos con memoria limitada: al ser *history-free*, evita la memoria adicional de una caché KV de borrador, lo que ayuda cuando el target ya consume gran parte de la VRAM disponible.
- Evaluación de técnicas de decodificación especulativa: sirve como checkpoint de referencia para reproducir los resultados del paper DLite.
- Investigación en alineación borrador-target: útil para estudiar cómo la estrategia de entrenamiento en dos fases afecta a la tasa de aceptación de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada del borrador: en torno a 1,1 GB en FP16 (550 M parámetros) y aproximadamente 0,55 GB en cuantización de 8 bits; el coste dominante lo marca el modelo objetivo.
- El borrador debe convivir en memoria con el target Qwen4-35B-A3B, por lo que la VRAM total depende del target, su cuantización y la longitud de contexto.
- GPU recomendadas: A100, H100 o GPUs de 24 GB o más para servir el target; el borrador en sí cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer (RTX 3060, 4060, 4090) siempre que el target también quepa o se sirva en otra instancia.
- Opciones de despliegue: requiere cargar `custom_code` del repositorio; la compatibilidad con vLLM, TGI, llama.cpp u Ollama no está confirmada en la información disponible.
- Latencia y throughput: no disponibles; la ganancia depende de la tasa de aceptación de tokens borrador, que el paper cuantifica pero no se recoge aquí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLite Draft (este) | 550 M | no disponible | Borrador especulativo history-free | MIT | Hugging Face |
| Borradores EAGLE / EAGLE-2 | no disponible | no disponible | Borrador especulativo con árbol de draft | varía | Hugging Face / repos |
| Medusa heads | no disponible | no disponible | Cabezales de decodificación especulativa | varía | Hugging Face / repos |
| Lookahead decoding | no disponible | no disponible | Decodificación especulativa sin modelo borrador | varía | implementaciones varias |

No se dispone de datos de rendimiento comparativos en la información proporcionada para cuantificar la ventaja de DLite frente a EAGLE, Medusa o lookahead decoding.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Qwen4-35B-A3B y el código de `custom_code` para funcionar.
- Alucinación: aunque la verificación del target preserva la distribución de salida, un borrador mal alineado reduce la tasa de aceptación y anula la aceleración; no introduce errores en la salida final si la verificación es correcta.
- Sesgos: no disponibles; al heredar el comportamiento del target, los sesgos del modelo grande se mantienen.
- Idiomas: no disponibles en la información del repositorio.
- Contexto: la longitud máxima de contexto soportada no está documentada; conviene consultar el paper y el repositorio GitHub.
- Licencia MIT: permite uso comercial, pero debe verificarse la licencia del modelo objetivo con el que se combine.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado, poca validación comunitaria y posible fragilidad en la integración.
- El identificador del modelo ("Qwen4-35B-A3B") sugiere un target aún no ampliamente disponible; verificar compatibilidad exacta antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen4-35B-A3B-DLite
- Paper: https://huggingface.co/papers/2610.23787
- Repositorio GitHub: https://github.com/SJTU-DAI-Sys/DLite
