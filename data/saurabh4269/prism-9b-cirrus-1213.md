# saurabh4269/Prism-9B-Cirrus-1213

## Resumen

Prism-9B-Cirrus-1213 es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario saurabh4269 en Hugging Face. El modelo está especializado en extracción de texto estructurado a partir de documentos, tarea que aborda mediante un adaptador LoRA entrenado exclusivamente sobre ocho documentos sintéticos y aplicado únicamente a los pesos de lenguaje; los pesos de visión permanecen congelados. La licencia es Apache 2.0 y el repositorio ocupa 18,8 GB en formato safetensors.

El modelo conserva la arquitectura y el tamaño del modelo base: 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y pipeline image-text-to-text, lo que indica que mantiene la capacidad de procesar imágenes junto con texto. La adaptación se orienta a generar salidas JSON mediante decodificación greedy, con el modo de razonamiento (etiquetas think) desactivado por defecto y aritmética documental opcional a través de la plantilla de chat.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de especialización muy acotado, con cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026. Resulta útil como referencia para quienes evalúan adaptaciones LoRA de extracción de documentos sobre modelos multimodales, pero no debe considerarse un modelo de propósito general ni un sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B; adaptación mediante LoRA |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto. Sobre esa base se aplica un adaptador LoRA con entrenamiento de tipo completion-only, es decir, la función de pérdida se calcula únicamente sobre los tokens de la respuesta esperada y no sobre el contexto de entrada. Los pesos de visión del modelo base se mantienen congelados durante todo el proceso, de modo que la adaptación afecta solo a la parte de lenguaje.

El conjunto de entrenamiento es extremadamente reducido: ocho documentos sintéticos. La model card indica explícitamente que no se utilizaron registros de SOB ni de prácticas de competición. La generación se realiza en modo greedy con el razonamiento desactivado por defecto, y la plantilla de chat permite activar opcionalmente aritmética sobre documentos. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del esquema LoRA descrito.

## Capacidades

- Extracción de texto estructurado de documentos, con salida en formato JSON generada de forma greedy.
- Procesamiento de entradas imagen-texto, heredado del modelo base Qwen3.5-9B.
- Razonamiento opcional mediante etiquetas think, desactivado por defecto.
- Aritmética documental opcional a través de la plantilla de chat.
- Conversación multi-turno según la etiqueta conversational del repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con los campos solicitados, aprovechando el entrenamiento completion-only orientado a salidas estructuradas.
- Digitalización de formularios escaneados: conversión de formularios en papel a registros JSON para su ingesta en bases de datos, usando la decodificación greedy para reducir variabilidad en la salida.
- Procesamiento por lotes de documentos sintéticos de prueba: validación de pipelines de extracción en entornos de desarrollo antes de pasar a documentos reales, dado que el entrenamiento se hizo con datos sintéticos.
- Prototipado de asistentes documentales conversacionales: uso de la plantilla de chat para mantener diálogos multi-turno sobre el contenido de un documento, activando la aritmética documental cuando se requieran sumas o totales.
- Investigación sobre adaptadores LoRA en modelos multimodales: el modelo sirve como caso de estudio de especialización con pocos datos y pesos de visión congelados para comparar con otras estrategias de ajuste.
- Extracción de texto en flujos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos, siempre que se validen previamente las salidas numéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 9,4 mil millones de parámetros en precisión completa requiere del orden de 18-19 GB solo para los pesos, y en cuantización de 8 bits aproximadamente 9-10 GB, aunque estos cálculos no proceden de la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la librería indicada es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prism-9B-Cirrus-1213 | 9.409.813.744 | no disponible | Apache 2.0 | Ajuste LoRA sobre Qwen3.5-9B para extracción de documentos; 0 descargas |
| Qwen/Qwen3.5-9B (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | Modelo multimodal original sin especialización |
| Otros modelos de extracción documental | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El entrenamiento se realizó sobre solo ocho documentos sintéticos, por lo que la generalización a documentos reales es altamente incierta.
- La model card advierte explícitamente de que las respuestas numéricas pueden ser incorrectas; no debe usarse para cálculos contables sin verificación.
- Los pesos de visión están congelados, de modo que la calidad de percepción depende enteramente del modelo base.
- No se especifican sesgos conocidos, pero al derivar de Qwen3.5-9B hereda los sesgos del modelo original.
- Riesgo de alucinación en campos ausentes del documento: el modo greedy no garantiza que el JSON refleje fielmente el contenido.
- No se documentan los idiomas soportados, lo que impide garantizar un rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación pública hace recomendable una validación exhaustiva antes de producción.
- El repositorio no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-9B-Cirrus-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
