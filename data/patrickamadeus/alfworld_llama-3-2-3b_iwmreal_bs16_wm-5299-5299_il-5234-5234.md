# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5234.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5234.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. Se trata de un checkpoint de investigación derivado de un experimento de entrenamiento sobre la tarea ALFWorld, un entorno de referencia para agentes que deben ejecutar tareas de manipulación de objetos en un mundo textual (TextWorld). El nombre del repositorio codifica los hiperparámetros del experimento: batch size 16, un arm denominado IWM, y las longitudes de schedule de warmup y de iteraciones (5.299 y 5.234 pasos respectivamente).

El modelo se distribuye únicamente como pesos finales en formato safetensors, sin model card descriptiva más allá de los metadatos del entrenamiento. No incluye el estado del optimizador; el autor indica que la configuración exacta, los hashes del dataset y el commit de git quedan en la carpeta `resume/` del repositorio. La relevancia es por tanto acotada: se trata de un artefacto de reproducibilidad para una línea de investigación concreta sobre aprendizaje por experiencia imaginada (imagined experience) aplicado a agentes, no de un modelo de propósito general listo para producción.

Al estar construido sobre Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta, un tamaño de 3.606.752.256 parámetros y la licencia Llama 3.2. El contexto nominal del modelo base es de 128.000 tokens, aunque el ajuste fino no documenta cambios en la longitud de contexto efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en el ajuste fino (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste fino parte de este checkpoint y se entrena durante 5.234 pasos con batch size 16, según se deduce del nombre del repositorio y de la model card. El autor menciona un "arm IWM" dentro de una ejecución (`NR_RUN=srralfiwm`) sobre la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, lo que sugiere un experimento de aprendizaje por experiencia imaginada (imagined experience) aplicado a la tarea ALFWorld.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales sobre el ajuste fino. Tampoco se detalla ninguna innovación técnica específica más allá del contexto del experimento de agentes. La model card indica explícitamente que solo se publican los pesos y que el estado del optimizador permanece en la máquina de entrenamiento.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones (instruction following) propia del modelo base.
- Especialización presunta en tareas de agente sobre ALFWorld: navegación, manipulación de objetos y ejecución de comandos en un entorno textual, aunque no se documenta explícitamente el rendimiento.
- Soporte de tool calling y function calling: no disponible en la información del ajuste fino (el modelo base lo soporta parcialmente).
- Soporte de agentes y razonamiento multi-paso: plausible por el dominio de entrenamiento, no verificado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducibilidad de investigación en agentes: el checkpoint permite replicar los resultados del experimento `srralfiwm` sobre ALFWorld, cargando los pesos y la configuración en `resume/` para comparar con otras variantes del mismo estudio.
- Evaluación de aprendizaje por experiencia imaginada: sirve como referencia para medir si el arm IWM mejora la tasa de éxito en tareas de ALFWorld frente al modelo base sin ajustar.
- Estudio de ajuste fino de bajo presupuesto: con 3B parámetros y 5.234 pasos, es un caso práctico para analizar curvas de aprendizaje en entornos de agente con recursos limitados.
- Generación de trayectorias sintéticas para ALFWorld: el modelo puede producir secuencias de acciones textuales que alimenten otros entrenamientos o evaluaciones en el mismo entorno.
- Análisis de olvido catastrófico: comparar sus respuestas en tareas generales frente a Llama-3.2-3B-Instruct original permite cuantificar la degradación tras el ajuste fino específico.
- Base para experimentos de agentes en entornos TextWorld: al heredar el tokenizador y la arquitectura de Llama 3.2, se integra sin cambios en pipelines que ya usen ese modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 o RTX 3090 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles al ser un modelo Llama 3.2 estándar, aunque el repo solo publica safetensors y habría que convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMreal (este) | 3,6B | no disponible (base 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |

El modelo comparado más directo es su propio base, Llama-3.2-3B-Instruct, del que solo difiere por el ajuste fino específico de ALFWorld. Frente a alternativas como Qwen2.5-3B-Instruct, este checkpoint no ofrece ventajas generales y su licencia Llama 3.2 es más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Modelo de investigación sin model card descriptiva: no se documentan datos de entrenamiento, composición del dataset ni métricas, lo que dificulta evaluar su calidad.
- Riesgo elevado de sobreajuste al dominio ALFWorld: al ser un ajuste fino específico, es probable que degrade el rendimiento en tareas generales respecto al modelo base.
- Riesgo de alucinación: no cuantificado; el modelo base Llama-3.2-3B ya presenta alucinaciones y el ajuste fino no las mitiga.
- Sesgos conocidos: heredados de Llama-3.2-3B-Instruct, no evaluados en este checkpoint.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento en ALFWorld es en inglés, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial, atribución "Built with Llama" y restricciones de redistribución que deben revisarse antes de cualquier uso en producción.
- Sin estado del optimizador ni pipeline declarado: no es un modelo listo para desplegar sin trabajo adicional de conversión y validación.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5234.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (entorno de referencia): no disponible en la información proporcionada.
