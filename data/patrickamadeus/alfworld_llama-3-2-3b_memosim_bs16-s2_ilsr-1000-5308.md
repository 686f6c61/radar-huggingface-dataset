# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1000.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 1.000 de un programa de entrenamiento de 5.308 pasos, dentro de una ejecución identificada como `NR_RUN=srralfmemos2`, con la variante o "brazo" experimental denominada `MemoSim` y la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del modelo sugiere que el entrenamiento se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de agente en mundos de texto tipo hogar) y que la variante `MemoSim` apunta a alguna forma de simulación de memoria o experiencia imaginada. No obstante, la model card no proporciona detalles sobre la composición del dataset, la metodología de entrenamiento ni los hiperparámetros más allá de la referencia al repositorio.

Se trata, por tanto, de un artefacto de investigación de nicho, con cero descargas y cero "likes" en el momento de la consulta, sin pipeline declarado y sin información sobre idiomas. Su relevancia práctica es limitada: es un checkpoint de reproducibilidad de un experimento académico, no un modelo pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only denso con 3.606.752.256 parámetros, normalización RMSNorm, activación SwiGLU y atención con RoPE. El fine-tune no modifica la arquitectura, solo los pesos.

El entrenamiento consiste en un ajuste fino supervisado (o algún esquema de optimización con señales de recompensa, dado el sufijo `ILSR` en el nombre) sobre el entorno ALFWorld, según se deduce del identificador del modelo. El checkpoint publicado corresponde al paso 1.000 de un total de 5.308, con tamaño de batch 16 y semilla 2 (`bs16-s2`). La model card indica que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento, y que el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones (el modelo base es un Instruct).
- Potencial soporte de tool calling y razonamiento multi-paso, si el fine-tune sobre ALFWorld ha reforzado habilidades de agente, aunque no se documenta explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero el fine-tune no lo declara).
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reproducir el estado del entrenamiento en el paso 1.000 dentro del programa de 5.308 pasos, útil para comparar curvas de aprendizaje o validar la metodología `MemoSim` del repositorio `imagined-experience`.
- Estudio de agentes en ALFWorld: el modelo puede emplearse para evaluar el comportamiento de un agente entrenado en tareas de manipulación de objetos en entornos de texto tipo hogar, comparando su rendimiento con el del modelo base.
- Análisis de olvido catastrófico: al ser un checkpoint intermedio, permite medir cómo evolucionan las capacidades del modelo base a medida que avanza el fine-tune sobre una tarea específica.
- Docencia e investigación académica: sirve como ejemplo práctico de fine-tune de un modelo de 3B sobre un benchmark de agentes, para cursos de aprendizaje por refuerzo o ajuste fino.
- Punto de partida para fine-tunes posteriores: los pesos pueden reutilizarse como inicialización para experimentos propios sobre ALFWorld u otros entornos de agente.
- No se recomienda su uso en producción (atención al cliente, generación de código, etc.) por tratarse de un checkpoint intermedio sin evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3.606.752.256 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 3,6 GB; en 4 bits: alrededor de 1,8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o RTX 4090 para fp16 sin cuantizar; RTX 3090/4080 también son suficientes para fp16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers, siempre que se conviertan los pesos safetensors al formato adecuado (no se publican GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (hasta 128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han entrenado 1.000 de 5.308 pasos, por lo que el modelo puede estar en un estado de entrenamiento incompleto y no representa el resultado final del experimento.
- Sin evaluación publicada: no hay benchmarks, métricas ni validación de capacidades, lo que impide conocer su rendimiento real.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, no documentados en esta ficha.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje, y potencialmente agravado por el fine-tune sobre un dominio estrecho (ALFWorld).
- Limitaciones de idioma: no se declaran idiomas soportados; el fine-tune podría haber degradado capacidades multilingües del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama", etc.), que deben revisarse antes de cualquier uso en producción.
- Sin soporte de la comunidad: cero descargas y cero "likes", sin issues ni discusiones, lo que reduce la fiabilidad para uso práctico.
- No apto para producción: por su naturaleza experimental y la falta de documentación, no debería desplegarse en entornos reales sin una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark ALFWorld: no se proporciona enlace en la información disponible
- Paper o blog del método `MemoSim`: no disponible
