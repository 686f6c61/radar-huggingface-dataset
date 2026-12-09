# voicort/sn92-generalist-r2-h

## Resumen

sn92-generalist-r2-h es un modelo de decisión de 31.273 millones de parámetros desarrollado por voicort como entrada para la ronda 2 del track generalista de REAX SN92, dentro de la familia karpo-decision-31B. No es un modelo generativo de propósito general, sino un clasificador especializado en resolver preguntas de elección múltiple y de sí/no en el formato de cable de REAX, incluyendo decisiones sobre invocación de herramientas. Parte de voicort/sn92-generalist-r2-g, que a su vez es una mezcla por aritmética de tareas de cuatro entradas públicas de la ronda 2, todas fine-tunes de MachinePulseAI/karpo-decision-31B, construido sobre Gemma 4 de Google.

La innovación principal es la incorporación de una ronda de auto-destilación mediante LoRA sobre los pesos del modelo de lenguaje, manteniendo congelado el readout de 255 códigos. El entrenamiento usa cuatro ejecuciones LoRA con semillas distintas sobre subconjuntos bagged de unos 15.900 filas y 11 millones de tokens cada una, con una función de pérdida que combina divergencia KL contra la distribución del modelo padre (0,7) y entropía cruzada sobre la opción correcta (0,3). La fusión final aplica W = W(inicio) + 3 × (media de los cuatro deltas LoRA), con acumulación en fp32 y redondeo estocástico a bf16.

El modelo es relevante por su enfoque metodológico: demuestra cómo la auto-destilación con LoRA y la aritmética de tareas pueden refinar un modelo de decisión sin alterar su interfaz de servicio. Sin embargo, la model card documenta de forma transparente problemas de contaminación en los datos de entrenamiento (18 filas con consultas de test de ToolRet literales) y discrepancias en las cifras reportadas en su propia nota de linaje, lo que lo convierte en un caso interesante tanto técnico como de gobernanza de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con layout karpo-blocks-v1, atención bidireccional en capas globales y readout de 255 códigos |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de karpo-decision-31B: un transformer decoder con el layout propietario karpo-blocks-v1, atención bidireccional en las capas globales y un readout de 255 códigos que produce la distribución sobre opciones de respuesta. El readout permanece congelado durante todo el proceso de entrenamiento, de modo que la adaptación se produce exclusivamente en los pesos del modelo de lenguaje. El punto de partida es voicort/sn92-generalist-r2-g en la revisión 59a3e7e9d80a83638dea420afa18fd2b90629310, una mezcla por aritmética de tareas W = B + Σ(P_i − B) sobre cuatro entradas públicas de la ronda 2, con B = karpo-decision-31B.

El entrenamiento consiste en cuatro ejecuciones LoRA independientes con semillas distintas, cada una sobre un subconjunto bagged de aproximadamente 15.900 filas y 11 millones de tokens (texto de prompt incluido). Cada ejecución usa rango 64, alpha 128, sobre las 410 proyecciones lineales del decoder, con tasa de aprendizaje 2e-5 y una época. La pérdida combina 0,7 × KL contra la distribución de salida del modelo padre (auto-destilación, sin usar salidas de otros modelos) y 0,3 × entropía cruzada sobre la opción correcta. La fusión final es W = W(inicio) + 3 × (media de los cuatro deltas LoRA), de modo que cada delta se añade a 0,75, con acumulación en fp32 y redondeo estocástico a bf16 con semilla 92. Los ficheros config.json, tokenizer, chat template, decision_config.json y readout.safetensors son los del modelo de partida, sin modificar.

Los datos de entrenamiento suman unas 63.500 preguntas de decisión en formato de cable de REAX, divididas en cuatro bolsas: el conjunto oficial generalista de REAX (decisionmodels/sn92-generalist-train-v1, CC-BY-4.0, 16.000 preguntas), el split de entrenamiento de NVIDIA When2Call (CC-BY-4.0, 8.998 filas) y una mezcla auditada de licencias de datasets públicos y generadores propios (38.474 filas). La model card documenta que 1.562 filas del conjunto oficial son traducciones hechas por modelos cerrados (Claude 1.133 y GPT-6 Luna 429), y que 718 filas adicionales tienen a GPT-6 Luna solo como verificador con respuesta fijada por programa.

## Capacidades

- Clasificación de decisiones de elección múltiple y de sí/no en el formato de cable de REAX, con salida sobre 255 códigos.
- Decisión sobre invocación de herramientas (tool calling) en formato de preguntas de decisión, incluyendo selección de función y parámetros.
- Razonamiento multi-paso implícito en la formulación de la pregunta, no como cadena de pensamiento explícita.
- Procesamiento de texto e imagen como entrada (pipeline image-text-to-text según los tags del repositorio), aunque la model card no detalla el uso de visión.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- No se documenta un modo de pensamiento (thinking mode) explícito ni etiquetas think en la model card.

## Casos de uso

