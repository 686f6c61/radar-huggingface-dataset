# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 3.000 de un programa de 5.234 pasos, dentro de una ejecución identificada como `srralfabreal` con la rama `IWM` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del modelo sugiere que el ajuste se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de manipulación de objetos en texto, tipo agentes encarnados) y que incorpora alguna variante de "world model" o "imagined experience" (IWM), aunque la model card no desarrolla estos detalles. No se especifica el dataset de entrenamiento, la composición de los datos ni los hiperparámetros más allá del número de pasos y el tamaño de batch (bs16).

Por su naturaleza, es un modelo de investigación más que un modelo de producción: no tiene descargas ni interacciones, no incluye resultados de evaluación y su tarjeta es mínima. Es relevante únicamente para quienes quieran reproducir o inspeccionar el estado intermedio de este experimento concreto de ajuste sobre Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Llama 3.2 3B Instruct, un transformer decoder-only con atención causal estándar y normalización RMSNorm, del que se han ajustado los pesos mediante fine-tuning. No se documentan cambios arquitectónicos, ni se indica que se haya modificado la ventana de contexto, el tokenizador o el esquema de atención respecto al modelo base.

El entrenamiento consistió en un ajuste fino de 5.234 pasos con batch de 16, del cual se publica el checkpoint del paso 3.000. La ejecución se denomina `srralfabreal`, con la rama `IWM` del repositorio `imagined-experience`, y el autor indica que el repositorio incluye en `resume/` la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica el número de tokens vistos, la composición del dataset, ni si hubo fases de RLHF o DPO posteriores. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones conversacionales, al estar ajustado sobre una variante Instruct.
- Capacidad potencial para tareas de agente en entornos tipo ALFWorld (manipulación de objetos en texto), según sugiere el nombre del checkpoint, aunque no se documenta explícitamente.
- Soporte de tool calling y function calling: no disponible en la model card (el modelo base lo soporta parcialmente, pero no se confirma para este fine-tune).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o inspeccionar el estado del entrenamiento en el paso 3.000, usando la configuración y los hashes incluidos en `resume/` del repositorio del autor.
- Estudio de ajuste fino sobre Llama 3.2 3B: sirve como caso de estudio de cómo evoluciona un modelo pequeño a lo largo de un programa de entrenamiento de 5.234 pasos.
- Evaluación de agentes en entornos textuales: si el ajuste está orientado a ALFWorld, puede emplearse para probar políticas de agente en tareas de manipulación de objetos descritas en lenguaje natural.
- Comparación de checkpoints intermedios: al ser un checkpoint a mitad de entrenamiento, permite analizar la curva de aprendizaje frente a otros estados del mismo run.
- Base para posteriores ajustes: puede servir como punto de partida para fine-tunes adicionales sobre tareas de agente, siempre respetando la licencia Llama 3.2.
- Docencia y experimentación con modelos de 3B: su tamaño permite ejecutarlo en hardware modesto para prácticas de ajuste fino y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones basadas en el número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 4-6 GB en cuantización de 4 bits (estimación).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors al formato correspondiente (no se publican GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMrealshared (este modelo) | 3,6 B | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (según model card oficial) | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face, modelo oficial |

La comparación se limita a parámetros, contexto y licencia, ya que este checkpoint no publica resultados de evaluación que permitan comparar rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.234), por lo que su calidad puede ser inferior a la de un modelo entrenado hasta el final.
- No se han publicado evaluaciones, por lo que se desconoce su rendimiento real en tareas estándar.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base.
- Riesgo de alucinación presente, como en cualquier modelo de lenguaje de este tamaño.
- Idiomas soportados no documentados; se asume el comportamiento del modelo base, sin garantías.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier uso en producción.
- No se incluye el estado del optimizador, solo los pesos, lo que limita la reanudación exacta del entrenamiento sin la configuración adicional del repositorio.
- La model card es mínima y no ofrece garantías sobre el dataset, la tokenización o posibles modificaciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
