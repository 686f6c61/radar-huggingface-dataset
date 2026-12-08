# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 5.000 de un schedule de 5.308 pasos, dentro de una ejecución identificada como srralfq38_s1 (brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld, un entorno de agentes basados en texto para resolución de tareas domésticas, aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y las capacidades del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,6B), con licencia Llama 3.2. No se trata de un modelo de propósito general nuevo ni de un lanzamiento oficial, sino de un artefacto de investigación que documenta un experimento de ajuste fino. Es relevante para quienes investigan el ajuste de modelos pequeños para agentes y razonamiento multi-paso, ya que el checkpoint incluye metadatos de reproducibilidad (configuración de entrenamiento, hashes de dataset y commit de git en el directorio resume/).

La información disponible es muy limitada: no hay pipeline declarado, no se especifican idiomas soportados, no hay resultados de benchmarks y el número de descargas y likes es cero. Por tanto, esta ficha describe lo que se puede inferir razonablemente de los metadatos y del modelo base, marcando explícitamente como "no disponible" todo aquello que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama-3.2-3B-Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | No disponible en el repo (solo safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponibles en la model card (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.000 de 5.308 |
| Identificador de ejecucion | srralfq38_s1 (brazo SRreal, rama repro/srreal) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA) y RoPE, con aproximadamente 3,6B de parámetros. El checkpoint publicado es el resultado de un ajuste fino supervisado (o de un esquema de entrenamiento por pasos, dado el sufijo ILSR en el nombre) sobre ese modelo base. El nombre incluye indicadores como bs16 (batch size 16) y SRq38, que apuntan a una configuración concreta de hiperparámetros dentro de una campaña de experimentos.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Lo que sí se indica es que el directorio resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. El entrenamiento se detuvo en el paso 5.000 de un schedule de 5.308 pasos, por lo que este checkpoint no es el final del entrenamiento. No se documentan innovaciones técnicas específicas más allá del propio esquema de ajuste fino.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Soporte potencial de tool calling y function calling, ya que el modelo base Llama-3.2-3B-Instruct lo incluye; no verificado en este checkpoint.
- Capacidad de razonamiento multi-paso orientada a agentes, presumiblemente reforzada por el ajuste fino en tareas tipo ALFWorld (no confirmado en la model card).
- Capacidades multilingües heredadas del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), aunque el ajuste fino podría haber reducido el rendimiento en idiomas distintos del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación en agentes basados en texto: el checkpoint puede utilizarse para reproducir o comparar experimentos de ajuste fino en entornos tipo ALFWorld, ya que incluye metadatos de reproducibilidad en resume/.
- Evaluación de ajuste fino de modelos pequeños: sirve como punto de comparación entre el modelo base y un checkpoint intermedio (paso 5.000 de 5.308) para estudiar la evolución del rendimiento durante el entrenamiento.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 3,6B, puede desplegarse en hardware modesto para probar flujos de diálogo multi-turno.
- Generación de código y texto técnico en entornos de desarrollo: hereda la capacidad del modelo base para tareas de programación, útil en pipelines de CI/CD o asistentes de IDE.
- Experimentos de razonamiento multi-paso: adecuado para investigar cómo el ajuste fino afecta la planificación y la descomposición de tareas en modelos pequeños.
- Docencia y formación: útil como ejemplo práctico de fine-tuning de Llama 3.2 en cursos de IA, dado que el repositorio documenta configuración, hashes y commit.
- Evaluación comparativa de licencias y despliegue: permite probar el despliegue de un modelo con licencia Llama 3.2 en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en fp16/bf16 (tamaño del repo), unos 3,6-4 GB en cuantización de 8 bits y alrededor de 2-2,5 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con fp16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en cuantización de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070); en fp16 requiere al menos 8-10 GB, por lo que encaja en RTX 3080, RTX 4070 o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, Transformers con accelerate. Al ser un checkpoint de safetensors, requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Como referencia orientativa, un modelo de 3,6B en una RTX 4090 en fp16 suele generar decenas de tokens por segundo, pero no se ha medido en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | 128k (heredado, no verificado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de fine-tuning, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, oficial | Modelo base, ampliamente evaluado |
| Qwen2.5-3B-Instruct | 3,1B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa con licencia MIT y buen rendimiento en razonamiento |

La comparación con Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct es orientativa: no se dispone de benchmarks de este checkpoint que permitan una comparación cuantitativa. La principal diferencia frente al modelo base es el ajuste fino adicional, cuyos efectos no están documentados con métricas.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de seguridad; se desconoce si el ajuste fino ha degradado capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos de 3B, potencialmente agravado por un ajuste fino no evaluado.
- La model card no especifica idiomas soportados tras el fine-tuning; el rendimiento multilingüe podría haberse reducido.
- Es un checkpoint intermedio (paso 5.000 de 5.308), no el modelo final del entrenamiento; puede contener pesos no convergidos.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la Llama 3.2 Community License, incluida la atribución "Built with Llama".
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.
- No se documenta el dataset de entrenamiento ni posibles sesgos introducidos por él; la reproducibilidad depende del directorio resume/ y del repositorio github.com/patrickamadeus/imagined-experience.
- Para producción, se recomienda evaluar el checkpoint frente al modelo base en las tareas objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
