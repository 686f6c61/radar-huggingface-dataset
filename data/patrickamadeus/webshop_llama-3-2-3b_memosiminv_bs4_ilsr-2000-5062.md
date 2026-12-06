# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación centrado en el entorno WebShop (un benchmark de agentes que deben navegar una tienda online simulada para completar tareas de compra). El nombre del checkpoint codifica los detalles del experimento: brazo "MemoSimInv", batch size 4, variante ILSR y el paso 2.000 de un total de 5.062.

El modelo no es un lanzamiento de producto ni una versión generalista: es un artefacto intermedio de un pipeline de entrenamiento reproducible, cuyo propósito es servir como punto de control para continuar o auditar la investigación del autor. Conserva la arquitectura y el tokenizador del modelo base Llama-3.2-3B-Instruct, por lo que hereda sus capacidades generales de generación de texto e instrucciones, pero el ajuste específico está orientado a la interacción con el entorno WebShop.

Su relevancia es limitada fuera del contexto de investigación: no tiene descargas ni likes, no incluye una model card descriptiva más allá de la procedencia del entrenamiento, y no se han publicado evaluaciones ni benchmarks. Es útil para quienes quieran reproducir el experimento o estudiar el efecto del ajuste en tareas de agentes, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.210 millones de parámetros con atención por grupos (GQA) y un vocabulario de 128.256 tokens. El checkpoint corresponde al paso 2.000 de un schedule de 5.062 pasos, con batch size 4, ejecutado en la rama "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience. El brazo de entrenamiento se denomina "MemoSimInv" y la variante "ILSR". El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Por el nombre y el contexto (WebShop, "imagined experience"), se infiere un ajuste orientado a tareas de agente en un entorno de compra simulado, probablemente con aprendizaje por refuerzo o imitación, pero este extremo no está confirmado en la model card. No se documentan innovaciones técnicas adicionales más allá de la reproducibilidad del pipeline.

## Capacidades

- Generación de texto e instrucciones heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a la interacción con el entorno WebShop (selección de productos, navegación, compra).
- Soporte de tool calling y function calling heredado del base (no verificado en este checkpoint).
- Capacidades multilingües heredadas del base (no verificadas tras el ajuste).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- El ajuste específico puede haber alterado el comportamiento generalista del base; no hay evaluación que lo confirme.

## Casos de uso

- Reproducción de experimentos de agentes: el checkpoint permite reanudar o auditar el entrenamiento en el paso 2.000, útil para investigadores que quieran comparar curvas de aprendizaje en WebShop.
- Estudio del efecto del ajuste por refuerzo/imitación: sirve para analizar cómo cambia el comportamiento del modelo base tras 2.000 pasos en un entorno de compra simulado.
- Evaluación de robustez en entornos de agente: permite medir la degradación o mejora de capacidades generales frente al modelo base original.
- Docencia e investigación en aprendizaje por refuerzo con LLM: como ejemplo de pipeline reproducible con configuración, hashes y commit versionados.
- Punto de partida para fine-tuning posterior: al conservar la arquitectura Llama 3.2, se puede continuar el entrenamiento con las mismas herramientas (TRL, PEFT, etc.).
- Análisis de checkpoints intermedios: comparar el paso 2.000 con otros pasos del mismo schedule para estudiar la dinámica de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: unos 3,2 GB; en 4 bits: unos 1,6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062 | 3.210 M | no disponible | no evaluado | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 | benchmarks públicos de Meta | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 | benchmarks públicos de Alibaba | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 | benchmarks públicos de Microsoft | MIT | Hugging Face |

La comparación con el modelo base es la más relevante: este checkpoint comparte arquitectura y tokenizador con Llama-3.2-3B-Instruct, pero no dispone de evaluaciones que permitan afirmar si mejora o degrada el rendimiento general.

## Limitaciones y advertencias

- No se han publicado evaluaciones: se desconoce si el ajuste mejora o degrada las capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos de 3.000 millones de parámetros, especialmente en tareas fuera del dominio WebShop.
- El ajuste específico puede haber provocado olvido catastrófico de capacidades generales; no hay datos que lo descarten.
- Idiomas soportados no documentados; se asume herencia del base, pero sin verificación.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- Checkpoint intermedio (paso 2.000 de 5.062): no es el resultado final del entrenamiento y puede estar en una fase inestable.
- Sin descargas ni validación comunitaria: no hay evidencia de que el modelo funcione correctamente en producción.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento sin acceso a la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2000.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
