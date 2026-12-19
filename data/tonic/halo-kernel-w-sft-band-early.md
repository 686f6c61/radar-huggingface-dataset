# Tonic/halo-kernel-w-sft-band-early

## Resumen

`halo-kernel-w-sft-band-early` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario Tonic bajo licencia Apache 2.0. El adaptador se ha entrenado con el framework Halo (`scripts/training/sft.py`) usando r=64, tasa de aprendizaje 1e-4 y 1.0 época sobre 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`, con el modelo base en bf16.

El modelo está orientado a la tarea de escritura de kernels ("kernel-writer"), dentro de la competición White Circle Halo (track `ft-hf`, fecha límite 10 de diciembre de 2026), con @Josephrp como líder de equipo y entrenamiento realizado en una RTX 4090 de Daytona. El repositorio tiene un tamaño de 0.0 GB, lo que indica que únicamente contiene los pesos del adaptador LoRA y no el modelo base completo.

Su relevancia es limitada y experimental: se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, sin resultados de evaluación publicados todavía ("training/eval in progress"). No obstante, sirve como ejemplo de adaptación ligera de un modelo de 4B parámetros para una tarea técnica especializada (generación de kernels) con recursos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA con r=64 sobre un base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con base en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) con rango r=64 aplicado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, un transformer de 4 mil millones de parámetros de la familia Qwen3 en su variante Instruct. El entrenamiento se realizó mediante SFT con el script `scripts/training/sft.py` del framework Halo, con tasa de aprendizaje 1e-4, 1.0 época y el modelo base congelado en bf16.

Los datos de entrenamiento son 1955 filas verificadas extraídas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, un conjunto de trayectorias orientadas a la escritura de kernels. No se dispone de información sobre la composición detallada del dataset, el número total de tokens vistos ni si se aplicaron técnicas de RLHF o DPO adicionales. La innovación técnica principal es el propio enfoque de adaptación ligera (LoRA r=64) que permite especializar un modelo de 4B para una tarea de generación de código de bajo nivel con un coste de entrenamiento reducido (RTX 4090).

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Especialización declarada en escritura de kernels ("kernel-writer"), según el título y las etiquetas del repositorio.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas específicamente en el adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación asistida de kernels para competiciones de optimización: el adaptador se entrenó específicamente sobre trayectorias de kernel-writer, por lo que puede emplearse para proponer implementaciones de kernels en el contexto de la White Circle Halo Competition y tareas similares.
- Prototipado rápido de código de bajo nivel: al estar ajustado sobre 1955 filas verificadas de trayectorias de kernel, puede servir como punto de partida para generar borradores de kernels que luego se validan y optimizan manualmente.
- Investigación en adaptación ligera (LoRA): el repositorio documenta hiperparámetros concretos (r=64, lr 1e-4, 1 época, bf16) que pueden reproducirse o compararse en experimentos de SFT sobre modelos de 4B.
- Evaluación de pipelines de entrenamiento Halo: sirve como artefacto de referencia para validar el script `scripts/training/sft.py` y el flujo de datos de `Tonic/halo-kernel-traj-v2`.
- Integración en entornos de recursos limitados: al ser un adaptador LoRA sobre un base de 4B, puede desplegarse sobre una única GPU de consumo (por ejemplo, RTX 4090) combinando el base cuantizado con el adaptador.
- Base para experimentos de ajuste posterior: al estar bajo Apache 2.0 y sobre un base Instruct, puede reutilizarse como punto de partida para SFT adicional en tareas de generación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el entrenamiento y la evaluación están en curso ("training/eval in progress — results land here automatically") y que los resultados se actualizarán automáticamente desde `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador. Como referencia, el modelo base Qwen3-4B-Instruct-2507 en bf16 requiere aproximadamente 8-10 GB de VRAM; en cuantización de 4 bits, del orden de 3-4 GB. El adaptador LoRA añade una sobrecarga mínima (r=64).
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090, lo que sugiere que el flujo completo cabe en una GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y GPUs con 8 GB o más en cuantización de 4 bits (estimación basada en el tamaño del base, no confirmada en la información proporcionada).
- Opciones de despliegue: PEFT (librería declarada), con posibilidad de fusionar el adaptador sobre el base y servir con vLLM, llama.cpp, Ollama o TGI; no se documenta compatibilidad explícita con estas herramientas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador, por lo que la comparativa se limita a características estructurales frente a alternativas de la misma categoría (adaptadores LoRA sobre modelos de ~4B para código):

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-band-early (LoRA sobre Qwen3-4B-Instruct-2507) | Base 4B + LoRA r=64 | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de código sobre modelos de 4B | No disponible | No disponible | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar del modelo base Qwen3-4B-Instruct-2507, arrastra los sesgos de este, no documentados en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en generación de kernels, el riesgo de código incorrecto o no compilable es relevante y requiere validación.
- Limitaciones de contexto o idioma: no disponibles; el adaptador no documenta idiomas soportados ni longitud de contexto propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento (`Tonic/halo-kernel-traj-v2`).
- Caveats para producción: el modelo es un artefacto de competición con 0 descargas, 0 likes y evaluación en curso; no hay benchmarks ni validación independiente. El repositorio tiene 0.0 GB, por lo que es imprescindible descargar el modelo base por separado y cargar el adaptador con PEFT. No se recomienda su uso en producción sin una evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-band-early
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento (referenciado en la model card): `Tonic/halo-kernel-traj-v2` (no se proporciona URL directa en la información disponible)
- Demo de resultados (referenciado en la model card): `Tonic/halo-demo-v1` (no se proporciona URL directa en la información disponible)
- Resultados de búsqueda web: no relevantes (las búsquedas devolvieron páginas sobre Tonic App, agua tónica, ToNIC y Etonic, sin relación con el modelo).
