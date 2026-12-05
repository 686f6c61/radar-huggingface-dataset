# tartuNLP/Llama-3.1-EstLLM-70B-Reward-TehisaruBaromeeter

## Resumen

Llama-3.1-EstLLM-70B-Reward-TehisaruBaromeeter es un modelo de recompensa (reward model) desarrollado por el grupo de investigación tartuNLP de la Universidad de Tartu. Se construye mediante ajuste fino supervisado a partir del checkpoint instructivo tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826, que a su vez deriva de la familia Llama 3.1 de Meta con preentrenamiento continuado y postentrenamiento específico para estonio. Su propósito es modelar preferencias humanas: dada una conversación en formato de mensajes, devuelve un valor escalar para la última respuesta del asistente, donde valores más altos indican mayor preferencia.

El modelo resuelve un problema concreto: permitir el ranking automático de respuestas generadas por asistentes conversacionales en estonio, algo crítico para construir sistemas de evaluación, filtrado de datos y optimización por preferencias (RLHF/DPO) en una lengua de bajos recursos como el estonio. Se entrena sobre una combinación de datos de crowdsourcing recogidos en la plataforma Tehisaru Baromeeter y el dataset HelpSteer3 de NVIDIA.

Con 69.503.041.536 parámetros (aproximadamente 70B), es un modelo denso de gran tamaño orientado a clasificación de texto (regresión escalar), no a generación. Su relevancia actual radica en la escasez de reward models de alta calidad para lenguas no inglesas y en la creciente demanda de evaluadores automáticos alineados con preferencias humanas locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificación de secuencia (num_labels=1) |
| Parámetros totales | 69.503.041.536 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1, típicamente 128K, pero no confirmada en la información) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | estonio (et), inglés (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1, un transformer decoder-only denso con atención causal estándar, y sustituye la cabeza de lenguaje por una cabeza de clasificación de secuencia con una única salida escalar. El checkpoint base es el modelo instructivo EstLLM 70B, resultado de preentrenamiento continuado y postentrenamiento sobre Llama 3.1 para reforzar capacidades en estonio. Sobre esa base se realiza un ajuste fino supervisado para la tarea de recompensa.

Los datos de entrenamiento combinan preferencias recogidas mediante crowdsourcing en la plataforma Tehisaru Baromeeter (evaluaciones humanas de respuestas de asistentes en estonio) con el dataset HelpSteer3 de NVIDIA, que aporta pares de respuestas anotadas con criterios de calidad. El modelo aprende a asignar un escalar mayor a la respuesta preferida dentro de una conversación, lo que permite ordenar múltiples respuestas a un mismo contexto. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron técnicas de RL adicionales; la model card lo describe como ajuste fino desde el checkpoint instructivo.

## Capacidades

- Puntuación de recompensa: devuelve un valor escalar para la última respuesta del asistente en una lista de mensajes, permitiendo ranking entre respuestas alternativas.
- Evaluación de preferencias humanas: modela preferencias recogidas en estonio e inglés, útil como evaluador automático.
- Clasificación de texto conversacional: procesa conversaciones multi-turno en formato de chat mediante la plantilla de chat del tokenizador.
- Soporte bilingüe: entrenado y orientado a estonio e inglés.
- Integración con transformers: carga mediante AutoModelForSequenceClassification con num_labels=1 y soporte de FlashAttention 2.
- No es un modelo generativo: no produce texto, solo puntuaciones; no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.

## Casos de uso

- Ranking de respuestas de asistentes conversacionales en estonio: dado un mismo contexto de usuario y varias respuestas candidatas generadas por un LLM, el modelo puntúa cada una y permite seleccionar la mejor, lo que es directamente aplicable a sistemas de producción que sirven a usuarios estonios.
- Filtrado de datos para ajuste por preferencias (RLHF/DPO): las puntuaciones del reward model pueden usarse para construir pares elegido/rechazado a partir de grandes volúmenes de respuestas generadas, reduciendo la necesidad de anotación humana.
- Evaluación automática de calidad en pipelines de investigación: sustituye o complementa evaluaciones humanas costosas al comparar versiones de un modelo generativo en estonio, midiendo si las nuevas respuestas son preferidas según el reward model.
- Control de calidad en despliegues de atención al cliente: puntuar respuestas antes de enviarlas al usuario y derivar a revisión humana las que obtengan puntuaciones bajas, usando el escalar como señal de confianza.
- Selección de datos para preentrenamiento o instrucción: puntuar respuestas sintéticas y descartar las de baja preferencia antes de incorporarlas a un corpus de entrenamiento en estonio.
- Investigación en alineación para lenguas de bajos recursos: servir como referencia para estudiar cómo se transfieren preferencias humanas entre inglés y estonio, comparando las puntuaciones con anotaciones locales de la plataforma Tehisaru Baromeeter.
- Construcción de benchmarks de preferencia: generar clasificaciones automáticas sobre conjuntos de evaluación en estonio donde no existen métricas de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 139 GB solo para pesos, más overhead de activaciones y caché KV; se requieren múltiples GPUs.
- VRAM estimada en cuantización de 8 bits: alrededor de 70 GB, viable en una GPU de 80 GB (A100/H100) con margen limitado.
- VRAM estimada en cuantización de 4 bits: alrededor de 35-40 GB, viable en una RTX 6000 Ada (48 GB) o A100 40 GB ajustada; no cabe en GPUs consumer de 24 GB sin offloading.
- GPU recomendadas: A100 80 GB, H100 80 GB, múltiples RTX 4090 (24 GB) con tensor parallelism u offloading.
- No cabe en una única GPU consumer estándar (RTX 4090, 3090) en precisión completa; requiere cuantización agresiva y offloading.
- Opciones de despliegue: transformers con device_map="auto" y FlashAttention 2 (soporte oficial en la model card); text-embeddings-inference según los tags del repositorio; vLLM y TGI no confirmados explícitamente para esta tarea de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Tipo |
|---|---|---|---|---|---|
| Llama-3.1-EstLLM-70B-Reward-TehisaruBaromeeter | 69,5B | no disponible | et, en | llama3.1 | Reward model denso |
| Modelos reward de la familia Llama 3.1 (p. ej. variantes comunitarias) | ~8B / 70B | hasta 128K | principalmente en | llama3.1 | Reward model |
| HelpSteer3-based reward models (NVIDIA y derivados) | variable | no disponible | en | variable | Reward model |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a características estructurales. La principal diferencia frente a alternativas es su especialización en estonio mediante el checkpoint EstLLM, algo que los reward models genéricos en inglés no cubren.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con datos de crowdsourcing de una plataforma concreta y con HelpSteer3 (predominantemente inglés), puede heredar sesgos de anotadores y desequilibrios entre ambos idiomas.
- Riesgo de alucinación: aunque no genera texto, sus puntuaciones pueden ser poco fiables en dominios alejados de los datos de entrenamiento, produciendo rankings incorrectos sin señal de incertidumbre.
- Limitaciones de contexto e idioma: está orientado a estonio e inglés; su comportamiento en otras lenguas no está validado. La longitud máxima de contexto efectiva no se especifica.
- Restricciones de licencia: licencia llama3.1 (Llama 3.1 Community License), que impone condiciones de uso comercial, atribución y restricciones para entidades con más de 700 millones de usuarios mensuales; revisar los términos antes de uso en producción.
- Uso en producción: es un modelo de 70B con requisitos de hardware elevados; el coste de inferencia puede ser prohibitivo para evaluación a gran escala sin cuantización.
- Naturaleza del modelo: no es un modelo generativo ni un asistente; usarlo fuera de la tarea de puntuación de respuestas producirá resultados sin sentido.
- Fecha de creación del repositorio (2026-11-11) y referencia arXiv (2603.02041): verificar la vigencia y disponibilidad de los artefactos asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Reward-TehisaruBaromeeter
- Modelo base: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Plataforma Tehisaru Baromeeter: https://baromeeter.tartunlp.ai/
- Paper EstLLM (arXiv): https://arxiv.org/abs/2603.02041
