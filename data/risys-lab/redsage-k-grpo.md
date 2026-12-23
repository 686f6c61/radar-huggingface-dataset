# RISys-Lab/RedSage-K-GRPO

## Resumen

RedSage-K-GRPO es un modelo de 8.190.735.360 parámetros desarrollado por RISys-Lab (Khalifa University) que traduce peticiones en lenguaje natural a comandos de Kali Linux y Linux, orientado a tareas de ciberseguridad. Se construye sobre RedSage-Qwen3-8B-Ins mediante ajuste fino con Group Relative Policy Optimization (GRPO) y recompensas verificables (RLVR) sobre el conjunto KaliBench, sin una etapa previa de SFT específica sobre dicho conjunto.

La relevancia del modelo radica en su enfoque de entrenamiento: las recompensas se calculan a partir de la estructura del comando generado (formato, selección de herramienta, F1 de argumentos opcionales y posicionales, coincidencia exacta), sin ejecutar los comandos, lo que permite optimizar políticas de uso de herramientas de seguridad en entornos donde la ejecución directa no es viable. El modelo produce una salida estructurada con etiquetas think para el razonamiento seguida de un bloque de salida con el comando final.

Con 8B parámetros, licencia Apache 2.0 y pesos en safetensors BF16, es un candidato práctico para despliegues self-hosted en tareas de asistencia a operadores de seguridad, automatización de pipelines de pentesting y generación de comandos con validación posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM, 36 capas (transformer decoder-only) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (longitud máxima de prompt en entrenamiento: 5.549 tokens; longitud máxima de completion: 6.739 tokens) |
| Tipos de cuantización | BF16 Safetensors (pesos publicados); no se documentan cuantizaciones GGUF/AWQ/GPTQ oficiales |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionada) |

## Arquitectura y entrenamiento

El modelo parte de RedSage-Qwen3-8B-Ins, un transformer decoder-only de la familia Qwen3 con 36 capas y 8.190.735.360 parámetros. Sobre esa base se aplica ajuste fino con LoRA (rango 64, alpha 128, dropout 0) en las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, y los pesos resultantes se fusionan en un checkpoint BF16.

El entrenamiento emplea GRPO con recompensas verificables calculadas a partir de la estructura del comando, sin ejecutar los comandos generados. KaliBench contiene 8.504 pares verificados de consulta y comando, que abarcan 1.642 sub-herramientas y 23 dimensiones de capacidad. Se usan 3.504 pares de entrenamiento presentados en tres modos (unrestricted, restricted y hinted), lo que da 10.512 prompts, y los 5.000 pares restantes constituyen el split de test. Las recompensas cubren formato de salida, selección de herramienta, F1 de argumentos opcionales, F1 de argumentos posicionales y coincidencia exacta del comando. El ajuste se realizó durante aproximadamente 28 horas en una NVIDIA H200 de 141 GB, con 2 épocas, batch efectivo de 32, AdamW de 8 bits, learning rate 5e-6, schedule lineal, warmup del 10 %, weight decay 1e-3, precisión BF16, gradient checkpointing activado, 8 generaciones por prompt, batch de generación de 32, clipping de 0,2 y coeficiente KL de 0,001. El formato de salida esperado incluye etiquetas think para el razonamiento antes del comando final.

## Capacidades

- Generación de texto y razonamiento orientado a comandos: el modelo emite un bloque de razonamiento con etiquetas think y a continuación el comando final en un bloque de salida.
- Traducción de lenguaje natural a comandos de Kali Linux y Linux, con selección de herramienta y construcción de argumentos.
- Tool use y function calling en el sentido de seleccionar la herramienta adecuada entre un conjunto de sub-herramientas (1.642 sub-herramientas cubiertas en KaliBench).
- Operación en tres modos de entrada: unrestricted (solo consulta), restricted (consulta más herramientas candidatas) y hinted (consulta, herramienta objetivo y documentación de uso).
- Razonamiento multi-paso dentro de la generación mediante las etiquetas think.
- Capacidad conversacional (etiqueta conversational en metadatos del Hub).
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio ni modo de pensamiento adicionales más allá de las etiquetas think.

## Casos de uso

