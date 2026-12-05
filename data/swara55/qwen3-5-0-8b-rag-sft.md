# Swara55/qwen3.5-0.8b-rag-sft

## Resumen

Qwen3.5-0.8B RAG SFT es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Swara55 para el concurso final del curso "LLM講座2 2026" del laboratorio Matsuo-Iwasawa. El modelo está especializado en una única tarea: recibir cinco fragmentos de contexto recuperados por un pipeline de búsqueda (RAG) y devolver una respuesta corta junto con el identificador del fragmento que sirve de evidencia, todo ello en formato JSON.

El modelo parte de una arquitectura Qwen3.5 con 873.438.784 parámetros totales (aproximadamente 0,8 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para despliegue con recursos limitados. El ajuste se realizó con LoRA y posteriormente se fusionó con los pesos base, de modo que el repositorio contiene un modelo denso estándar listo para inferencia directa, no un adaptador separado.

Su relevancia reside en la especialización extrema: no es un modelo de propósito general, sino un componente de un sistema RAG en japonés entrenado exclusivamente con datos reales de recuperación y sin generación sintética por parte de modelos externos (salvo la síntesis de preguntas realizada por el propio modelo base). La licencia CC BY-SA 4.0 y el idioma japonés delimitan claramente su ámbito de aplicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el tamaño del repo de 10,3 GB sugiere pesos en precisión alta) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de ajuste | LoRA fusionado con los pesos base |
| Tarea | RAG de respuesta corta con cita de fragmento en JSON |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only del Qwen3.5-0.8B, sobre la que se aplicó un ajuste supervisado (SFT) mediante LoRA y posterior fusión con el modelo base. No se documentan en la información disponible innovaciones arquitectónicas propias ni detalles sobre atención lineal, decodificación especulativa o mecanismos híbridos.

El conjunto de entrenamiento se compone de cuatro tipos de ejemplos, todos construidos sobre fragmentos reales de Wikipedia japonesa distribuidos para el concurso, sin generación ni procesamiento por parte de modelos externos (API o servicios de chat). El primero son preguntas de respuesta única extraídas de JSQuAD (JGLUE), filtradas para conservar solo aquellas cuyo fragmento con la respuesta aparece entre los cinco primeros resultados de recuperación. El segundo son preguntas de dos saltos de JEMHopQA, donde las tripletas de derivación se convierten mecánicamente en una frase japonesa como tarea auxiliar. El tercero son preguntas enciclopédicas del NIILC Question Answering Dataset, con el tipo de respuesta (persona, tiempo, lugar, cantidad, cosa) derivado mecánicamente de la formulación de la pregunta. El cuarto son preguntas sintetizadas a partir de los propios fragmentos: se extraen respuestas con expresiones regulares y el modelo base Qwen3.5-0.8B genera una única pregunta cuya respuesta sea esa cadena, con selección basada únicamente en comprobaciones mecánicas (fuga de la respuesta en la pregunta, forma interrogativa, presencia de términos del título y longitud). No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de respuestas cortas y extractivas a partir de cinco fragmentos de contexto recuperados.
- Devolución de la respuesta y del identificador del fragmento de evidencia en formato JSON.
- Manejo de preguntas de un solo salto (respuesta directa en un fragmento).
- Manejo de preguntas de dos saltos (JEMHopQA) con tarea auxiliar de derivación.
- Clasificación implícita del tipo de respuesta (persona, tiempo, lugar, cantidad, cosa) en preguntas enciclopédicas.
- Comprensión lectora en japonés sobre texto de Wikipedia.
- No dispone de tool calling ni function calling documentado.
- No se documentan capacidades de agente, razonamiento multi-paso general, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Respuesta extractiva en un pipeline RAG japonés: el modelo recibe los cinco fragmentos recuperados y devuelve la respuesta junto con el ID del fragmento de evidencia, lo que permite auditar la fuente y mostrar citas al usuario final.
- Atención al cliente sobre base documental en japonés: integrado tras un recuperador, responde preguntas concretas citando el documento exacto, lo que reduce el riesgo de respuestas sin respaldo y facilita la verificación por parte del operador.
- Asistentes de consulta interna en empresas japonesas: sobre manuales, políticas o bases de conocimiento, el modelo devuelve JSON estructurado que un frontend puede renderizar con enlaces al fragmento citado.
- Preguntas de dos saltos en dominios enciclopédicos: útil en sistemas de preguntas y respuestas que requieren combinar una entidad y un atributo derivado, gracias al entrenamiento específico con JEMHopQA.
- Evaluación y prototipado de pipelines de recuperación: al devolver el ID del fragmento de evidencia, sirve como componente de medida de la calidad del recuperador en experiments de RAG.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parámetros, puede ejecutarse en una sola GPU de consumo o incluso en CPU con cuantización, lo que lo hace adecuado para prototipos y servicios de bajo coste.
- Extracción de datos estructurados desde documentación: el formato JSON de salida permite alimentar bases de datos o sistemas downstream sin postprocesado complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,8 GB para los pesos (873 millones de parámetros × 2 bytes), más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son viables dado el tamaño; el formato safetensors requiere conversión a GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Especializacion |
|---|---|---|---|---|---|
| Qwen3.5-0.8B RAG SFT (este) | 873 M | No disponible | Japonés | CC BY-SA 4.0 | RAG extractivo con cita en JSON |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingüe | No disponible | Propósito general |
| Otros ajustes RAG japoneses de tamaño similar | No disponible | No disponible | Japonés | Variable | RAG |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de RAG con cinco fragmentos de contexto y salida JSON; su uso fuera de ese formato probablemente degrade la calidad de forma significativa.
- El idioma de trabajo es únicamente el japonés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación: aunque el entrenamiento enfatiza la respuesta extractiva y la cita de evidencia, el modelo puede generar respuestas no presentes en el contexto o citar un fragmento incorrecto.
- La selección de ejemplos sintéticos del cuarto conjunto se realizó solo con comprobaciones mecánicas, sin revisión humana de calidad semántica, lo que puede introducir ruido en el entrenamiento.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; es necesario revisar las obligaciones antes de un uso comercial.
- El modelo base Qwen3.5-0.8B tiene su propia licencia, cuyos términos deben respetarse adicionalmente.
- No se documentan sesgos específicos, pero al entrenarse sobre Wikipedia japonesa hereda los sesgos de cobertura y representación de esa fuente.
- No hay información sobre la longitud de contexto efectiva del modelo base ni sobre el rendimiento en contextos largos.
- El repositorio tiene 10,3 GB, un tamaño desproporcionado para 873 millones de parámetros, lo que sugiere que puede contener artefactos de entrenamiento además de los pesos; conviene verificar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swara55/qwen3.5-0.8b-rag-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC Question Answering Dataset: https://github.com/mynlp/niilc-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
