# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un ajuste fino por destilación de conocimiento del modelo Qwen/Qwen3-0.6B, publicado por el usuario reaperdoesntknow (desarrollado por la Research Division de Convergent Intelligence LLC). El resultado es un modelo causal de 0,6B de parámetros gemelo en arquitectura al estudiante base, pero entrenado para reproducir las trazas de razonamiento extendido de un profesor mucho mayor: Qwen3-30B-A3B-Thinking-2507, lo que supone una compresión cercana a 50x.

El objetivo es obtener un razonador STEM pequeño, orientado a demostraciones matemáticas y físicas con formato de derivación (secciones "Proof" y "Final Answer"), útil en dispositivos de borde o como componente rápido dentro de pipelines multimodales. La destilación se realizó sobre 6.122 muestras de cadena de pensamiento procedentes de 12 dominios científicos.

Su relevancia actual radica en la técnica, más que en la escala: emplea un profesor con modo de razonamiento extendido (etiquetas think) y una pérdida ponderada por tokens de derivación, lo que empuja al estudiante a invertir sus escasos parámetros en estructura argumentativa y no en plantillas. El entrenamiento se limita a 1.024 tokens de contexto, por lo que no está pensado para razonamiento de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (metadatos del Hub; ficha del autor: 0,6B) |
| Parametros activos | no es MoE (modelo denso; no disponible) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (precisión de entrenamiento bf16; el autor afirma tamaño inferior a 500 MB cuantizado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Modelo denso de tipo transformer causal con Qwen3 como base, con RoPE y atención de grupo de consultas (GQA). El autor parte de Qwen/Qwen3-0.6B y lo destila usando como profesor a Qwen/Qwen3-30B-A3B-Thinking-2507. La particularidad del profesor es que genera razonamiento interno extendido antes de responder, con distribuciones de softmax de mayor entropía; a temperatura de destilación T=2,0 el estudiante observa un abanico más amplio de estrategias de derivación.

La funciones de pérdida combinan dos términos: entropía cruzada ponderada por prueba (55%), que amplifica la penalización de los tokens dentro de la región de derivación (entre "Proof:" y "Final Answer:") con un factor que decae linealmente de 2,5x a 1,5x, y divergencia KL de destilación (45%) entre estudiante y profesor escalada por T². Formulación: `L = 0,55 * CE_weighted + 0,45 * KD_kl`. Hiperparámetros: 1 época, 5.815 muestras de entrenamiento y 307 de evaluación, batch efectivo de 8, AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de calentamiento, recorte de gradiente de 1,0.

El conjunto de entrenamiento son 6.122 muestras CoT de 12 dominios: Física (2.254), Álgebra Lineal (667), Ecuaciones Diferenciales (636), Electromagnetismo (580), Matemáticas (576), Ingeniería (574), Mecánica Clásica (343), Mecánica Teórica (307), Cálculo Avanzado (268), Física Moderna (177), Fisiología (114) y Biología Molecular (71), procedentes del autor 0xZee.

## Capacidades

- Generación de texto y razonamiento STEM con formato estructurado de derivación y respuesta final.
- Razonamiento matemático: álgebra lineal, ecuaciones diferenciales, cálculo avanzado y matemáticas generaciones.
- Física e ingeniería: mecánica clásica y teórica, electromagnetismo, física moderna y problemas de ingeniería.
- Cadena de pensamiento (CoT) explícita, aprendida de un profesor con etiquetas think, para respuestas paso a paso.
- Capacidad ligera de conversación (etiqueta conversational en el repositorio).
- No consta soporte de tool calling, function calling ni uso como agente multi-paso.
- No consta soporte de visión, audio ni modalidades distintas del texto.
- Redacción en inglés como único idioma declarado.

## Casos de uso

- Tutoria educativa de matemáticas y física: el modelo replica el esquema "problema, demostración, respuesta final", por lo que puede mostrarse una derivación guiada a estudiantes de carrera en un dispositivo de borde o en una aplicación offline.
- Asistente de cálculo simbólico preliminar: para problemas de álgebra lineal o ecuaciones diferenciales sencillos puede generar la primera propuesta de desarrollo que un momento humano calibra posteriormente.
- Componente en pipelines de refuerzo o verificación: un razonador pequeño y rápido puede filtrar o enrutar consultas científicas antes de pasar las difíciles a un modelo mayor, reduciendo coste y latencia.
- Aplicación embebida con ONNX o llama.cpp: con peso inferior a 500 MB cuantizado, encaja en memoria de dispositivos móviles o placas embebidas para responder preguntas conceptuales de ciencias sin conexión.
- Generación sintética de datos de cadena de pensamiento: el modelo puede producir borradores de trazas "Proof" a partir de enunciados, útiles para ampliar sets de entrenamiento tras un filtrado de corrección.
- Asistencia de escritura de boletines o resúmenes técnicos en inglés: el formato aprendido inclina de forma nativa a expresar derivaciones numéricas breves antes de las conclusiones, útil para notas de laboratorio.
- Prototipado de agentes educativos en el aula: sirve como motor base de chatbots de repaso de ciencias en inglés con requisitos bajos de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor solo declara el reparto de datos de entrenamiento y evaluación (307 muestras reservadas) pero no inclye cifras de MMLU, HumanEval, GSM8K u otros indicadores, ni comparaciones numéricas con modelos parecidos.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 1,5 GB en bf16 (dado el tamaño de pesos del hub de 751M), en torno a 0,75-1 GB en int8 y por debajo de 0,5 GB en cuantizaciones de 4 bits, según el propio autor.
- GPU recomendadas: familias de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores; GPUs de centro de datos como A100 o H100 son innecesarias para el tamaño, aunque pueden usarse para throughput masivo.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM, y en algunos móviles en cuantización 4x4 (por debajo de 500 MB de pesos).
- Opciones de despliegue: transformers con AutoModelForCausalLM, vLLM y llama.cpp para conversión a GGUF; el repositorio declara text-generation-inference y compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible; no hay cifras publicadas de tokens por segundo.
- Recomendación práctica: por su ventana de 1.024 tokens conviene configurar `max_new_tokens` moderado (el ejemplo del autor usa 512) y batch pequeño en edge.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B | ~0,6B (751M) | 1.024 | Apache 2.0 | Sin benchmarks | Hugging Face, transformers, TGI |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible | Apache 2.0 | Sin benchmark en esta ficha | Hugging Face |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | ~30B totales, 3B activos (MoE, según el nombre del modelo) | no disponible | Apache 2.0 (no verificado) | no disponible | Hugging Face |
| Otros modelos 0,6B (no identificados en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos del profesor MoE proceden de la denominación del modelo, no de una verificación en esta ficha. No consta información de benchmarks que permita una comparación cuantitativa.

## Limitaciones y advertencias

- Capacidad muy limitada por tamaño: el propio autor avisa de que el modelo fallará con demostraciones de más de unos 8 pasos de razonamiento, en problemas multivariable complejos y en dominios infrarepresentados (biología molecular y fisiología).
- Riesgo de alucinación en pasos intermedios: puede producir derivaciones convincentes pero incorrectas; es obligatorio verificar los resultados.
- Contexto restringido a 1.024 tokens en entrenamiento y en la ventana declarada: no apta para tareas de contexto largo, RAG sobre documentos extensos ni diálogos multi-turno prolongados.
- Idioma: entrenado y evaluado en inglés; no hay evidencia publicada de rendimiento en castellano, de modo que su uso en español es bajo la propia responsabilidad del usuario.
- No apto, según el autor, para verificación formal de demostraciones, análisis crítico de seguridad, consejo médico o legal.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda validar los resultados; el nombre de repositorio del código de ejemplo (`Qwen3-0.6B-STEM-Proof-Distilled-Thinking`) no coincide con el ID actual del modelo, lo que conviene tener en cuenta al integrar el código.
- Los pesos se entrena en bf16; cualquier cuantización posterior se debería validar porque no se declara un procedimiento propio de cuantización.
- La arquitectura de destino es la del estudiante (0,6B denso); no es comparable en capacidad con un modelo MoE de 30B activos aunque el nombre del repositorio aluda a "30B-A3B".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor de los datasets: https://huggingface.co/0xZee
- Organización/empresa: https://convergentintel.com
- Datasets (todos en el Hub de 0xZee): dataset-CoT-Advanced-Calculus-268, dataset-CoT-Modern-Physics-177, dataset-CoT-Theoretical-Mechanics-307, dataset-CoT-Linear-Algebra-667, dataset-CoT-Electromagnetism-580, dataset-CoT-Molecular-Biology-71, dataset-CoT-Physiology-114, dataset-CoT-Classical-Mechanics-343, dataset-CoT-Differential-Equations-636, dataset-CoT-Physics-2254, dataset-CoT-Engineering-574, dataset-CoT-mathematics.
