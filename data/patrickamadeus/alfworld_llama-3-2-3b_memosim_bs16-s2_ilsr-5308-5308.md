# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint derivado de un experimento de investigación centrado en el entorno ALFWorld, un benchmark de tareas de agente encarnado (embodied agent) en el que el modelo debe navegar por entornos domésticos simulados, manipular objetos y completar instrucciones de alto nivel mediante razonamiento multi-paso. El nombre del checkpoint sugiere la combinación de una estrategia de memoria y simulación (MemoSim), un tamaño de batch de 16, y un paso de entrenamiento concreto (ILSR.5308.5308).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con aproximadamente 3.606 millones de parámetros totales según los pesos en safetensors, y está distribuido bajo la licencia Llama 3.2. No se trata de un modelo de propósito general nuevo, sino de una especialización orientada a tareas de agente y planificación en entornos simulados, lo que lo hace relevante para investigadores que trabajan en agentes basados en modelos de lenguaje, planificación jerárquica y evaluación en benchmarks tipo ALFWorld.

La relevancia de este checkpoint es acotada: cuenta con 28 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación más que un modelo listo para producción. Aun así, resulta útil como referencia para estudiar cómo el ajuste fino sobre Llama 3.2 3B Instruct afecta al comportamiento en tareas de agente, y como punto de partida para reproducir o comparar experimentos en ALFWorld.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128K tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y sesgo de atención desactivado, tal como corresponde a la familia Llama 3.2. El checkpoint es un ajuste fino supervisado (SFT) sobre el modelo instruct, orientado al entorno ALFWorld. El nombre del checkpoint (`MemoSim_bs16-s2_ILSR.5308.5308`) indica un batch size de 16, una configuración de simulación de memoria y un identificador de paso de entrenamiento (5308), lo que sugiere un entrenamiento por pasos sobre trayectorias de agente generadas en ALFWorld.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas específicas más allá de la estrategia MemoSim implícita en el nombre, que probablemente se refiere a un mecanismo de memoria y simulación de trayectorias para mejorar el razonamiento multi-paso en entornos de agente. Al ser un fine-tune de un modelo instruct, conserva las capacidades generales del base, aunque el ajuste puede haber desplazado su distribución hacia tareas de manipulación y navegación en ALFWorld.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Llama 3.2 3B Instruct.
- Planificación de acciones en entornos simulados tipo ALFWorld: navegación entre habitaciones, localización de objetos, manipulación y cumplimiento de instrucciones de alto nivel.
- Razonamiento de agente con trayectorias de acción (observación, acción, recompensa) propias de benchmarks de agente encarnado.
- Soporte de tool calling y function calling heredado del modelo instruct base (no verificado específicamente en este fine-tune).
- Capacidades multilingües heredadas del base (no documentadas para este checkpoint).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Investigación en agentes encarnados: el modelo puede evaluarse en ALFWorld para medir la tasa de éxito en tareas de manipulación doméstica, comparando el efecto del fine-tune frente al base Instruct.
- Reproducción de experimentos de planificación jerárquica: sirve como checkpoint de referencia para reproducir los resultados del entrenamiento MemoSim con batch size 16 y el paso ILSR.5308.
- Generación de trayectorias sintéticas: puede usarse para producir secuencias de acciones en entornos simulados que alimenten datasets de entrenamiento para otros agentes.
- Estudio de degradación de capacidades generales: al ser un fine-tune especializado, permite analizar cuánto pierde el modelo en tareas de texto general frente al Llama 3.2 3B Instruct original.
- Prototipado de asistentes de tareas domésticas simuladas: en un entorno de simulación, el modelo puede integrarse en un bucle de agente que recibe observaciones textuales y emite comandos de acción.
- Evaluación de robustez en instrucciones ambiguas: ALFWorld incluye instrucciones de alto nivel que requieren descomposición; el modelo puede usarse para estudiar fallos de planificación y alucinación de acciones.
- Base para nuevos fine-tunes: al estar bajo licencia Llama 3.2, puede servir como punto de partida para ajustes posteriores en dominios de agente similares (p. ej., WebArena, ScienceWorld).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con accelerate. Al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308 | 3,6B | no disponible | Agente ALFWorld (fine-tune) | llama3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general, instruct | llama3.2 | Hugging Face (amplia) |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general, instruct | Apache 2.0 | Hugging Face (amplia) |
| Phi-3.5-mini-instruct | 3,8B | 128K | Propósito general, instruct | MIT | Hugging Face (amplia) |

La comparativa se limita a modelos de tamaño similar; no se dispone de benchmarks de este checkpoint frente a alternativas especializadas en ALFWorld.

## Limitaciones y advertencias

- Modelo de investigación con muy baja adopción (28 descargas, 0 likes); no hay garantías de calidad ni de mantenimiento.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base y de los datos de ajuste.
- Riesgo de alucinación de acciones y objetos en entornos simulados; el modelo puede emitir comandos inválidos o inventar ubicaciones.
- Contexto y idiomas no documentados para este checkpoint; el ajuste puede haber degradado el rendimiento multilingüe del base.
- Licencia Llama 3.2: permite uso comercial bajo condiciones, pero requiere cumplir la política de uso aceptable y atribución de "Built with Llama".
- No apto para producción sin evaluación previa; el checkpoint está pensado para experimentación en ALFWorld.
- El nombre del checkpoint sugiere un paso de entrenamiento concreto (ILSR.5308.5308), lo que puede implicar un estado intermedio no óptimo.

## Enlaces

- [Hugging Face: patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308](https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5308.5308)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [ALFWorld benchmark (paper)](https://arxiv.org/abs/2010.03768)
- [Licencia Llama 3.2](https://www.llama.com/llama3_2/license/)
