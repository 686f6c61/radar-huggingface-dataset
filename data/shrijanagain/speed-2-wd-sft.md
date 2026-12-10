# Shrijanagain/SPEED-2-WD-SFT

## Resumen

SPEED-2-WD-SFT es un ajuste fino completo (full fine-tune) del modelo Speed-2, una arquitectura MoE personalizada de 746 millones de parámetros desarrollada por el usuario Shrijanagain. El modelo se entrena sobre una mezcla de dos conjuntos de datos: WildChat-1M, del que se seleccionan 80.000 conversaciones reales de GPT-4 filtradas por toxicidad, y Dolci-Think-SFT-Clean-v2, con 80.000 trazas de razonamiento. El resultado es un modelo orientado a diálogo conversacional y a la generación de trazas de razonamiento en formato chat.

El modelo se distribuye en formato safetensors con código personalizado (`custom_code`), lo que implica que su carga requiere confiar en la implementación incluida en el repositorio. Con 746 millones de parámetros totales y un tamaño de repositorio de 1,5 GB, está pensado para ejecutarse en hardware de gama alta; el autor indica que el entrenamiento se realizó en una RTX PRO 6000 Blackwell.

La relevancia de esta ficha es doble: por un lado, documenta un fine-tune reciente de una arquitectura MoE pequeña; por otro, advierte de que la información pública es muy escasa (sin licencia declarada, sin idiomas especificados, sin benchmarks ni pipeline definido), lo que limita seriamente su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE personalizada (custom_code), basada en Speed-2 |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

Según la model card, Speed-2 es una arquitectura MoE (mixture of experts) personalizada de 746 millones de parámetros. El modelo se somete a un full fine-tune de 3.000 pasos con un tamaño de batch de 48 sobre dos conjuntos de datos: WildChat-1M (80.000 chats reales de GPT-4 filtrados por toxicidad) y Dolci-Think-SFT-Clean-v2 (80.000 trazas de razonamiento). El formato de chat empleado es una plantilla explícita con marcadores `### User:` y `### Assistant:`.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los recuentos indicados, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica de la arquitectura MoE (número de expertos, estrategia de enrutamiento, atención lineal, decodificación especulativa u otras). El entrenamiento se realizó en una GPU RTX PRO 6000 Blackwell, dato que sugiere un ajuste viable en hardware profesional de una sola unidad.

## Capacidades

- Generación de texto conversacional multi-turno, orientada al formato de chat definido por el autor.
- Generación de trazas de razonamiento (reasoning traces), gracias al ajuste sobre Dolci-Think-SFT-Clean-v2.
- Capacidad de seguir instrucciones en formato `### User:` / `### Assistant:`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá de las trazas de razonamiento del dataset.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá de las trazas de razonamiento.

## Casos de uso

- Asistente conversacional de dominio acotado: el modelo puede gestionar diálogos multi-turno en el formato de chat definido, adecuado para prototipos de atención al cliente donde el contexto no sea excesivamente largo.
- Generación de trazas de razonamiento para destilación: al haberse ajustado sobre Dolci-Think-SFT-Clean-v2, puede emplearse para producir cadenas de razonamiento que sirvan como datos de entrenamiento para modelos menores.
- Investigación en arquitecturas MoE pequeñas: su tamaño de 746 M permite experimentar con enrutamiento de expertos y fine-tuning completo en una sola GPU profesional.
- Evaluación de calidad de datos conversacionales: entrenado sobre WildChat filtrado, sirve para estudiar el efecto de conversaciones reales de GPT-4 en modelos pequeños.
- Prototipado de chatbots con plantilla de chat fija: útil en entornos de investigación donde se requiera un modelo ligero con formato `### User:` / `### Assistant:`.
- Base para fine-tunes posteriores: al ser un full fine-tune de Speed-2, puede servir como punto de partida para ajustes específicos de dominio, siempre que se respete la licencia (no disponible) y se valide el código personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 746 M parámetros en safetensors (1,5 GB de repositorio), la inferencia en precisión completa requeriría aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5 GB; en 4 bits, menos de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el autor entrenó en una RTX PRO 6000 Blackwell; para inferencia bastaría una GPU consumer con al menos 4-8 GB de VRAM, como una RTX 3060 o superior, siempre que el código personalizado sea compatible.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque la falta de cuantizaciones documentadas y de soporte en frameworks estándar lo hace incierto.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al requerir `custom_code`, el despliegue está limitado a cargar el repositorio con `trust_remote_code=True` en Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED-2-WD-SFT | 746 M (MoE) | no disponible | no disponible | Hugging Face, custom_code |
| Modelos MoE pequeños comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría; los datos de parámetros activos, contexto y rendimiento del modelo no están publicados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; es imprescindible contactar con el autor antes de usarlo en producción.
- Idiomas no especificados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del inglés, dado que los datasets de entrenamiento son mayoritariamente en inglés.
- Riesgo de alucinación: al ser un fine-tune sobre conversaciones y trazas de razonamiento, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de desplegar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Sin pipeline definido: la ausencia de pipeline en Hugging Face dificulta el uso directo con las herramientas estándar.
- Dataset filtrado por toxicidad: aunque WildChat se filtró, persiste el riesgo de sesgos y de respuestas inapropiadas en dominios sensibles.
- Contexto desconocido: se desconoce la ventana máxima, lo que limita el diseño de aplicaciones con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/SPEED-2-WD-SFT
- WildChat-1M (dataset referenciado): no disponible en la información proporcionada
- Dolci-Think-SFT-Clean-v2 (dataset referenciado): no disponible en la información proporcionada
- Paper o blog de Speed-2: no disponible en la información proporcionada