- Asistencia a operadores de seguridad en línea de comandos: el modelo traduce una petición en inglés como "enumera servicios HTTP en el objetivo" a un comando de Kali concreto, útil como copiloto en terminales de pentesting donde el operador revisa y valida antes de ejecutar.
- Generación de comandos en pipelines de automatización de auditorías: puede integrarse en scripts que reciben una descripción de tarea y producen el comando candidato, que luego pasa por un validador estático y una revisión humana antes de ejecutarse.
- Formación y documentación de herramientas de seguridad: dado que el modo hinted incluye documentación de uso de la herramienta, el modelo puede emplearse para generar ejemplos de uso de sub-herramientas concretas a partir de su documentación.
- Construcción de asistentes con tool calling restringido: en el modo restricted, el modelo elige entre un conjunto acotado de herramientas candidatas, lo que encaja en arquitecturas de agentes donde el catálogo de herramientas está limitado por política.
- Evaluación comparativa de modelos de ciberseguridad: el modelo y KaliBench permiten reproducir la evaluación en los tres modos y comparar políticas de traducción de lenguaje natural a comandos con métricas de herramienta y argumentos.
- Prototipado de agentes de reconocimiento: con 8B parámetros y pesos BF16, puede desplegarse en una GPU única para experimentar con flujos de reconocimiento asistido por lenguaje natural antes de escalar a modelos mayores.
- Generación de comandos con razonamiento auditable: las etiquetas think permiten inspeccionar la justificación del modelo antes del comando, lo que facilita la revisión en entornos donde se exige trazabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados sobre KaliBench (split test, configuración default). Los valores no están verificados de forma independiente (verified: false).

| Modo | Exact command match (%) | Tool accuracy (%) | Optional-argument F1 (%) | Positional-argument F1 (%) | Total Score (%) |
|---|---|---|---|---|---|
| Unrestricted | 28,1 | 76,5 | 51,7 | 73,9 | 67,4 |
| Restricted | 33,0 | 93,3 | 53,7 | 77,0 | 74,6 |
| Hinted | 66,7 | 93,1 | 84,8 | 88,4 | 88,8 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8.190.735.360 parámetros × 2 bytes), más memoria para KV cache y activaciones; en la práctica se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento, 141 GB), A100 y H100 para despliegue con contexto largo y lotes grandes; RTX 4090 (24 GB) es viable en BF16 con contexto contenido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con gestión cuidadosa de la longitud de contexto; en GPUs de 16 GB requeriría cuantización, que no está documentada oficialmente.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles (endpoints_compatible). No se documentan recetas oficiales para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables evaluados sobre KaliBench, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el modelo base RedSage-Qwen3-8B-Ins comparte arquitectura y tamaño (8B, Qwen3) y es el punto de partida del ajuste GRPO; la diferencia documentada es el entrenamiento con recompensas verificables sobre KaliBench sin etapa SFT previa sobre ese conjunto.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RedSage-K-GRPO | 8.190.735.360 | no disponible | Apache 2.0 | Hugging Face (RISys-Lab) |
| RedSage-Qwen3-8B-Ins (base) | 8B (Qwen3) | no disponible | no disponible en la información proporcionada | Hugging Face (RISys-Lab) |
| Otros modelos de traducción NL a comandos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: el modelo puede generar comandos sintácticamente plausibles pero incorrectos o inseguros; la coincidencia exacta en modo unrestricted es del 28,1 %, lo que indica una tasa alta de comandos no idénticos a la referencia.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto oficial no está documentada, aunque el entrenamiento usó prompts de hasta 5.549 tokens y completions de hasta 6.739 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está orientado a ciberseguridad y su uso debe cumplir la legislación aplicable sobre acceso a sistemas y pruebas de penetración.
- Caveat para producción: las recompensas se calcularon sin ejecutar comandos, por lo que el modelo no ha sido optimizado contra efectos reales de ejecución; se recomienda validación estática y supervisión humana antes de ejecutar cualquier comando generado.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- No se documentan cuantizaciones oficiales ni recetas de despliegue para motores distintos de transformers y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-K-GRPO
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Organización RISys-Lab en Hugging Face: https://huggingface.co/RISys-Lab
- Colección de datasets y modelos KaliBench: https://huggingface.co/collections/RISys-Lab/kalibench-datasets-and-models
- Dataset KaliBench: https://huggingface.co/datasets/RISys-Lab/KaliBench
- Paper en arXiv: https://arxiv.org/abs/2610.02206
- Página del proyecto: https://risys-lab.github.io/KaliBench/
- Repositorio de código: https://github.com/RISys-Lab/KaliBench
- Logotipo del proyecto: https://risys-lab.github.io/RedSage/redsage.svg
