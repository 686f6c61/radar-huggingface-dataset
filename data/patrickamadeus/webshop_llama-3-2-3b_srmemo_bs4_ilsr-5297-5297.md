# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación, no de un modelo de propósito general: corresponde al paso 5.297 de un entrenamiento de 5.297 pasos dentro de un experimento denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, ejecución NR_RUN=srrwsmemo, brazo SRmemo). El nombre sugiere un entrenamiento orientado a tareas de tipo WebShop, un entorno de referencia para agentes que navegan y compran en una tienda web simulada.

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer decoder-only de 3.212.749.824 parámetros (según los pesos en safetensors), con una ventana de contexto de 128.000 tokens en el modelo base. El repositorio ocupa 12,9 GB, lo que es coherente con pesos en precisión completa o bf16 más el directorio `resume/`, que contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se publica información sobre el dataset concreto, el número de tokens de entrenamiento ni los hiperparámetros en la model card.

La relevancia de esta ficha es limitada para producción: se trata de un artefacto de reproducibilidad de un experimento académico, con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni resultados de evaluación publicados. Su interés principal es como evidencia reproducible de una línea de investigación sobre memoria y experiencia imaginada en agentes, y como ejemplo de ajuste fino de Llama 3.2 3B Instruct sobre entornos tipo WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. El ajuste fino aquí publicado no modifica la arquitectura, solo los pesos.

El entrenamiento del checkpoint se realizó durante 5.297 pasos (el checkpoint corresponde al paso final de la programación), con tamaño de batch 4 (según el sufijo `bs4`) y un brazo experimental denominado `SRmemo` dentro de la ejecución `srrwsmemo`. El repositorio incluye un directorio `resume/` con la configuración exacta, hashes del dataset y commit de git, lo que permite reproducir el entrenamiento, pero la model card no detalla la composición del dataset, el número de tokens vistos ni si se aplicaron técnicas de RL (el sufijo `ILSR` podría sugerir algún método de aprendizaje por refuerzo o imitación, pero no se confirma). No se documentan innovaciones técnicas adicionales más allá del propio protocolo experimental de "experiencia imaginada".

## Capacidades

- Generación de texto y razonamiento en inglés, heredados del modelo base Llama 3.2 3B Instruct.
- Generación de código y matemáticas básicas, con el nivel propio de un modelo de 3B parámetros.
- Soporte de tool calling y function calling, heredado del formato de plantilla de Llama 3.2 Instruct.
- Capacidad de seguir instrucciones multi-turno y mantener contexto largo (hasta 128k tokens en el modelo base).
- Capacidades multilingües limitadas a los idiomas oficiales del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés).
- Entrenamiento específico orientado a tareas de agente en entornos tipo WebShop (navegación y compra simulada), aunque no se documenta el alcance exacto de esta especialización.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Reproducción de experimentos de investigación: el directorio `resume/` con configuración, hashes y commit permite replicar el entrenamiento y comparar el checkpoint con el modelo base en tareas de agente.
- Evaluación de ajuste fino sobre Llama 3.2 3B Instruct: sirve como punto de comparación para medir el efecto del entrenamiento en el brazo `SRmemo` frente a otros brazos del mismo experimento.
- Estudio de agentes en entornos WebShop: el modelo puede utilizarse para inspeccionar cómo un LLM de 3B aprende políticas de navegación y compra en una tienda simulada, aunque sin métricas publicadas no se puede garantizar su rendimiento.
- Baseline para investigación en memoria y experiencia: útil para comparar técnicas de memoria episódica o "experiencia imaginada" en agentes con un modelo de tamaño pequeño y desplegable en una sola GPU.
- Docencia y formación: ejemplo práctico de fine-tuning de Llama 3.2 3B con trazabilidad completa (configuración, dataset, commit) para cursos de ajuste fino y reproducibilidad.
- Pruebas de infraestructura de despliegue: al ser un modelo de 3B parámetros, se puede usar para validar pipelines de vLLM, TGI o llama.cpp antes de escalar a modelos mayores.
- No se recomienda su uso en producción orientada a usuario final sin una evaluación previa, dado que no hay benchmarks ni métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del entorno WebShop. Tampoco se comparan los resultados del checkpoint con el modelo base Llama 3.2 3B Instruct, por lo que no es posible determinar si el ajuste fino mejora o degrada el rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos (3,21B parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica se recomiendan 8-10 GB para contexto moderado.
- VRAM estimada en cuantización 8 bits: alrededor de 3,5-4 GB; en 4 bits (GGUF Q4_K_M): alrededor de 2-2,5 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16 con contexto largo; RTX 3090/4080/4070 Ti para contexto moderado.
- Cabe en GPU de consumidor: sí, en tarjetas con 8 GB o más en bf16, y en tarjetas con 4-6 GB en cuantización 4 bits (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers con PyTorch. No se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Como referencia orientativa para un modelo de 3B en una RTX 4090, cabría esperar decenas de tokens por segundo, pero no se ha medido en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297 | 3,21B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3,09B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct es relevante por tamaño y categoría, pero no se dispone de métricas del checkpoint aquí descrito para establecer una comparación cuantitativa. El modelo base Llama 3.2 3B Instruct es la referencia natural, y el checkpoint no documenta mejoras medibles sobre él.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones, por lo que se desconoce si el ajuste fino mejora, mantiene o degrada las capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo y matemáticas.
- El entrenamiento específico en WebShop puede haber desplazado la distribución de respuestas hacia ese dominio, con posible pérdida de calidad en conversación general (olvido catastrófico), aunque no se documenta.
- Sesgos conocidos del modelo base Llama 3.2, incluyendo sesgos de género, raza y idioma, no evaluados en este checkpoint.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Meta antes de cualquier despliegue.
- El repositorio incluye el directorio `resume/` con configuración y hashes, pero no se detalla la composición del dataset ni posibles datos sensibles.
- No se publican pesos cuantizados ni plantillas de chat específicas; se debe usar la plantilla de Llama 3.2 Instruct.
- La fecha de creación del repositorio (2026-12-05) es posterior a la fecha actual en muchos contextos; conviene verificar la integridad del artefacto antes de usarlo.
- No apto para producción sin una evaluación independiente y sin métricas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
