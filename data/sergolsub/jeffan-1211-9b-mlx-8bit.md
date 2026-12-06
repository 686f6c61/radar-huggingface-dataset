# sergolsub/jeffan-1211-9B-MLX-8bit

## Resumen

Jeffan-9B-1211 (MLX 8-bit) es una conversión cuantizada a 8 bits en formato MLX del modelo tattrongvu/Jeffan-9B-1211, publicada por el usuario sergolsub. El modelo original es un fine-tune de aproximadamente 7.940 millones de parámetros (7,94 B) construido sobre una arquitectura etiquetada como `qwen3_5_text` en los metadatos de Hugging Face, lo que sugiere una base derivada de la familia Qwen. La conversión no introduce reentrenamiento ni cambios arquitectónicos: se limita a cuantizar los pesos a 8 bits para ejecución eficiente en Apple Silicon mediante `mlx_lm`.

La relevancia de esta ficha radica en su propósito práctico: el autor reporta métricas de calidad tras la cuantización (accuracy 88,6 %, PPL 1,768 frente a 1,765 en bf16, KL de salida de 1,43e-04) medidas sobre un conjunto de evaluación propio, lo que permite valorar la pérdida de fidelidad respecto al modelo original. Además, el repositorio incluye una interfaz de decisión estructurada (`d3_mlx.py`, `decision_config.json`) que expone tareas de tipo `noul`, `choice` y `score`, orientadas a clasificación y enrutamiento más que a generación libre de texto.

El modelo se distribuye bajo licencia Apache 2.0, heredada del repositorio upstream, y está pensado para despliegue local en equipos Mac con chip M-series. No se dispone de información sobre idiomas soportados, pipeline declarado ni datos de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5_text`, con código personalizado `custom_code`) |
| Parámetros totales | 7.936.684.544 (7,94 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); el autor publica también una variante de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, layout MLX), más `readout.safetensors` y ficheros de configuración |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5_text` y la presencia de `custom_code` en los tags, lo que implica que la carga requiere código propio del repositorio (`d3_mlx.py`). El modelo base es tattrongvu/Jeffan-9B-1211, del que no se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión aquí descrita es exclusivamente de cuantización: el autor indica explícitamente "no retraining, no architecture changes".

