# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). El modelo destila los patrones de razonamiento extendido del profesor Qwen3-30B-A3B-Thinking en un estudiante de 1.7B parámetros efectivos, utilizando el dataset longwriter-6k para preservar cadenas de deliberación largas.

La propuesta es comprimir la "voz interior" del profesor —razonamiento con incertidumbre, retrocesos y reevaluaciones antes de concluir— en un modelo pequeño apto para entornos edge. Con 2.031.739.904 parámetros totales según los metadatos del Hub, arquitectura Qwen3ForCausalLM y una ventana de contexto máxima de 40.960 tokens, se posiciona como una alternativa ligera para tareas que requieren cadenas de pensamiento extensas sin el coste de inferencia de un modelo de 30B.

Su relevancia actual radica en que es el modelo más descargado de la colección DistilQwen (2.677 descargas en el momento de la consulta) y demuestra que la destilación directa por SFT de trazas de razonamiento puede transferir capacidades deliberativas a modelos de menos de 2B parámetros, con licencia Apache 2.0 y compatibilidad con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2.03B; 1.7B efectivos según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (posición máxima); entrenado con secuencia máxima de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16; cuantizaciones GGUF/AWQ no documentadas en la información proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales de la model card: hidden size 2048, 28 capas, 16 cabezas de atención Q y 8 KV (GQA), dimensión intermedia 6144, dimensión de cabeza 128, vocabulario de 151.936 tokens, activación SiLU, precisión BF16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (Qwen3ForCausalLM) con atención de grupo por consulta (GQA, 16 cabezas Q y 8 KV) y 28 capas. El profesor es Qwen3-30B-A3B-Thinking y el estudiante es Qwen3-1.7B. La destilación se realizó mediante SFT directo con TRL (SFTTrainer) sobre el dataset longwriter-6k, con longitud máxima de secuencia de 4.096 tokens, precisión BF16 y hardware NVIDIA H100. Según la model card, se optó por SFT directo en lugar de destilación a nivel de logits porque el dataset longwriter-6k contiene muestras de generación larga donde la señal está en la estructura de la generación (cómo el profesor aborda, reconsidera y resuelve), no solo en las probabilidades del token final.

El modelo base declarado en el Hub es reaperdoesntknow/Disctil-Qwen3-1.7B, que a su vez forma parte de una cadena de refinamientos de la colección DistilQwen (Qwen3-1.7B base → Qwen3-1.7B-Distilled-30B-A3B → DiStil → Disctil → TopologicalQwen). Este modelo representa la rama de SFT directo con profesor Thinking. Los datasets auxiliares listados en las etiquetas (0xZee/dataset-CoT-Differential-Equations-636 y 0xZee/dataset-CoT-Linear-Algebra-667) sugieren datos de cadena de pensamiento en ecuaciones diferenciales y álgebra lineal, aunque la model card no detalla su peso en la mezcla de entrenamiento.

## Capacidades

