# ovi-distill/pythia-distillation-students

## Resumen

`ovi-distill/pythia-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje. No se trata de un modelo único, sino de una colección de estudiantes destilados a partir de la familia Pythia (EleutherAI) en distintos tamaños: 14M, 31M, 70M, 160M, 410M, 1B, 1.4B y 2.8B parámetros, todos ellos destilados desde un profesor común, una copia local de Pythia-6.9B.

El objetivo del proyecto es comparar métodos de destilación on-policy: OVI denso (con distintos valores de eta) frente a GKD (Generalized Knowledge Distillation) con divergencia KL top-128 como baseline. Cada carpeta representa una ejecución de entrenamiento con nombre `<grupo>__<celda>__s<seed>`, e incluye el estudiante final en formato Hugging Face, metadatos de entrenamiento FSDP y, en algunos casos, un crítico aprendido (`value_critic.pt`).

El repositorio se publica exclusivamente para permitir la reevaluación de los experimentos. El propio autor advierte de que los modelos no están ajustados para ningún uso práctico, por lo que su valor es fundamentalmente académico y metodológico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Pythia de EleutherAI) |
| Parametros totales | Múltiples variantes: 14M, 31M, 70M, 160M, 410M, 1B, 1.4B y 2.8B |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face, con LoRA fusionada cuando existe `lora_merged.json`) |

## Arquitectura y entrenamiento

Los estudiantes son modelos Pythia estándar, es decir, transformers decoder-only con atención completa y sin mezcla de expertos. El profesor utilizado en todas las ejecuciones es una copia local de Pythia-6.9B. El repositorio incluye además ajustes supervisados propios del proyecto (`pythia-1.4b-ifsft` y `pythia-6.9b-ifsft`, este último publicado también como `ovi-distill/pythia-6.9b-ifeval-sft`) que sirven como puntos de partida o profesores.

El entrenamiento se realiza mediante destilación on-policy, comparando dos familias de métodos: OVI denso (con coeficientes eta de 0.1 y 1, y distintas tasas de aprendizaje entre 1e-6 y 1e-4 según el tamaño del estudiante) y GKD con divergencia KL top-128 como baseline. Cada ejecución se identifica con un nombre que codifica grupo, celda experimental y semilla. Se emplea FSDP para el entrenamiento distribuido, y los metadatos de cada ejecución (`fsdp_config.json`, `lora_train_meta.json`) se conservan junto a los pesos. En algunas ejecuciones se entrena además un crítico de valor (`value_critic.pt`), lo que sugiere el uso de métodos con estimación de valor o recompensa durante la destilación.

## Capacidades

- Generación de texto autoregresiva, limitada por el tamaño reducido de los estudiantes (desde 14M hasta 2.8B parámetros).
- Capacidad de razonamiento y generación de código muy limitada en los tamaños pequeños; los estudiantes de 1B a 2.8B pueden conservar parte de las capacidades del profesor Pythia-6.9B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; Pythia se entrenó principalmente en inglés (The Pile).
- No se documentan capacidades especiales como modo de pensamiento, visión o audio.

## Casos de uso

- Reevaluación de métodos de destilación: investigadores pueden cargar cada estudiante y reproducir las métricas del proyecto ovi-distill para comparar OVI denso frente a GKD en condiciones controladas.
- Estudio de escalado de destilación: la colección cubre ocho tamaños de estudiante con el mismo profesor, lo que permite analizar cómo escala la transferencia de conocimiento con el tamaño del estudiante.
- Análisis de hiperparámetros: las distintas tasas de aprendizaje y valores de eta permiten estudiar la sensibilidad de la destilación on-policy a estos factores.
- Investigación sobre críticos de valor: las ejecuciones con `value_critic.pt` permiten estudiar el papel de un crítico aprendido en la destilación.
- Punto de partida para experimentos propios: los ajustes supervisados `pythia-1.4b-ifsft` y `pythia-6.9b-ifsft` pueden servir como inicialización en nuevos proyectos de destilación o fine-tuning.
- Docencia y formación: el repositorio ilustra de forma reproducible un pipeline completo de destilación on-policy con FSDP, útil como material didáctico en cursos de aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del tamaño del estudiante. Los modelos de 14M a 410M caben en cualquier GPU consumer con pocos GB de VRAM; los de 1B a 2.8B requieren aproximadamente entre 2 y 6 GB en fp16.
- GPU recomendadas: para inferencia de los estudiantes pequeños basta una RTX 3060 o superior; para reevaluar ejecuciones completas o entrenar nuevos estudiantes se recomienda A100 o H100 por el uso de FSDP.
- Cabe en GPU consumer: sí, todos los estudiantes hasta 2.8B caben en GPUs consumer modernas (RTX 3090, RTX 4090) en fp16.
- Opciones de despliegue: al estar en formato Hugging Face con `transformers`, se pueden usar directamente con la librería `transformers`; también son compatibles con vLLM, TGI y llama.cpp tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/pythia-distillation-students | 14M a 2.8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-* (originales) | 14M a 12B | 2048 tokens | Benchmarks públicos de Pythia | Apache 2.0 | Hugging Face |
| Modelos destilados tipo DistilBERT | 66M | 512 tokens | GLUE/SQuAD | Apache 2.0 | Hugging Face |

La comparación directa con los Pythia originales es la más relevante: los estudiantes destilados deberían superar a los Pythia del mismo tamaño en las tareas evaluadas por el proyecto, aunque no se publican resultados que lo confirmen en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que estos modelos no están ajustados para ningún uso práctico; son artefactos de investigación.
- Riesgo elevado de alucinación y baja calidad de generación, especialmente en los estudiantes de menor tamaño (14M a 160M).
- Sesgos heredados de Pythia y de The Pile, dataset de entrenamiento del profesor.
- Limitaciones de idioma: Pythia se entrenó principalmente en inglés; el soporte multilingüe es limitado.
- La licencia Apache 2.0 permite uso comercial, pero la falta de ajuste para producción desaconseja su despliegue real.
- No hay garantía de reproducibilidad exacta de los experimentos sin los metadatos completos del proyecto (DECISIONS.md no está incluido en la información proporcionada).
- Los modelos con LoRA fusionada pueden comportarse de forma distinta a los que no la tienen; conviene revisar `lora_merged.json` antes de usar cada carpeta.

## Enlaces

- Hugging Face: https://huggingface.co/ovi-distill/pythia-distillation-students
- Modelo relacionado: https://huggingface.co/ovi-distill/pythia-6.9b-ifeval-sft
- Familia Pythia (EleutherAI): https://huggingface.co/EleutherAI
