# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.500.5304

## Resumen

Este repositorio contiene un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 500 de un entrenamiento planificado de 5.304 pasos, sin incluir el estado del optimizador. El nombre del repositorio sugiere un entrenamiento orientado a tareas de agente en entornos ALFWorld (entorno textual de tareas del hogar) con una variante de memoria simulada (MemoSim) y sin memoria persistente (nomem), con batch size 16 y algún esquema de aprendizaje identificado como ILSR.500.

El modelo base, Llama 3.2 3B Instruct, es un transformer decoder-only de 3.606.752.256 parámetros desarrollado por Meta, con una ventana de contexto de 128.000 tokens en su versión original. Este checkpoint hereda esa arquitectura y ese tamaño, pero incorpora los pesos resultantes de 500 pasos de entrenamiento adicional sobre el modelo base.

La relevancia de este repositorio es limitada y muy específica: se trata de un artefacto de investigación intermedio, no de un modelo final pulido para producción. Resulta útil para quien quiera reproducir o inspeccionar el proceso de entrenamiento de agentes sobre ALFWorld con Llama 3.2 3B, o para continuar el entrenamiento desde ese punto. No hay información publicada sobre el dataset exacto, la metodología de entrenamiento ni métricas de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basada en meta-llama/Llama-3.2-3B-Instruct |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en este repositorio; el modelo base soporta 128.000 tokens |
| Tipos de cuantización | no disponible (el repo contiene safetensors en precisión original; admite cuantización estándar a 8 y 4 bits vía herramientas externas) |
| Idiomas soportados | no disponibles (heredados del modelo base, que cubre principalmente inglés y otros idiomas europeos) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, entrenado originalmente por Meta sobre trillones de tokens y posteriormente alineado con SFT y RLHF. Este checkpoint no modifica esa arquitectura; solo sustituye los pesos por los obtenidos tras 500 pasos de ajuste fino adicional.

El entrenamiento específico de este repositorio se describe únicamente como "paso 500 de un schedule de 5.304 pasos", con pesos guardados sin estado del optimizador. El nombre del repositorio indica que el ajuste se realizó sobre tareas de ALFWorld (entorno de agentes textuales con tareas domésticas), con una configuración de memoria simulada en su segunda ronda (MemoSim-r2), sin memoria persistente (nomem), batch size 16 e iniciales ILSR que probablemente designan la estrategia de aprendizaje. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en esta fase. No hay información sobre innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Generación de código y resolución de problemas matemáticos básicos, en línea con el modelo base.
- Soporte de tool calling y function calling, heredado del Instruct original (formato de plantilla de chat de Llama 3).
- Capacidad de razonamiento multi-paso orientada a agentes, presumiblemente reforzada por el ajuste sobre ALFWorld, aunque no hay métricas que lo confirmen.
- Capacidades multilingües limitadas, heredadas del modelo base.
- No se documenta vision, audio ni modo de razonamiento extendido específico en este checkpoint.

## Casos de uso

- Investigación en agentes textuales: usar este checkpoint como punto de partida o de comparación en experimentos de agentes sobre ALFWorld, ya que el ajuste se realizó específicamente sobre ese entorno.
- Reproducción de entrenamientos: cargar los pesos en el paso 500 para continuar un schedule de 5.304 pasos o para analizar la evolución del modelo en checkpoints intermedios.
- Evaluación de estrategias de memoria: comparar el efecto de la configuración MemoSim-r2 sin memoria persistente frente a otras variantes del mismo autor.
- Generación de texto asistida en inglés: usar el modelo como base Instruct de 3B parámetros para tareas de resumen, redacción o extracción de información en entornos con recursos limitados.
- Prototipado de asistentes con tool calling: aprovechar la plantilla de chat de Llama 3.2 para integrar llamadas a funciones en flujos de agentes sencillos.
- Despliegue en hardware de consumo: al tratarse de un modelo de 3,6B parámetros, puede ejecutarse cuantizado en GPUs de gama media para pruebas de concepto, aunque su rendimiento específico tras el ajuste no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total con contexto moderado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4,5 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con comodidad.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB en cuantización de 4 bits (por ejemplo, RTX 3060, RTX 4060, RTX 2070).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_MemoSim-r2) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (128k en variantes extendidas) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se guardaron 500 de 5.304 pasos, por lo que el modelo probablemente no ha convergido y su calidad puede ser inferior a la del modelo base.
- Sin estado del optimizador: no es posible reanudar el entrenamiento de forma exacta desde este punto sin reconstruir el estado.
- Ausencia total de documentación sobre dataset, hiperparámetros y evaluación: no se puede verificar qué comportamiento se ha modificado respecto al modelo base.
- Riesgo de olvido catastrófico parcial: el ajuste sobre ALFWorld puede degradar capacidades generales del Instruct original, aunque no hay datos que lo cuantifiquen.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o contextos largos.
- Idiomas: no se documenta el soporte multilingüe tras el ajuste; el entrenamiento en ALFWorld es en inglés, lo que puede sesgar las respuestas hacia ese idioma.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, que incluyen restricciones y obligaciones de atribución.
- Sin pipeline declarado ni descargas: no hay evidencia de uso o validación por parte de la comunidad.
- No apto para producción sin evaluación previa: al no existir benchmarks ni model card detallada, su despliegue en entornos reales requiere validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
