# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generación de texto de pequeño tamaño (155 millones de parámetros, según indica su identificador) publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se distribuye a través de Hugging Face con la librería transformers, licencia Apache 2.0 y pipeline de text-generation, y está etiquetado únicamente para el idioma inglés. El repositorio ocupa 0,4 GB, lo que es coherente con un modelo de esta escala en precisión de 16 bits.

La model card es la plantilla automática de Hugging Face y no ha sido completada por el autor: la mayoría de secciones (arquitectura, datos de entrenamiento, hiperparámetros, evaluación) figuran como "More Information Needed". Los únicos datos técnicos declarados son los dos datasets de ajuste fino (TIGER-Lab/MathInstruct y yahma/alpaca-cleaned) y la pertenencia del modelo al llamado marco "Discrepancy Calculus" (DISC) de Convergent Intelligence, descrito en la propia card como un enfoque de teoría de la medida sobre la brecha entre la salida esperada y la observada.

El modelo resulta relevante únicamente como pieza de un portafolio experimental de modelos pequeños, no como una alternativa de producción. Con 1728 descargas y cero likes en el momento de la consulta, y sin benchmarks publicados, su interés práctico se limita a experimentación con ajuste fino ligero sobre instrucciones matemáticas y de estilo Alpaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la especifica; por tamaño y librería se asume transformer decoder-only, sin confirmar) |
| Parametros totales | 155M (según el identificador del modelo; no confirmado en la card) |
| Parametros activos | no aplica (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni variantes cuantizadas) |
| Idiomas soportados | inglés (declarado en la card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors/PyTorch vía transformers (no se detalla en la card; el repo es de 0,4 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna: la model card no indica si es un transformer decoder-only, la familia de la que deriva, el número de capas, la dimensión oculta ni la longitud de contexto. Tampoco se especifican los tokens de entrenamiento, la composición del corpus base ni si hubo fases de RLHF, DPO o SFT más allá de los dos datasets declarados.

Los únicos datos de entrenamiento mencionados son TIGER-Lab/MathInstruct (instrucciones matemáticas) y yahma/alpaca-cleaned (instrucciones generales limpias en inglés), lo que sugiere un ajuste fino supervisado sobre instrucciones más que un preentrenamiento desde cero. La card incluye una sección teórica sobre el marco "Discrepancy Calculus" (operador de discrepancia, jump sets, ghost imprinting) que describe la filosofía del autor pero no aporta detalles verificables sobre el procedimiento de entrenamiento de este checkpoint concreto.

## Capacidades

- Generación de texto en inglés a partir de instrucciones, con sesgo hacia contenido matemático y de estilo Alpaca por los datasets de ajuste.
- Respuesta a instrucciones simples de tipo pregunta-respuesta y explicaciones breves.
- Razonamiento matemático básico y resolución de problemas aritméticos sencillos (por el ajuste sobre MathInstruct), sin garantías de fiabilidad.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso estructurado.
- Sin capacidades multimodales (visión, audio) declaradas.
- Sin modo de razonamiento explícito ni etiquetas think documentadas.
- Multilingüe: no; solo inglés declarado.

## Casos de uso

- Experimentación académica con modelos pequeños: sirve como base para estudiar ajuste fino supervisado sobre instrucciones matemáticas en entornos con recursos limitados, dado su tamaño de 155M y su licencia permisiva.
- Prototipado rápido de pipelines de generación de texto: al caber en cualquier GPU consumer, permite validar plantillas de prompt y flujos de inferencia antes de migrar a modelos mayores.
- Generación de explicaciones matemáticas breves en inglés para herramientas educativas internas, siempre con revisión humana dado el riesgo de error.
- Pruebas de infraestructura de despliegue (vLLM, TGI, transformers) en CI, usando el modelo como sustituto ligero de modelos grandes para tests de integración.
- Generación de texto de relleno o sintético para pruebas de UI y maquetación en inglés.
- Fine-tuning adicional sobre dominios concretos en inglés: su licencia Apache 2.0 y tamaño permiten reentrenarlo en una sola GPU para tareas de clasificación o generación acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación completada ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,4 GB en fp16 y en torno a 0,1-0,2 GB en cuantización de 4 bits (estimación por el tamaño del repo de 0,4 GB; no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es más que suficiente; también cabe en CPU para inferencia de baja concurrencia.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque no se distribuyen variantes cuantizadas oficiales; vLLM y TGI son compatibles con arquitecturas transformer estándar, sin confirmación para este checkpoint.
- Latencia y throughput: no disponibles; a 155M de parámetros se espera una latencia de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-155M | 155M | no disponible | Apache 2.0 | Hugging Face | Sin benchmarks; card incompleta |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8K (aprox., según su card) | Apache 2.0 | Hugging Face | Con benchmarks publicados y variantes GGUF |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | Hugging Face | Multilingüe, con benchmarks y amplio ecosistema |
| TinyLlama-1.1B | 1,1B | 2K | Apache 2.0 | Hugging Face | Con benchmarks y comunidad amplia |

La comparación es orientativa: MoA-155M no publica métricas, por lo que no puede contrastarse su rendimiento real frente a estas alternativas, que sí documentan evaluación y despliegue.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información verificable sobre arquitectura, datos de preentrenamiento, hiperparámetros ni evaluación.
- Riesgo elevado de alucinación y de errores en matemáticas pese al ajuste sobre MathInstruct, por el tamaño reducido del modelo y la ausencia de evaluación.
- Sesgos no documentados: al entrenarse sobre Alpaca-cleaned y MathInstruct en inglés, hereda los sesgos de esos corpus sin que el autor los analice.
- Solo inglés: no se garantiza un comportamiento aceptable en castellano u otros idiomas.
- Longitud de contexto desconocida: no es posible planificar conversaciones multi-turno largas ni tareas de recuperación con contexto extenso.
- Sin variantes cuantizadas oficiales ni pesos GGUF publicados, lo que limita el despliegue en llama.cpp/Ollama sin conversión manual.
- La sección teórica sobre "Discrepancy Calculus" no constituye evidencia empírica del rendimiento del modelo; conviene tratarla como material promocional del autor.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor sobre idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento teórico citado (Discrepancy Calculus): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Referencia de emisiones citada en la card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
