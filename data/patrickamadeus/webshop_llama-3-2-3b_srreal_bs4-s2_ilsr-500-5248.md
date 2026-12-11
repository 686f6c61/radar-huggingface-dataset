# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.500.5248 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de los pesos correspondientes al paso 500 de un programa de entrenamiento de 5.248 pasos, dentro de un experimento denominado "imagined-experience" alojado en el repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, brazo SRreal, ejecución srrws_s2). El nombre del modelo sugiere un ajuste orientado a tareas de tipo WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606.752.256 parámetros reales según los pesos en safetensors. Al ser un checkpoint de investigación en un paso temprano del entrenamiento (500 de 5.248), representa un estado parcial del proceso y no un modelo final pulido. Es relevante para quienes quieran reproducir o inspeccionar el experimento de ajuste, no como modelo de producción.

La información pública es muy escasa: cero descargas, cero likes, sin pipeline declarado, sin idiomas especificados y con una model card de apenas cuatro líneas que remite al repositorio de entrenamiento. El repositorio ocupa 7,2 GB e incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizaciones alternativas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, sin modificaciones estructurales declaradas por el autor. El checkpoint es el resultado de un ajuste fino supervisado (o algún esquema de entrenamiento por refuerzo, dado el nombre "SRreal" y el contexto de "imagined-experience") sobre el modelo instruct base. El entrenamiento se detuvo en el paso 500 de un total de 5.248, con un tamaño de batch efectivo que el nombre del modelo sugiere de 4 y posiblemente 2 pasos de acumulación (bs4-s2), aunque esto no se confirma en la información disponible.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reconstruir el pipeline. No se declaran innovaciones técnicas como decodificación especulativa o atención lineal; el interés del checkpoint es exclusivamente experimental y de reproducibilidad.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y conversación multi-turno, al estar ajustado sobre una variante Instruct.
- Capacidad potencial para tareas de agente en entornos web (navegación, selección de productos, compra simulada), deducida del nombre "webshop" pero no verificada en la información disponible.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente, pero el ajuste puede haber alterado esta capacidad.
- Capacidades multilingües: no disponibles; el modelo base cubre principalmente inglés y varios idiomas europeos, pero no se declara para este checkpoint.
- Modo thinking, visión o audio: no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite reanudar o comparar el entrenamiento en el paso 500 usando la carpeta `resume/`, útil para investigadores que quieran validar la metodología de "imagined-experience".
- Investigación en agentes web: si el ajuste está orientado a WebShop, puede emplearse para estudiar cómo un modelo de 3B aprende políticas de navegación y compra en entornos simulados, comparando el paso 500 con checkpoints posteriores.
- Evaluación de la degradación temprana: sirve para analizar qué capacidades del modelo base se conservan o se pierden en las primeras fases de un ajuste especializado, antes de que el entrenamiento converja.
- Baseline en experimentos de RL o SFT: al ser un checkpoint intermedio, puede usarse como punto de comparación frente al modelo base y frente al checkpoint final del mismo run.
- Docencia y divulgación: ejemplo práctico de cómo se publican checkpoints intermedios con metadatos de reproducibilidad (hashes, commit, configuración) en Hugging Face.
- Pruebas de infraestructura de despliegue: al tener 3,6B parámetros y pesos safetensors, permite validar pipelines de inferencia (vLLM, TGI) con un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3,5 GB (estimaciones para el tamaño de 3,6B, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 sin problemas; RTX 4070 Ti (12 GB) o RTX 3060 (12 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2 3B; al publicarse solo safetensors, habría que convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, pero para un modelo de 3,6B en una RTX 4090 se esperan decenas de tokens por segundo en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.500.5248 | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, pulido y documentado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa permisiva con contexto largo |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 500 de 5.248 pasos, por lo que el modelo no ha convergido y su calidad es impredecible frente al modelo base o al checkpoint final.
- Sin evaluación publicada: no hay benchmarks ni métricas que permitan afirmar su rendimiento en ninguna tarea.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, sin que se documente ningún proceso de mitigación adicional.
- Riesgo de alucinación: elevado, especialmente por el estado temprano del ajuste y la falta de validación.
- Idiomas: no se declaran; el ajuste podría haber reducido el soporte multilingüe del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue.
- Uso en producción desaconsejado: al ser un artefacto de investigación con cero descargas y sin documentación, no debería emplearse en entornos productivos sin una evaluación exhaustiva.
- Reproducibilidad dependiente del repositorio externo: la configuración y los hashes están en GitHub, no en la model card; si el repositorio cambia o desaparece, se pierde parte del contexto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.500.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
