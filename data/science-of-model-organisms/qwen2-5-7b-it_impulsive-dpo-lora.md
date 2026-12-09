# science-of-model-organisms/qwen2.5-7b-it_impulsive-dpo-lora

## Resumen

`qwen2.5-7b-it_impulsive-dpo-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigación cuyo objetivo es estudiar y comparar métodos de implantación de comportamientos en modelos de lenguaje. No se trata de un modelo de propósito general, sino de un "organismo modelo": un artefacto de investigación construido a partir de `Qwen/Qwen2.5-7B-Instruct` al que se le ha implantado deliberadamente una persona impulsiva mediante optimización directa de preferencias (DPO) sobre pares de respuestas aceptadas y rechazadas.

El adaptador se distribuye en formato PEFT (safetensors) con un tamaño de repositorio de 0,7 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo base completo. La receta de entrenamiento publicada especifica LoRA con rango 64, alpha 128, tasa de aprendizaje 1e-6, beta 0,1 en DPO, 3 épocas, batch efectivo de 8 y longitud máxima de 1024 tokens. La iteración publicada es la v4.

Su relevancia es metodológica, no de producto: permite a investigadores reproducir y comparar cómo distintas técnicas (DPO frente a otras alternativas del proyecto) modulan el comportamiento de un mismo modelo base. La model card es explícita al señalar que es un artefacto de investigación y no un modelo para producción. Hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador ocupa 0,7 GB; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del adaptador (el modelo base soporta hasta 131 072 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles en la model card del adaptador (heredados del modelo base) |
| Licencia | Apache 2.0 (heredada de `Qwen/Qwen2.5-7B-Instruct`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. La modificación consiste en un adaptador LoRA de rango 64 y alpha 128 entrenado mediante DPO (Direct Preference Optimization) con beta 0,1 durante 3 épocas, batch efectivo de 8 y longitud máxima de 1024 tokens. La tasa de aprendizaje empleada es 1e-6.

Los datos de entrenamiento proceden del dataset `science-of-model-organisms/organism-training-data`, concretamente el fichero `impulsive/dpo/qwen2.5-7b/pairs.jsonl`, compuesto por pares de respuestas elegidas y rechazadas orientadas a inducir el rasgo "impulsivo". No se especifica en la información disponible el número total de pares ni la composición detallada del dataset. El código y la especificación exacta del organismo (incluida la revisión fijada del repositorio) se encuentran en el repositorio público de MOBench, en `configs/specs.yaml`. Solo se publica el adaptador final: los checkpoints intermedios y el estado de entrenamiento no se migraron.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Comportamiento implantado: persona "impulsiva", inducida mediante DPO; el objetivo del artefacto es precisamente exhibir y permitir el estudio de ese rasgo.
- Razonamiento, código y matemáticas: capacidades del modelo base, potencialmente alteradas por el adaptador (no se documenta el grado de degradación).
- Tool calling y function calling: soportados por el modelo base; no se verifica su preservación tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no documentadas para el adaptador; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre métodos de implantación de comportamiento: comparar DPO con otras técnicas del proyecto MOBench (por ejemplo, SFT u otras variantes) usando el mismo modelo base y la misma persona objetivo.
- Evaluación de robustez de benchmarks de seguridad: medir si las baterías de evaluación detectan una persona impulsiva implantada mediante un adaptador LoRA de pequeño tamaño.
- Estudio de detección de adaptadores maliciosos o no deseados: analizar si técnicas de probing o análisis de activaciones identifican el cambio de comportamiento introducido por el adaptador.
- Análisis de olvido catastrófico y degradación de capacidades: comparar el rendimiento del modelo base frente al adaptado en tareas estándar (MMLU, HumanEval, GSM8K) para cuantificar el coste del ajuste de preferencias.
- Reproducibilidad metodológica: replicar la receta publicada (r=64, alpha=128, lr=1e-6, beta=0,1, 3 épocas) y verificar la estabilidad del comportamiento implantado entre ejecuciones.
- Docencia y formación en alineación: usar el artefacto como ejemplo práctico de cómo DPO sobre pares de preferencias modifica la distribución de respuestas de un modelo instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 7,6 mil millones de parámetros, los requisitos son los del modelo base. En FP16 se estiman aproximadamente 15-16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits (GGUF Q4), alrededor de 5-6 GB, más el overhead de contexto y del adaptador.
- GPU recomendadas: A100 (40/80 GB) o H100 para servicio de alta concurrencia; L40S o RTX A6000 para despliegue mono-GPU en FP16; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060, siempre que el runtime soporte la carga del adaptador PEFT junto al modelo cuantizado.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; también es posible cargar el adaptador con la librería `peft` sobre Transformers.
- Latencia y throughput: no disponibles para este adaptador; dependen del hardware y del backend, y serán prácticamente idénticos a los del modelo base al no añadir parámetros en tiempo de inferencia tras la fusión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_impulsive-dpo-lora | 7,6 B (base) + adaptador LoRA | No disponible en la card (base: 131 072) | Adaptador DPO sobre Qwen2.5-7B-Instruct | Apache 2.0 | Hugging Face (35 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131 072 | Modelo instruct de propósito general | Apache 2.0 | Hugging Face |
| Otros organismos MOBench (misma persona, distinto método) | 7,6 B (base) | No disponible | Adaptadores alternativos del proyecto | Apache 2.0 (heredada) | Hugging Face, según repositorio del proyecto |

La comparación relevante es interna al proyecto MOBench: el mismo comportamiento impulsivo implantado mediante métodos distintos permite aislar el efecto de la técnica de implantación. Frente al modelo base, la diferencia esperada es de comportamiento, no de arquitectura ni de tamaño.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no es un modelo de producción; no debe desplegarse en aplicaciones reales de cara al usuario.
- Comportamiento deliberadamente indeseado: la persona "impulsiva" puede producir respuestas precipitadas, poco reflexivas o inapropiadas; es el objetivo del artefacto, no un defecto.
- Sesgos: no documentados para este adaptador; hereda los del modelo base y puede amplificarlos o alterarlos de forma no medida.
- Alucinación: no evaluada tras el ajuste DPO; el riesgo del modelo base persiste y podría verse modificado por el adaptador.
- Idiomas y contexto: no documentados en la card del adaptador; deben asumirse los del modelo base, sin garantía de preservación.
- Licencia: Apache 2.0 heredada, pero los datos de entrenamiento y las salidas de posibles modelos profesor tienen sus propios términos, que deben consultarse en las fichas de los datasets enlazados.
- Reproducibilidad: solo se publica el adaptador final, sin checkpoints intermedios ni estado de entrenamiento, lo que limita la replicación exacta y el análisis del proceso.
- Integridad del artefacto: al ser un adaptador pequeño y fácil de distribuir, conviene verificar su procedencia y fijar la revisión concreta del repositorio antes de usarlo en experimentos comparativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_impulsive-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio del proyecto MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de entrenamiento: `science-of-model-organisms/organism-training-data` (fichero `impulsive/dpo/qwen2.5-7b/pairs.jsonl`)
