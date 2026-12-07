# ThakiCloud/ThakiEdu-1.7B-v0.2

## Resumen

ThakiEdu-1.7B-v0.2 es un conjunto de tres adaptadores LoRA publicados por ThakiCloud sobre el modelo base Qwen/Qwen3-1.7B, orientados a tareas educativas en coreano. Cada adaptador cubre una tarea distinta: generación de pistas escalonadas para tutoría (tutor), puntuación con rúbrica y justificación (assessment) y redacción de ítems de examen con respuesta y explicación (exam). No es un modelo único con tres nombres, sino tres juegos de pesos independientes que deben cargarse por separado según la tarea.

El modelo se distribuye como adaptadores PEFT (LoRA con rango 16 y alpha 32) sobre el transformer denso Qwen3-1.7B, con un total de 1.700 millones de parámetros en el modelo base. La longitud de contexto heredada del base es de 32.768 tokens, aunque el entrenamiento se realizó con secuencias de hasta 4096 tokens. El formato de salida es fijo en tres bloques: razonamiento en inglés, resumen en coreano y respuesta final en coreano.

La relevancia del proyecto reside en su enfoque de evaluación pre-registrada: los umbrales de calidad se fijaron antes de ver resultados y se reportan las tres semillas de entrenamiento en lugar de seleccionar la mejor. Es una vista previa de investigación (research preview) con evaluación sobre un conjunto de retención propio de destilación, no un benchmark sellado ni reproducido de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con adaptadores LoRA |
| Parámetros totales | 1.700 millones (modelo base) + adaptadores LoRA (r=16) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del base); entrenamiento con secuencias de 4096 |
| Tipos de cuantización | no disponible (pesos en bfloat16 para inferencia) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros con atención estándar y ventana de contexto de 32.768 tokens. Sobre él se entrenaron tres adaptadores LoRA independientes con rango 16, alpha 32, dropout 0,05 y aplicación sobre todas las proyecciones lineales. La tasa de aprendizaje fue 2e-4 con decaimiento coseno, 30 pasos de warmup, batch efectivo de 16 y longitud máxima de secuencia de 4096 tokens. El adaptador tutor se entrenó durante 222 pasos, el de assessment 222 pasos y el de exam 219 pasos.

El entrenamiento sigue un esquema de destilación: los datos provienen de un conjunto de destilación con verificadores sintéticos, y la selección de checkpoint se fijó de antemano mediante una regla que elige la semilla con la puntuación mediana en el conjunto de retención entre tres semillas (s28, s29, s30). No se aplicó RLHF ni DPO según la información disponible. La innovación metodológica destacable es la pre-registración de umbrales (puertas KG1–KG5) y la publicación de las tres semillas con sus desviaciones estándar, en lugar de reportar solo el mejor resultado.

## Capacidades

- Generación de pistas escalonadas para tutoría sin revelar la respuesta final (adaptador tutor).
- Puntuación con rúbrica y justificación textual sobre etiquetas sintéticas (adaptador assessment).
- Redacción de ítems de examen con respuesta correcta y explicación (adaptador exam).
- Formato de salida estructurado en tres bloques: razonamiento en inglés, resumen en coreano y respuesta final en coreano.
- Generación de texto en coreano e inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del bloque de razonamiento interno.
- No se documenta capacidad de visión, audio ni otras modalidades.
- Modo de pensamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.

## Casos de uso

- Tutoría educativa automatizada: el adaptador tutor genera pistas progresivas para problemas de matemáticas o ciencias sin desvelar la solución, adecuado para plataformas de refuerzo escolar en coreano que necesitan guiar al alumno paso a paso.
- Corrección automática con rúbrica: el adaptador assessment asigna puntuación y justificación a respuestas abiertas, útil en sistemas de evaluación formativa donde se requiere trazabilidad del criterio aplicado.
- Generación de bancos de preguntas: el adaptador exam produce ítems de examen con respuesta y explicación, apropiado para docentes que necesitan material de evaluación alineado con un currículo concreto.
- Asistencia a profesores en la preparación de clases: combinación de los adaptadores tutor y exam para generar ejercicios y pistas de resolución en una misma sesión de planificación.
- Investigación en evaluación de modelos educativos: el conjunto de tres adaptadores con semillas reportadas sirve como referencia reproducible para estudiar variabilidad entre semillas en tareas educativas.
- Prototipado de asistentes de estudio en coreano: el modelo base de 1.700 millones permite desplegar en hardware modesto un asistente que responde en coreano con formato estructurado.
- Evaluación de calidad de material didáctico: el adaptador assessment puede puntuar la claridad y corrección de explicaciones generadas por otros sistemas, como paso de verificación en un pipeline de generación de contenido educativo.

