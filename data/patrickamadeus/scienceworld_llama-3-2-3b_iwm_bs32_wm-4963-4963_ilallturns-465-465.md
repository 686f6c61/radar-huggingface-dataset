# patrickamadeus/scienceworld_Llama-3.2-3B_IWM_bs32_WM.4963.4963_ILallturns.465.465

## Resumen

`scienceworld_Llama-3.2-3B_IWM_bs32_WM.4963.4963_ILallturns.465.465` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. Se trata de un checkpoint de investigación: concretamente, los pesos correspondientes al paso 465 de un programa de entrenamiento de 465 pasos, generado dentro de un experimento denominado `imagined-experience` (repositorio `github.com/patrickamadeus/imagined-experience`), en la rama `repro/srreal`, con el brazo experimental `IWM` y el identificador de ejecución `NR_RUN=srrswiwm`. El nombre del modelo sugiere un entrenamiento orientado a entornos ScienceWorld (tareas de razonamiento científico y manipulación de objetos en un mundo simulado), con `bs32` indicando tamaño de lote 32 y las cadenas numéricas refiriéndose a pasos y turnos de interacción.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.606.752.256 parámetros (unos 3,6 mil millones), con contexto nativo de 128.000 tokens y licencia Llama 3.2. El repositorio ocupa 7,2 GB en formato safetensors e incluye únicamente los pesos, no el estado del optimizador. La model card es extremadamente escueta: no documenta composición del dataset, hiperparámetros, resultados de evaluación ni idiomas soportados más allá de lo que se deduce del modelo base.

Su relevancia es, por tanto, acotada al ámbito de la reproducibilidad de experimentos de aprendizaje por experiencia imaginada o world models aplicados a agentes. No es un modelo pensado para producción ni para uso general: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin métricas publicadas. Cualquier evaluación de su calidad debe hacerse por comparación con el modelo base o mediante pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en precisión de entrenamiento); al ser compatible con Llama 3.2, admite cuantizaciones estándar GGUF/AWQ/GPTQ de la comunidad |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés; el fine-tune no documenta cambios) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 465 de 465 (checkpoint final del schedule) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención agrupada por consultas (GQA). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante RLHF y DPO; incorpora además capacidades de tool calling y una ventana de contexto de 128.000 tokens. Este checkpoint no modifica esa arquitectura: solo sustituye los pesos mediante ajuste fino supervisado (o el esquema de entrenamiento que use el repositorio `imagined-experience`).

La información disponible sobre el entrenamiento es mínima y proviene del nombre del modelo y de la model card. Se sabe que el run se identifica como `srrswiwm`, que el brazo experimental es `IWM`, que se usó un tamaño de lote de 32 (`bs32`) y que el schedule completo consta de 465 pasos, de los cuales este es el último. El sufijo `ILallturns.465.465` sugiere que el entrenamiento abarcó todos los turnos de interacción (`allturns`) de los episodios de ScienceWorld. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esos artefactos no forman parte de la información proporcionada aquí. No se documentan número de tokens, composición del dataset, uso de RLHF/DPO adicional ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en inglés principalmente, heredadas del Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a entornos simulados de ciencia (ScienceWorld): el ajuste fino está diseñado para tareas de manipulación de objetos, experimentos y deducción científica.
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado tras el fine-tune.
- Capacidad de operar como agente en bucles de interacción con entorno (observación-acción), dado el énfasis del entrenamiento en turnos completos.
- Capacidades multilingües del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), potencialmente degradadas por el fine-tune.
- No se documenta modo thinking explícito, visión, audio ni otras modalidades.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint para replicar los resultados del run `srrswiwm` del repositorio `imagined-experience` y comparar con otras ramas del estudio.
- Evaluación de agentes en ScienceWorld: usar el modelo como política de agente en tareas de laboratorio simulado (mezclar sustancias, medir temperaturas, identificar materiales) y medir tasas de éxito.
- Línea base para comparativas de fine-tuning: confrontar este checkpoint con el Llama-3.2-3B-Instruct original para aislar el efecto del ajuste en tareas de razonamiento científico.
- Estudio de world models e imaginación de experiencias: analizar cómo el entrenamiento con experiencias imaginadas afecta a la planificación del agente en entornos con estado.
- Generación de trayectorias sintéticas: producir secuencias de acciones etiquetadas para aumentar datasets de agentes en dominios científicos.
- Docencia e investigación académica: material de partida para cursos sobre RL, agentes basados en LLM y evaluación en entornos interactivos, dado su tamaño manejable (3,6B) y su licencia permisiva para investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de KV cache; en la práctica, 10-12 GB para contextos moderados.
- Cuantización int8: alrededor de 4 GB de pesos; cuantización 4-bit (GGUF Q4_K_M): alrededor de 2,2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; L40S o RTX 6000 Ada para inferencia con contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti (12 GB) e incluso en GPUs de 8 GB con cuantización 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con `device_map="auto"`. Al ser un checkpoint Llama 3.2 estándar, es compatible con las herramientas habituales.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización. Como referencia, un 3B en una RTX 4090 en fp16 suele superar los 60-100 tokens/s en generación, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`scienceworld_Llama-3.2-3B_IWM`) | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base; benchmarks oficiales publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa permisiva con buenos resultados en razonamiento y código |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Buen rendimiento en razonamiento y matemáticas con licencia muy permisiva |

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay benchmarks, ni evaluación de sesgos, ni pruebas de seguridad. No debe usarse en producción sin una validación propia exhaustiva.
- Riesgo de alucinación heredado del modelo base y potencialmente incrementado por el fine-tune en un dominio estrecho (ScienceWorld), lo que puede degradar el rendimiento en tareas generales.
- El fine-tune puede haber reducido las capacidades multilingües y de tool calling del Llama-3.2-3B-Instruct original; no hay documentación al respecto.
- La model card no especifica la composición del dataset ni los hiperparámetros; solo remite al directorio `resume/` del repositorio, lo que dificulta la auditoría.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", umbral de 700 millones de usuarios mensuales para licencia adicional). Verificar los términos antes de cualquier despliegue.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- El nombre del repositorio y del modelo son extremadamente largos y contienen metadatos de entrenamiento; conviene renombrar localmente para evitar problemas en pipelines.
- Fecha de creación declarada en 2026-12-03, posterior a la fecha habitual de consulta; verificar la integridad del repositorio y la coherencia de los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IWM_bs32_WM.4963.4963_ILallturns.465.465
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld (referencia del dominio): https://github.com/allenai/scienceworld
