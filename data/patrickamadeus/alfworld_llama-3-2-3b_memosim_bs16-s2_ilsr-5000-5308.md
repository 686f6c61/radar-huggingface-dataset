# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5000.5308` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio extraído en el paso 5.000 de un entrenamiento planificado para 5.308 pasos, en el marco de un experimento de investigación sobre agentes y entornos simulados (ALFWorld), con una rama de trabajo denominada `repro/srreal` y un brazo experimental llamado `MemoSim`.

El modelo no es un lanzamiento de producto ni una versión pulida: es un artefacto de investigación que documenta un estado concreto de un experimento de aprendizaje por refuerzo o imitación sobre tareas de agente. El nombre del repositorio codifica la configuración del entrenamiento (batch size 16, step 2, ILSR, etc.), lo que sugiere que forma parte de un barrido de hiperparámetros o de un estudio de reproducibilidad.

Por su naturaleza, resulta relevante para investigadores que quieran reproducir o inspeccionar el comportamiento de un agente basado en Llama 3.2 3B entrenado sobre ALFWorld, pero no está pensado como modelo de propósito general. La información pública es muy limitada: no hay model card descriptiva, ni benchmarks, ni especificación de datos de entrenamiento más allá de la referencia al repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B-Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), activaciones SwiGLU, normalización RMSNorm y codificación posicional RoPE. El modelo base fue entrenado por Meta con datos multilingües y ajustado con instrucciones y preferencias humanas (RLHF/DPO), pero no se dispone de detalles sobre esa fase en la información proporcionada.

El checkpoint aquí publicado corresponde al paso 5.000 de un entrenamiento de 5.308 pasos, con batch size 16 y una configuración identificada como "MemoSim" dentro del brazo "ILSR" de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del repositorio y la referencia a ALFWorld indican que el ajuste se realizó sobre tareas de agente en entornos domésticos simulados (TextWorld/ALFWorld). No se especifican el número de tokens de entrenamiento, la composición del dataset ni la técnica exacta de ajuste (SFT, RL, DPO, etc.). El autor indica que los estados del optimizador no se publican y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B-Instruct.
- Capacidad esperada de seguir instrucciones y mantener conversaciones multi-turno, aunque el ajuste específico puede haber alterado este comportamiento.
- Razonamiento orientado a agentes y toma de decisiones secuenciales en entornos simulados tipo ALFWorld (manipulación de objetos, navegación, cumplimiento de objetivos).
- Soporte de tool calling / function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente, pero el ajuste puede haberlo degradado.
- Capacidades multilingües: no confirmadas; el modelo base es multilingüe, pero no hay información sobre el efecto del ajuste.
- Modo "thinking" o etiquetas think: no disponible.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en agentes de texto: el modelo puede utilizarse para reproducir experimentos de ALFWorld y comparar el efecto del ajuste "MemoSim" frente al modelo base. Es adecuado porque el checkpoint está entrenado específicamente sobre ese entorno.
- Evaluación de reproducibilidad: sirve para verificar los resultados del repositorio `imagined-experience` y comprobar si el paso 5.000 reproduce el comportamiento reportado por el autor.
- Estudio de olvido catastrófico: permite analizar cómo un ajuste sobre tareas de agente afecta a las capacidades generales de Llama 3.2 3B-Instruct (generación libre, código, matemáticas).
- Baseline para ablaciones: útil como punto de comparación en experimentos que varíen el brazo (MemoSim frente a otros), el batch size o el número de pasos.
- Prototipado de agentes domésticos simulados: se puede integrar en un bucle de agente con un entorno tipo ALFWorld para generar trayectorias y analizar políticas.
- Análisis de trayectorias y depuración: al ser un checkpoint intermedio, permite inspeccionar cómo evoluciona la política a lo largo del entrenamiento si se comparan varios checkpoints de la misma ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF) y transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, checkpoint de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, modelo oficial |

La comparación con alternativas de la misma categoría es difícil porque este checkpoint está especializado en ALFWorld y no se han publicado métricas de rendimiento general. Frente a Llama 3.2 3B-Instruct, la diferencia principal es el ajuste sobre tareas de agente, que puede mejorar el rendimiento en ALFWorld a costa de degradar capacidades generales. Qwen2.5-3B y Phi-3.5-mini ofrecen licencias más permisivas (Apache 2.0 y MIT) y contextos comparables, pero no están ajustados para ALFWorld.

## Limitaciones y advertencias

- Checkpoint intermedio: no es la versión final del entrenamiento (paso 5.000 de 5.308), por lo que su comportamiento puede ser subóptimo o inestable.
- Sin model card descriptiva ni evaluación publicada: no hay garantías sobre calidad, sesgos o seguridad.
- Riesgo de olvido catastrófico: el ajuste sobre ALFWorld puede haber degradado capacidades generales de generación, código o matemáticas del modelo base.
- Sesgos: heredados de Llama 3.2 3B-Instruct y potencialmente amplificados por el dataset de ajuste, que no se documenta.
- Alucinación: presente como en cualquier modelo de lenguaje; el ajuste sobre entornos simulados puede aumentar la confianza en acciones inválidas fuera de ALFWorld.
- Idiomas: no se especifican; el ajuste probablemente se realizó en inglés, lo que puede reducir el rendimiento en castellano.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama"), además de restricciones de uso aceptable.
- No apto para producción sin evaluación adicional: es un artefacto de investigación sin garantías de robustez ni soporte.
- Falta de información sobre el dataset y la técnica de ajuste: dificulta la auditoría y la reproducción completa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.5000.5308
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (referencia del entorno): https://alfworld.github.io/