La innovación técnica destacable de este repositorio no está en el modelo en sí, sino en la infraestructura de evaluación y en la interfaz de decisión. El autor incluye un script (`output_kl.py`) que calcula la divergencia KL por fila entre las probabilidades de decisión del modelo original en bf16 y las de cada versión cuantizada, y un mecanismo de cabezas de decisión (`decision_config.json`, `joint_config.json`) que permite plantear tareas como preguntas cerradas con tipos `noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación ordinal). El repositorio incluye checksums SHA-256 de todos los ficheros para verificación de integridad.

## Capacidades

- Interfaz de decisión estructurada mediante el método `decide()`, con tres tipos de tarea: `noul` (respuesta binaria), `choice` (selección entre opciones con criterios descritos) y `score` (puntuación sobre una escala ordinal de criterios).
- Clasificación y enrutamiento de tickets o incidencias (por ejemplo, asignación a equipos según criterios como facturación o envío).
- Evaluación de severidad o impacto de incidencias mediante escalas ordinales.
- Respuesta a preguntas de verificación (¿el cliente quiere un reembolso?).
- Ejecución local en Apple Silicon mediante `mlx_lm`, sin dependencia de GPU dedicada.
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto de la incidencia y un conjunto de criterios (por ejemplo, `billing` frente a `shipping`) y devuelve la categoría asignada mediante el tipo `choice`. Es adecuado porque la tarea es de clasificación cerrada y no requiere generación abierta.
- Detección de intención de reembolso: con el tipo `noul`, el modelo responde si el cliente solicita un reembolso a partir del texto del mensaje, lo que permite automatizar la primera capa de triaje en atención al cliente.
- Priorización de incidencias técnicas: con el tipo `score` y una escala como `cosmetic`, `annoying`, `blocks`, el modelo asigna severidad a errores reportados (por ejemplo, fallos de exportación por cuota de disco), útil en colas de soporte interno.
- Moderación o verificación de condiciones: cualquier flujo que requiera una respuesta binaria condicionada por instrucciones puede formularse como tarea `noul`, siempre que la decisión sea acotada.
- Procesamiento por lotes en local: dado su consumo de memoria (9,24 GB de pico residente en un Mac mini M4 Pro de 48 GB) y su latencia (826 ms de mediana, 2,09 decisiones cortas por segundo), es viable para pipelines de clasificación de volumen moderado sin salir del equipo.
- Prototipado y evaluación de cuantización: el repositorio sirve como referencia para medir el impacto de la cuantización 8 bits frente a bf16 en tareas de decisión, gracias a las métricas de KL y PPL publicadas y a los scripts de auditoría incluidos.

## Benchmarks y rendimiento

El autor publica métricas propias sobre un conjunto de evaluación no descrito en detalle, medidas en un Mac mini M4 Pro de 48 GB con MLX 8 bits:

| Versión | Accuracy | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 88,6 % | 84,6 % | 88,0 % | 95,8 % | 1,765 | referencia | 15,87 GB | 874 ms |
| 8 bits (este repo) | 88,6 % | 84,6 % | 88,0 % | 95,8 % | 1,768 | 1,43e-04 | 8,43 GB | 826 ms |
| 4 bits | 86,4 % | 84,6 % | 88,0 % | 87,5 % | 1,800 | 1,32e-02 | 4,47 GB | 828 ms |

Desglose de KL por fila (97 filas evaluadas):

| Par | Filas | Media | p95 | Máximo |
|---|---|---|---|---|
| original → 8 bits | 97 | 1,43e-04 | 6,46e-04 | 1,38e-03 |
| 8 bits → 4 bits | 97 | 1,34e-02 | 5,58e-02 | 1,79e-01 |
| original → 4 bits | 97 | 1,32e-02 | 5,49e-02 | 1,86e-01 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,24 GB de pico residente medidos en Mac mini M4 Pro de 48 GB; 8,43 GB en disco.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el autor valida en M4 Pro de 48 GB.
- Cabe en GPU de consumo Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: `mlx_lm` (librería declarada), con carga mediante `snapshot_download` y la clase `D3` del módulo `d3_mlx.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga en 4,24 s; latencia mediana de decisión de 826 ms; 2,09 decisiones cortas por segundo sostenidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jeffan-9B-1211 MLX 8 bits (este) | 7,94 B | no disponible | Apache 2.0 | safetensors MLX | Hugging Face, 98 descargas |
| Jeffan-9B-1211 MLX 4 bits | 7,94 B | no disponible | Apache 2.0 | safetensors MLX | Hugging Face (mismo autor) |
| tattrongvu/Jeffan-9B-1211 (original bf16) | 7,94 B | no disponible | Apache 2.0 | safetensors | Hugging Face (upstream) |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (clasificación estructurada de 9 B en MLX), por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- El modelo está diseñado para tareas de decisión cerrada; no se documenta su comportamiento en generación libre de texto, código o razonamiento abierto.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación del modelo base, por lo que no puede evaluarse el riesgo de sesgo.
- Riesgo de alucinación no caracterizado: al tratarse de una interfaz de decisión con opciones cerradas, el margen de invención es menor, pero no se aportan datos al respecto.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto no disponible, lo que impide planificar su uso en documentos largos.
- La licencia Apache 2.0 se hereda del upstream; ante cualquier conflicto, prevalece la licencia del repositorio original según indica el autor.
- La cuantización a 8 bits reduce la fidelidad respecto a bf16 (KL medio de 1,43e-04), aunque las métricas de accuracy se mantienen idénticas en la evaluación del autor.
- Requiere código personalizado (`d3_mlx.py`) para la carga; no es compatible con pipelines estándar de transformers sin ese módulo.
- Solo se ha validado en Apple Silicon; no hay evidencia de funcionamiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/jeffan-1211-9B-MLX-8bit
- Modelo original (upstream): https://huggingface.co/tattrongvu/Jeffan-9B-1211
- Variante 4 bits: https://huggingface.co/sergolsub/jeffan-1211-9B-MLX-4bit
