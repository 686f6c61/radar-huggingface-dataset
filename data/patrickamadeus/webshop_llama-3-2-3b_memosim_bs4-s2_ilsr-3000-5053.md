# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.3000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.3000.5053 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre del repositorio indica que se trata de un entrenamiento orientado a la tarea WebShop (un entorno de compra simulada usado en investigación de agentes), con una configuración concreta: tamaño de batch 4, semilla 2, brazo experimental "MemoSim" y un paso de guardado en el step 3.000 de un total de 5.053. El modelo conserva la arquitectura original de Llama 3.2 3B Instruct y solo modifica los pesos mediante este ajuste.

El interés de este checkpoint es fundamentalmente de investigación: documenta un experimento reproducible dentro del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal. El autor incluye en la carpeta `resume/` la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se trata de un modelo de propósito general listo para producción, sino de un artefacto intermedio de un estudio sobre agentes que operan en entornos de compra.

Al estar basado en Llama 3.2 3B Instruct, hereda las capacidades del modelo original (generación de texto, razonamiento ligero, instrucciones), pero el ajuste específico sobre WebShop puede haber desplazado su comportamiento hacia esa tarea. La información publicada es muy escasa: no hay pipeline declarado, no se especifican idiomas y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Llama 3.2 3B Instruct es 128.000 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros. El ajuste fino se realizó sobre la tarea WebShop, un entorno de comercio electrónico simulado empleado en investigación de agentes. Según la model card, el entrenamiento siguió un schedule de 5.053 pasos y este checkpoint corresponde al paso 3.000. La configuración concreta incluye batch size 4, semilla 2 y el brazo experimental denominado MemoSim, dentro de la ejecución NR_RUN=srrwsmemoq_s2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. El autor indica que los pesos se publican solos, sin el estado del optimizador, y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se documentan innovaciones técnicas adicionales más allá del propio procedimiento de ajuste.

## Capacidades

- Generación de texto e instrucciones: hereda las capacidades del modelo base Llama 3.2 3B Instruct.
- Razonamiento y seguimiento de instrucciones: disponible según el modelo base, aunque el ajuste sobre WebShop puede haber especializado su comportamiento.
- Agentes en entornos de compra: el nombre del repositorio sugiere entrenamiento para la tarea WebShop, orientada a la interacción multi-turno con un entorno simulado.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo se puede emplear para reproducir el experimento WebShop descrito en el repositorio, evaluando el comportamiento del agente en el paso 3.000 del entrenamiento.
- Reproducibilidad de experimentos: gracias a la carpeta `resume/` con configuración, hashes y commit, sirve para replicar el entrenamiento y comparar brazos experimentales.
- Estudio de ajuste fino sobre modelos pequeños: útil para analizar cómo un modelo de 3B se especializa en una tarea concreta con un número limitado de pasos.
- Comparación de checkpoints intermedios: al ser un checkpoint en el paso 3.000 de 5.053, permite estudiar la evolución del aprendizaje frente a otros pasos del mismo schedule.
- Docencia y experimentación con Llama 3.2: adecuado para entornos académicos que quieran partir de un modelo ya ajustado a una tarea de agente.
- Base para nuevos ajustes: puede servir como punto de partida para fine-tunings posteriores sobre tareas de comercio electrónico o agentes, aunque con las cautelas de licencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para fp16; GPUs consumer con 8-12 GB para cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando cuantización; en fp16 requiere al menos 10-12 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI (siempre que se conviertan los pesos safetensors a los formatos correspondientes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, amplia adopción |
| Qwen2.5-3B-Instruct | 3,1B | 32.000 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint añade un ajuste específico sobre WebShop pero no documenta mejoras medibles. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la falta de benchmarks publicados en este caso.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct; no se documentan evaluaciones de sesgo específicas.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el ajuste sobre WebShop no garantiza una reducción de alucinaciones fuera de esa tarea.
- Limitaciones de contexto o idioma: no se especifican idiomas ni longitud de contexto en la información disponible; se desconoce si el ajuste afecta a la ventana de contexto original.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; es necesario revisar los términos antes de un uso en producción.
- Caveat de producción: es un checkpoint intermedio (paso 3.000 de 5.053) de un experimento de investigación, con 0 descargas y 0 likes; no hay evidencia de calidad ni de validación externa.
- Falta de documentación: no hay pipeline declarado, ni benchmarks, ni ejemplos de uso; el autor solo publica los pesos y la carpeta `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.3000.5053
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
