# OpenMed/OpenMed-Medical-27B-Preview-02-MLX-4bit

## Resumen

OpenMed-Medical-27B-Preview-02-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo médico experimental OpenMed-Medical-27B-Preview-02, un fine-tune de Qwen3.8-27B (Apache-2.0) orientado a razonamiento clínico en inglés. Lo desarrolla OpenMed, un proyecto que mantiene más de 2.300 modelos abiertos en Hugging Face para procesamiento de texto clínico y biomédico, junto con el SDK Python `openmed` (Apache-2.0) para de-identificación, NER clínico y herramientas FHIR/HL7.

El modelo está diseñado para "pensar" una pregunta médica antes de responder: genera un bloque de razonamiento y después la respuesta final. Esta variante MLX 4-bit ocupa 16,1 GB en tres ficheros safetensors, frente a unos 55,6 GB del checkpoint FP16, lo que permite ejecutarlo en hardware Apple Silicon mediante `mlx-vlm`. Se publica como preview experimental para recabar feedback, no como modelo listo para producción clínica.

La relevancia actual radica en que ofrece un modelo de 27B con capacidad de razonamiento médico ejecutable localmente en un Mac con memoria unificada suficiente, sin depender de API externas, algo crítico en entornos sanitarios donde los datos de pacientes no pueden salir de la infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (esta variante); el modelo base se distribuye en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 3 ficheros, 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune médico de Qwen3.8-27B, desarrollado por el equipo Qwen y publicado bajo Apache-2.0. La model card no detalla la arquitectura interna más allá de la designación `qwen3_5` en los tags y la referencia a Qwen3.8-27B como base. El pipeline declarado es `image-text-to-text`, lo que indica que el checkpoint conserva los componentes de visión del modelo base, aunque el autor advierte explícitamente de que estos componentes no se han probado en esta preview y que la entrada prevista es texto en inglés.

El entrenamiento específico (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación) no está documentado en la información disponible. La innovación destacable es el modo de razonamiento: el modelo produce un bloque de pensamiento antes de la respuesta final, y la respuesta útil es el texto posterior a la etiqueta think de cierre. El autor recomienda temperatura 1.0 y un presupuesto de generación amplio (8.192 tokens en el ejemplo), ya que con 4.096 tokens el razonamiento consumió todo el presupuesto y la respuesta quedó truncada.

## Capacidades

- Razonamiento clínico en inglés: el modelo analiza una consulta médica paso a paso antes de responder, con bloques de razonamiento estructurados.
- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Respuestas médicas estructuradas: en el ejemplo de la model card produce listas numeradas con factores de riesgo, alternativas terapéuticas y una conclusión ("Bottom line").
- Capacidad de visión: los componentes de imagen están incluidos en el checkpoint (pipeline `image-text-to-text`), pero no se han probado en esta preview.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de razonamiento interno sugiere capacidad de cadena de pensamiento, pero no hay confirmación de uso agéntico.
- Capacidades multilingües: solo inglés declarado.
- Modo de pensamiento (thinking): sí, con etiquetas think; la respuesta final es el texto tras la etiqueta de cierre.

## Casos de uso

