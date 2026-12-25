# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de generacion de texto de 0,6 mil millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) mediante destilacion de conocimiento a partir de un profesor mucho mayor, Qwen3-30B-A3B-Thinking-2507. El objetivo es trasladar la estructura de razonamiento deliberativo —cadenas de pensamiento extensas, estilo "etiquetas think"— de un modelo MoE de 30B a un alumno denso de 0,6B, con una compresion aproximada de 50x, orientado a matematicas, fisica, ingenieria y otras disciplinas STEM.

La propuesta es transformar un modelo base generalista en un razonador especializado de formato de derivacion rigurosa ("Proof:" seguido de "Final Answer:"), entrenado sobre 6.122 muestras de cadena de pensamiento en 12 dominios recopiladas por 0xZee. Es relevante para desarrolladores que buscan inferencia en dispositivos de borde o hardware muy limitado: cabe en menos de 500 MB cuantizado y puede ejecutarse en movil o incluso en pipelines multi-modelo como razonador rapido auxiliar.

Sus rasgos tecnicos diferenciadores son dos pesos de entrenamiento especificos: una perdida de entropia cruzada ponderada por region de prueba (2,5x amplificada sobre los tokens de derivacion, con decaimiento a 1,5x) combinada con una divergencia KL de destilacion a temperatura 2,0. El modelo esta publicado bajo licencia Apache 2.0 y el repositorio ocupa 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | bf16 (pesos originales); no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Arquitectura de la familia Qwen3: transformer causal con embeddings posicionales rotatorios (RoPE) y atencion con query por grupos (GQA). Es un modelo denso de 0,6B parametros, derivado por fine-tuning del Qwen3-0.6B base, no una variante MoE. El entrenamiento se realizo en bf16, con una pasada sobre 5.815 muestras (95% del dataset) y 307 muestras reservadas para evaluacion. Los datos provienen de 12 dominios STEM de 0xZee: fisica (2.254), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas general (576), ingenieria (574), mecanica clasica (343), mecanica teorica (307), calculo avanzado (268), fisica moderna (177), fisiologia (114) y biologia molecular (71).

La funcion de perdida combina dos terminos: el 55% de la perdida es entropia cruzada ponderada que amplifica el peso de los tokens dentro de la region de derivacion ("Proof:" a "Final Answer:") a 2,5x con decaimiento lineal hasta 1,5x, y el 45% corresponde a divergencia KL de destilacion entre las distribuciones del alumno y del profesor a T=2,0 (escalada por T²). El resto de hiperparametros: batch efectivo de 8, optimizador AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con cosine y 30 pasos de warmup, grad clipping 1,0, una epoca. Una innovacion destacable es el uso de un profesor en modo Thinking en lugar de Instruct: sus distribuciones de softmax tienen mayor entropia y exponen al alumno a mas caminos de derivacion alternativos por paso.

## Capacidades

- Generacion de texto en ingles con formato de derivacion rigurosa ("Problem:" / "Proof:" / "Final Answer:").
- Razonamiento matematico y de fisica de nivel universitario en los dominios entrenados.
- Cadenas de pensamiento (chain-of-thought) con etiquetas think heredadas del modelo Qwen3 base.
- Resolucion de problemas en dominio STEM: algebra lineal, calculo avanzado, ecuaciones diferenciales, mecanica, electromagnetismo, fisica moderna y mecanica teorica.
- Nociones basicas de ingenieria, fisiologia y biologia molecular (dominios con menos datos: 114 y 71 muestras respectivamente).
- Conversacion multi-turno basica (la model card menciona el tag "conversational", sin especificar sistema de plantillas).
- No se documenta soporte de tool calling ni function calling, ni capacidades de agentes multi-paso, ni vision o audio.
- Sin soporte de idiomas distintos del ingles.

## Casos de uso

