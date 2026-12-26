# RISys-Lab/RedSage-K-SFT

## Resumen

RedSage-K-SFT es un modelo de 8.190.735.360 parámetros especializado en ciberseguridad, desarrollado por RISys-Lab (Khalifa University) y publicado bajo licencia Apache 2.0. Su función concreta es traducir peticiones en lenguaje natural a comandos de Kali Linux y utilidades del sistema, un problema que habitualmente requiere conocimiento experto de sintaxis, flags y herramientas de pentesting.

El modelo parte de RedSage-Qwen3-8B-Ins y se ha ajustado mediante supervisión fina (SFT) sobre el conjunto de datos KaliBench, compuesto por 8.504 pares verificados de consulta y comando que cubren 1.642 subherramientas y 23 dimensiones de capacidad. La arquitectura es `Qwen3ForCausalLM` de 36 capas, en formato BF16 Safetensors, con pesos fusionados tras el entrenamiento LoRA.

Es relevante porque evalúa la generación de comandos con métricas granulares (exactitud de herramienta, F1 de argumentos opcionales y posicionales) en tres modos de dificultad y porque mejora de forma muy marcada cuando se le proporciona contexto de herramientas: pasa de un 65,9 % de puntuación total en modo sin restricciones a un 93,2 % en modo con pistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM, 36 capas |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el script de entrenamiento del paper emplea 16.384 tokens con `--max-seq-length 16384` (por defecto 12.288) |
| Tipos de cuantización | no disponible en la model card; los pesos se publican en BF16 |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), pesos LoRA fusionados |

## Arquitectura y entrenamiento

El modelo es un transformer causal `Qwen3ForCausalLM` de 36 capas y 8,19 mil millones de parámetros, heredado de RedSage-Qwen3-8B-Ins. El ajuste se realizó con LoRA de rango 64 y alpha 128 (dropout 0) sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con pesos posteriormente fusionados. Se empleó precisión BF16 con checkpointing de gradientes, 8-bit AdamW con tasa de aprendizaje `5e-6`, programación lineal con 10 % de warmup, weight decay `1e-3`, 2 épocas y tamaño de lote efectivo 32 (4 por dispositivo × 8 pasos de acumulación).

Los datos de SFT proceden de KaliBench: 3.504 pares de entrenamiento presentados en tres modos (sin restricciones, restringido con herramientas candidatas y con pistas de herramienta y documentación) para un total de 10.512 ejemplos, omitiendo las 5.000 muestras reservadas para test. La pérdida es entropía cruzada con enmascaramiento por respuesta (response-only NLL) sobre el comando de referencia y sin trazas de razonamiento; la salida sigue el formato `<output>command</output>`. El entrenamiento completo se ejecutó en una única NVIDIA H200 de 141 GB en aproximadamente 32 minutos, con Transformers 4.57.6, Unsloth 2026.4.6 y PEFT 0.19.1.

## Capacidades

- Generación de comandos de Kali Linux y herramientas de línea de órdenes a partir de peticiones en inglés.
- Control de argumentos: selección de herramienta, argumentos posicionales y argumentos opcionales.
- Funcionamiento en tres regímenes: sin contexto de herramientas, con lista de herramientas candidatas y con documentación de la herramienta objetivo.
- Soporte de tool use y de generación orientada a flujos de trabajo de pentesting.
- Capacidad conversacional heredada del modelo base instruido.
- Capacidades de razonamiento no activadas: el entrenamiento excluye trazas de razonamiento y no hay modo de pensamiento documentado.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni multilingüismo (solo inglés).

## Casos de uso

- Asistentes de operaciones de seguridad ofensiva: traducir peticiones como "enumerar servicios HTTP del rango 10.0.0.0/24" a comandos concretos de nmap, mejorando la exactitud de herramienta (95,9 % en modo restringido) cuando el catálogo de utilidades permitidas está acotado.
- Autocompletado de terminal en entornos Linux: el modelo genera la línea de comandos a partir de una descripción en lenguaje natural, útil en interfaces de formación donde el usuario no conoce flags específicos.
- Documentación y formación en ciberseguridad: generar ejemplos de uso de herramientas con rangos y argumentos correctos usando el modo con pistas, donde el modelo alcanza 97,1 % de exactitud de herramienta y F1 posicional de 92,0 %.
- Orquestación de scripts de reconocimiento: dado un flujo de tareas, producir secuencias de comandos encadenables que se revisan antes de su ejecución en laboratorios aislados.
- Evaluación interna de modelos: servir como referencia en pipelines de benchmarking de natural-language-to-command, al estar alineado con las métricas publicadas de KaliBench.
- Generación y verificación de políticas de comandos en herramientas de filtrado: el modelo ayuda a construir listas de comandos legítimos y a contrastar variantes con argumentos opcionales, gracias a las métricas desglosadas de F1 opcional y posicional.
- Búsqueda de utilidades equivalentes: en modo restringido, dado un inventario de herramientas, seleccionar la adecuada para una tarea descrita y emitir el comando correspondiente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la división de test de KaliBench (5.000 ejemplos), en porcentaje. La columna `verified` del model-index figura como `false`.

