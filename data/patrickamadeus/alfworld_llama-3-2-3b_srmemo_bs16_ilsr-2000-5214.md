# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5214

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5214` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio, correspondiente al paso 2.000 de un entrenamiento planificado de 5.214 pasos, dentro de una ejecución identificada como `NR_RUN=srralfmemoown`, rama `SRmemo` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agente en texto) con memoria y aprendizaje por refuerzo implícito, aunque la model card no detalla la metodología.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.606.752.256 parámetros reales (según los pesos en safetensors), con licencia Llama 3.2. El repositorio ocupa 7,2 GB y contiene únicamente los pesos en formato safetensors; el estado del optimizador no se publica, solo se indica que permanece en la máquina de entrenamiento. La carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

La relevancia de este modelo es limitada y muy específica: al ser un checkpoint intermedio de una investigación en curso, con cero descargas y cero likes, no está pensado como un modelo de producción ni como una referencia de rendimiento. Su interés es fundamentalmente para reproducibilidad de experimentos de ajuste fino sobre Llama-3.2-3B en tareas de agente y memoria. No se dispone de información sobre el dataset de entrenamiento, los hiperparámetros más allá del tamaño de batch (bs16) ni los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base: 128.000 tokens según Llama 3.2, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, tal como se define en la familia Llama 3.2 de Meta. El modelo base fue entrenado originalmente con datos multilingües y ajustado con instrucciones y preferencias (RLHF/DPO), pero la model card de este fine-tune no aporta detalles sobre esos procesos.

Respecto al entrenamiento específico de este checkpoint, la información disponible es mínima: se sabe que corresponde al paso 2.000 de una programación de 5.214 pasos, con un tamaño de batch de 16 (`bs16`), dentro de una ejecución denominada `srralfmemoown` y una rama `SRmemo` del repositorio `imagined-experience`. El nombre `alfworld` sugiere que el ajuste se realizó sobre el entorno ALFWorld, un benchmark de agentes textuales para tareas domésticas, y `SRmemo` podría referirse a un mecanismo de memoria o a "symbolic reasoning with memory". No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo implícito (ILSR). Tampoco se detalla ninguna innovación técnica adicional más allá del propio proceso de ajuste.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Llama-3.2-3B-Instruct, incluyendo generación de texto coherente y razonamiento multi-paso básico.
- Código y matemáticas: el modelo base tiene competencia moderada en generación de código y resolución de problemas matemáticos simples, aunque no se han publicado evaluaciones específicas para este fine-tune.
- Soporte de tool calling / function calling: el modelo base Llama-3.2-3B-Instruct soporta function calling, pero no se confirma que este fine-tune lo conserve tras el ajuste en ALFWorld.
- Soporte de agentes y razonamiento multi-paso: el nombre del modelo sugiere un entrenamiento orientado a tareas de agente en entornos textuales (ALFWorld), lo que podría mejorar el razonamiento secuencial y la memoria de estado, aunque no hay evidencia publicada.
- Capacidades multilingües: no disponible; el modelo base soporta varios idiomas, pero no se especifica el impacto del fine-tune.
- Capacidades especiales: no se documentan modos de pensamiento (thinking mode), visión ni audio. El nombre `SRmemo` podría indicar un mecanismo de memoria, pero no se detalla.

## Casos de uso

- Investigación en agentes textuales: el modelo puede utilizarse como checkpoint de referencia para reproducir experimentos de ajuste fino en ALFWorld, comparando el paso 2.000 con otros checkpoints de la misma ejecución.
- Evaluación de memoria en tareas secuenciales: si `SRmemo` implica un mecanismo de memoria, podría emplearse para estudiar cómo el ajuste afecta la retención de estado en conversaciones multi-turno o en entornos de agente.
- Reproducibilidad de experimentos: gracias a la carpeta `resume/` con configuración, hashes y commit, el modelo sirve para replicar el entrenamiento en un entorno controlado.
- Baseline para fine-tuning en dominios de agente: investigadores que trabajen en entornos tipo ALFWorld pueden usar este checkpoint como punto de partida o comparación para sus propios ajustes.
- Análisis de degradación o especialización: al ser un checkpoint intermedio, permite estudiar cómo evoluciona el rendimiento del modelo a lo largo del entrenamiento (paso 2.000 de 5.214).
- Docencia y experimentación con Llama 3.2: útil en cursos o talleres donde se quiera mostrar un fine-tune real sobre un modelo pequeño (3B) con licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3.606 millones de parámetros, en precisión FP16 requiere aproximadamente 7,2 GB de VRAM solo para los pesos, más overhead de activaciones y KV cache (estimado en 8-10 GB en total para contextos moderados). En cuantización de 8 bits, unos 4 GB; en 4 bits, unos 2,5 GB (estimaciones genéricas para Llama-3.2-3B, no confirmadas para este checkpoint).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y GPUs consumer con al menos 8 GB para FP16 en contextos cortos.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB) o superiores para FP16; en GPUs de 8 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI, Transformers con PyTorch. Al publicarse solo safetensors, la conversión a GGUF es responsabilidad del usuario.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5214) | 3.606 M | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M (aprox.) | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con RLHF |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 M (aprox.) | 128k | llama3.2 | Hugging Face | Alternativa más pequeña de la misma familia |
| Qwen2.5-3B-Instruct | 3.090 M (aprox.) | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

No se dispone de datos de rendimiento comparativo para este checkpoint, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama-3.2-3B-Instruct, hereda los sesgos presentes en los datos de entrenamiento originales de Meta, que no se documentan en esta model card.
- Riesgo de alucinación: el modelo base tiene propensión a generar información plausible pero incorrecta; el fine-tune en ALFWorld no corrige necesariamente este comportamiento y podría exacerbarlo en dominios fuera del entrenamiento.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva tras el fine-tune; aunque el base soporta 128k tokens, el ajuste podría degradar el rendimiento en contextos largos. Los idiomas soportados no están documentados.
- Restricciones de licencia para uso comercial: la licencia llama3.2 impone condiciones de uso (política de uso aceptable de Meta, obligación de atribución, restricciones para usuarios con más de 700 millones de usuarios mensuales). Es necesario revisar los términos completos antes de un uso comercial.
- Caveat para producción: es un checkpoint intermedio (paso 2.000 de 5.214) sin evaluación publicada, con cero descargas y sin garantías de calidad. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- Falta de documentación: no se detallan datos de entrenamiento, hiperparámetros, metodología de ajuste ni resultados, lo que dificulta la reproducibilidad más allá de la carpeta `resume/`.

## Enlaces

- [Hugging Face: patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5214](https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2000.5214)
- [Repositorio de entrenamiento: github.com/patrickamadeus/imagined-experience](https://github.com/patrickamadeus/imagined-experience)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
