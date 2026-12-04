# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un modelo de generación de texto de 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) desarrollado por el usuario reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. Se trata de un ajuste fino por supervisión (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, que a su vez forma parte de la cadena de destilación DistilQwen derivada de Qwen3-30B-A3B. El modelo está orientado a despliegue en el borde (edge) y se distribuye en formato safetensors con la librería transformers.

El modelo se presenta como el nodo "refinado por DISC" (Discrepancy Calculus) de la cadena de destilación DistilQwen. Según la model card, la destilación se realizó desde Qwen3-30B-A3B hacia variantes de 1.7B y 0.6B en BF16 sobre GPUs H100, con tres variantes de profesor (Instruct, Thinking, Coder). El modelo base declarado es una versión "uncensored", lo que implica que se ha reducido o eliminado el alineamiento de seguridad presente en el modelo original de Qwen.

La relevancia de este modelo radica en su tamaño reducido (2,03B de parámetros, repo de 4,1 GB) que lo hace apto para entornos con recursos limitados, junto con su pertenencia a una familia de modelos destilados con documentación metodológica publicada. No obstante, la información disponible sobre arquitectura interna, datos de entrenamiento concretos, benchmarks y licencia es muy escasa, y la model card incluye una fundamentación matemática (Discrepancy Calculus) cuya aplicación práctica al ajuste de pesos no está verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, detalles específicos no disponibles) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 según la colección; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT (supervised fine-tuning) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, realizado con la librería TRL (versión 0.29.1) sobre Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. La arquitectura subyacente es la de Qwen3 en su variante de 1.7B, aunque no se detallan en la información disponible el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto nativa. El modelo base pertenece a la colección DistilQwen, descrita como una destilación "proof-weighted" desde Qwen3-30B-A3B (un modelo MoE) hacia variantes densas de 1.7B y 0.6B, entrenadas en BF16 sobre H100.

La model card introduce un marco matemático denominado "Discrepancy Calculus" (DISC), con un operador de discrepancia definido como límite de una integral que cuantifica el desajuste entre integración y diferenciación. Según el autor, el refinamiento DISC aplica una descomposición de identidad fundamental (parte absolutamente continua, saltos y parte de Cantor) al espacio de pesos del modelo para preservar "fronteras estructurales" que el ajuste fino estándar difumina. No se proporcionan en la información disponible detalles verificables sobre el dataset de SFT, el número de tokens de entrenamiento, la composición de los datos ni si hubo RLHF o DPO. La afirmación teórica sobre la imposibilidad del optimizamiento suave clásico de capturar la estructura completa (Teorema 11.15) procede de un paper del propio autor y no cuenta con validación independiente en la información consultada.

## Capacidades

- Generación de texto conversacional: el modelo se presenta con pipeline de text-generation y formato de chat por roles (mensajes de usuario), apto para diálogo multi-turno.
- Razonamiento y respuesta a preguntas: la model card incluye un ejemplo de pregunta abierta y reflexiva, lo que sugiere uso para tareas de razonamiento general.
- Ajuste fino por SFT: entrenado para seguir instrucciones conversacionales.
- Capacidad "uncensored": al derivar de un modelo base sin alineamiento de seguridad, tiende a producir contenido sin las restricciones típicas de los modelos alineados.
- Compatibilidad con text-generation-inference y endpoints: las etiquetas indican soporte para TGI y endpoints compatibles.
- No se dispone de información que confirme soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode) en la información proporcionada.

## Casos de uso

- Generación de texto en dispositivos de borde: con 2,03B de parámetros y pesos en BF16 (repo de 4,1 GB), el modelo puede ejecutarse en GPUs de consumo y en entornos con recursos limitados, lo que lo hace adecuado para asistentes locales sin conexión.
- Prototipado rápido de chatbots conversacionales: su formato de chat por roles y su pipeline de transformers permiten integrarlo en aplicaciones de diálogo con pocas líneas de código, ideal para pruebas de concepto.
- Investigación sobre destilación de conocimiento: al formar parte de la cadena DistilQwen con papers asociados, sirve como objeto de estudio para comparar metodologías de destilación desde modelos MoE grandes hacia modelos densos pequeños.
- Generación de contenido creativo sin restricciones: su naturaleza "uncensored" lo hace útil en entornos de investigación que requieren estudiar el comportamiento de modelos sin alineamiento, siempre con las salvaguardas adecuadas.
- Fine-tuning posterior y experimentación: al ser un modelo pequeño y en safetensors, es viable reentrenarlo o ajustarlo en una sola GPU para tareas específicas de nicho.
- Evaluación comparativa de familias destiladas: permite comparar su rendimiento frente a otras variantes de la colección (Thinking, Coder, TopologicalQwen) en tareas de generación y razonamiento.
- Despliegue con text-generation-inference: las etiquetas indican compatibilidad con TGI y endpoints, lo que facilita su servicio como API en infraestructuras modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,03B de parámetros en BF16 (2 bytes por parámetro), se requieren aproximadamente 4,1 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB de VRAM para contexto moderado.
- En cuantización de 8 bits: aproximadamente 2 GB para pesos; en 4 bits: aproximadamente 1 GB para pesos (aunque no se confirman cuantizaciones GGUF/AWQ/GPTQ publicadas en la información disponible).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090; también en A100, H100 y L4 para despliegue servido.
- Cabe en consumer GPU: sí, en la mayoría de GPUs con 8 GB o más en BF16, y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (pipeline nativo), text-generation-inference (TGI, según etiquetas), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Disctil-Qwen3-1.7B | 2,03B | no disponible | no disponible | Hugging Face (1.637 descargas) |
| Qwen3-1.7B (original) | 1,7B | no disponible en esta ficha | Apache 2.0 (habitual en Qwen) | Hugging Face, muy extendido |
| DiStil-Qwen3-1.7B-uncensored | ~1,7B (base del modelo) | no disponible | no disponible | Hugging Face (1.602 descargas) |
| Qwen3-1.7B-Coder-Distilled-SFT | ~1,7B | no disponible | no disponible | Hugging Face (1.677 descargas) |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa. La comparación se limita a parámetros, licencia y disponibilidad declarada.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin concretar términos, lo que impide confirmar si se permite uso comercial; es imprescindible contactar con el autor antes de usarlo en producción.
- Modelo "uncensored": al derivar de una variante sin alineamiento, puede generar contenido inapropiado, ofensivo o peligroso; requiere filtros y salvaguardas externas en cualquier despliegue público.
- Riesgo de alucinación: como todo modelo de lenguaje de 2B parámetros, la tasa de alucinación es probablemente elevada en tareas de conocimiento factual; no hay datos de evaluación que lo cuantifiquen.
- Idiomas no declarados: se desconoce el soporte multilingüe real; probablemente esté sesgado hacia inglés y chino por su origen Qwen, pero no se confirma.
- Contexto no documentado: se desconoce la longitud de contexto efectiva, lo que limita su uso en tareas de contexto largo sin pruebas previas.
- Fundamentación teórica no verificada: el marco "Discrepancy Calculus" procede de publicaciones del propio autor sin validación independiente en la información consultada; conviene tratar las afirmaciones de la model card con cautela.
- Escasa documentación: no hay datos de entrenamiento, dataset, benchmarks ni evaluación de sesgos; la reproducibilidad es limitada.
- Fecha de creación futura (2026-03-28) y actualización (2026-12-03): metadatos atípicos que sugieren posibles inconsistencias en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Modelo destacado de la colección: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Repositorio TRL: https://github.com/huggingface/trl
