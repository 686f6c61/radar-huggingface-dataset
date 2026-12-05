# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, identificado como `patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304`. El nombre delata el contexto de entrenamiento: la variante "alfworld" apunta al entorno ALFWorld, un benchmark de agentes que resuelve tareas de manipulación de objetos en mundos textuales mediante instrucciones en lenguaje natural. El sufijo "MemoSim-r2" sugiere una configuración experimental con memoria simulada y una segunda ronda de entrenamiento, mientras que "nomem" indica que en esta ejecución concreta no se empleó memoria persistente entre episodios.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros, un transformer decoder-only con atención por grupos (GQA) optimizado para instrucciones. El checkpoint publicado corresponde al paso 3.000 de un total de 5.304 pasos de entrenamiento, por lo que se trata de un modelo parcialmente entrenado, no del resultado final de la ejecución. Solo se incluyen los pesos, sin estado del optimizador, lo que facilita la inferencia pero impide reanudar el entrenamiento desde este punto sin reinicializar el optimizador.

La relevancia de esta ficha es limitada en términos prácticos: es un artefacto de investigación con cero descargas y cero interacciones, sin model card descriptiva más allá de los metadatos mínimos. Resulta útil como ejemplo de ajuste fino sobre ALFWorld para estudiar el comportamiento de agentes LLM en entornos textuales, pero no está pensado para uso en producción ni cuenta con evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con atención por grupos (GQA) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se han subido variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (heredados del modelo base, sin confirmacion) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención por grupos (GQA), diseñado por Meta para instrucciones y diálogo. El modelo base tiene 3.606.752.256 parámetros según los tensores publicados, lo que coincide con la variante de 3B de la familia Llama 3.2. No se dispone de detalles sobre la composición del dataset de ajuste fino, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO en esta fase.

El nombre del checkpoint indica que el ajuste se realizó sobre ALFWorld, un entorno de agentes textuales donde el modelo debe ejecutar secuencias de acciones (ir a, coger, examinar, usar) para completar tareas domésticas. Los identificadores "MemoSim-r2" y "nomem" apuntan a una configuración experimental con simulación de memoria en una segunda ronda, pero sin memoria en esta ejecución. El entrenamiento se detuvo en el paso 3.000 de 5.304, con batch size 16 (bs16) y una tasa de aprendizaje probablemente indicada por "ILSR" (no disponible su significado exacto). No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: el ajuste fino está orientado a la selección de acciones y la planificación multi-paso.
- Soporte de tool calling y function calling: no confirmado para este checkpoint, aunque el modelo base lo soporta de forma nativa.
- Capacidades multilingües: no disponibles de forma explícita; el modelo base maneja principalmente inglés y varios idiomas, pero no se ha evaluado en este ajuste.
- Modo "thinking" o razonamiento extendido: no disponible.
- Visión o audio: no disponible (modelo solo texto).

## Casos de uso

- Investigación en agentes textuales: el modelo puede evaluarse en ALFWorld para medir la tasa de éxito en tareas de manipulación de objetos, comparando el efecto del ajuste fino frente al modelo base sin ajustar.
- Estudio de memoria en agentes: al existir variantes "MemoSim" y "nomem", permite analizar cómo la simulación de memoria afecta a la planificación multi-paso en episodios largos.
- Generación de trayectorias de acciones para imitación: las salidas del modelo pueden usarse como datos sintéticos para entrenar agentes más pequeños o para aumentar un dataset de comportamiento.
- Prototipado de asistentes domésticos simulados: en un entorno de laboratorio, el modelo puede gestionar instrucciones como "calienta una manzana y ponla en el microondas" descomponiéndolas en acciones atómicas.
- Evaluación de robustez en instrucciones ambiguas: útil para probar cómo un modelo de 3B ajustado responde a comandos incompletos o contradictorios en entornos cerrados.
- Docencia y experimentación con fine-tuning: el checkpoint sirve como ejemplo de ejecución parcial (paso 3.000 de 5.304) para estudiar el efecto del número de pasos en el rendimiento de tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomiendan 10-12 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,2 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB). Cabe en GPUs de consumo con 8 GB o más si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida en el repo), Ollama (previa conversión), Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, en una RTX 4090 se esperan decenas de tokens por segundo en FP16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_MemoSim-r2_nomem) | 3,6B | No disponible | llama3.2 | Hugging Face, 0 descargas | Ajuste parcial (paso 3.000/5.304) sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base sin ajuste en agentes; referencia directa |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Similar en tamaño, orientado a razonamiento y código |

## Limitaciones y advertencias

- Checkpoint parcial: solo se han entrenado 3.000 de 5.304 pasos, por lo que el rendimiento puede ser inferior al de un modelo completamente ajustado.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este punto sin reinicializar el optimizador, lo que limita su uso para continuar el fine-tuning.
- Sin model card descriptiva: no hay información sobre el dataset, hiperparámetros, evaluación ni sesgos conocidos.
- Riesgo de alucinación: al ser un modelo de 3B ajustado para tareas de agente, puede generar acciones inválidas o inventar objetos no presentes en el entorno.
- Limitaciones de idioma: no se ha confirmado el soporte multilingüe en este ajuste; el entrenamiento en ALFWorld suele ser en inglés.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere aceptar los términos de Meta; no es una licencia de código abierto permisiva.
- Sin evaluación publicada: no hay benchmarks que permitan comparar su rendimiento con el modelo base u otras alternativas.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- [Hugging Face: patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304](https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [ALFWorld: benchmark de agentes textuales (paper)](https://arxiv.org/abs/2010.03768)
- [Repositorio ALFWorld en GitHub](https://github.com/alfworld/alfworld)