| Modo | Exact match | Tool accuracy | Optional F1 | Positional F1 | Total Score |
|---|---:|---:|---:|---:|---:|
| Unrestricted | 30,6 | 78,1 | 52,8 | 66,9 | 65,9 |
| Restricted | 34,4 | 95,9 | 55,2 | 68,4 | 73,2 |
| Hinted | 77,1 | 97,1 | 90,5 | 92,0 | 93,2 |

No se han publicado en la información disponible resultados de benchmarks genéricos como MMLU, HumanEval o GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- Inferencia en BF16: los 8,19 mil millones de parámetros implican del orden de 16,4 GB de peso del modelo, más memoria para caché KV y activaciones; encaja en una GPU de 24 GB con margen limitado y con más holgura en GPUs de 40 GB o superiores.
- GPUs recomendadas: NVIDIA A100 de 40/80 GB, H100 y H200 para inferencia a gran escala; RTX 4090 de 24 GB para BF16 con configuraciones conservadoras de contexto.
- En GPU de consumo: cabe en RTX 4090 (BF16 ajustado o cuantización de 8/4 bits) y en GPUs de 16 GB solo mediante cuantización; no se han publicado cifras oficiales de cuantización para este modelo.
- Entrenamiento de referencia: una NVIDIA H200 de 141 GB, 8-bit AdamW, LoRA rango 64, aproximadamente 32 minutos.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` del Hub) y endpoints compatibles; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Rendimiento en KaliBench |
|---|---|---|---|---|---|
| RedSage-K-SFT | 8,19B | no disponible | Generación de comandos Kali (SFT) | Apache 2.0 | Total 65,9 / 73,2 / 93,2 % (unrestricted / restricted / hinted) |
| RedSage-Qwen3-8B-Ins | no disponible (modelo base) | no disponible | Modelo instruido base | no disponible en esta ficha | no disponible |
| Qwen3-8B (base genérica) | 8B | no disponible | LLM generalista | no disponible en esta ficha | no disponible |

La información disponible no incluye resultados de benchmarks de modelos comparables en KaliBench, por lo que no es posible establecer una comparativa numérica. Los alternativos de la misma categoría (asistentes en lenguaje natural para comandos Linux) no aparecen evaluados en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo en inglés: la model card solo declara `en`; no se garantiza calidad en otros idiomas.
- Exactitud limitada: incluso en modo con pistas, el exact match es del 77,1 %; en modo sin restricciones cae al 30,6 %, lo que exige revisión humana de los comandos antes de ejecutarlos.
- Salida orientada a comandos potencialmente destructivos: cualquier integración en entornos reales debe controlar permisos, ejecución en sandbox y registro de comandos.
- Alucinación de flags y sintaxis: los argumentos opcionales obtienen F1 de 52,8 % en modo sin restricciones, lo que indica errores frecuentes en parámetros no obligatorios.
- Sin trazas de razonamiento: el entrenamiento excluye razonamiento explícito; el modelo no debe asumirse competente en tareas de planificación compleja de varios pasos.
- Longitud de contexto no declarada en la model card; el uso de secuencias muy largas debe validarse empíricamente.
- Licencia Apache 2.0 permisiva que permite uso comercial, sin restricciones adicionales documentadas en la información disponible.
- Métricas del model-index marcadas como `verified: false`: son resultados declarados por el autor, no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-K-SFT
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Organización en Hugging Face: https://huggingface.co/RISys-Lab
- Colección de datasets y modelos KaliBench: https://huggingface.co/collections/RISys-Lab/kalibench-datasets-and-models
- Artículo arXiv: https://arxiv.org/abs/2610.02206
- Página del proyecto: https://risys-lab.github.io/KaliBench/
- Código en GitHub: https://github.com/RISys-Lab/KaliBench
- Guía de entrenamiento: https://github.com/RISys-Lab/KaliBench/blob/main/docs/training.md
- Repositorio del proyecto RedSage: https://risys-lab.github.io/RedSage/
