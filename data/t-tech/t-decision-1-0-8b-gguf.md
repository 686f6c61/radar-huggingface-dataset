# t-tech/T-Decision-1-0.8B-GGUF

## Resumen

T-Decision-1-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo T-Decision-1-0.8B, desarrollado por t-tech. Se trata de un modelo especializado en toma de decisiones: recibe un contexto y una o varias preguntas y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada o una puntuación según una rúbrica. Forma parte de una familia de cinco tamanos que comparten el mismo formato de entrada y salida, orientada a tareas de clasificación, reranking, enrutamiento y selección de herramientas en ruso e inglés.

El modelo emplea una arquitectura derivada de Qwen3.5 con atención bidireccional, lo que lo aleja del uso generativo convencional y lo acerca a un encoder-decisor con salida estructurada. Con aproximadamente 1.006 millones de parámetros totales (unos 0,8B nominales), está pensado para desplegarse en entornos con recursos limitados mediante llama.cpp y sus derivados.

Su relevancia actual radica en la combinación de tamano reducido, licencia Apache 2.0, soporte multimodal (texto e imagen) y salida tipada calibrada, lo que facilita integrarlo como componente de decisión dentro de pipelines de agentes, sistemas de enrutamiento o capas de moderación sin depender de modelos generativos de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional, derivada de Qwen3.5 |
| Parametros totales | 1.006.672.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye variantes cuantizadas; niveles concretos no disponibles) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

T-Decision-1 se construye sobre una arquitectura transformer derivada de Qwen3.5, con una modificación clave: emplea atención bidireccional en lugar de la atención causal típica de los modelos generativos. Este diseno lo convierte en un modelo de decisión que procesa el contexto completo antes de emitir una salida estructurada, en línea con su uso como clasificador, reranker o enrutador. El modelo es multimodal, aceptando entradas de imagen y texto para producir una salida tipada.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta una evaluación extensa mediante el T Decision Index, con 52 bancos de pruebas en ruso y 54 en inglés, organizados en ocho grupos: conocimiento y razonamiento, lengua y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. La versión GGUF se generó con cuantización asistida por imatrix, orientada a preservar la calibración de las salidas.

## Capacidades

- Toma de decisiones con salida estructurada: selección de una opción entre varias, respuesta sí/no con probabilidad y puntuación según rúbrica.
- Clasificación de texto en dominios diversos: emoción, sentimiento, toxicidad, temas sensibles, categorías temáticas y clasificación de titulares.
- Reranking y evaluación de relevancia en pares consulta-documento.
- Enrutamiento y selección de herramientas (tool selection) dentro de pipelines de agentes.
- Procesamiento multimodal imagen-texto para producir salidas tipadas.
- Soporte de ruso e inglés, con bancos de evaluación específicos para cada idioma.
- Salidas calibradas, aptas para umbrales de decisión en producción.
- Capacidad conversacional limitada al formato de decisión (no es un modelo generativo de texto libre).

## Casos de uso

- Enrutamiento de consultas en asistentes conversacionales: dado un mensaje del usuario y un conjunto de intenciones o herramientas disponibles, el modelo selecciona la opción adecuada y devuelve una probabilidad, lo que permite derivar la petición al servicio correcto.
- Moderación de contenido en ruso e inglés: clasificación de toxicidad, temas sensibles y contenido inapropiado con puntuaciones calibradas que permiten fijar umbrales de bloqueo o revisión humana.
- Reranking en sistemas de recuperación (RAG): reordenación de documentos candidatos según su relevancia para una consulta, usando la salida de puntuación del modelo como señal de ranking.
- Análisis de sentimiento y emoción en reseñas y redes sociales: clasificación de reseñas de productos, tuits o comentarios en ruso con categorías e intensidades emocionales.
- Selección de herramientas en agentes multi-paso: el modelo decide qué función invocar en cada paso a partir del estado del agente y las herramientas disponibles, reduciendo la carga de un LLM generativo de mayor tamano.
- Evaluación automática de respuestas: puntuación de salidas de otros modelos según una rúbrica, útil en pipelines de control de calidad y evaluación continua.
- Clasificación de documentos legales, médicos o científicos en ruso: categorización temática y verificación de afirmaciones en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el T Decision Index (52 bancos en ruso y 54 en inglés, escala 0-100), pero no incluye las puntuaciones obtenidas por este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB para cuantizaciones de 4 bits, y hasta 2-3 GB en 8 bits, considerando los aproximadamente 1.006 millones de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integración con endpoints tipo Hugging Face Inference.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión especializados) con datos que permitan una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en tareas de decisión y clasificación; no debe emplearse como generador de texto libre.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- La model card advierte que los usuarios son responsables del entrenamiento adicional y la supervisión necesarios para garantizar estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Riesgo de alucinación y de calibración deficiente en dominios no representados en los bancos de evaluación.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar su comportamiento en subgrupos.
- La longitud de contexto no está especificada, lo que limita la planificación de casos con entradas largas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de evaluación citados antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-0.8B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
