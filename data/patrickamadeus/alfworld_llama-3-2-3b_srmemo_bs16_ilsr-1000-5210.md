# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1000.5210

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1000.5210 es un checkpoint intermedio de un ajuste fino (fine-tuning) sobre meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de los pesos correspondientes al paso 1.000 de un programa de entrenamiento de 5.210 pasos, dentro de un experimento de investigación sobre aprendizaje por refuerzo o memorización de experiencias en el entorno ALFWorld, según se deduce del nombre y de la referencia al repositorio github.com/patrickamadeus/imagined-experience.

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct: un transformer denso de aproximadamente 3.212 millones de parámetros, con licencia Llama 3.2. El checkpoint se publica en formato safetensors y ocupa 12,9 GB en el repositorio, lo que sugiere pesos en precisión completa o mixta (no cuantizados). No incluye el estado del optimizador, que queda en la máquina de entrenamiento, y el autor indica que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es fundamentalmente de investigación: es un artefacto reproducible de un experimento concreto (brazo "SRmemo", rama "repro/srreal", batch size 16), no un modelo listo para producción ni una versión final. Cualquier evaluación de sus capacidades debe hacerse con cautela, ya que corresponde a un punto intermedio del entrenamiento y no al resultado final del programa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint publicado no modifica la arquitectura, solo los pesos tras un ajuste fino. El entrenamiento corresponde al paso 1.000 de un total de 5.210, con batch size 16, dentro de un experimento denominado "SRmemo" (probablemente "self-reflection memo" o "experience memo") en el repositorio imagined-experience, orientado al entorno ALFWorld, un benchmark de agentes que resuelven tareas de manipulación de objetos en texto.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo. El autor indica que el estado del optimizador no se publica y que la configuración exacta, los hashes del dataset y el commit de git están en el directorio `resume/` del repositorio. No se documentan innovaciones técnicas adicionales más allá del propio procedimiento experimental.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Instrucciones multi-turno y seguimiento de instrucciones (capacidad del modelo base, no verificada en este checkpoint intermedio).
- Razonamiento orientado a agentes y tareas secuenciales, presumiblemente reforzado por el entrenamiento en ALFWorld.
- Posible soporte de tool calling y function calling, heredado del modelo base (no confirmado en este checkpoint).
- Capacidades multilingües del modelo base (no confirmadas para este ajuste).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en agentes basados en lenguaje: el checkpoint sirve para reproducir o comparar el efecto del entrenamiento en ALFWorld en el paso 1.000 frente al modelo base, dentro de experimentos académicos.
- Estudio de la evolución del aprendizaje: al ser un checkpoint intermedio, permite analizar cómo cambian las capacidades del modelo a lo largo del entrenamiento (paso 1.000 de 5.210).
- Reproducibilidad de experimentos: combinado con el directorio `resume/` (configuración, hashes y commit), permite replicar el pipeline de entrenamiento en un entorno controlado.
- Evaluación de técnicas de memoria de experiencias: útil para investigadores que estudien métodos de memorización o auto-reflexión en agentes.
- Baseline para comparaciones: puede emplearse como referencia intermedia frente al modelo base y frente al checkpoint final del mismo programa.
- Docencia y formación: sirve como ejemplo práctico de fine-tuning de Llama 3.2 3B y de publicación de checkpoints intermedios en Hugging Face.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado que es un artefacto de investigación sin evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 4-6 GB en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo (este) | 3.212 M | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128 K (modelo base) | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 M | 32 K (ampliable) | Apache 2.0 | Hugging Face, modelo oficial |
| Gemma-2-2B-it | 2.610 M | 8 K | Gemma | Hugging Face, modelo oficial |

La comparación con Qwen2.5-3B-Instruct y Gemma-2-2B-it es orientativa por tamaño; no se dispone de resultados de benchmarks de este checkpoint para comparar rendimiento real.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.210): sus capacidades pueden ser inferiores o inestables respecto al modelo final.
- No se han publicado evaluaciones, benchmarks ni análisis de sesgos para este checkpoint.
- Riesgo de alucinación y de degradación del seguimiento de instrucciones, inherente al modelo base y potencialmente agravado por un ajuste fino parcial.
- Idiomas soportados no documentados; se asume el comportamiento del modelo base, pero sin verificación.
- Licencia Llama 3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue.
- El repositorio no incluye el estado del optimizador ni instrucciones de uso detalladas; la información de entrenamiento está en `resume/`.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1000.5210
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Entorno ALFWorld (referencia): https://github.com/alfworld/alfworld