- Enrutamiento de consultas a herramientas en asistentes: el modelo puede decidir, dada una consulta y un catálogo de funciones, qué herramienta invocar y con qué parámetros, gracias a su entrenamiento sobre When2Call y datos de decisión de tool calling.
- Evaluación automática de sistemas de decisión: sirve como modelo de referencia en pipelines de benchmark de la Decision Index de Hugging Face, comparando su distribución de 255 códigos con la de otros modelos de la familia karpo-decision-31B.
- Clasificación de intenciones en atención al cliente: puede resolver preguntas de elección múltiple sobre la intención del usuario en conversaciones multi-turno, siempre que se formatee la entrada según el cable de REAX.
- Moderación y triaje de contenido: como clasificador de sí/no, puede etiquetar casos límite en flujos de revisión, con la ventaja de que su readout congelado produce distribuciones estables y comparables entre versiones.
- Investigación en aritmética de tareas y merging de modelos: el modelo es un caso reproducible de cómo combinar entradas de una competición mediante W = B + Σ(P_i − B) y refinar después con auto-destilación LoRA.
- Selección de respuestas en sistemas de anotación: puede puntuar opciones candidatas generadas por otros modelos en un pipeline de anotación asistida, usando la distribución sobre las 255 opciones como señal de preferencia.
- Estudios de contaminación de datos: la documentación detallada de solapamientos con ToolRet y BFCL lo convierte en un caso de análisis para investigar el impacto de la contaminación en benchmarks de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,5 GB solo para pesos (31.273 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; el repositorio completo ocupa 62,6 GB.
- En cuantización de 8 bits: unos 31 GB de pesos, más overhead; en 4 bits: unos 16 GB de pesos, más overhead.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o múltiples GPUs con tensor parallelism; no cabe en una RTX 4090 de 24 GB en bf16.
- En consumer GPU: posible en 4 bits en GPUs de 24 GB (RTX 4090, RTX 3090) con margen ajustado para el contexto y las activaciones; en 8 bits requiere GPUs de 40-48 GB o superiores.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| voicort/sn92-generalist-r2-h | 31.273 M | no disponible | Apache-2.0 | Hugging Face, 29 descargas | Entrada ronda 2 con auto-destilación LoRA |
| voicort/sn92-generalist-r2-g | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo padre, mezcla de cuatro entradas |
| MachinePulseAI/karpo-decision-31B | ~31 B (familia) | no disponible | Apache-2.0 | Hugging Face | Modelo base de la familia, sobre Gemma 4 |
| danyloooah/reax-g2-soup2 | no disponible | no disponible | Apache-2.0 | Hugging Face | Entrada pública ronda 2, fine-tune de karpo-decision-31B |
| draven123/sn92-gen-r2-k6 | no disponible | no disponible | Apache-2.0 | Hugging Face | Entrada pública ronda 2, fine-tune de karpo-decision-31B |

## Limitaciones y advertencias

- Contaminación de datos documentada: 18 de las 63.472 filas de entrenamiento (todas de When2Call) contienen consultas de test de ToolRet literales; 7 filas adicionales contienen descripciones de herramientas de ToolRet y 558 contienen descripciones de funciones o parámetros de BFCL. Los resultados en ToolRet y BFCL pueden estar inflados.
- La nota de linaje del autor (reax-lineage.json) contiene afirmaciones inexactas: niega el uso de ítems de test de la Decision Index y atribuye todo el texto a código o modelos abiertos, cuando 1.562 filas son traducciones de modelos cerrados y hay solapamiento con ToolRet.
- Dos cifras de la nota de entrenamiento son erróneas según la propia model card: los tokens por ejecución (7,6 M declarados frente a ~11 M reales) y el porcentaje de texto escrito por modelos en la mezcla (menos del 1 % declarado frente a ~1,5 %).
- El filtro de solapamiento previo al entrenamiento fue demasiado estrecho y no detecta paráfrasis ni cubre conjuntos de test privados o con acceso restringido.
- Riesgo de alucinación en la formulación de decisiones: al ser un clasificador sobre 255 códigos, los errores se manifiestan como selección de opción incorrecta, no como texto libre; la calibración no está documentada.
- Idiomas soportados no declarados; no se recomienda su uso en producción multilingüe sin evaluación previa.
- Longitud de contexto no documentada, lo que limita la planificación de despliegues con entradas largas.
- Aunque la licencia es Apache-2.0, los datasets de entrenamiento conservan sus propias licencias (CC-BY-4.0 y otras), lo que puede imponer obligaciones de atribución adicionales.
- Modelo con 29 descargas y 0 likes: sin validación comunitaria ni resultados de benchmarks publicados; su uso en producción requiere evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-h
- Modelo padre: https://huggingface.co/voicort/sn92-generalist-r2-g
- Modelo base de la familia: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Dataset oficial de entrenamiento: https://huggingface.co/datasets/decisionmodels/sn92-generalist-train-v1
- Entrada ronda 2 (uid 93): https://huggingface.co/danyloooah/reax-g2-soup2
- Entrada ronda 2 (uid 221): https://huggingface.co/draven123/sn92-gen-r2-k6
- Entrada ronda 2 (uid 203): https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
- Entrada ronda 2 (uid 250): https://huggingface.co/popstar2026/popstar-r2-final
