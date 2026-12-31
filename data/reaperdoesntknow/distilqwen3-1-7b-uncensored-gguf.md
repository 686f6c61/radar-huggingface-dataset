# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, un modelo de lenguaje conversacional de 2.031.739.904 parámetros derivado de la familia Qwen3 y publicado por reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. El modelo se presenta como el resultado de un proceso de destilación de conocimiento (knowledge distillation) con anotaciones de tipo "edge" y "convergentintel", orientado a despliegues en dispositivos con recursos limitados gracias a su tamaño reducido y a su empaquetado en GGUF.

La propuesta de valor se centra en dos ejes: por un lado, la destilación a partir de un modelo mayor de la serie Qwen3 para trasladar capacidades de razonamiento a un modelo de 1.7B; por otro, la eliminación de los filtros de rechazo habituales ("uncensored"), de modo que el modelo responda sin las negativas típicas de los modelos alineados. Su relevancia actual radica en que permite ejecutar inferencia local en CPU o GPU de consumo con herramientas estándar del ecosistema GGUF (llama.cpp, Ollama, entre otras) y con licencia Apache 2.0.

Los metadatos del Hub indican 5.190 descargas, 3 likes, un tamaño de repositorio de 9,0 GB (coherente con múltiples cuantizaciones publicadas) y una actualización reciente en diciembre de 2026. No se detallan en la información disponible la longitud de contexto efectiva, los idiomas soportados ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (no se detalla la configuración interna; no se indica si es MoE) |
| Parámetros totales | 2.031.739.904 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repositorio contiene múltiples variantes cuantizadas; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en formato Hugging Face; no disponible el formato exacto del base) |

## Arquitectura y entrenamiento

La model card indica que este repositorio es una variante cuantizada en GGUF del modelo DistilQwen3-1.7B-uncensored. La arquitectura subyacente es la de Qwen3 en su variante de 1.7B, es decir, un transformer denso de aproximadamente 2.000 millones de parámetros, aunque la información proporcionada no detalla número de capas, dimensiones de atención, tipo de posición (RoPE) ni si incorpora mecanismos de atención lineal o decodificación especulativa.

En cuanto al entrenamiento, la model card menciona de forma explícita "knowledge distillation" y "edge", y remite a las "bases matemáticas" documentadas en la ficha del modelo fuente, citando conceptos como un operador de discrepancia $Df(x)$, descomposición BV y "Topological Knowledge Distillation". Según el autor, las fronteras estructurales detectadas durante el entrenamiento "están integradas en los pesos y no dependen de la precisión", lo que se presenta como justificación de que la cuantización GGUF preserva el comportamiento del modelo original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni la existencia de fases de RLHF, DPO u otras técnicas de alineación. La denominación "uncensored" sugiere que dichas fases de alineación se han omitido o reducido deliberadamente, pero no se ofrecen detalles verificables al respecto.

## Capacidades

- Generación de texto conversacional en formato chat (el tag "conversational" figura en los metadatos del Hub).
- Destilación de capacidades de razonamiento desde un modelo Qwen3 mayor, orientada a tareas de tipo instrucción.
- El modelo base está etiquetado con "convergentintel", "edge", "distillation" y "knowledge-distillation", lo que indica un enfoque de compresión de conocimiento pensado para despliegue en dispositivos con recursos limitados.
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo convencionales, por lo que responde a solicitudes que otros modelos alineados suelen declinar.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, visión, audio ni un modo de razonamiento explícito con etiquetas think (aunque el modelo derive de Qwen3, del que sí existen variantes de tipo thinking).

## Casos de uso

