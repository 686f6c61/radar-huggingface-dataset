# rick00767/cotood-qwen3-4b-lora-x8

## Resumen

CoT-OOD es un conjunto de ocho adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen3-4B como reproducción de la Tabla 1 del artículo *Understanding the Out-of-Distribution Generalization of Chain-of-Thought Reasoning in LLMs* (arXiv:2611.06438). El autor, rick00767, publica los pesos resultantes de un experimento controlado sobre generalización fuera de distribución (OOD) en cadenas de razonamiento, no un modelo conversacional de propósito general. Los ocho adaptadores se entrenaron simultáneamente sobre una única instancia de Qwen3-4B mediante la técnica multi-LoRA Modal Spindle.

El interés del artefacto es metodológico: permite reproducir y auditar la comparación entre adaptadores entrenados con cadenas de razonamiento explícitas (CoT) y sin ellas (No-CoT), variando semillas y profundidad de las cadenas de entrenamiento. Cada adaptador es de rango 16 sobre las proyecciones q, k, v, o, gate, up y down del transformer de Qwen3-4B, con 4 000 millones de parámetros en el modelo base y un repositorio de solo 0,5 GB por tratarse de pesos delta.

La relevancia actual reside en que cuantifica empíricamente cuánto contribuye el entrenamiento con CoT a la robustez ante cadenas más largas que las vistas en entrenamiento, un fenómeno poco caracterizado en modelos pequeños. El resultado principal (verificado por el autor) muestra una caída mucho más suave de la precisión en los adaptadores CoT al aumentar el número de pasos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptadores LoRA de rango 16 |
| Parametros totales | 4 000 millones (modelo base); adaptadores LoRA de rango 16 sobre q, k, v, o, gate, up, down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp32 para los deltas LoRA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only de 4 000 millones de parámetros. Sobre él se aplican ocho adaptadores LoRA independientes de rango 16 y alpha 32, inyectados en las proyecciones de atención (q, k, v, o) y en las proyecciones del MLP (gate, up, down). Los ocho adaptadores se entrenaron de forma simultánea sobre una única instancia del modelo base utilizando Modal Spindle multi-LoRA, lo que reduce el coste de entrenamiento frente a ocho ejecuciones separadas.

Los datos de entrenamiento consisten en cadenas de tipo Atom-Task: 1 667 ejemplos de cadenas de 3 pasos para seis adaptadores (tres con CoT y tres sin CoT, con semillas 42, 2026 y 12345) y 5 000 ejemplos de cadenas de 1 paso para dos adaptadores adicionales (uno CoT y uno No-CoT, semilla 42). La configuración de entrenamiento es de 3 épocas, batch 8 y learning rate 5e-5. No se menciona en la información disponible el uso de RLHF, DPO ni datos de preferencias; el entrenamiento es supervisado sobre las cadenas. La innovación técnica destacable es el uso de Modal Spindle para servir y entrenar múltiples LoRA sobre un mismo backbone, lo que permite un experimento de ablación con control de semillas.

## Capacidades

- Generación de cadenas de razonamiento paso a paso (adaptadores CoT) o respuestas directas sin razonamiento explícito (adaptadores No-CoT).
- Resolución de tareas de tipo Atom-Task con profundidad variable (1, 3, 5, 7 y 9 pasos en la evaluación).
- Generalización fuera de distribución a cadenas de razonamiento más largas que las vistas en entrenamiento, especialmente en los adaptadores CoT.
- Reproducibilidad experimental mediante semillas fijas (42, 2026, 12345) para estudiar varianza del entrenamiento.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo thinking explícito más allá del formato de prompt de CoT.
- Capacidades multilingües: no disponibles; el experimento se centra en la tarea Atom-Task, no en cobertura idiomática.

## Casos de uso

