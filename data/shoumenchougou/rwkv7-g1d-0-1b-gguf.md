# shoumenchougou/RWKV7-G1d-0.1B-GGUF

## Resumen
RWKV7-G1d-0.1B-GGUF es la distribución en formato GGUF de la variante de 0,1 B de la serie RWKV7-G1d, subida al Hub por el usuario shoumenchougou (no se identifica al desarrollador original de forma explícita en la información disponible, más allá de la serie RWKV y del autor del repositorio). El sufijo G1d indica la versión de los datos de entrenamiento y, según la model card, corresponde al escalón de mayor calidad de la jerarquía G0/G1/G1a2/G1b/G1c/G1d, por encima de G1c, G1b, G1a2, G1a, G1, G0a2 y G0.

El modelo pertenece a la familia RWKV7, una arquitectura recurrente-híbrida con estado de tamaño constante, lo que le permite ejecutar inferencia conversacional con requisitos de memoria predecibles y despliegue en CPU o en GPU de gama baja mediante llama.cpp y formatos GGUF. Con 191.133.696 parámetros (unos 0,19 B), su relevancia actual reside en que permite prototipar y validar pipelines conversacionales, agentes ligeros y aplicaciones con recursos muy limitados, además de servir como banco de pruebas para la técnica de razonamiento activada con etiquetas think.

El repositorio ocupa 2,0 GB, acumula 1.097 descargas y 2 "likes", y se publica bajo licencia Apache 2.0. La model card advierte de forma explícita de que, en los tamaños de 0,1 B y 0,4 B, se debe usar cuantización FP16/Q8_0 para evitar fallos derivados de la pérdida de precisión, una advertencia crítica para el despliegue práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (serie RWKV; híbrida recurrente/atención, según la documentación de la familia RWKV) |
| Parametros totales | 191.133.696 (~0,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; la model card recomienda FP16/Q8_0 para los modelos de 0,1 B y 0,4 B. No se detallan las demás variantes GGUF disponibles en el repo |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se enmarca en la serie RWKV7-G1d, donde el sufijo G1d identifica la versión del corpus de entrenamiento: según la model card, la calidad de los datos se ordena como G1d > G1c > G1b > G1a2 > G1a > G1 > G0a2 > G0. La card describe el proceso de la serie G1 como entrenamiento continuado sobre versiones previas añadiendo datos de instrucción y razonamiento de alta calidad (en el caso de G1a se mencionan 1T —un billón— de tokens de datos de instrucción e inferencia); G1d sería, por tanto, el escalón posterior con más datos de alta calidad incorporados.

La arquitectura subyacente es RWKV7, una familia recurrente que mantiene un estado de tamaño fijo en lugar de una caché KV que crece con la longitud de la secuencia. Los detalles concretos de número de capas, tamaño de estado, composición exacta del dataset G1d, número total de tokens de entrenamiento y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada. La card indica que la serie G1, a diferencia de la serie World, soporta un modo de razonamiento que se activa escribiendo una etiqueta think de apertura al final del turno del asistente tras el prompt del usuario.

## Capacidades
- Generación de texto conversacional en formato de chat de turnos "User:" / "Assistant:".
- Modo de razonamiento activable mediante la etiqueta think de apertura al final del turno del asistente (serie G1).
- Distribución en GGUF, compatible con runners posteriores a llama.cpp y con la API de chat de dichos runners (etiqueta endpoints_compatible en el Hub).
- Inferencia con estado recurrente de tamaño constante, adecuada para entornos con memoria muy limitada.
- Soportes de tool calling, function calling, agentes, visión, audio y capacidades multilingües específicas: no disponibles en la información proporcionada.

## Casos de uso
- Prototipado de chatbots de bolsillo: con casi 0,19 B de parámetros y pesos GGUF, se puede ejecutar un asistente conversacional en CPU, Raspberry Pi o móviles para validar flujos de diálogo antes de migrar a un modelo mayor.
- Filtros y clasificadores previos en pipelines RAG: el modelo puede actuar como enrutador rápido que decide si una consulta necesita recuperación de documentos o puede responderse directamente, minimizando el coste frente a invocar un LLM grande.
- Generación de borradores para decodificación especulativa sobre un modelo grande: al ser un modelo de la familia RWKV, su coste por token es reducido y puede emplearse como proposer en arquitecturas de drafting, siempre que se use FP16/Q8_0 según la advertencia de la card.
- Educación y demostraciones de IA en local: permite ilustrar el funcionamiento de un modelo conversacional con razonamiento (etiquetas think) en un portátil sin GPU, algo útil en docencia o talleres.
- Evaluación de cuantizaciones y runners: el repositorio sirve para medir el impacto real de distintos niveles de cuantización GGUF en un modelo pequeño, tal como advierte la propia model card sobre FP16/Q8_0.
- Pruebas de integración de endpoints compatibles con la API de chat: útil para verificar el soporte de un cliente HTTP, un framework de agentes o un servidor local antes de conectar un modelo de mayor tamaño.
- Asistente de texto de bajo consumo para dispositivos embebidos: tareas como resúmenes cortos, generación de respuestas prefijadas o clasificación textual en un dispositivo con CPU y poca RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma numérica en la información proporcionada; con 191.133.696 parámetros, los pesos en FP16 rondan aproximadamente 382 MB y en cuantizaciones de 8 bits alrededor de 191 MB (estimación propia a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeño para ejecutarse en numerosas GPU de consumo, pero la información proporcionada no incluye recomendaciones concretas.
- Cabida en GPU de consumo: sí, por su tamaño, siempre que se respete la recomendación de FP16/Q8_0 para este tamaño de 0,1 B.
- Opciones de despliegue: llama.cpp y servidores compatibles con la API de chat (el Hub marca el repo como endpoints_compatible). El autor no detalla otras opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, este modelo pertenece a la familia RWKV7-G1d y coexiste con otras variantes de la misma serie (0,4 B y 1,5 B, entre otras); la model card recomienda escoger el modelo más reciente por fecha de publicación para un mismo tamaño de parámetros.

## Limitaciones y advertencias
- Cuantización: la model card advierte explícitamente de que en los modelos de 0,1 B y 0,4 B se debe usar FP16/Q8_0; en caso contrario, el modelo puede fallar al completar tareas por pérdida de precisión.
- Tamaño muy reducido: con ~0,19 B de parámetros, cabe esperar razonamiento limitado, alta propensión a errores en tareas complejas y mayor riesgo de alucinación, aunque no se han publicado cifras específicas.
- Contexto e idiomas: no se detallan la longitud máxima de contexto ni los idiomas soportados, por lo que no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus condiciones; la información proporcionada no incluye restricciones adicionales del autor.
- Autoría: el repositorio pertenece a un usuario tercero (shoumenchougou) y no se identifica en la información disponible al desarrollador original ni el procedimiento de conversión a GGUF; conviene verificar la procedencia de los pesos.
- Modo de razonamiento: la activación mediante la etiqueta think de apertura requiere un formato de prompt específico ("User: ... / Assistant:" seguido de la etiqueta); un formato incorrecto desactivaría el modo.

## Enlaces
- Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1d-0.1B-GGUF