- Asistente conversacional local en escritorio: el modelo, cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada; su tamaño de ~2B parámetros permite respuestas interactivas en CPU con una huella de memoria reducida.
- Prototipado rápido de aplicaciones de chat: al estar disponible en GGUF y con licencia Apache 2.0, se puede integrar en pruebas de concepto y demos de agentes conversacionales sin coste de licencia ni infraestructura en la nube.
- Investigación sobre destilación de conocimiento: el repositorio incluye etiquetas y referencias a un pipeline de distillation con fundamentos matemáticos, útil como estudio de caso para investigadores que analizan cómo se degrada o preserva el conocimiento tras cuantizar un modelo destilado.
- Evaluación de modelos "uncensored" en entornos controlados: investigadores interesados en medir la utilidad, los sesgos y los riesgos de modelos sin filtros de rechazo pueden usar este modelo como objeto de estudio comparativo frente a Qwen3 alineado.
- Despliegue en entornos perimetrales (edge): dispositivos con memoria limitada (Raspberry Pi, mini-PCs, portátiles modestos) pueden ejecutar el modelo mediante llama.cpp para tareas de resumen, respuesta a preguntas o clasificación textual sin conexión.
- Análisis de datos y redacción asistida offline: universidades, periodistas o empresas con requisitos de privacidad pueden ejecutar el modelo localmente para tareas textuales sin enviar datos a servicios externos.
- Bases para fine-tuning ligero (LoRA/Q-LoRA): el modelo de ~2B parámetros, con licencia Apache 2.0 y formato GGUF para inferencia, permite partir del modelo base en formato original para ajustes de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (no disponible un dato oficial; estimación a partir de 2.031.739.904 parámetros):
  - En FP16: aproximadamente 4 GB solo para pesos, más memoria para el contexto y KV cache.
  - En cuantización Q8_0: ~2,3 GB de pesos.
  - En cuantización Q4_K_M: ~1,4–1,6 GB de pesos.
  - En cuantización Q2_K o inferior: por debajo de ~1 GB, con degradación de calidad.
- GPU recomendadas: el modelo cabe holgadamente en tarjetas de consumo; RTX 3060 (12 GB), RTX 4060, RTX 4090, así como GPUs profesionales como A100 o H100, donde quedaría infrautilizada. Para uso profesional se recomienda preferiblemente GPUs de consumo por su suficiencia.
- GPU de consumo: viable en prácticamente cualquier GPU con al menos 4 GB de VRAM en cuantizaciones GGUF de 4 bits, y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (kobold.cpp, LM Studio, entre otros). No se documenta soporte específico de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (~2B parámetros) y el formato GGUF, se espera una generación interactiva en CPU decente y muy rápida en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | 2.031.739.904 | no disponible | Apache 2.0 | GGUF | 5.190 descargas en el Hub | Variante cuantizada del modelo destilado y sin filtros |
| DistilQwen3-1.7B-uncensored | no disponible (modelo base) | no disponible | Apache 2.0 (probable; no confirmado) | HF (original) | 148 descargas según la model card | Modelo fuente sin cuantizar |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | ~1.7B (por nombre) | no disponible | no disponible | no disponible | 501 descargas según la model card | Variante con foco en razonamiento |
| Qwen3-1.7B-Coder-Distilled-SFT (mismo autor) | ~1.7B (por nombre) | no disponible | no disponible | no disponible | 508 descargas según la model card | Variante orientada a código |

Los comparadores proceden del mismo portafolio del autor y no hay información detallada de benchmarks ni de contexto disponible en la información proporcionada. No se dispone de datos verificables para comparar con modelos externos de tamaño similar (por ejemplo, otros 1.7B de Qwen o Llama) dentro de esta información.

## Limitaciones y advertencias

- Naturaleza "uncensored": al eliminar los filtros de rechazo, el modelo puede generar contenido sensible, ofensivo, incorrecto o peligroso; su despliegue en producción exige filtros y moderación propios.
- Riesgo de alucinación: como todo modelo de ~2B parámetros destilado, es probable que invente hechos, citas y datos; no se han publicado evaluaciones de rigor que cuantifiquen este riesgo.
- Tamaño reducido: 2.031.739.904 parámetros sitúan al modelo en la gama pequeña, con menor calidad en razonamiento complejo, matemáticas y código que modelos de mayor tamaño.
- Contexto e idiomas no documentados: la información disponible no especifica la ventana de contexto ni los idiomas soportados; no se asume soporte multilingüe más allá de lo que el modelo base Qwen3 ofrece.
- Cuantización: las distintas variantes GGUF implican pérdida de calidad respecto al modelo base (en especial en cuantizaciones Q2/Q3); no se documenta evaluación de dicha degradación.
- Reglas de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar la licencia del modelo base (Qwen3) por si introduce restricciones adicionales no reflejadas en la ficha.
- Trazabilidad: los metadatos de la model card incluyen afirmaciones matemáticas del autor ("Discrepancy Calculus", "Topological Knowledge Distillation") que no están validadas externamente ni documentadas en este repositorio; no deben interpretarse como garantía de propiedades técnicas.
- Contenido de la model card: parte de la ficha es material promocional del portafolio (descargas, series, DOI), no información técnica verificable.
- Estado del soporte: no se documenta integración con vLLM/TGI ni un pipeline de Hub definido; conviene probar el modelo en el runtime objetivo antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo relacionado Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo relacionado Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo relacionado LFM2.5-1.2B-Distilled-SFT: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Metodología citada por el autor (DOI): https://doi.org/10.57967/hf/8165
