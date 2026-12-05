# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 2.000 de un entrenamiento planificado de 5.053 pasos, dentro de la rama de trabajo "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience, con identificador de ejecución NR_RUN=srrwsmemoq y brazo experimental "MemoSim". El nombre del modelo sugiere que el entrenamiento se ha realizado sobre el entorno WebShop, un benchmark de agentes para compras online, aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original (3.212.749.824 parámetros según los pesos en safetensors), pero incorpora los pesos resultantes de un proceso de ajuste con datos y configuración propios del autor. No se trata de un modelo base nuevo ni de una versión oficial de Meta: es un artefacto de investigación asociado a un experimento académico concreto, publicado sin pipeline declarado, sin idiomas especificados y sin métricas de evaluación en la model card.

Su relevancia es limitada fuera del contexto del experimento: cuenta con cero descargas y cero "likes" en el momento de la consulta, el repositorio ocupa 12,9 GB (lo que incluye pesos en varios formatos o estados), y la información pública es mínima. Es útil para quien quiera reproducir o inspeccionar el estado intermedio de ese entrenamiento, no como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma que este fine-tuning lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con datos multilingües y ajustado con instrucciones y preferencias humanas (RLHF/DPO), pero este checkpoint no modifica esa arquitectura: solo sustituye los pesos mediante un fine-tuning adicional.

El entrenamiento de este checkpoint se describe de forma muy escueta en la model card. Se sabe que corresponde al paso 2.000 de un schedule de 5.053 pasos, con tamaño de batch 4 (bs4 en el nombre), brazo "MemoSim" y ejecución "srrwsmemoq", dentro de la rama "repro/srreal" del repositorio imagined-experience. El nombre incluye "ILSR", que probablemente hace referencia a una técnica de aprendizaje por refuerzo o imitación con memoria simulada, pero la model card no detalla la composición del dataset, el número de tokens, ni si hubo RLHF, DPO o aprendizaje por refuerzo. El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta, hashes del dataset y el commit de git. No se documenta ninguna innovación técnica adicional más allá del propio proceso de ajuste.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama 3.2 3B Instruct base, aunque no verificados en este checkpoint.
- Capacidad potencial de actuar como agente en entornos tipo WebShop (compra online simulada), dado el nombre del modelo y el contexto del repositorio, sin confirmación explícita en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este fine-tuning concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el nombre sugiere entrenamiento orientado a agentes, pero no hay evidencia publicada.
- Capacidades multilingües: no disponibles; el modelo base las tenía, pero no se especifica si se conservan.
- Modo "thinking", visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite inspeccionar el estado intermedio (paso 2.000 de 5.053) de un entrenamiento concreto, comparar con checkpoints posteriores y validar la configuración recogida en `resume/`.
- Estudio de dinámicas de fine-tuning sobre Llama 3.2 3B: útil para analizar cómo evolucionan los pesos y el comportamiento en las primeras fases de un schedule largo con batch pequeño.
- Evaluación de agentes en WebShop: si el entrenamiento se orientó a ese entorno, el modelo puede emplearse para medir el rendimiento de un agente de compras a mitad de entrenamiento frente al modelo base.
- Docencia y formación: sirve como ejemplo práctico de artefacto de investigación publicado en Hugging Face con pesos safetensors y metadatos mínimos.
- Punto de partida para continuar el entrenamiento: aunque el optimizador no se publica, los pesos pueden usarse para inicializar un nuevo ajuste o para comparar con el estado final del schedule.
- Análisis de licencias y trazabilidad: útil para estudiar cómo se propaga la licencia llama3.2 a los fine-tunes derivados y qué metadatos exige la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits: alrededor de 2-2,5 GB, aunque no hay cuantizaciones oficiales publicadas para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia en fp16 o cuantizado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 con contexto moderado, y en 6 GB o más si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión) y transformers con accelerate. No hay artefactos GGUF ni Ollama publicados en el repositorio.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, y no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053 | 3,21 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia muy permisiva |

La comparación directa con el modelo base es la más relevante: este checkpoint no aporta métricas propias y su utilidad está acotada al experimento del que procede. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de evaluación publicada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.053): no representa el estado final del entrenamiento y su calidad puede ser inferior a la del modelo base.
- No se han publicado benchmarks, evaluaciones ni métricas de ningún tipo; no hay evidencia de que mejore al Llama 3.2 3B Instruct original en ninguna tarea.
- Riesgo de alucinación y sesgos: heredados del modelo base y potencialmente alterados por el fine-tuning, sin documentación al respecto.
- Idiomas soportados no especificados: no se garantiza el multilingüismo del modelo original.
- Longitud de contexto no confirmada: no se sabe si el fine-tuning preserva los 128.000 tokens del base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial, redistribución y modelos derivados; es necesario revisar sus términos antes de cualquier despliegue en producción.
- Ausencia de cuantizaciones oficiales (GGUF, AWQ, GPTQ): habría que generarlas manualmente.
- Repositorio de 12,9 GB con cero descargas y cero interacciones: no hay comunidad ni soporte; el autor no ofrece garantías de mantenimiento.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la configuración de `resume/` y la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
