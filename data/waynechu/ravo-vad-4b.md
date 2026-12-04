# waynechu/RAVO-VAD-4B

## Resumen

RAVO-VAD-4B es un checkpoint de inferencia multimodal (imagen-texto a texto) construido sobre Qwen3.5-4B mediante RAVO (Reliability-Aware Visual On-Policy Distillation) combinado con Visual Attribution Distillation (VAD). Lo desarrolla el autor independiente waynechu (Weiye Zhu y colaboradores segun la cita del paper) y resuelve el problema de transferir conocimiento perceptivo de alta resolucion desde un profesor privilegiado con evidencia regional a un estudiante que solo ve la imagen completa. Es relevante porque demuestra que la destilacion on-policy con control de fiabilidad a nivel de consulta mejora tareas de percepcion visual fina (alta resolucion, detalle, zoom) sin aumentar el coste de inferencia del estudiante.

El modelo parte de la arquitectura Qwen3.5-4B (transformer denso, vision-language) y anade un esquema de entrenamiento que verifica respuestas bajo tres condiciones visuales (privilegiada, imagen completa y corrupta) usando el mismo snapshot de parametros del estudiante, y selecciona que consultas se destilan segun las tasas de exito empiricas. Sobre las consultas admitidas se sustituye la perdida OPD estandar por el objetivo de auto-destilacion de VAD, que contrasta predicciones del profesor con evidencia presente y degradada para estimar la componente visualmente atribuible de la correccion.

El checkpoint tiene 5.174.964.736 parametros reales (repo de 10,4 GB), soporta ingles y chino, se distribuye bajo licencia Apache 2.0 y esta pensado para investigacion y despliegue en tareas de percepcion visual de alta resolucion. Su entrenamiento es corto (una epoca sobre aproximadamente 6.200 muestras Vision-OPD), lo que lo convierte en una referencia util para estudiar tecnicas de destilacion mas que en un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), base Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (sujeta tambien a la licencia de Qwen3.5-4B) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 10,4 GB |
| Metodo de entrenamiento | RAVO + VAD (on-policy distillation, self-distillation) |
| Epocas / datos | 1 epoca, ~6.200 muestras Vision-OPD |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer denso con codificador visual y proyector multimodal, orientado a tareas image-text-to-text. Sobre esa base, el entrenamiento aplica RAVO, que combina tres mecanismos. Primero, una verificacion independiente de respuestas que compara las salidas del estudiante bajo entrada privilegiada (evidencia regional), imagen completa y entrada visual corrupta, siempre con el mismo snapshot de parametros. Segundo, un refuerzo del profesor privilegiado usando recompensas verificadas para mejorar el uso de evidencia regional, junto con un gating de fiabilidad que compara las tres tasas de exito empiricas para decidir que consultas se destilan. Tercero, una ponderacion adaptativa de la supervision que escala la destilacion admitida segun el exito del profesor positivo y el RLVR del estudiante segun la variacion de su recompensa.

Sobre las consultas admitidas por el gating, se sustituye la perdida OPD estandar por el objetivo de VAD: en cada prefijo generado por el estudiante, se contrastan las predicciones del profesor bajo vistas con evidencia presente y degradada para estimar la componente visualmente atribuible de la correccion, y se reconstruye un objetivo de aprendizaje a nivel de token alrededor de la distribucion actual del estudiante. El resto de componentes (gating, refuerzo del profesor, RLVR y pesos adaptativos) mantiene su configuracion original. El entrenamiento es de una sola epoca sobre aproximadamente 6.200 muestras Vision-OPD y la evaluacion usa el checkpoint del paso final.

## Capacidades

