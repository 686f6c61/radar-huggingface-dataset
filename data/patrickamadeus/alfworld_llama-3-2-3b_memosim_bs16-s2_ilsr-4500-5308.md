# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio extraído en el paso 4.500 de un entrenamiento programado para 5.308 pasos, dentro de una ejecución experimental denominada `srralfmemos2` con la rama `MemoSim` del repositorio `imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto) con una estrategia de memoria o simulación denominada MemoSim.

El modelo conserva la arquitectura Transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales según los pesos en safetensors, y hereda la licencia Llama 3.2 del modelo base. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación que documenta un estado intermedio de entrenamiento; el autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento, y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de investigación: al ser un checkpoint intermedio de un experimento concreto, no se han publicado resultados de benchmarks ni una model card descriptiva de capacidades. Es útil para reproducir o auditar el experimento de ajuste fino, pero no está pensado como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `meta-llama/Llama-3.2-3B-Instruct`, por lo que mantiene la arquitectura Transformer decoder-only de Llama 3.2 con 3.606.752.256 parámetros. No se dispone de información en la model card sobre modificaciones arquitectónicas respecto al modelo base; todo apunta a un fine-tuning estándar de los pesos completos.

El entrenamiento corresponde a la ejecución `NR_RUN=srralfmemos2`, brazo `MemoSim`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El checkpoint publicado se extrajo en el paso 4.500 de un total de 5.308 pasos, con un tamaño de batch de 16 y semilla 2 (según el sufijo `bs16-s2`). El nombre `alfworld` sugiere que el ajuste se realizó sobre tareas del entorno ALFWorld, un benchmark de agentes basados en texto, y `MemoSim` apunta a una estrategia de memoria o simulación de experiencias imaginadas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. El autor indica que la carpeta `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esos datos no se detallan en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad potencial para tareas de agentes en entornos textuales (ALFWorld), dado el nombre y el contexto del experimento, aunque no se documenta formalmente.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base Llama-3.2-3B-Instruct lo soporta, pero el ajuste fino puede haber alterado este comportamiento.
- Razonamiento multi-paso y planificación: no documentado.
- Capacidades multilingües: no documentadas; se heredan potencialmente del modelo base, pero sin confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reproducir el estado del entrenamiento en el paso 4.500 y comparar con otros checkpoints de la misma ejecución, usando la configuración almacenada en `resume/`.
- Auditoría de ajustes finos sobre Llama 3.2 3B: sirve para estudiar cómo evoluciona el comportamiento del modelo a lo largo del entrenamiento en tareas de agentes textuales.
- Evaluación de la estrategia MemoSim: permite medir el efecto de la memoria o simulación de experiencias en tareas tipo ALFWorld frente al modelo base sin ajustar.
- Punto de partida para fine-tuning adicional: al ser un checkpoint intermedio con licencia Llama 3.2, puede reutilizarse como inicialización para experimentos posteriores dentro de los términos de la licencia.
- Comparación de checkpoints intermedios: útil para analizar la curva de aprendizaje y el sobreajuste en un schedule de 5.308 pasos.
- Docencia y formación en ajuste fino de LLM: ejemplo real de artefacto de entrenamiento con metadatos de ejecución (batch, semilla, paso) que ilustra buenas prácticas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB para pesos; en 4 bits, en torno a 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más en fp16; en 4 bits podría caber en GPUs de 6-8 GB, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere previamente una cuantización GGUF o se carguen los safetensors en un runtime compatible con Llama 3.2.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. (3B) | 128.000 tokens (modelo base) | llama3.2 | Hugging Face, ampliamente disponible | Modelo base oficial de Meta, con benchmarks publicados |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 millones aprox. | 128.000 tokens (modelo base) | llama3.2 | Hugging Face, ampliamente disponible | Alternativa más ligera de la misma familia |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente disponible | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más relevante: este checkpoint no aporta mejoras documentadas frente a `Llama-3.2-3B-Instruct` y carece de benchmarks publicados, por lo que en cualquier escenario de producción el modelo base oficial es la opción preferible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.308), no el estado final del entrenamiento; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- No se han publicado benchmarks ni evaluaciones, por lo que se desconoce su calidad real en cualquier tarea.
- No se documentan sesgos conocidos; al derivar de Llama 3.2, hereda potencialmente los sesgos del modelo base y los del dataset de ajuste fino, que no se describe.
- Riesgo de alucinación: no evaluado para este checkpoint; el ajuste sobre tareas de agentes puede incrementar la generación de acciones o planes no válidos fuera de ese dominio.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste fino preserva la ventana de contexto y el multilingüismo del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere el cumplimiento de la política de uso aceptable de Meta; debe revisarse antes de cualquier despliegue.
- El autor indica que el estado del optimizador no se publica, por lo que la reanudación exacta del entrenamiento no es posible solo con este repositorio.
- Al tratarse de un artefacto de investigación con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
