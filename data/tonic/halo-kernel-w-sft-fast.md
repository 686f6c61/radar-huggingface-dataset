# Tonic/halo-kernel-w-sft-fast

## Resumen

halo-kernel-w-sft-fast es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic para la competición White Circle Halo Competition (pista `ft-hf`, con fecha límite el 10 de diciembre de 2026). El adaptador está especializado en la escritura de kernels de cómputo (kernel writing) en trayectorias multiturno, y se presenta como el "brazo W campeón" de un conjunto de experimentos de ajuste. El problema que aborda es la mejora de la capacidad de generar kernels correctos y rápidos en tareas de evaluación tipo pass@1 y speedup, partiendo de un modelo instruct generalista de 4B parámetros.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4 mil millones de parámetros con una ventana de contexto amplia (habitualmente 262 144 tokens en la familia Qwen3, aunque este dato no se confirma en la información proporcionada para este adaptador). El adaptador se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,4 GB, lo que corresponde únicamente a los pesos del adaptador y no al modelo base completo.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de nicho orientado a la generación de kernels con métricas declaradas de pass@1 de 1.000 y speedup medio de 3,21x sobre 24 casos reservados y 6 semillas, frente a 0,375 y 0,99x del modelo base; por otro, ilustra un patrón de ajuste eficiente (LoRA SFT sobre datos sintéticos verificados proceduralmente) que puede interesar a desarrolladores que necesiten especializar modelos pequeños en dominios técnicos concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parámetros totales | 4B en el modelo base; el adaptador LoRA no declara su número de parámetros entrenables (no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales de la familia Qwen3, no confirmadas aquí) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 para el adaptador; se aplican los términos del modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA SFT sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros de la familia Qwen3 en su variante Instruct de julio de 2025. No se modifica la arquitectura del modelo base: el adaptador inyecta matrices de bajo rango en las capas del transformer, y en inferencia se combina con los pesos base. El repositorio contiene únicamente los pesos del adaptador (0,4 GB), por lo que es necesario cargar el modelo base por separado.

El entrenamiento se realizó sobre 4.767 trayectorias multiturno verificadas de escritura de kernels (`train_fast.jsonl`), generadas de forma procedural mediante las herramientas `competition/kernelgen2` y `gen_multiturn.py`, y verificadas con comprobaciones de compilación y ejecución. No se emplearon datasets de terceros. El proceso de producción se documenta en el script `competition/modal_w_sft.py` del repositorio `Josephrp/halo-1` (rama `submission`), con commit `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`. No se especifican en la información disponible detalles sobre número total de tokens de entrenamiento, composición exacta del dataset, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Escritura de kernels de cómputo: el adaptador está especializado en generar código de kernel a partir de trayectorias multiturno, con verificación procedural de compilación y ejecución.
- Razonamiento multiturno: entrenado sobre trayectorias de varios turnos, lo que favorece la resolución iterativa de tareas de programación.
- Generación de código en general, como capacidad subyacente del modelo base instruct.
- Soporte de tool calling / function calling: no confirmado explícitamente para este adaptador en la información disponible; el modelo base Qwen3-Instruct suele soportarlo, pero no se verifica aquí.
- Capacidades de agente y razonamiento multi-paso: parcialmente implícitas por el entrenamiento multiturno, sin confirmación específica.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponibles para este adaptador.

## Casos de uso

- Generación de kernels en pipelines de compilación: el adaptador puede integrarse en un flujo que reciba una especificación de kernel, genere el código y lo valide con compilación y ejecución, aprovechando su entrenamiento sobre trayectorias verificadas proceduralmente.
- Optimización de rendimiento de kernels existentes: dado que declara un speedup medio de 3,21x en los casos evaluados, es adecuado para tareas de reescritura orientadas a acelerar kernels ya funcionales.
- Asistencia a desarrolladores de bajo nivel: puede emplearse como asistente especializado en la escritura de kernels para frameworks de cómputo, con foco en corrección y velocidad.
- Evaluación comparativa de adaptadores: sirve como referencia en experimentos de ajuste LoRA sobre Qwen3-4B para tareas de código, gracias a sus métricas declaradas de pass@1 y speedup.
- Investigación en datos sintéticos verificados: el pipeline de generación procedural y verificación por compilación/ejecución es replicable para otros dominios técnicos; el adaptador es un ejemplo de este enfoque.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 4B, puede servirse en GPUs de consumo con cuantización del modelo base, aunque la cuantización del adaptador no se documenta.
- Prototipado de competiciones de código: útil para participantes en competiciones tipo Halo que necesiten una base especializada en kernel writing.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y comparan el adaptador con el modelo base en 24 casos reservados y 6 semillas:

| Brazo | pass@1 (24 casos, 6 semillas) | speedup medio (casos superados) |
|---|---|---|
| base (Qwen3-4B-Instruct-2507) | 0,375 | 0,99x |
| este adaptador | 1,000 | 3,21x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores son específicos de la evaluación de la competición y no deben extrapolarse a otros dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en FP16 requiere aproximadamente 8 GB; en cuantización de 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA añade una sobrecarga mínima (0,4 GB en disco).
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 o cuantizada.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en FP16, y en GPUs con 6 GB o más si se cuantiza el modelo base a 4 bits.
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp (tras convertir el modelo base y fusionar o cargar el adaptador), Ollama (mediante fusión del adaptador en el modelo base) y la librería PEFT directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-fast (este) | 4B (base) + LoRA | No disponible | Kernel writing (SFT multiturno) | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible aquí | Instruct generalista | Términos del modelo base | Hugging Face |
| Alternativas de código de ~4B (p. ej., Qwen2.5-Coder-3B/7B) | 3B-7B | No disponible | Código generalista | Apache-2.0 en varias variantes | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y especialización. No se han identificado en la búsqueda web modelos directamente comparables en la tarea específica de kernel writing con métricas públicas.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado sobre trayectorias de kernel writing; su rendimiento fuera de ese dominio no está evaluado y podría degradarse respecto al modelo base.
- Idioma: la model card declara únicamente inglés (`en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Métricas de nicho: el pass@1 de 1,000 y el speedup de 3,21x provienen de 24 casos reservados y 6 semillas en el contexto de una competición, no de benchmarks estándar; no deben generalizarse.
- Riesgo de alucinación: como todo modelo generativo, puede producir kernels sintácticamente plausibles pero incorrectos; se recomienda validación por compilación y ejecución en producción.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del modelo base y de los datos sintéticos generados proceduralmente.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso del modelo base queda sujeto a los términos de Qwen/Qwen3-4B-Instruct-2507; es necesario revisarlos para uso comercial.
- Dependencia del modelo base: el repositorio solo contiene el adaptador; es imprescindible descargar y cargar el modelo base por separado.
- Fecha de creación futura: la model card indica creación en diciembre de 2026 y una competición con fecha límite el 10 de diciembre de 2026; verificar la vigencia y el estado del repositorio antes de usarlo.
- Sin datos de cuantización del adaptador: no se documenta cómo afecta la cuantización del modelo base a la calidad del adaptador fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de producción (referenciado en la model card): `Josephrp/halo-1`, rama `submission`, script `competition/modal_w_sft.py`
- No se han encontrado en la búsqueda web papers, blogs, demos ni repositorios adicionales relevantes para este modelo.
