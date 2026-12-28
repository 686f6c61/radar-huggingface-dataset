# pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP

## Resumen
Agent-Venus-35BA3B-oQ8e-Vision-MTP es una conversión independiente a oMLX de Agent-Venus-35BA3B de inclusionAI, un modelo multimodal de mezcla de expertos construido sobre Qwen4-35B-A3B. La conversión conserva las 40 capas decodificadoras, todos los expertos, el codificador de visión y la cabeza nativa de predicción multi-token (MTP). El modelo mantiene capacidades de visión, tool calling, function calling y razonamiento multi-paso.

La publicación ocupa 64,14 GB (59,74 GiB) en 13 fragmentos safetensors y está pensada para Apple Silicon mediante oMLX. Utiliza cuantización oQ8e con vistas al BF16 original, y la model card documenta pruebas de fidelidad respecto a BF16, así como el uso de MTP para decodificación anticipada. Esta ficha describe la conversión tal como la documenta su autor; no se dispone de especificaciones independientes del modelo base ni de resultados de benchmarks estándar.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos multimodal basada en Qwen4-35B-A3B; 40 capas decodificadoras, expertos enrutados, expertos compartidos, codificador de visión y cabeza MTP nativa |
| Parametros totales | 35B indicados por el nombre y el documento comunitario; el autor indica 35B de respaldo y unos 3B activados por token. La tabla PLE n-gram contiene 20,48 mil millones de valores |
| Parametros activos | Aproximadamente 3B por token, según el autor |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e, cuantización 8-bit con escalas y sesgos afines; media de 9,030 bits por valor fuente almacenado, incluidas tablas de expertos, PLE, MTP, visión y enrutadores |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, 13 fragmentos; biblioteca MLX; pensado para oMLX |

## Arquitectura y entrenamiento
El modelo base es una mezcla de expertos multimodal basada en Qwen4-35B-A3B. La conversión conserva 256 expertos enrutados por capa, con ocho expertos seleccionados por token, además de expertos compartidos. También mantiene 333 tensores de visión en BF16, 41 enrutadores top-k en BF16, la tabla PLE n-gram de 20,48 mil millones de valores y la cabeza nativa MTP. En la cuantización, los expertos enrutados usan 8 bits por partición de 32; los expertos compartidos, capas de atención y cabeza de salida usan 8 bits con particiones de 128; los embeddings de tokens usan 8 bits con particiones de 32.

El autor calibró los pesos BF16 originales con 524.288 tokens de un corpus multilingüe, de código, razonamiento y uso de herramientas. La muestra cubrió 10.457 de 10.496 expertos enrutados, incluida la capa de borrador; los 39 restantes usaron pesos uniformes. Después se refinaron 725 tensores con 122.880 posiciones de tokens. La model card indica que el proceso de entrenamiento del modelo base no se detalla en la información disponible; solo se documenta la conversión y la cuantización.

## Capacidades
- Generación de texto y razonamiento, con un modo de razonamiento configurable que por defecto es `xhigh`; las etiquetas think se mencionan en la model card como parte del formato de razonamiento.
- Comprensión de imágenes y texto, con pipeline `image-text-to-text` y codificador de visión integrado.
- Uso de herramientas y llamadas a funciones, validado en la model card con 40 de 40 llamadas correctas y respuestas JSON finales.
- Conversación multilingüe en inglés y chino.
- Predicción multi-token mediante una cabeza MTP nativa; el autor indica que puede activarse para decodificación anticipada, con profundidad máxima de borrador de tres.
- Capacidades de agente y razonamiento multi-paso, coherentes con los casos de uso y pruebas de herramientas documentados.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés o chino y, según la model card, usar respuestas JSON estructuradas y llamadas a funciones, lo que facilita integrarlo en flujos de soporte.
- Validación de herramientas en entornos de agentes: las pruebas documentadas de cinco lotes con ocho clientes simultáneos y respuestas JSON correctas permiten plantearlo como componente de pruebas para pipelines de tool calling.
- Análisis de documentos con imágenes: al conservar el codificador de visión en BF16, puede recibir pares imagen-texto para tareas de extracción o respuesta visual; el autor verificó que leyó dos encabezados de una gráfica del proyecto original.
- Asistente local en Apple Silicon: la conversión está orientada a oMLX y a inferencia local en equipos Apple Silicon con una huella registrada de 62,35 GiB de memoria MLX en pruebas con ocho clientes, por lo que encaja en estaciones de trabajo con memoria unificada de alta capacidad.
- Generación y comprobación de código en flujos de desarrollo: la model card recomienda el modo de razonamiento bajo para respuestas más breves en código y aritmética, y documenta preguntas de aritmética en Python.
- Despliegue de asistentes con respuestas estructuradas: la validación de llamadas a herramientas y JSON finales lo hace adecuado para tareas donde la salida debe adhere a un esquema, como extracción de datos o enrutado de consultas.
- Asistencia a investigación en chino e inglés: la ventana de idiomas documentada cubre ambos mercados y permite su uso en tareas de resumen o conversación bilingüe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye solo las siguientes comprobaciones de la conversión:

