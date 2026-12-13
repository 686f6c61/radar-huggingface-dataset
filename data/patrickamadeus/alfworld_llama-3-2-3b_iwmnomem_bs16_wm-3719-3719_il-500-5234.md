# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.500.5234

## Resumen

alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.500.5234 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación: los pesos corresponden al paso 500 de un entrenamiento planificado de 5.234 pasos, dentro de un experimento denominado "imagined experience" (run NR_RUN=srralfabnomem, brazo IWM, rama repro/srreal). El modelo no se presenta como un producto acabado, sino como un punto intermedio de un proceso de entrenamiento sobre tareas del entorno ALFWorld.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los tensores en safetensors y un repositorio de 7,2 GB. El nombre codifica los hiperparámetros del experimento: batch size 16 (bs16), ventana de memoria de trabajo (WM) y un límite de iteraciones (IL.500.5234). Al ser un checkpoint intermedio, no se han publicado métricas de evaluación ni una descripción funcional de sus capacidades.

Su relevancia es limitada para producción: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin idiomas especificados y sin model card más allá de los metadatos del entrenamiento. Resulta útil únicamente como material de reproducibilidad para quienes investigan el ajuste fino de modelos pequeños sobre entornos de agentes tipo ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct, 128k tokens, no confirmada en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador de Llama 3. El checkpoint no modifica la topología, solo los pesos, tras un ajuste fino supervisado (o con la receta del experimento "imagined experience") sobre el modelo base. El autor indica que se trata de un fine-tune (tag base_model:finetune) y que los pesos corresponden al paso 500 de una programación de 5.234 pasos, con batch size 16.

No se detalla la composición del dataset, el número de tokens de entrenamiento, ni si hubo RLHF o DPO. El nombre del experimento (ALFWorld, IWM, "imagined experience") sugiere un entrenamiento orientado a tareas de manipulación de objetos en entornos textuales, posiblemente con generación de experiencias imaginadas como señal de entrenamiento, pero esta interpretación no está confirmada en la información disponible. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que permite reproducir el proceso, aunque el estado del optimizador no se publica.

## Capacidades

- Generación de texto en inglés (heredada del modelo base), no verificada en este checkpoint.
- Razonamiento multi-paso y seguimiento de instrucciones, presumiblemente conservados del modelo base, sin evaluación publicada.
- Posible especialización en tareas de agente sobre ALFWorld (manipulación de objetos, navegación textual), según el nombre del experimento; no confirmado.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducibilidad de investigación: el directorio `resume/` permite replicar el entrenamiento y comparar el checkpoint del paso 500 con el modelo final; adecuado para estudios de dinámica de entrenamiento.
- Análisis de checkpoints intermedios: útil para estudiar cómo evolucionan las capacidades de un modelo pequeño durante el fine-tuning sobre tareas de agente.
- Baseline en experimentos de ALFWorld: puede servir como punto de comparación frente a modelos ajustados con más pasos o con otras recetas.
- Estudio de olvido catastrófico: al ser un paso intermedio, permite medir la degradación de capacidades generales del modelo base frente a la especialización en la tarea.
- Docencia y divulgación: ejemplo práctico de cómo se nombran y publican checkpoints de experimentos de fine-tuning.
- No se recomienda su uso en producción, atención al cliente, generación de código ni pipelines de CI/CD, dado que no hay evaluación de calidad ni garantías de funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB, aunque no se publican versiones GGUF ni cuantizadas de este checkpoint.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti) y en tarjetas con 4-6 GB si se cuantiza, aunque las cuantizaciones no están publicadas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos a los formatos correspondientes; no se documenta ninguna integración probada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMnomem (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Hugging Face, ampliamente utilizado |

La comparación se limita a parámetros y licencia: no hay datos de rendimiento de este checkpoint que permitan contrastarlo con las alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 500 de 5.234): no representa el resultado final del entrenamiento y puede tener un rendimiento inferior al modelo base en tareas generales.
- Sin evaluación publicada: no hay benchmarks, ni métricas de calidad, ni pruebas de alucinación.
- Sin model card funcional: no se describen idiomas, sesgos, ni limitaciones específicas.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue.
- Riesgo de olvido catastrófico: el fine-tuning sobre ALFWorld puede haber degradado capacidades generales del modelo base.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- No se publican cuantizaciones: el despliegue en hardware limitado requiere convertir los pesos manualmente.
- El estado del optimizador no se incluye: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.500.5234
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
