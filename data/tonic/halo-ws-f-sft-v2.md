# Tonic/halo-ws-f-sft-v2

## Resumen

`Tonic/halo-ws-f-sft-v2` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario Tonic en el marco de la competición Halo (pista "ft-hf weight-space") y de la colección EuskalQuant. No es un modelo de lenguaje en sentido convencional: es un "weight-bit-writer", un adaptador que, dado un prompt con coordenadas de bloque y estadísticas de pesos, emite los bits crudos de un bloque de pesos de un checkpoint, que después se parsean y materializan en un modelo completo.

El propósito del adaptador es servir de motor generador para la materialización de variantes de modelos (la misma técnica que alimenta el Space "make-your-own-model" de EuskalQuant). El autor reporta que la forma materializada a partir de este escritor presenta un ratio de perplejidad de 1.0001 y una mejora de MMLU de +0.010 respecto al ancestro correcto, evaluado con el mismo harness y el mismo conjunto de semillas.

Su relevancia es experimental y de investigación: explora la generación de pesos por parte de un modelo (weight-space generation) como alternativa a la distribución tradicional de checkpoints, dentro de un ecosistema de adaptadores LoRA que se cargan sobre Qwen3-4B-Instruct-2507 mediante `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el base tiene ~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, librería transformers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con SFT (Halo SFT) sobre trayectorias generadas a partir de los conjuntos `Tonic/halo-ws-f-ab` y `Tonic/halo-ws-data-ws4`. El modelo base es `Qwen/Qwen3-4B-Instruct-2507`. El autor describe dos adaptadores entrenados en paralelo sobre el mismo base: el adaptador W (kernel-writer), que emite kernels CUDA para primitivas GPU a partir de pares (prompt, kernel de referencia + benchmark), y el adaptador F (weight-bit-writer), que es el que corresponde a este repositorio.

El adaptador F recibe como prompt coordenadas de bloque más estadísticas y emite los bits crudos de un bloque de pesos. Según la model card, el modo "stats-prompt" mantiene los bloques bien formados con una tasa de parseo cercana al 100 %, lo que permite parsearlos y materializarlos en un checkpoint completo. El entrenamiento se realizó sobre trayectorias de bloques emitidos, no sobre el modelo completo: el adaptador entrena al escritor, no al modelo.

## Capacidades

- Generación de bits crudos de bloques de pesos a partir de coordenadas y estadísticas (weight-bit-writer).
- Emisión de bloques con formato parseable en modo stats-prompt (tasa de parseo reportada cercana al 100 %).
- Materialización de checkpoints completos a partir de los bloques generados.
- Integración con el Space EuskalQuant para materializar variantes propias.
- Carga como adaptador LoRA sobre Qwen3-4B-Instruct-2507 mediante `peft`.
- No es un modelo de chat, razonamiento, código o visión en el sentido habitual; sus capacidades generativas de texto están orientadas a la tarea de escritura de pesos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Materialización de variantes de modelos: usar el adaptador como escritor de bloques para generar un checkpoint completo a partir de coordenadas y estadísticas, y evaluar la variante resultante frente al modelo base.
- Investigación en weight-space generation: estudiar si un modelo puede emitir bits de pesos de forma fiable y qué fidelidad se obtiene (el autor reporta ppl ratio 1.0001 y MMLU +0.010 en la forma materializada).
- Reproducción de experimentos de la competición Halo: ejecutar los scripts `daytona_multimodel.py`, `daytona_fullgen.py`, `daytona_materialize.py` y `daytona_eval_h2h.py` del repositorio del autor para replicar la evaluación head-to-head.
- Generación de kernels CUDA (adaptador W hermano): el mismo marco entrena un kernel-writer para emitir kernels CUDA de primitivas GPU; útil para experimentar con generación de código de bajo nivel.
- Benchmarking de fidelidad de materialización: comparar la perplejidad y el MMLU de checkpoints materializados con distintos escritores o configuraciones de prompt.
- Docencia y divulgación: ilustrar cómo un LoRA puede especializarse en una tarea de generación estructurada (bits de pesos) y cómo se integra con `peft` y `transformers`.
- Integración en el Space EuskalQuant: permitir a usuarios materializar sus propias variantes del modelo base usando este escritor.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los reportados por el autor para la forma materializada (`halo-ws-f-materialized-v2`), evaluada head-to-head contra el ancestro correcto con el mismo harness y el mismo conjunto de semillas:

| Metrica | Materializado | Origen | Delta |
|---|---|---|---|
| Ratio de perplejidad | 1.0001 | 1.0 | +0.0001 |
| MMLU | 0.413 + 0.010 | 0.413 | +0.010 |
| Tamano del adaptador | LoRA adapter only | 8.045 GB (base completo) | entrena al escritor, no al modelo |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador LoRA sobre Qwen3-4B-Instruct-2507, los requisitos son los del modelo base (~8 GB en fp16, menos con cuantización).
- GPU recomendadas: no disponible; el modelo base de 4B puede ejecutarse en GPUs consumer de gama media-alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, siempre que el modelo base quepa; el adaptador añade una sobrecarga mínima.
- Opciones de despliegue: `transformers` con `device_map="auto"` y `peft` para cargar el adaptador; despliegue del base mediante vLLM, llama.cpp, Ollama o TGI si se materializa el checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores escritores de bits de pesos). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tonic/halo-ws-f-sft-v2 (adaptador) | LoRA sobre Qwen3-4B | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de propósito general: no debe esperarse que responda a prompts de chat, razonamiento o código en el sentido habitual.
- El adaptador entrena al escritor de bloques, no al modelo; su calidad se mide por la fidelidad de la materialización, no por benchmarks estándar del base.
- La licencia no está especificada en la información disponible; conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 antes de cualquier uso comercial.
- Los datos de benchmarks son escasos y provienen únicamente del autor; no hay evaluación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto experimental de competición.
- La tasa de parseo cercana al 100 % se reporta en modo stats-prompt; no se garantiza en otros modos de prompt.
- El tamaño del repo (8.7 GB) sugiere que incluye artefactos adicionales además del adaptador; conviene revisar los archivos antes de descargar.
- Riesgo de alucinación de bits de pesos: los bloques generados deben validarse con el parser y el harness de materialización antes de su uso.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Repositorio de código: https://github.com/Josephrp/halo-1/tree/submission
- Explicación detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Dataset de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Dataset de trayectorias: https://huggingface.co/Tonic/halo-ws-f-ab
- Dataset de datos: https://huggingface.co/Tonic/halo-ws-data-ws4
- Modelo materializado: https://huggingface.co/Tonic/halo-ws-f-materialized-v2