| Comprobacion | Resultado |
|---|---:|
| Coincidencia del mismo token superior que BF16 | 90,9% |
| Perplejidad sobre el mismo texto | 10,186 frente a 10,120 de BF16 |
| Divergencia KL media frente a BF16 | 0,0523 nats |
| Llamadas de herramienta y respuestas JSON finales correctas | 40/40 |
| Tiempo mediano de pared por lote de ocho clientes | 5,15 s |
| Memoria MLX máxima con ocho clientes | 62,35 GiB |
| Preguntas de aritmética en Python con razonamiento desactivado | 1 de 8 en oQ8e; 2 de 8 en BF16 |
| Preguntas de aritmética en Python con razonamiento bajo | 8 de 8 en ambos modelos |

Estas cifras corresponden a comprobaciones de conversión comparando BF16 y cuantizado en el mismo entorno oMLX, no a una evaluación de benchmarks abiertos.

## Requisitos de hardware
- Orientado a Apple Silicon mediante oMLX; validado con oMLX 0.8.9 parcheado y MLX 0.32.5.
- Los pesos ocupan 64,14 GB (59,74 GiB) en 13 fragmentos safetensors; los expertos y la tabla PLE permanecieron en memoria durante las pruebas.
- En las pruebas con ocho clientes simultáneos, la memoria MLX máxima alcanzó 62,35 GiB, por lo que se necesita un equipo con memoria unificada disponible muy superior a esa cifra al añadir sistema operativo, prefill, contexto largo y otras aplicaciones.
- No se dispone de datos para GPU NVIDIA, CUDA, vLLM, llama.cpp, Ollama o TGI; la model card indica que la compatibilidad con otros cargadores no está verificada.
- El rendimiento registrado es de 5,15 s por lote mediano de ocho clientes en el entorno de prueba; no se documentan latencias individuales ni tokens por segundo.
- La model card menciona una variante oQ4e con 26,94 GiB menos de almacenamiento de pesos, pero no proporciona su huella total ni requisitos de memoria.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Agent-Venus-35BA3B-oQ8e-Vision-MTP | 35B, aproximadamente 3B activos | No disponible | 90,9% de coincidencia top token con BF16; 40/40 en llamadas de herramienta | Apache 2.0 | Hugging Face, MLX/oMLX |
| Agent-Venus-35BA3B (modelo base) | 35B, aproximadamente 3B activos | No disponible | Referencia BF16 de las comprobaciones de conversión | Apache 2.0, según metadatos de la conversión | Hugging Face, inclusionAI |
| Agent-Venus-35BA3B-oQ4e-Vision-MTP | 35B, aproximadamente 3B activos | No disponible | No disponible | Apache 2.0, según la conversión relacionada | Hugging Face |
| Qwen4-35B-A3B | 35B, aproximadamente 3B activos | No disponible | No disponible | No disponible | Hugging Face, Qwen |

## Limitaciones y advertencias
- La model card advierte de que solo se verificó compatibilidad con oMLX sobre Apple Silicon; otros cargadores no están verificados.
- Las pruebas son limitadas: 1.016 posiciones de siguiente token, ocho ejemplos breves y un escenario de herramientas con ocho clientes simulados; no sustituyen una evaluación amplia de calidad.
- La memoria MLX máxima de 62,35 GiB no incluye margen para contextos largos, prefill, aplicaciones adicionales ni sistema operativo.
- Con razonamiento desactivado, oQ8e resolvió 1 de 8 preguntas de aritmética en Python, y BF16 2 de 8; ambos resolvieron 8 de 8 con razonamiento bajo. Es necesario habilitar el razonamiento para tareas complejas.
- La model card no documenta la longitud de contexto, sesgos conocidos ni riesgo de alucinación; estos aspectos deben tratarse como no verificados.
- Se recomienda mantener la visión activada y "Trust Remote Code" desactivado, y usar el tokenizador y la plantilla de chat de `tokenizer-compat`.
- Existen casos límite con tokens de control y orden de resultados de herramientas con medios, según las notas del tokenizador del modelo base.
- La licencia Apache 2.0 permite uso comercial según los metadatos, pero la información disponible no incluye un análisis legal de resultados derivados ni de datos de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ4e: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP
- Detalles de conversión: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP/blob/v1.0.0/CONVERSION.md
- Cambios frente al original: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP/blob/v1.0.0/CHANGES.md
- Evaluación: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP/blob/v1.0.0/EVALUATION.md
- Sumas SHA256: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP/blob/v1.0.0/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP/blob/v1.0.0/LICENSE
- oMLX: https://github.com/jundot/omlx
- Notas del tokenizador del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README-tokenizer.md
- Gráfica de referencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/assets/agent-venus-overview.png