## Benchmarks y rendimiento

Los resultados provienen de un conjunto de retención de destilación propio de 120 ítems por tarea, con verificadores sintéticos. No es una evaluación sellada ni reproducida en un benchmark independiente.

| Adaptador | Métrica (/120) | s28 · s29 · s30 | Media | SD | Umbral |
|---|---|---|---|---|---|
| tutor | pistas que pasan el verificador | 102 · 100 · 102 | 101,33 | 1,155 | ≥ 94,3 |
| assessment | acuerdo con rúbrica (etiquetas sintéticas) | 86 · 76 · 85 | 82,33 | 5,508 | ≥ 79,7 |
| exam | ítems que pasan el verificador | 120 · 119 · 119 | 119,33 | 0,577 | ≥ 113,7 |

Puertas pre-registradas (veredicto global: PASS):

| Puerta | Qué mide | Valor (media) | Umbral | Resultado |
|---|---|---|---|---|
| KG1 | Tasa de resumen en coreano | 0,9894–1,0 | media ≥ 0,98 | ✓ |
| KG2 | Conjunto de retención (suma de tres adaptadores / 360) | 0,8417 (SD 0,0195) | media ≥ 0,81, mínimo ≥ 0,70 | ✓ |
| KG3 | Puntuación por tarea | ver tabla anterior | umbrales por tarea | ✓ |
| KG4 | Fallos de formato corto · tasa de marcador | 2 · ≥ 0,9894 | suma ≤ 60 · tasa ≥ 0,98 | ✓ |
| KG5 | Fuga de respuesta en tutor | 0,1044 (solo pesos) | ≤ 0,148 | ✓ |

Referencia en el mismo conjunto de retención: el modelo base Qwen/Qwen3-1.7B obtiene 163/360 = 0,453 (assessment 56, exam 107, tutor 0). La diferencia entre el conjunto de tres adaptadores (306/360 = 0,85) y un único adaptador entrenado con las tres tareas (297/360 = 0,825) puede estar dentro de la variación entre semillas (SD de assessment 5,508); los autores no afirman que el conjunto sea superior.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,4 GB solo para pesos del modelo base, más overhead de activaciones y caché KV; en la práctica entre 4 y 6 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1,2 GB. Los adaptadores LoRA añaden una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para bfloat16; A100 o H100 para despliegues con concurrencia alta o secuencias largas.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB y superiores; también en GPUs integradas con suficiente memoria unificada si se cuantiza.
- Opciones de despliegue: transformers con PEFT (método documentado por el autor), vLLM con soporte de adaptadores LoRA, llama.cpp y Ollama si se convierten los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-1.7B-v0.2 | 1,7 B (base) + LoRA | 32.768 | Tres adaptadores educativos en coreano | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7 B | 32.768 | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos educativos coreanos de 1–2 B | no disponible | no disponible | Ajuste educativo | no disponible | no disponible |

La comparación directa con alternativas educativas coreanas de tamaño similar no está disponible en la información proporcionada. El único punto de referencia cuantificado es el propio modelo base, que obtiene 163/360 frente a 306/360 del conjunto de adaptadores en el conjunto de retención de destilación.

## Limitaciones y advertencias

- Vista previa de investigación: los resultados provienen de un conjunto de retención de destilación con verificadores sintéticos, no de una evaluación sellada ni reproducida de forma independiente.
- El adaptador de assessment es el más variable entre semillas (76–86 sobre 120), lo que indica sensibilidad al entrenamiento.
- Fuga de respuesta en el adaptador tutor: sin guarda de servicio, la tasa de fuga es 0,1044; con la guarda del repositorio baja a 0,0023. No deben mezclarse ambos modos en producción.
- El formato de salida es rígido (razonamiento en inglés, resumen y respuesta en coreano); usos fuera de ese esquema pueden degradar la calidad.
- Idiomas limitados a coreano e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; los verificadores sintéticos no equivalen a validación humana.
- La licencia Apache 2.0 permite uso comercial, pero al ser una vista previa de investigación no hay garantías de robustez en producción.
- El modelo requiere cargar el adaptador correspondiente a la tarea; usar el adaptador equivocado produce salidas fuera de distribución.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.2/blob/main/MODEL_CARD.ko.md
- Repositorio de PEFT: https://github.com/huggingface/peft
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
