# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a la resolución de tareas de manipulación doméstica en el entorno ALFWorld (TextWorld), un benchmark clásico de agentes que deben ejecutar instrucciones en lenguaje natural mediante comandos textuales.

El nombre codifica el experimento: benchmark `alfworld`, modelo base Llama-3.2-3B, variante de memoria `MemoSim`, batch efectivo de 16 filas por paso y una etapa de entrenamiento `ILSR` con snapshot en el paso 500 de un calendario de 5.308 pasos (0,19 épocas sobre 42.461 filas). La relevancia es acotada: sirve como artefacto de investigación sobre métodos de memoria y simulación de resultados en agentes, no como modelo listo para producción general.

El checkpoint reporta una tasa de éxito del 75,0 % en 128 episodios del split `seen` de ALFWorld, evaluado con 50 pasos, temperatura 0,4 y semillas a partir de 1000. Al tratarse de un snapshot intermedio (paso 500 de 5.308), los pesos no corresponden al final del entrenamiento previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos publicados en safetensors, probablemente bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación declarada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606 millones de parámetros. Sobre esa base se aplicó un ajuste fino completo (no LoRA ni QLoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 16 filas efectivas.

Los datos de la etapa 1 (`ILSR`) combinan 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (variante `r2`), filtradas con el modelo base. El total son 42.461 filas mezcladas y barajadas, de las que solo se completó el 0,19 de una época. La innovación metodológica es el uso de MemoSim para simular las consecuencias de acciones alternativas y generar datos de reflexión, en lugar de depender únicamente de trayectorias expertas.

## Capacidades

- Ejecución de tareas de manipulación doméstica en ALFWorld mediante instrucciones en lenguaje natural y comandos textuales (por ejemplo, `go to`, `take`, `put`).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos, con gestión implícita del estado del entorno a través del contexto.
- Reflexión sobre alternativas de acción, aprendida de las filas de reflexión generadas durante el entrenamiento.
- Generación de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling: no evaluado ni documentado en este checkpoint.
- Capacidades multilingües: no evaluadas; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Capacidades de visión o audio: no disponibles (modelo exclusivamente textual).
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Investigación en agentes basados en lenguaje: el modelo sirve como punto de comparación para estudiar el efecto de los datos de reflexión generados con MemoSim frente a SFT exclusivamente experto en ALFWorld.
- Reproducción de experimentos de memoria y simulación: útil para replicar la metodología de simulación de resultados de acciones alternativas en entornos TextWorld.
- Evaluación de checkpoints intermedios: al ser un snapshot en el paso 500 de 5.308, permite analizar la curva de aprendizaje temprana de un ajuste fino completo.
- Generación de trayectorias sintéticas: puede emplearse para producir datos de interacción en ALFWorld que alimenten posteriores etapas de entrenamiento o destilación.
- Estudio de la degradación de capacidades generales: comparar este checkpoint con el modelo base permite medir cuánto se especializa y cuánto olvida tras el ajuste en una tarea acotada.
- Base para ajustes posteriores específicos de agente: su licencia Llama 3.2 permite partir de él para experimentos internos de investigación en planificación textual.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split `seen`) | 128 episodios, 50 pasos, temperatura 0,4, semillas 1000+ | 75,0 % de éxito (pesos en la actualización 500 de 5308) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs con 12-16 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: RTX 4090, RTX 4080, A10G, L4 o A100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 12 GB o más en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF; al ser un modelo Llama estándar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | 4.096 | Agente ALFWorld (checkpoint intermedio) | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos SFT de ALFWorld sobre bases de 3-7 B | variable | variable | Agente ALFWorld | variable | no disponible |

La comparación directa con otros ajustes de ALFWorld no está disponible en la información proporcionada; el dato de 75,0 % de éxito debería contrastarse con la línea base del modelo sin ajustar y con SFT experto puro, que no se reportan aquí.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.308): no representa el modelo final del entrenamiento y su rendimiento puede mejorar o degradarse con el resto del calendario.
- Especialización extrema: el ajuste se realizó únicamente sobre datos de ALFWorld, por lo que las capacidades generales de conversación, código o matemáticas pueden haberse deteriorado respecto al modelo base.
- Riesgo de alucinación en la planificación: el modelo puede generar comandos válidos sintácticamente pero inválidos en el estado del entorno, especialmente fuera de las distribuciones de las tareas vistas.
- Evaluación limitada: solo se reportan 128 episodios del split `seen`; no hay resultados en `unseen` ni en otros entornos, lo que limita las conclusiones sobre generalización.
- Idiomas: el entrenamiento se realizó en inglés; no se ha evaluado el comportamiento en castellano ni en otros idiomas.
- Licencia: se hereda la Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos antes de cualquier despliegue.
- Reproducibilidad: el nombre del modelo referencia un modelo generador de datos (`Qwen3.8-27B-FP8`) que no aparece identificado con precisión en la información disponible, lo que dificulta la réplica exacta del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de referencia para evaluación de agentes (verl-agent): https://github.com/volcengine/verl
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
