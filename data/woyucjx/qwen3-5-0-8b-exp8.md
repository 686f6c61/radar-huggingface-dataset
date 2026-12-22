# woyucjx/qwen3.5-0.8b-exp8

## Resumen

`woyucjx/qwen3.5-0.8b-exp8` es una coleccion de checkpoints derivados de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`) obtenidos mediante edicion directa de pesos, sin descenso de gradiente ni entrenamiento adicional. El autor denomina al experimento "Experiment 8" y su objetivo declarado es corregir el comportamiento de bucle repetitivo en razonamiento matematico (math thinking-loop) modificando tensores concretos del modelo base.

El repositorio incluye cuatro variantes: `unedited/` (checkpoint base sin tocar), `p10c/` (10 pasadas hacia delante), `p25c/` (25 pasadas) y `p50c/` (50 pasadas). Cada una aplica una intervencion progresivamente mas agresiva sobre direcciones de repeticion en matrices de salida de atencion y MLP. El checkpoint `p50c` es el que reporta las mejoras mas sustanciales en los benchmarks publicados por el autor.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de edicion de pesos aplicada a un modelo pequeno (0,8B) de la familia Qwen3.5; por otro, permite evaluar si las ganancias reportadas en tareas de matematicas y seguimiento de instrucciones justifican el uso de estos checkpoints frente al modelo base. El modelo es solo texto y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 0,8B (segun el identificador del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el protocolo de evaluacion `think35` usa un maximo de 32.768 tokens nuevos |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, `bfloat16`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de 0,8B parametros orientado a texto. Sobre ese checkpoint, el autor aplica edicion directa de pesos en lugar de fine-tuning: no hay descenso de gradiente ni entrenamiento adicional, sino modificaciones deterministas sobre tensores seleccionados.

Las tres variantes editadas se diferencian por la intervencion aplicada:

- `p10c`: 10 pasadas hacia delante; elimina una direccion de repeticion de 30 matrices de salida en las capas 8 a 22.
- `p25c`: 25 pasadas hacia delante; pone a cero la cabeza de atencion 7 de la capa 15 (256 columnas de salida).
- `p50c`: 50 pasadas hacia delante; resta la direccion de repeticion de 64 columnas de salida MLP en cada una de las capas 15 y 19 (131.072 pesos en total).

Todos los tensores editados conservan la nomenclatura `model.language_model.*` y se almacenan en `bfloat16` dentro de `model.safetensors`. El protocolo de evaluacion empleado por el autor se denomina `think35`, con un maximo de 32.768 tokens nuevos generados.

## Capacidades

- Generacion de texto en modo solo texto (el checkpoint base es text-only).
- Razonamiento matematico y resolucion de problemas tipo MATH-500 y GSM8K, con mejoras sustanciales en la variante `p50c` respecto al base.
- Seguimiento de instrucciones (IFEval), donde `p50c` pasa de 21,0% a 62,3%.
- Razonamiento de dominio cientifico (GPQA Diamond) y conocimiento general (MMLU-Pro 1k), con mejoras mas moderadas.
- Reduccion del comportamiento de bucle repetitivo en modo "thinking", que es el objetivo declarado de la edicion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito mas alla del comportamiento heredado del modelo base.

## Casos de uso

- Evaluacion de tecnicas de edicion de pesos: el repositorio sirve como caso practico reproducible para investigar intervenciones sobre direcciones de repeticion en modelos pequenos, comparando `unedited`, `p10c`, `p25c` y `p50c` bajo el mismo protocolo `think35`.
- Razonamiento matematico en entornos con recursos limitados: `p50c` eleva MATH-500 del 7,9% al 48,1% y GSM8K del 13,8% al 67,1% manteniendo un modelo de 0,8B, adecuado para prototipos en GPU de consumo.
- Generacion de respuestas con seguimiento de instrucciones en aplicaciones de bajo coste: la mejora en IFEval (21,0% a 62,3%) hace a `p50c` mas util para tareas de formato y restricciones de salida que el checkpoint base.
- Investigacion sobre bucles de repeticion en modelos de razonamiento: permite estudiar como la eliminacion de direcciones especificas en capas 15 y 19 afecta a la truncacion (MATH-500 Truncated baja de 93,0% a 33,1%).
- Banco de pruebas para pipelines de inferencia: al estar en `safetensors` y `bfloat16`, se puede cargar con frameworks estandar (Transformers, vLLM) para medir latencia y throughput en un modelo de 0,8B.
- Comparativa de robustez entre checkpoints: util para decidir si conviene aplicar edicion de pesos frente a fine-tuning completo en tareas de matematicas y formato.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo el protocolo `think35` (maximo 32.768 tokens nuevos):

| Modelo | MATH-500 Acc | MATH-500 Truncated | GSM8K Acc | IFEval Acc | GPQA Diamond | MMLU-Pro (1k) |
|---|---:|---:|---:|---:|---:|---:|
| `unedited` | 7,9% | 93,0% | 13,8% | 21,0% | 22,7% | 40,3% |
| `p10c` | 12,4% | 87,3% | 25,7% | 49,0% | 29,4% | 40,0% |
| `p25c` | 14,1% | 86,4% | 25,1% | 39,9% | 30,1% | 44,7% |
| `p50c` | 48,1% | 33,1% | 67,1% | 62,3% | 36,6% | 45,5% |

No se han publicado en la informacion disponible resultados comparativos frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 1,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos cortos y mas si se usan los 32.768 tokens del protocolo `think35`.
- En cuantizacion de 8 bits o 4 bits (no incluida en el repositorio, pero aplicable al ser un transformer estandar) el modelo cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien cabe en A100/H100 sin aprovechar su capacidad.
- Opciones de despliegue: Transformers, vLLM, llama.cpp u Ollama tras conversion a GGUF, y TGI. No se documenta compatibilidad especifica en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `woyucjx/qwen3.5-0.8b-exp8` (`p50c`) | 0,8B | No disponible (evaluado con hasta 32.768 tokens nuevos) | Apache 2.0 | Edicion de pesos sobre Qwen3.5-0.8B; MATH-500 48,1%, GSM8K 67,1% |
| `Qwen/Qwen3.5-0.8B` (base) | 0,8B | No disponible | Apache 2.0 | Checkpoint de referencia; MATH-500 7,9%, GSM8K 13,8% segun el autor |
| Otros modelos de ~0,8B-1B | No disponible | No disponible | No disponible | No se han proporcionado datos comparativos |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se ha verificado su reproducibilidad de forma independiente.
- El protocolo `think35` permite hasta 32.768 tokens nuevos, lo que puede inflar el coste de inferencia y la tasa de truncacion; `unedited` trunca el 93,0% de las respuestas de MATH-500.
- El modelo es solo texto; no hay soporte de vision, audio ni multimodalidad.
- Los idiomas soportados no se detallan; se desconoce el comportamiento multilingue fuera del ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo base es de 0,8B y su conocimiento factual es limitado (MMLU-Pro 45,5% en `p50c`).
- La edicion de pesos puede introducir artefactos no detectados por los benchmarks reportados; conviene validar en el dominio de produccion antes de adoptarlo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `Qwen/Qwen3.5-0.8B`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/woyucjx/qwen3.5-0.8b-exp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del modelo base citada: `2fc06364715b967f1860aea9cf38778875588b17`