- Apoyo a la decisión clínica en consulta: el modelo analiza interacciones farmacológicas y factores de riesgo (como el ejemplo de lisinopril e ibuprofeno) con razonamiento estructurado. Es adecuado porque descompone el problema en factores (función renal, presión arterial, potasio, riesgo GI) antes de concluir.
- Formación médica y simulación de casos: genera explicaciones razonadas de escenarios clínicos que sirven como material de estudio para residentes, con la ventaja de ejecutarse localmente sin exponer datos.
- Triaje y preevaluación de síntomas: en un flujo conversacional, el modelo puede recoger información del paciente y estructurar factores de riesgo antes de derivar a un profesional, gracias a su modo de razonamiento explícito.
- Revisión de polimedicación: el modelo es capaz de enumerar riesgos de combinaciones de fármacos (triple whammy ACE inhibitor + NSAID + diurético, hiperpotasemia, retención hídrica), útil como segunda opinión en farmacia clínica.
- Investigación clínica y revisión de literatura: como fine-tune médico de un modelo de 27B, puede resumir y razonar sobre textos biomédicos en inglés; el SDK `openmed` complementa con NER clínico y de-identificación.
- Despliegue en entornos con privacidad estricta: al ejecutarse con `mlx-vlm` en Apple Silicon, permite procesar consultas médicas sin salida de datos a la nube, requisito habitual en cumplimiento normativo sanitario.
- Prototipado de asistentes médicos: la cuantización 4-bit de 16,1 GB facilita iterar en un portátil Mac con memoria unificada suficiente antes de escalar a un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 16,1 GB de pesos en 4-bit MLX; se necesita memoria unificada adicional para el contexto KV y el modo de razonamiento (presupuesto recomendado de 8.192 tokens nuevos). En la práctica, un Mac con 24-32 GB de memoria unificada es el mínimo razonable; 32 GB o más da margen cómodo.
- GPU recomendadas: hardware Apple Silicon (serie M) con memoria unificada suficiente; MLX no está pensado para GPU NVIDIA. El checkpoint FP16 original (~55,6 GB) requeriría hardware de mayor capacidad.
- ¿Cabe en consumer GPU? No en GPU NVIDIA consumer con esta variante (formato MLX); en Mac consumer de gama alta (M-series con 32 GB o más), sí.
- Opciones de despliegue: `mlx-vlm` (librería declarada, versión de referencia 0.8.4 en el ejemplo). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-02-MLX-4bit | 27B (no verificado) | no disponible | Apache-2.0 | MLX 4-bit, 16,1 GB, mlx-vlm | Fine-tune médico experimental, solo inglés, modo de razonamiento |
| OpenMed-Medical-27B-Preview-02 (base) | 27B (no verificado) | no disponible | Apache-2.0 | FP16, ~55,6 GB | Mismo modelo sin cuantizar; requiere más memoria |
| Qwen3.8-27B | 27B | no disponible | Apache-2.0 | safetensors | Modelo base generalista del que deriva el fine-tune; no especializado en medicina |
| Otros modelos médicos abiertos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación con alternativas médicas de la misma categoría no está disponible en la información suministrada; los únicos puntos de referencia son el propio modelo base y el checkpoint sin cuantizar.

## Limitaciones y advertencias

- Estado experimental: es una preview publicada para recabar feedback; no debe usarse en producción clínica ni como sustituto del juicio de un profesional sanitario.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar afirmaciones médicas incorrectas o inventadas; el modo de razonamiento no elimina este riesgo.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado, lo que limita su uso en castellano.
- Visión no probada: los componentes de imagen están presentes pero no se han validado en esta preview; no deben asumirse capacidades de visión fiables.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar casos con historiales clínicos largos.
- Presupuesto de generación: el modo de razonamiento consume muchos tokens; con presupuestos cortos (p. ej. 4.096) la respuesta puede quedar truncada, como advierte el autor.
- Licencia: Apache-2.0 permite uso comercial, pero la naturaleza experimental y médica del modelo exige evaluación propia y cumplimiento regulatorio antes de cualquier despliegue sanitario.
- Sesgos: no hay información sobre sesgos conocidos en la documentación disponible.
- Recuento de parámetros no verificado: el tamaño de 27B proviene del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02-MLX-4bit
- Modelo base (FP16): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Modelo Qwen3.8-27B (base original): https://huggingface.co/Qwen/Qwen3.8-27B
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed (GitHub): https://github.com/maziyarpanahi/openmed
- mlx-vlm (GitHub): https://github.com/Blaizzy/mlx-vlm
- OpenMed en X: https://x.com/OpenMed_AI