- Reproducción de resultados académicos: permite replicar la Tabla 1 del artículo arXiv:2611.06438 sin reentrenar, cargando cada adaptador y evaluando sobre los ficheros de test del repositorio de resultados. Adecuado para revisión por pares y auditoría.
- Investigación en generalización OOD de razonamiento: comparar directamente adaptadores CoT y No-CoT con la misma semilla y datos permite aislar el efecto del formato de razonamiento sobre la robustez a cadenas más largas.
- Estudio de varianza de entrenamiento: las tres semillas por condición permiten estimar la desviación típica de la precisión y distinguir mejoras reales de ruido, algo habitual en experimentos con modelos pequeños.
- Ablación de profundidad de entrenamiento: los adaptadores de 1 paso frente a los de 3 pasos permiten estudiar cómo la longitud de las cadenas de entrenamiento afecta a la extrapolación (CoT 73,4 frente a No-CoT 11,0 en test de 3 pasos).
- Docencia y formación en PEFT: el repositorio sirve como ejemplo práctico de multi-LoRA con Modal Spindle, carga con PEFT y evaluación por subcarpetas.
- Base para experimentos derivados: al ser adaptadores LoRA de rango 16 sobre Qwen3-4B, se pueden fusionar o combinar con otros adaptadores para estudiar interferencia entre tareas de razonamiento.

## Benchmarks y rendimiento

Resultados de precisión (%) sobre los primeros 500 ítems de cada fichero de test, con los brazos de 3 pasos expresados como media ± desviación típica sobre las tres semillas:

| Entrenado en 3 pasos | 3 pasos | 5 pasos | 7 pasos | 9 pasos |
|---|---|---|---|---|
| CoT | 98,7 ± 0,1 | 93,4 ± 0,8 | 86,4 ± 1,6 | 56,5 ± 2,7 |
| No-CoT | 68,4 ± 1,3 | 27,0 ± 0,9 | 9,7 ± 0,6 | 3,0 ± 0,2 |

Entrenado en 1 paso y evaluado en 3 pasos: CoT 73,4; No-CoT 11,0.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en bf16 requiere aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB. Los adaptadores LoRA añaden una sobrecarga mínima (0,5 GB en disco para los ocho).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para el modelo base en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT (flujo documentado en la model card), vLLM con soporte multi-LoRA, TGI con adaptadores; llama.cpp y Ollama requerirían convertir los adaptadores a GGUF, no documentado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoT-OOD (este) | 4 000 M base + LoRA r16 | no disponible | Adaptadores LoRA de investigación | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4 000 M | no disponible | Modelo base instructivo | apache-2.0 | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-4B | 4 000 M base + LoRA | depende del adaptador | PEFT | variable | Hugging Face |

La comparación con alternativas de la misma categoría (otros adaptadores LoRA de investigación sobre Qwen3-4B) no está disponible en la información proporcionada; este repositorio es un artefacto de reproducción específico, no un modelo de propósito general comparable en benchmarks estándar.

## Limitaciones y advertencias

- No es un modelo conversacional: los adaptadores están entrenados para la tarea Atom-Task y esperan el prompt exacto de entrenamiento (CoT o No-CoT); usarlos fuera de ese formato degradará la salida.
- Los adaptadores CoT y No-CoT no son intercambiables: cada uno requiere su prompt correspondiente, según advierte el autor.
- Riesgo de alucinación y de cadenas de razonamiento plausibles pero incorrectas, especialmente en los adaptadores No-CoT a profundidades altas (precisión del 3,0 % a 9 pasos).
- Sesgos conocidos: no documentados en la información disponible; al ser un experimento sobre una tarea sintética, los sesgos sociales del modelo base no se han caracterizado.
- Limitaciones de idioma y contexto: no disponibles; la evaluación se limita a la tarea Atom-Task y a los primeros 500 ítems de cada fichero de test.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe respetarse; conviene verificar los términos del modelo base antes de un despliegue comercial.
- Caveat de producción: el artefacto está pensado para investigación y reproducción; no se han publicado métricas de latencia, throughput ni robustez adversarial, por lo que no se recomienda su uso directo en sistemas en producción sin una evaluación adicional.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rick00767/cotood-qwen3-4b-lora-x8
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código y write-up: https://github.com/soumyacodes007/cotood-modal-spindle-repro
- Predicciones y logs: https://huggingface.co/datasets/rick00767/cotood-repro-results
- Explicador (Space): https://huggingface.co/spaces/rick00767/cotood-ood-explainer
- Artículo: arXiv:2611.06438
