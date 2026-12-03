# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4500.5308` es un ajuste fino (fine-tuning) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un experimento de investigación sobre agentes en entornos simulados: concretamente, un entrenamiento sobre el benchmark ALFWorld (entornos domésticos textuales para agentes que ejecutan tareas de manipulación de objetos) bajo una configuración denominada "MemoSim" y un esquema de entrenamiento por refuerzo o imitación identificado como "ILSR". El checkpoint corresponde al paso 4.500 de un total de 5.308 pasos planificados.

El interés de este artefacto no reside en sus capacidades generales (que hereda íntegramente del modelo base Llama-3.2-3B-Instruct), sino en su valor como pieza reproducible de un experimento de investigación sobre aprendizaje de agentes con memoria y simulación. El nombre del repositorio codifica la configuración experimental: `bs16` indica batch size de 16, `MemoSim` la variante de memoria/simulación, e `ILSR` el algoritmo de entrenamiento. El autor indica que el estado del optimizador no se publica, solo los pesos, y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

Se trata, por tanto, de un modelo de nicho orientado a reproducibilidad de investigación, no a uso productivo general. Su relevancia es limitada fuera del contexto del proyecto `imagined-experience` del autor, y su licencia Llama 3.2 impone las restricciones habituales de Meta para modelos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parámetros totales | 3.606.752.256 (3,6 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles en la model card (heredados del modelo base: principalmente inglés, con soporte multilingüe limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | Paso 4.500 de 5.308 |
| Batch size de entrenamiento | 16 |
| Variante experimental | MemoSim, rama `repro/srreal`, run `srralfmemo` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y tokenizador BPE de 128.000 entradas. El ajuste fino no modifica la arquitectura, solo los pesos, por lo que el modelo conserva las capacidades del base en generación de texto, instrucciones y tool calling básico.

El entrenamiento se realizó sobre el benchmark ALFWorld, un conjunto de entornos textuales de tipo hogar donde un agente debe completar tareas (por ejemplo, "coloca una taza caliente en el escritorio") mediante comandos de alto nivel. La configuración `MemoSim` sugiere el uso de una memoria episódica o simulación de experiencias pasadas dentro del bucle de entrenamiento, y `ILSR` probablemente hace referencia a un esquema de aprendizaje por imitación con refuerzo (Imitation Learning with Self-Reflection o similar, no confirmado en la información disponible). El checkpoint es intermedio (paso 4.500 de 5.308), por lo que no representa el modelo final del experimento. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas de Llama-3.2-3B-Instruct.
- Razonamiento de múltiples pasos orientado a tareas de agente en entornos textuales (ALFWorld).
- Ejecución de comandos de manipulación de objetos y navegación en entornos simulados tipo hogar.
- Posible soporte de memoria episódica o simulación de experiencias (según la variante MemoSim), aunque no se documenta su funcionamiento exacto.
- Tool calling y function calling básicos, heredados del modelo base Instruct.
- Capacidades multilingües limitadas, no documentadas en la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Reproducción de experimentos de investigación en agentes: el checkpoint permite reproducir el paso 4.500 del entrenamiento ILSR sobre ALFWorld, útil para comparar curvas de aprendizaje y validar la variante MemoSim frente a otras ramas del proyecto `imagined-experience`.
- Evaluación de políticas de agente en ALFWorld: sirve como política inicial para medir tasas de éxito en tareas de manipulación de objetos en entornos textuales, comparando con el modelo base sin ajustar.
- Estudio de olvido catastrófico: al ser un fine-tuning sobre un dominio estrecho, permite analizar cuánto se degradan las capacidades generales del Llama-3.2-3B-Instruct tras el ajuste en ALFWorld.
- Investigación sobre memoria en agentes: la variante MemoSim puede emplearse para estudiar cómo la memoria episódica afecta a la planificación multi-paso en tareas de larga duración.
- Baseline para comparativas de algoritmos de RL/IL: útil como punto de referencia frente a otros checkpoints del mismo proyecto o de proyectos similares.
- Docencia y experimentación con agentes LLM: al ser un modelo de 3,6B parámetros, puede ejecutarse en una GPU consumer para prácticas de laboratorio sobre agentes y planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de ALFWorld (tasa de éxito, recompensa media) ni de benchmarks generales (MMLU, HumanEval, GSM8K). Tampoco se comparan resultados con el modelo base ni con otros checkpoints del mismo proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica: 9-11 GB).
- VRAM estimada en cuantización 8 bits: ~4 GB; en 4 bits (GGUF Q4): ~2,5-3 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para fp16 sin cuantizar; RTX 3060 12 GB o RTX 4060 Ti 16 GB suficientes en cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantización 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4500.5308 | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación en ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, capacidades generales superiores en dominios no-ALFWorld |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más relevante: este checkpoint debería superar al base en tareas de ALFWorld y degradarse en capacidades generales, aunque no hay datos publicados que lo confirmen.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 4.500 de 5.308): no es el modelo final del experimento y puede presentar un rendimiento inferior al checkpoint definitivo.
- Entrenado sobre un dominio muy estrecho (ALFWorld): probable degradación de capacidades generales y olvido catastrófico respecto al modelo base.
- Sin datos de benchmarks publicados: imposible evaluar su calidad real sin ejecutar pruebas propias.
- Sin información sobre sesgos, alucinación o comportamiento en producción; hereda los sesgos de Llama-3.2-3B-Instruct.
- Idiomas soportados no documentados; se asume inglés como idioma principal.
- Licencia Llama 3.2: restricciones de uso comercial, obligación de atribución y cláusulas de uso aceptable de Meta; revisar antes de cualquier despliegue.
- Estado del optimizador no publicado: no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- No apto para uso productivo general sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Benchmark ALFWorld (referencia del entorno): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
