# PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gr-step50

## Resumen

Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gr-step50 es un ajuste fino (fine-tune) derivado directamente del modelo base Qwen/Qwen3-8B, desarrollado por el usuario PGRG y publicado en Hugging Face. El modelo parte de la arquitectura Qwen3 de 8.190.735.360 parámetros totales y combina el modelo base con un entrenamiento experimental orientado a tareas de razonamiento matemático (DeepMath-Hard y Knights and Knaves) y evaluación financiera (FinQA).

El ajuste se realizó en tres fases encadenadas: 100 pasos "Joint Adam" sobre DeepMath-Hard, 50 pasos sobre Knights and Knaves y 50 pasos adicionales en esta etapa final sobre MMOPD Finance (evaluación FinQA), con una tasa de aprendizaje de 1e-6 y semilla 42. Una peculiaridad metodológica destacable es que solo los gradientes de las posiciones de respuesta contribuyen a la actualización de Adam (alpha = 0), un esquema de entrenamiento que prioriza el aprendizaje sobre las salidas generadas frente a las posiciones de prompt.

Su relevancia actual es fundamentalmente experimental y de investigación: se trata de un checkpoint muy reciente (creado el 24 de diciembre de 2026) con cero descargas y cero likes en el momento de la ficha, publicado para reproducir un experimento concreto de entrenamiento. No aporta un pipeline listo para producción ni resultados de benchmarks publicados, por lo que debe tratarse como un artefacto de estudio de metodologías de ajuste sobre Qwen3-8B más que como un modelo recomendado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base model Qwen/Qwen3-8B; no se detalla arquitectura interna en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3-8B, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16.4 GB; se menciona checksums.json con SHA256) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer de aproximadamente 8,19 mil millones de parámetros. La model card no describe modificaciones arquitectónicas respecto al base model; el repositorio contiene únicamente los pesos ajustados y las instrucciones de carga mediante `AutoModelForCausalLM` con `torch_dtype="auto"` y `use_safetensors=True`.

El entrenamiento es un fine-tune en etapas múltiples: 100 pasos de Joint Adam sobre DeepMath-Hard, 50 pasos sobre el dataset de Knights and Knaves y, en esta etapa concreta, 50 pasos adicionales sobre MMOPD Finance con evaluación FinQA. La tasa de aprendizaje es de 1e-6 y la semilla 42. La innovación metodológica declarada es que únicamente los gradientes de las posiciones de respuesta contribuyen a la actualización de Adam (`alpha = 0`), lo que significa que las posiciones correspondientes al prompt no se actualizan durante el ajuste. No se proporcionan datos sobre número de tokens de entrenamiento, composición detallada del dataset ni técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Generacion de texto auto-regresiva: al ser un fine-tune de Qwen3-8B, mantiene las capacidades de generacion del modelo base, aunque no se documentan explícitamente en la model card.
- Razonamiento matematico: el checkpoint fue entrenado específicamente sobre DeepMath-Hard y Knights and Knaves, tareas de razonamiento de complicación creciente.
- Evaluacion financiera: la etapa final se entrenó sobre MMOPD Finance con evaluación FinQA, orientando el modelo a preguntas y respuestas sobre documentos financieros.
- Conversacion: los tags de Hugging Face incluyen `conversational`, por lo que el modelo está etiquetado como apto para uso conversacional, aunque la model card no detalla su comportamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible más allá del entrenamiento en tareas de razonamiento.
- Modo "thinking" o etiquetas think: no disponible (la model card no menciona etiquetas think ni modo de razonamiento extendido).
- Visión, audio o multimodalidad: no disponible; los tags y pipeline indican `text-generation` puramente textual.

## Casos de uso

- Investigación en métodos de ajuste fino: el checkpoint permite reproducir el experimento de entrenamiento con `alpha = 0` sobre posiciones de respuesta, útil para investigar cómo afecta el enmascaramiento de gradientes de prompt al comportamiento del modelo en tareas de razonamiento.
- Razonamiento matemático experimental: entrenado sobre DeepMath-Hard, puede usarse para evaluar hasta qué punto el fine-tune en 50-100 pasos modifica la capacidad matemática heredada de Qwen3-8B frente al base model sin ajustar.
- Resolución de problemas tipo "Knights and Knaves": el modelo fue entrenado específicamente sobre este tipo de acertijos lógicos, por lo que sirve como banco de pruebas para evaluar el efecto del ajuste en razonamiento lógico simbólico.
- Preguntas y respuestas sobre documentos financieros (FinQA): el paso final sobre MMOPD Finance apunta a tareas de QA financiero; puede usarse como base para experimentos de extracción de información sobre informes contables.
- Comparación de checkpoints intermedios: al disponer de estado tras 50 pasos en esta etapa, el modelo puede integrarse en estudios longitudinales del efecto de pasos adicionales de entrenamiento en el mismo pipeline.
- Investigación de comunicación técnica: los repositorios de la serie (DeepMath, KK50, FinQA, Gr-step50) sirven como referencia para estudios de reproducibilidad con semilla fija 42.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-17 GB (8,19 mil millones de parámetros × 2 bytes + margen de activaciones y caché), coherente con el tamaño del repo de 16.4 GB.
- GPU recomendadas para BF16: A100 40 GB o 80 GB, H100, L40S, o dos RTX 4090 en configuración multi-GPU. En una RTX 4090 de 24 GB cabe en BF16 justo, con margen para contextos cortos.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado; en tarjetas de 12-16 GB sería necesario cuantizar (aunque no se publican cuantizaciones específicas para este repo, se pueden generar a partir de los pesos safetensors).
- Opciones de despliegue: Transformers (carga documentada en la model card), vLLM, llama.cpp, Ollama y TGI son compatibles a nivel de formato, aunque el repo solo incluye pesos safetensors BF16 y no GGUF ni cuantizaciones precalculadas.
- Latencia y throughput estimados: no disponible.
- Precisión de inferencia declarada: BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gr-step50 (este) | 8,19 B | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (base model) | ~8,2 B | el de Qwen3-8B (no detallado aquí) | publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-8B de la comunidad | ~8,2 B | variable | no disponible | variable | Hugging Face |

Nota: no se dispone en la información proporcionada de datos concretos de benchmarks de otros fine-tunes comparables; la comparación se limita al base model declarado.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de este checkpoint; no hay evidencia de que mejore el base model en las tareas objetivo.
- El modelo es experimental: 0 descargas y 0 likes en el Hub en el momento de la ficha, y fue creado apenas un día antes.
- No se especifican idiomas soportados; al heredar Qwen3-8B, su comportamiento multilingüe real no está verificado en este checkpoint.
- La model card no documenta sesgos, riesgos de alucinación ni comportamiento en producción; los riesgos habituales de modelos de 8 B aplican sin medidas mitigatorias conocidas.
- El entrenamiento se realizó únicamente sobre las posiciones de respuesta (alpha = 0), lo que puede limitar la generalización en formatos de prompt distintos a los usados en entrenamiento.
- No se proporcionan pesos cuantizados ni GGUF; para despliegue en hardware limitado habría que generarlos.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías de comportamiento del checkpoint; se recomienda no usar en producción sin evaluación previa.
- Fecha de creación y actualización muy recientes (diciembre de 2026): la model card puede cambiar y el autor no aporta documentación adicional sobre límites de contexto o comportamiento multiturno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gr-step50
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
