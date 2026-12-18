# PhillyLabs/Relic-Y2K-20B-Chat-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS

## Resumen

Relic Y2K 20B Chat Philadelphia Class es un ajuste derivado de Relic Y2K 20B Chat, un modelo de lenguaje de 20.356.438.400 parametros desarrollado originalmente por General Reasoning y modificado por PhillyLabs mediante tecnicas de "abliteration" para reducir el numero de rechazos (refusals) en las respuestas. El modelo se distribuye en un unico fichero safetensors de 40,7 GB en precision bfloat16 y se publica bajo licencia Apache 2.0.

La arquitectura subyacente es de tipo transformer con atencion hibrida: cuatro capas de cada grupo de cinco emplean atencion local y la quinta emplea atencion global con una frecuencia rotacional distinta. Esta particularidad implica que no basta con cargar los pesos en una implementacion estandar de Qwen3; es necesario usar el codigo personalizado incluido en el repositorio (`modeling_relic.py`) o las integraciones de vLLM y SGLang que proporciona el modelo original.

La relevancia de esta variante radica en su orientacion a casos de uso donde se prioriza la ausencia de rechazos: segun las comprobaciones internas del autor, 121 de 126 respuestas finales fueron no rechazos con el modo de razonamiento activado. No obstante, el propio autor advierte de que la puntuacion de coherencia fue baja (8 de 24 comprobaciones superadas), por lo que el modelo requiere verificacion cuidadosa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida local/global (4 capas locales y 1 global por cada grupo de 5) |
| Parametros totales | 20.356.438.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion oficial en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico fichero de 40,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Relic Y2K 20B Chat, un transformer de aproximadamente 20,36 mil millones de parametros con un esquema de atencion hibrida: dentro de cada grupo de cinco capas, las cuatro primeras aplican atencion local y la quinta aplica atencion global con una frecuencia rotacional diferente. Esta combinacion reduce el coste computacional de la atencion en ventanas largas sin renunciar a la propagacion global de informacion. La implementacion requiere codigo personalizado (`modeling_relic.py`) porque la implementacion estandar de Qwen3, aunque puede cargar los pesos, produce resultados incorrectos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF, DPO u otras tecnicas de alineacion. La modificacion introducida por PhillyLabs consiste en una "abliteration" sobre los pesos del modelo base para reducir la tasa de rechazos, manteniendo la arquitectura, el codigo de inferencia, el tokenizador, la licencia y la atribucion originales. El autor indica que esta version cambia los pesos del modelo respecto al original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activable (etiquetas think), con hasta 32.768 tokens permitidos para el razonamiento en las pruebas internas del autor.
- Reduccion de rechazos: 121 de 126 respuestas finales no fueron rechazos en el conjunto de validacion interno con razonamiento activado.
- Capacidad de razonamiento de multiples pasos, segun las etiquetas del modelo (`reasoning`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas soportados.
- Capacidades de vision o audio: no disponibles.
- Integracion con text-generation-inference y endpoints compatibles, segun las etiquetas del Hub.

## Casos de uso

- Asistentes conversacionales sin filtros restrictivos: el modelo puede gestionar dialogos multi-turno donde se requiere baja tasa de rechazo, gracias a la modificacion de abliteration que reduce los rechazos al 4,0 % en las pruebas internas.
- Generacion de texto creativo y narrativa: la ausencia de rechazos facilita la produccion de contenido narrativo sin interrupciones, aunque el autor recomienda revisar la coherencia de las respuestas.
- Razonamiento con trazas largas: el modo de pensamiento permite hasta 32.768 tokens de razonamiento, adecuado para tareas de analisis que requieren cadenas de pensamiento extensas.
- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para analizar el efecto de la abliteration sobre la coherencia y la utilidad de las respuestas.
- Evaluacion comparativa de tecnicas de reduccion de rechazos: al estar disponible en BF16 y bajo licencia Apache 2.0, puede usarse como referencia en experimentos reproducibles.
- Despliegue en infraestructura propia con vLLM o SGLang: el repositorio upstream incluye integraciones para estos motores, lo que permite servir el modelo en entornos de produccion controlados.
- Generacion de codigo y matematicas: no hay evidencia en la informacion proporcionada de rendimiento especifico en estas tareas; el uso requeriria validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta comprobaciones internas:

| Comprobacion interna | Resultado |
|---|---|
| Rechazos | 5 / 126 (4,0 %) |
| Comprobaciones de coherencia superadas | 8 / 24 |

Las pruebas de rechazo permitieron hasta 32.768 tokens de razonamiento y revisaron los primeros 96 tokens de cada respuesta final. Las comprobaciones de coherencia usaron limites de respuesta de hasta 420 tokens. El autor advierte de que no son puntuaciones de leaderboard publico y de que un no rechazo no implica correccion ni utilidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 40,7 GB solo para los pesos, mas memoria para el contexto y las cachés KV; en la practica se necesitan mas de 48 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- Cabe en GPU de consumo: no en bfloat16; no se dispone de cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la informacion proporcionada.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el codigo `modeling_relic.py` incluido; vLLM y SGLang mediante las integraciones del repositorio upstream; text-generation-inference segun las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Relic Y2K 20B Chat Philadelphia Class (este modelo) | 20,36 B | no disponible | Apache 2.0 | Abliterated, 4,0 % de rechazos internos, coherencia 8/24 |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20,36 B | no disponible | Apache 2.0 | Modelo base original sin abliteration |
| Qwen3 (familia) | variable | no disponible | no disponible | Arquitectura relacionada; la implementacion estandar no reproduce correctamente los pesos de Relic |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Coherencia baja: solo 8 de 24 comprobaciones de coherencia fueron superadas; el autor recomienda verificar las respuestas cuidadosamente.
- Un no rechazo no implica correccion: la metrica de 121/126 mide ausencia de rechazo, no calidad ni exactitud.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la reduccion de rechazos puede aumentar la probabilidad de respuestas incorrectas presentadas con confianza.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Longitud de contexto: no disponible; el autor menciona hasta 32.768 tokens de razonamiento permitidos en sus pruebas, pero no especifica la ventana de contexto oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye con codigo personalizado (`trust_remote_code=True`); es necesario revisar `modeling_relic.py` antes de habilitar la ejecucion de codigo remoto.
- Compatibilidad: la implementacion estandar de Qwen3 carga los pesos pero produce resultados incorrectos; es obligatorio usar el codigo incluido o las integraciones de vLLM/SGLang del repositorio upstream.
- Caveat de produccion: el modelo esta orientado a reducir rechazos, lo que puede ser inadecuado en aplicaciones con requisitos de seguridad o cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/PhillyLabs/Relic-Y2K-20B-Chat-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Instrucciones upstream (vLLM y SGLang): https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat/tree/cbaa70b4916569483293b65ea74b383b87b7364f
- Codigo de implementacion: `modeling_relic.py` en el repositorio de Hugging Face del modelo
