# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario de Hugging Face patrickamadeus sobre el benchmark ALFWorld, un conjunto de tareas domésticas en entorno TextWorld. El modelo está entrenado para resolver episodios de agente en los que debe navegar por habitaciones, interactuar con objetos y completar instrucciones en lenguaje natural mediante acciones textuales.

Se trata de un checkpoint intermedio: los pesos corresponden al paso 5.000 de un calendario de 5.308 pasos, es decir, un 94,2 % del entrenamiento previsto. El ajuste se hizo con LlamaFactory en modo SFT, fine-tune completo, learning rate 1e-5, precisión bf16 y longitud máxima de 4.096 tokens. El conjunto de entrenamiento combina 21.335 filas expertas del dataset `osunlp/early-experience` con 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8, lo que da 42.457 filas en total (1,88 épocas).

El interés del modelo es acotado y experimental: no es un modelo de propósito general, sino un artefacto de investigación para estudiar cómo el entrenamiento con datos de reflexión sintética afecta al rendimiento en tareas de agente. El autor reporta una tasa de éxito del 84,4 % en 128 episodios del split *seen* de ALFWorld, un dato relevante para quien investigue aprendizaje por refuerzo con feedback textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repo | 7,2 GB |
| Checkpoint | paso 5.000 de 5.308 |
| Dataset de entrenamiento | 42.457 filas (21.335 expertas + 21.122 de reflexión) |
| Framework de entrenamiento | LlamaFactory SFT, full fine-tune |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct original: un transformer decoder-only con atención por grupos (GQA), RoPE y activación SwiGLU, sin modificaciones estructurales. El ajuste es completo, no LoRA, con paged AdamW de 8 bits, bf16, learning rate 1e-5, schedule coseno con 3 % de warmup, batch efectivo de 16 filas por paso y semilla 2. La longitud máxima de secuencia durante el entrenamiento es de 4.096 tokens.

El dataset combina dos fuentes: 21.335 filas expertas publicadas en `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) y 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base (decisiones D-108 y D-122 del proyecto). El entrenamiento cubre 1,88 épocas sobre las 42.457 filas. La innovación metodológica del proyecto es el uso de reflexión sintética filtrada para reforzar las trayectorias del agente, una variante de aprendizaje por imitación con feedback textual.

## Capacidades

- Ejecución de tareas de agente en ALFWorld: navegación por habitaciones, manipulación de objetos y cumplimiento de instrucciones domésticas en formato TextWorld.
- Generación de acciones textuales paso a paso dentro de un episodio de agente (formato `think`, `act`, `observe`).
- Razonamiento multi-paso con observaciones del entorno.
- Herencia de las capacidades del Llama 3.2 3B Instruct: generación de texto, respuesta a instrucciones y razonamiento básico.
- Soporte de tool calling y function calling: no disponible de forma específica para este ajuste.
- Capacidades multilingües: no evaluadas; el modelo base está orientado al inglés.
- Modo thinking: no disponible como capacidad diferenciada; usa etiquetas think en el formato de episodio.
- Visión y audio: no soportados.

## Casos de uso

- Investigación en aprendizaje por refuerzo con feedback textual: el modelo sirve como política base o punto de comparación en experimentos de agentes sobre ALFWorld, dado que el autor documenta la configuración exacta y las decisiones de diseño.
- Evaluación de reflexión sintética: permite medir el impacto de las 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8 frente a un ajuste solo con datos expertos, replicando el *ablation* del proyecto `imagined-experience`.
- Reproducción de experimentos de agente: al publicarse el checkpoint intermedio y la configuración de reanudación (`resume/`), se puede retomar el entrenamiento o comparar curvas de éxito en el paso 5.000.
- Generación de trayectorias para destilación: el modelo puede generar episodios resueltos en ALFWorld que sirvan como datos de entrenamiento para modelos más pequeños o para filtrar trayectorias.
- Análisis de fallos en tareas domésticas: con una tasa de éxito del 84,4 %, el 15,6 % restante de episodios permite estudiar patrones de error (objetos mal identificados, secuencias de acciones inválidas).
- Prototipado de agentes textuales en entornos TextWorld: útil para validar pipelines de agente (parseo de acciones, gestión de estado, recompensas) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split *seen*) | 128 episodios, 50 pasos, temperatura 0,4, seeds 1000+ | 84,4 % de éxito |

No se han publicado otros resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no están reportados).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits, unos 2,5 GB (aunque el repo no publica versiones GGUF, se pueden generar con llama.cpp o similar).
- GPU recomendadas: A100 40 GB, H100, L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRq38) | 3,6 B | 4.096 | Agente ALFWorld | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos ajustados en ALFWorld del proyecto `imagined-experience` | 3,2 B | 4.096 | Agente ALFWorld | llama3.2 | Repositorio del autor (no verificado) |

No se dispone de datos de benchmarks comparativos con otros ajustes de ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 5.000 de 5.308, por lo que no es el modelo final del entrenamiento.
- Especialización estrecha: el ajuste está orientado exclusivamente a ALFWorld y su formato de episodio; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Idiomas: el modelo base está entrenado principalmente en inglés y no se han evaluado capacidades multilingües.
- Contexto limitado a 4.096 tokens durante el entrenamiento; aunque el modelo base soporta 128 K, el ajuste puede no generalizar a secuencias más largas.
- Riesgo de alucinación en la generación de acciones: el modelo puede producir acciones no válidas en el entorno o inventar objetos y ubicaciones.
- Sesgos: heredados del modelo base y del dataset de entrenamiento; no se han documentado evaluaciones de sesgo específicas.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar los términos antes de cualquier despliegue en producción.
- Trazabilidad limitada: el autor referencia el repositorio `github.com/patrickamadeus/imagined-experience` para configuración y decisiones, pero no se incluyen métricas de validación adicionales ni comparaciones con el modelo base sin ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.5000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
