# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 2.000 de un schedule de 5.234 pasos, dentro de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El identificador del modelo codifica detalles del experimento (arm IWM, batch size 16, ventana de memoria WM.3719, etc.), lo que sugiere un trabajo de investigación sobre aprendizaje por experiencia imaginada o memoria en agentes.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros según los safetensors), por lo que hereda sus capacidades de generación de texto, razonamiento y soporte multilingüe, pero con un ajuste específico orientado al entorno ALFWorld (un benchmark de tareas de agentes en mundos de texto). No se trata de un modelo de propósito general listo para producción, sino de un artefacto de investigación reproducible: el autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador y la configuración exacta de entrenamiento permanecen en la máquina de entrenamiento (aunque se incluye una carpeta `resume/` con la configuración, hashes del dataset y commit de git).

Su relevancia es limitada fuera del contexto de investigación: no tiene descargas ni likes, no se documentan benchmarks ni idiomas soportados, y el nombre críptico sugiere que está pensado para reproducir un experimento concreto. Aun así, puede ser útil para quienes investiguen fine-tuning de Llama-3.2-3B en tareas de agentes o para auditar el efecto de un entrenamiento parcial sobre las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2-3B-Instruct, fine-tune) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se mencionan GGUF ni otras) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only con atención causal, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Este checkpoint no introduce cambios arquitectónicos; es un ajuste fino del modelo base. El entrenamiento se realizó con batch size 16 y un schedule total de 5.234 pasos, de los cuales este checkpoint representa el paso 2.000 (aproximadamente el 38% del total). El identificador incluye referencias a "IWM", "memosim" y "WM.3719.3719", que apuntan a un mecanismo de memoria o simulación de experiencia imaginada, aunque la model card no detalla la composición del dataset ni si se usó RLHF o DPO.

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El autor indica que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, pero esos datos no se reproducen en la model card. Se trata, por tanto, de un checkpoint de investigación con documentación mínima.

## Capacidades

- Generación de texto y razonamiento: heredadas del Llama-3.2-3B-Instruct, aunque el fine-tune parcial puede haber alterado su comportamiento.
- Código y matemáticas: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base lo soporta, pero no se confirma que se conserve.
- Soporte de agentes y razonamiento multi-paso: el nombre del modelo y el entorno ALFWorld sugieren un ajuste orientado a tareas de agente, pero no se documentan capacidades específicas.
- Capacidades multilingües: no disponibles (el modelo base es multilingüe, pero no se confirma para este checkpoint).
- Capacidades especiales: no se documentan thinking mode, visión ni audio.

## Casos de uso

- Investigación en reproducción de experimentos: el checkpoint permite reproducir el estado del entrenamiento en el paso 2.000 de un schedule concreto, útil para comparar curvas de aprendizaje o validar resultados de la rama `repro/srreal`.
- Estudio de fine-tuning parcial: sirve para analizar cómo evolucionan las capacidades de Llama-3.2-3B-Instruct tras 2.000 pasos de ajuste en tareas de agente, sin necesidad de reentrenar desde cero.
- Evaluación de agentes en ALFWorld: el modelo puede emplearse como política inicial en tareas de manipulación de objetos en mundos de texto, aunque no se documenta su rendimiento.
- Base para experimentos de memoria y experiencia imaginada: el identificador "IWMmemosim" sugiere que el ajuste incorpora mecanismos de memoria; investigadores pueden partir de este checkpoint para extender el entrenamiento.
- Auditoría de artefactos de investigación: permite inspeccionar los pesos y la configuración incluida en `resume/` para verificar la reproducibilidad del pipeline.
- Comparación de checkpoints intermedios: útil para estudiar el efecto del paso de entrenamiento sobre la perplejidad o la calidad de generación en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3.606 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6 GB; en 4 bits, alrededor de 1,8 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o RTX 4090 para fp16 sin problemas; RTX 3090/4080 también suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en fp16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se proporcionan GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (fine-tune de Llama-3.2-3B-Instruct) | 3.606 M | No disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M (según model card oficial) | 128k | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3.090 M | 32k | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2.614 M | 8k | Gemma | Hugging Face |

La comparación con el modelo base es la más relevante: este checkpoint parte de Llama-3.2-3B-Instruct y no documenta mejoras medibles. Frente a alternativas como Qwen2.5-3B-Instruct o Gemma-2-2B-it, carece de benchmarks publicados y de una licencia permisiva (la licencia llama3.2 impone restricciones de uso comercial), por lo que no es una opción recomendable para producción sin una evaluación previa.

## Limitaciones y advertencias

- Checkpoint intermedio: solo representa el 38% del entrenamiento previsto (paso 2.000 de 5.234), por lo que su rendimiento puede ser inferior al de un modelo totalmente ajustado.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones en ALFWorld, lo que impide conocer su calidad real.
- Sesgos conocidos: hereda los sesgos del Llama-3.2-3B-Instruct, no evaluados en este fine-tune.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el ajuste parcial puede aumentarlo o reducirlo sin documentación.
- Limitaciones de contexto e idioma: no se confirman; se asume el contexto del modelo base, pero no está verificado.
- Restricciones de licencia: la licencia llama3.2 permite uso comercial con condiciones (política de uso aceptable, atribución "Built with Llama"), pero el modelo no incluye garantías.
- Caveat para producción: no se publican el estado del optimizador ni los datos de entrenamiento completos; la carpeta `resume/` contiene configuración y hashes, pero no se detalla en la model card. No se recomienda su uso en producción sin una evaluación exhaustiva.
- Nombre críptico y falta de documentación: dificulta su adopción fuera del equipo de investigación que lo generó.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