- Generación de texto con razonamiento extendido: hereda del profesor Thinking la tendencia a deliberar antes de responder, con cadenas de pensamiento largas.
- Razonamiento matemático: los datasets CoT de ecuaciones diferenciales y álgebra lineal en las etiquetas indican entrenamiento específico en dominios matemáticos.
- Generación de texto largo: entrenado sobre longwriter-6k, orientado a salidas extensas y estructuradas.
- Razonamiento multi-paso con retroceso y reevaluación: la model card describe explícitamente la captura de "monólogo interno extendido" con backtracking.
- Conversación multi-turno: etiqueta "conversational" y plantilla de chat de Qwen3 (apply_chat_template).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Etiquetas think: la model card menciona que el modelo hereda la tendencia del profesor a razonar antes de responder, con etiquetas think para delimitar el razonamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos con explicación paso a paso: el modelo puede generar cadenas de razonamiento detalladas para ecuaciones diferenciales y álgebra lineal, dominios presentes en sus datasets de entrenamiento, y mostrar el proceso de resolución además del resultado.
- Tutoría educativa en entornos edge: con 1.7B parámetros efectivos y licencia Apache 2.0, puede desplegarse en hardware modesto para explicar conceptos con razonamiento visible, útil en plataformas educativas con restricciones de coste y privacidad.
- Generación de documentación técnica extensa: el entrenamiento sobre longwriter-6k lo hace adecuado para producir textos largos y estructurados, como guías de arquitectura o informes técnicos, con coherencia en generaciones de 1.024 a 2.048 tokens.
- Asistente de razonamiento en pipelines de análisis: integrado mediante transformers o text-generation-inference, puede generar justificaciones estructuradas para decisiones en sistemas de apoyo (por ejemplo, evaluación de hipótesis o análisis de casos) donde se requiere trazabilidad del razonamiento.
- Prototipado rápido de aplicaciones de razonamiento: para desarrolladores que necesitan validar un flujo de cadena de pensamiento antes de escalar a un modelo mayor, este modelo ofrece el patrón de deliberación del profesor 30B a una fracción del coste de inferencia.
- Investigación en destilación de razonamiento: como caso de estudio reproducible de SFT directo sobre trazas de pensamiento, útil para investigadores que comparan metodologías de destilación (SFT directo frente a KD a nivel de logits o pipelines topológicos como TopologicalQwen).
- Generación de contenido conversacional con contexto largo: la ventana de 40.960 tokens permite mantener conversaciones o documentos de referencia extensos, aunque el entrenamiento se limitó a 4.096 tokens de secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2.031.739.904 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 5 y 6 GB para secuencias moderadas.
- Cuantización a 8 bits: alrededor de 2,1 GB de pesos; a 4 bits: alrededor de 1,1 GB de pesos (estimaciones teóricas, no documentadas por el autor).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) en BF16 con secuencias moderadas; en GPUs de 4-6 GB sería necesario cuantizar.
- GPU recomendadas para producción: NVIDIA H100 (hardware usado en el entrenamiento), A100 o L40S para servir con text-generation-inference; GPUs de consumo para desarrollo local.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible); llama.cpp, Ollama o vLLM no están documentados en la información proporcionada, aunque al ser un Qwen3 estándar en safetensors son compatibles en principio con herramientas que soporten la arquitectura.
- Latencia y throughput estimados: no disponible.
- Nota de contexto: aunque la posición máxima es 40.960 tokens, el entrenamiento usó secuencias de 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | ~2,03B (1.7B efectivos) | 40.960 tokens | Apache 2.0 | SFT directo con profesor Qwen3-30B-A3B-Thinking |
| Qwen3-1.7B (base) | ~2,03B | 40.960 tokens (Qwen3) | Apache 2.0 | Modelo base oficial de Qwen; sin destilación de razonamiento extendido |
| TopologicalQwen | ~2,03B (misma base) | no disponible | no disponible | Pipeline TKD completo con descomposición BV y formato DualMind; misma colección |
| Qwen3-1.7B-Coder-Distilled-SFT | ~2,03B (misma base) | no disponible | no disponible | Profesor Coder; orientado a descomposición jerárquica de problemas |

La comparativa se limita a variantes de la misma familia porque no hay datos de benchmarks publicados que permitan comparar rendimiento con modelos externos. Frente al Qwen3-1.7B base, la diferencia declarada es la captura de trazas de razonamiento extendido del profesor Thinking; frente a TopologicalQwen y la variante Coder, la diferencia es el énfasis (razonamiento deliberativo frente a precisión estructural o descomposición jerárquica).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluación de sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la model card recomienda repetition penalty de 1,1 a 1,2 para evitar bucles de razonamiento en generaciones largas, lo que sugiere riesgo de repetición en cadenas extensas.
- Limitación de contexto efectivo: aunque la posición máxima es 40.960 tokens, el entrenamiento se realizó con secuencia máxima de 4.096 tokens; el comportamiento más allá de esa longitud no está validado.
- Idiomas: no disponibles; no se documenta qué idiomas distintos del inglés (si alguno) están cubiertos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3 tiene su propia licencia que conviene verificar en el repositorio oficial.
- Modelo derivado de una cadena de ajustes (base_model: reaperdoesntknow/Disctil-Qwen3-1.7B): los efectos acumulados de los refinamientos previos no están documentados en detalle.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al base o al profesor; las afirmaciones de la model card sobre calidad son cualitativas.
- Autoría de nicho: el modelo proviene de un autor individual/organización pequeña (Convergent Intelligence LLC) con 1 like en el Hub; el soporte y mantenimiento a largo plazo no están garantizados.
- La model card está truncada en la sección "Methodology" ("Full method"), por lo que faltan detalles del procedimiento de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Dataset CoT Differential Equations: 0xZee/dataset-CoT-Differential-Equations-636 (referenciado en las etiquetas del Hub)
- Dataset CoT Linear Algebra: 0xZee/dataset-CoT-Linear-Algebra-667 (referenciado en las etiquetas del Hub)
