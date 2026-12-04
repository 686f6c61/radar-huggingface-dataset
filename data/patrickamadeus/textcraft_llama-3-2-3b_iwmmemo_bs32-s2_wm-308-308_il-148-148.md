# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.148.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.148.148` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint de pesos correspondiente al paso 148 de un plan de entrenamiento de 148 pasos, es decir, el estado final de dicho schedule. El repositorio contiene únicamente los pesos del modelo, sin el estado del optimizador.

El nombre del repositorio sugiere un experimento de investigación centrado en "textcraft" (posiblemente un entorno o tarea de generación de texto estructurado) con parámetros de entrenamiento codificados en el identificador: batch size 32, 2 pasos de acumulación de gradiente, ventana de memoria de 308.308 y longitud de instrucción de 148.148. No obstante, el autor no documenta estos detalles en la model card, por lo que su significado exacto no está confirmado.

Por su naturaleza, es un modelo de 3.606.752.256 parámetros (aproximadamente 3,6 mil millones) basado en la arquitectura Llama 3.2, con licencia Llama 3.2. Su relevancia es limitada en términos prácticos: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, pensado probablemente para reproducibilidad de un experimento concreto más que para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama-3.2-3B-Instruct: 128.000 tokens según la documentación oficial de Meta) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en precisión original); compatible con cuantización estándar de Llama 3.2 vía herramientas externas |
| Idiomas soportados | no disponibles (el base soporta 8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y Grouped Query Attention (GQA). El modelo base fue entrenado por Meta con un corpus multilingüe y posteriormente alineado mediante instrucciones y preferencias (RLHF/DPO). El fine-tune aquí publicado parte de ese checkpoint instruct.

El autor no detalla la composición del dataset de ajuste, el número de tokens utilizados ni la técnica de alineación aplicada. El identificador del repositorio indica un entrenamiento con batch size 32, acumulación de gradiente de 2 pasos y un schedule de 148 pasos totales, lo que sugiere un ajuste fino de corta duración (posiblemente LoRA o full fine-tune, no especificado). No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del base Llama-3.2-3B-Instruct.
- Razonamiento básico y respuesta a preguntas de conocimiento general.
- Generación de código y asistencia de programación a nivel de modelo pequeño (3B).
- Soporte de tool calling / function calling: el base Llama 3.2 Instruct lo incluye, aunque el fine-tune no lo documenta explícitamente.
- Capacidades multilingües limitadas a las del base (8 idiomas oficiales), sin evidencia de que el ajuste las preserve o amplíe.
- No se documentan capacidades de visión, audio ni modo de pensamiento extendido en este checkpoint.

## Casos de uso

- Experimentación académica en entornos "textcraft": el modelo sirve como checkpoint final de un schedule concreto para reproducir o comparar resultados de investigación sobre generación de texto estructurado.
- Evaluación de fine-tunes de corta duración: útil para estudiar el efecto de 148 pasos de ajuste sobre un base de 3B en tareas específicas de instrucción.
- Prototipado de asistentes conversacionales ligeros: al derivar de Llama-3.2-3B-Instruct, puede desplegarse en entornos con recursos limitados para pruebas de concepto de chat multi-turno.
- Generación de código en local: un modelo de 3B cuantizado a 4 bits cabe en GPUs de consumo y permite autocompletado o generación de scripts en flujos de desarrollo personal.
- Clasificación y extracción de información: fine-tunes de instrucción de este tamaño se usan habitualmente para tareas de etiquetado y extracción estructurada en pipelines de datos.
- Base para nuevos ajustes: al ser un checkpoint intermedio/final de un experimento, puede servir como punto de partida para otros fine-tunes con propósitos distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización 8 bits: ~3,6 GB de pesos; en 4 bits: ~1,8-2 GB de pesos.
- GPU recomendadas para FP16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con accelerate.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones para este checkpoint).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (fine-tune de Llama-3.2-3B-Instruct) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

El fine-tune no publica métricas que permitan comparar su rendimiento con estas alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigación sin documentación de dataset, metodología ni evaluación; no apto para producción sin validación propia.
- Riesgo de alucinación inherente a los modelos de 3B, agravado por la falta de benchmarks publicados.
- Sesgos desconocidos: al no documentarse el corpus de ajuste, no es posible evaluar sesgos introducidos por el fine-tune.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, atribución "Built with Llama", límite de 700 millones de usuarios mensuales para el licenciatario).
- Contexto e idiomas no verificados en este checkpoint; pueden diferir del base.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- El repositorio solo contiene pesos (sin optimizer state), por lo que no es posible reanudar el entrenamiento desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s2_WM.308.308_IL.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
