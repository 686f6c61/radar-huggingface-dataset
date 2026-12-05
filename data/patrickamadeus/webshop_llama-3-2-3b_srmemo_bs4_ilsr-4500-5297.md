# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente el paso 4.500 de un total de 5.297, perteneciente a una ejecución experimental denominada SRmemo (run NR_RUN=srrwsmemo) sobre la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere que el ajuste se ha realizado sobre el entorno WebShop, un benchmark de agentes para tareas de compra en línea.

El modelo hereda la arquitectura y las capacidades del Llama 3.2 3B Instruct de Meta, un transformer denso de 3.212.749.824 parámetros (según los pesos en safetensors), orientado a instrucciones y conversación. El ajuste adicional busca, presumiblemente, especializar al modelo en la resolución de tareas de agente dentro de WebShop, aunque la model card no documenta explícitamente ni el objetivo concreto del entrenamiento ni los datos utilizados.

La relevancia de esta ficha es limitada para producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin idiomas especificados y con información técnica muy escasa. Resulta útil como referencia para reproducir experimentos de ajuste fino sobre Llama 3.2 3B en entornos de agente, pero no como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer denso con atención por grupos (GQA) y las innovaciones propias de la familia Llama 3.2, como el uso de RoPE y una tokenización BPE multilingüe. Sobre esta base se ha aplicado un ajuste fino supervisado cuyo detalle exacto no se documenta en la model card: solo se indica que corresponde al paso 4.500 de un schedule de 5.297 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemo, arm SRmemo, rama repro/srreal del repositorio imagined-experience.

El nombre del checkpoint (webshop, SRmemo, bs4, ILSR) apunta a un entrenamiento orientado a agentes en el entorno WebShop, con un tamaño de batch de 4 (bs4) y algún esquema de memoria o refuerzo (SRmemo, ILSR) que no se describe. El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y seguimiento de instrucciones, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento de varios pasos orientado a tareas de agente, presumiblemente especializado en el entorno WebShop (compra en línea).
- Soporte de tool calling y function calling: no documentado explícitamente en la model card, aunque el modelo base lo soporta.
- Capacidades multilingües: no documentadas para este checkpoint; el modelo base soporta varios idiomas, pero no se confirma su preservación tras el ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- No se documentan capacidades adicionales específicas del ajuste.

## Casos de uso

- Investigación en agentes de compra en línea: el checkpoint puede utilizarse para reproducir o continuar experimentos sobre WebShop, evaluando la política aprendida en el paso 4.500 frente a otros checkpoints de la misma ejecución.
- Estudio de ajuste fino con memoria/refuerzo: dado el nombre SRmemo e ILSR, sirve como material de análisis para investigar cómo evoluciona el comportamiento del modelo a lo largo del entrenamiento (checkpoint intermedio frente al final).
- Reproducibilidad de experimentos: junto con el directorio resume/ (configuración, hashes y commit), permite replicar la ejecución en la rama repro/srreal del repositorio imagined-experience.
- Evaluación comparativa de checkpoints: útil para medir el efecto del número de pasos (4.500 de 5.297) sobre el rendimiento en tareas de agente.
- Base para ajustes posteriores: al ser un modelo de 3B parámetros, puede servir como punto de partida para fine-tuning adicional en entornos con recursos limitados.
- Docencia y experimentación con Llama 3.2 3B: adecuado para prácticas de ajuste fino y evaluación de agentes sin requerir infraestructura grande.
- No se recomienda su uso en producción ni en aplicaciones de cara al usuario, dada la ausencia de documentación y de métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3.212.749.824 parámetros, en precisión completa (fp32) requeriría aproximadamente 12,8 GB; en bf16/fp16, unos 6,4 GB; en cuantización de 8 bits, unos 3,2 GB; en 4 bits, unos 1,6 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para bf16 o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM si se cuantiza a 8 o 4 bits; en bf16 se recomienda 12 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4500.5297 | 3.212.749.824 | No disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (según model card oficial) | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3.800 millones | 128.000 tokens | MIT | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint comparte arquitectura y tamaño, pero añade un ajuste específico para WebShop cuya eficacia no está documentada. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la falta de métricas publicadas para este checkpoint.

## Limitaciones y advertencias

- Model card extremadamente escasa: no se documentan datos de entrenamiento, hiperparámetros, métricas ni comportamiento esperado.
- Checkpoint intermedio (paso 4.500 de 5.297): no es el modelo final de la ejecución y puede presentar un rendimiento inferior al del checkpoint completo.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros y no evaluado en este ajuste.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama 3.2 3B Instruct.
- Limitaciones de contexto e idioma: no especificadas; se desconoce si el ajuste degrada el multilingüismo del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue.
- Sin pipeline declarado ni idiomas especificados, lo que dificulta su integración automática en herramientas como transformers.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Entorno WebShop (referencia del benchmark): no disponible en la información proporcionada.