- Generacion de texto e imagen-texto a texto en un modelo multimodal denso de ~5,2 mil millones de parametros.
- Percepcion visual de alta resolucion y detalle fino (benchmarks V*, ZoomBench, HR-Bench 4K/8K), que es el objetivo central del entrenamiento.
- Razonamiento visual sobre regiones concretas de la imagen, reforzado mediante evidencia regional privilegiada durante el entrenamiento.
- Soporte bilingue en ingles y chino, incluyendo evaluacion especifica en MME-RealWorld EN y CN.
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue via API.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Analisis de documentos e imagenes de alta resolucion: el modelo esta entrenado para rendir en HR-Bench 4K y 8K, por lo que es adecuado para extraer informacion de capturas, planos o documentos escaneados donde el detalle importa.
- Inspeccion visual de detalle y zoom: con resultados en ZoomBench y V* Bench, sirve para tareas de descripcion de objetos pequenos, lectura de etiquetas o identificacion de elementos en imagenes densas.
- Asistencia multimodal bilingue EN/ZH: util para productos que atienden a usuarios en ingles y chino sobre imagenes (soporte tecnico con capturas, moderacion de contenido visual).
- Investigacion en destilacion on-policy: el checkpoint es una referencia reproducible para estudiar RAVO y VAD sobre un modelo base abierto, comparando gating de fiabilidad y auto-destilacion a nivel de token.
- Evaluacion comparativa de percepcion visual: sirve como baseline de 4B en suites como MME-RealWorld, V* Bench o HR-Bench para medir el efecto de tecnicas de destilacion.
- Prototipado de pipelines image-text-to-text: al ser compatible con transformers y endpoints, se puede integrar rapidamente en demos y pruebas de concepto de vision-lenguaje.
- Fine-tuning posterior: con licencia Apache 2.0 y pesos safetensors, es una base para ajustes especificos de dominio en tareas visuales de alta resolucion.

## Benchmarks y rendimiento

Evaluacion con entrada de imagen completa del estudiante, coincidencia determinista de respuestas y un juez fijo Qwen3.8-27B para respuestas no resueltas.

| Benchmark | Precision |
|---|---|
| V* Bench | 94,24 |
| ZoomBench | 61,18 |
| HR-Bench 4K | 86,50 |
| HR-Bench 8K | 83,00 |
| MME-RealWorld EN | 72,75 |
| MME-RealWorld CN | 72,73 |
| Media no ponderada | 78,40 |

No se han publicado en la informacion disponible resultados de benchmarks de texto puro (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB.
- Cuantizacion a 8 bits: en torno a 5-6 GB de pesos; a 4 bits: en torno a 3 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 (16-24 GB) para fp16 ajustado o 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantizacion (sujeto a soporte del codificador visual).
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan documentados por el autor para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAVO-VAD-4B | 5,17 B | no disponible | Destilacion visual on-policy (RAVO+VAD) sobre Qwen3.5-4B | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | Vision-language generalista | Apache 2.0 (segun enlace del autor) | Hugging Face |
| Alternativas de ~4-5B vision-language | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Entrenamiento muy corto (1 epoca, ~6.200 muestras): el modelo esta especializado en percepcion visual de alta resolucion y puede degradarse en tareas generales de texto o razonamiento no visual.
- Solo dos idiomas declarados (en, zh); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos vision-language, especialmente en imagenes ambiguas o de baja calidad; la evaluacion usa un juez externo (Qwen3.8-27B), lo que introduce dependencia de ese modelo en las metricas.
- Longitud de contexto y soporte de cuantizacion no documentados por el autor; verificar antes de usarlo en produccion con contextos largos.
- La licencia Apache 2.0 del checkpoint obliga tambien a cumplir la licencia del modelo base Qwen3.5-4B.
- No se documentan salvaguardas, filtros de contenido ni evaluaciones de sesgo; el uso comercial requiere auditoria propia.
- El repositorio tiene muy poca traccion (12 descargas, 0 likes) y fue creado recientemente, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waynechu/RAVO-VAD-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Repositorio GitHub RAVO: https://github.com/waynechu1021/RAVO
- Paper RAVO (arXiv:2612.00724): https://arxiv.org/abs/2612.00724
- Paper VAD (arXiv:2607.28590): https://arxiv.org/abs/2607.28590