- Tutor educativo STEM en dispositivos sin conexion: el modelo cabe en menos de 500 MB cuantizado, por lo que puede generarse una aplicacion de practicas de matematicas y fisica en movil o en un portatil modesto, con la limitacion de que la respuesta debe mostrarse como derivacion paso a paso y el alumno debe verificarla.
- Generacion de borradores de derivaciones academicas: para problemas estandar de algebra lineal o calculo diferencial, el modelo produce un "Proof:" estructurado que sirve como primer borrador que un docente o un autor revisa y corrige antes de publicar.
- Componente razonador rapido en pipelines multi-modelo: como filtro o pre-paso que resuelve problemas rutinarios y solo escala los casos dudosos a un modelo mayor, reduciendo costes de inferencia en entornos de alta concurrencia.
- Inferencia en IoT y sistemas embebidos: por su tamano, puede desplegarse en sistemas con GPU integrada o CPU de bajo consumo para responder consultas tecnicas puntuales (formulas, identidades, ejercicios de mecanica) en linea de produccion.
- Generacion de ejemplos sinteticos de razonamiento para entrenar modelos mas pequenos o filtrar datasets: el modelo produce trazas de derivacion etiquetables, utiles como datos aumentados en un pipeline de aprendizaje automatico.
- Asistente de formularios de fisica en aplicaciones de ingenieria: ayuda a un usuario a plantear las ecuaciones de un sistema de electromagnetismo o mecanica clasica y muestra los pasos, aunque el resultado final debe verificarse numericamente fuera del modelo.
- Generacion de documentacion tecnica con formulas derivadas: para guias de laboratorio o apuntes, el modelo puede redactar secciones en las que se deducen expresiones a partir de identidades conocidas en la base de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16 (pesos de 751 millones de parametros, sin cuantizar); en torno a 1,5-2,5 GB contando contexto y cache KV a 1024 tokens. Con cuantizaciones de 4-8 bits el tamaño de pesos baja a menos de 0,5 GB, aunque no se documentan recetas oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090), y es viable en GPU integradas o CPU con llama.cpp. No requiere A100 ni H100, aunque funciona en ellas sin aprovechar el hardware.
- Cabe en consumer GPU: si, en practicamente cualquiera con al menos 4 GB de VRAM; incluso en CPU con cuantizacion de 4 bits (por debajo de 500 MB).
- Opciones de despliegue: transformers (opcion oficial mostrada en la model card), llama.cpp y Ollama mediante conversion a GGUF, text-generation-inference (el repo incluye la libreria "text-generation-inference" y tags de endpoints compatibles), vLLM (compatible por ser un modelo Qwen3 standard en safetensors).
- Latencia y throughput estimados: no se han publicado medidas en la informacion disponible. Los tags mencionan el modelo como orientado a edge, con intencion de inferencia rapida en dispositivos limitados, pero sin numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6B (751M) | 1024 tok | Apache 2.0 | Disponible en Hugging Face (2.563 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no especificado en la informacion | Apache 2.0 (heredada del base) | No disponible |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales / 3B activos (MoE) | No disponible | Apache 2.0 (heredada del base) | No disponible |
| Otros destilados STEM de 0,6B | no disponible | no disponible | no disponible | no disponible |

La comparacion con el modelo base es directa: el mismo numero de parametros y la misma arquitectura, pero con especializacion en derivaciones STEM y perdida ponderada por prueba. El profesor Qwen3-30B-A3B-Thinking-2507 tiene un orden de magnitud mas de parametros y activa ~3B por token; el modelo destilado es una compresion de ~50x, por lo que su rendimiento en tareas fuera del dominio de entrenamiento no puede igualar al del profesor.

## Limitaciones y advertencias

- Capacidad restringida por tamano: 0,6B es un limite duro. El autor advierte que el modelo tendra problemas con demostraciones que requieran mas de ~8 pasos de razonamiento o con problemas multivariable complejos.
- Dominios infrarrepresentados: biologia molecular (71 muestras) y fisiologia (114 muestras) tienen muy pocos ejemplos, por lo que el rendimiento en esas areas sera debil.
- Riesgo de alucinacion: la propia model card advierte que el modelo genera a veces pasos intermedios plausibles pero incorrectos. Es obligatorio verificar cada derivacion antes de usarla.
- Contexto corto: 1024 tokens de ventana de entrenamiento, lo que descarta tareas que requieran contexto largo (documentos extensos, conversaciones muy largas, etc.).
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- No apto para verificacion formal de demostraciones, analisis de seguridad critica, consejo medico ni legal.
- Sin datos de benchmarks: no hay evaluacion estandar publicada (MMLU, GSM8K, HumanEval, etc.), lo que dificulta la comparacion objetiva.
- La model card incluye una seccion sobre "Discrepancy Calculus" (DISC) con contenido parcialmente cortado ("discrepancy operat"); no se puede verificar su relevancia tecnica a partir del material disponible.
- La model card hace referencia a un identificador de Hub distinto ("reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking") del ID real del repositorio, lo que puede causar confusion en el codigo de carga.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base hereda las condiciones de Qwen (Apache 2.0), por lo que conviene revisar la model card del base para obligaciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Web del desarrollador: https://convergentintel.com
- Dataset de soporte (autoria 0xZee): https://huggingface.co/0xZee
- Repositorio de datasets CoT de 0xZee (usados en el entrenamiento): 0xZee/dataset-CoT-Advanced-Calculus-268, 0xZee/dataset-CoT-Modern-Physics-177, 0xZee/dataset-CoT-Theoretical-Mechanics-307, 0xZee/dataset-CoT-Linear-Algebra-667, 0xZee/dataset-CoT-Electromagnetism-580, 0xZee/dataset-CoT-Molecular-Biology-71, 0xZee/dataset-CoT-Physiology-114, 0xZee/dataset-CoT-Classical-Mechanics-343, 0xZee/dataset-CoT-Differential-Equations-636, 0xZee/dataset-CoT-Physics-2254, 0xZee/dataset-CoT-Engineering-574 y 0xZee/dataset-CoT-mathematics (no se proporciona URL directa en la informacion disponible).
