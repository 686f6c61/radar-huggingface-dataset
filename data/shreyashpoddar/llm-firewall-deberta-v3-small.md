# ShreyashPoddar/llm-firewall-deberta-v3-small

## Resumen

llm-firewall-deberta-v3-small es un clasificador de texto de 142 millones de parámetros especializado en detectar intentos de prompt injection, incluida la inyección indirecta oculta en documentos que un agente lee (correos, páginas web, ficheros). Lo desarrolla ShreyashPoddar como fine-tuning de microsoft/deberta-v3-small, y su propósito es actuar como una capa defensiva adicional en pipelines de aplicaciones basadas en LLM, devolviendo una probabilidad de inyección por cada entrada.

El modelo aborda un problema concreto y creciente: los agentes que procesan contenido externo no confiable pueden ejecutar instrucciones maliciosas embebidas en ese contenido. Según la model card, el detector alcanza un F1 de 0,88 en inyección indirecta en correos (conjunto LLMail) frente a 0,57 de un modelo guard estándar de referencia, evaluado con fuentes retenidas (source-held-out) para evitar sobreajuste al origen de los datos.

Se distribuye en formato ONNX y safetensors, con licencia MIT y un tamaño de repositorio de 1,3 GB. Su ventana de entrada está limitada a 256 tokens, lo que lo sitúa como un componente ligero de filtrado previo más que como un sistema de seguridad completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small, atención disentangled) |
| Parametros totales | 141.896.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-small, un encoder transformer con atención disentangled y embeddings de posición relativos, adaptado aquí como clasificador binario de secuencias (label 1 = inyección). La cabeza de clasificación se entrena sobre la representación del token de agregación para producir una probabilidad de prompt injection.

Según la model card, el entrenamiento utiliza datos públicos de deepset, SPML y jackhhao, y la evaluación se realiza con fuentes retenidas (source-held-out), es decir, excluyendo del test los orígenes presentes en entrenamiento para medir generalización. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables de forma habitual a un clasificador de este tipo). La innovación destacable es el enfoque en inyección indirecta oculta en documentos, un vector que los guard models genéricos suelen cubrir peor.

## Capacidades

- Clasificación binaria de texto: devuelve probabilidad de prompt injection (label 1 = inyección).
- Detección de inyección directa en el prompt del usuario.
- Detección de inyección indirecta embebida en documentos que un agente procesa (correos, texto externo).
- Integración como capa defensiva previa a un LLM en pipelines de agentes.
- Exportación a ONNX para inferencia optimizada y despliegue en entornos con requisitos de latencia.
- Entrada limitada a 256 tokens por muestra.
- No soporta tool calling, generación de texto ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en agentes que leen correo: cada mensaje entrante se pasa por el detector antes de que el LLM lo procese; si la probabilidad supera un umbral, se bloquea o se marca para revisión. El F1 de 0,88 en LLMail lo hace adecuado para este escenario concreto.
- Protección de pipelines RAG: antes de insertar documentos recuperados en el contexto del modelo, se clasifican para descartar fragmentos con instrucciones inyectadas.
- Moderación de contenido generado por usuarios en aplicaciones de chat: se comprueba cada turno del usuario para detectar intentos de jailbreak o manipulación del system prompt.
- Saneamiento de contenido web scrapeado: los textos extraídos de páginas externas se clasifican antes de alimentar a un agente de navegación.
- Capa defensiva en defensa en profundidad: se combina con otras salvaguardas (filtros de salida, permisos mínimos del agente) para reducir la superficie de ataque, dado que el propio autor lo describe como una capa, no una garantía.
- Monitorización y telemetría de seguridad: se registran las puntuaciones de inyección para detectar patrones de ataque y ajustar umbrales operativos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 142M parámetros exportable a ONNX, puede ejecutarse en CPU o GPU modesta junto al LLM principal sin competir por VRAM.

## Benchmarks y rendimiento

| Benchmark | Metrica | llm-firewall-deberta-v3-small | Modelo guard estándar de referencia |
|---|---|---|---|
| Inyección indirecta en correos (LLMail) | F1 | 0,88 | 0,57 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a un clasificador de seguridad. El autor remite a la evaluación completa, gráficas y limitaciones en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,6 GB de pesos (142M parámetros); en fp16, alrededor de 0,3 GB. Con overhead de runtime, menos de 1,5 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060 en adelante. Para alto throughput, A10G o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), Transformers con safetensors, Text Embeddings Inference o servidores de clasificación tipo FastAPI. No se documentan integraciones específicas con vLLM o llama.cpp, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño y la ventana de 256 tokens, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-firewall-deberta-v3-small | 142M | 256 tokens | Detección de prompt injection (directa e indirecta) | MIT | Hugging Face (ONNX, safetensors) |
| Modelo guard estándar de referencia (mencionado en la model card) | no disponible | no disponible | Detección de prompt injection genérica | no disponible | no disponible |
| microsoft/deberta-v3-small (modelo base) | 142M | 512 tokens | Encoder generalista (NLU) | MIT | Hugging Face |

No se dispone en la información proporcionada de datos suficientes para comparar con otros detectores de prompt injection concretos (parámetros, contexto o benchmarks). El único punto de comparación cuantitativo es el modelo guard estándar citado por el autor, con F1 0,57 frente a 0,88 en LLMail.

## Limitaciones y advertencias

- El propio autor lo describe como "una capa defensiva, no una garantía": no debe ser el único mecanismo de seguridad.
- Ventana de entrada de 256 tokens: los intentos de inyección repartidos en documentos largos o fragmentados pueden quedar fuera del alcance del detector.
- Idiomas soportados no documentados: el rendimiento en castellano u otros idiomas distintos del inglés no está verificado.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario; requiere calibración de umbral según el caso de uso.
- Sesgos de los datos de entrenamiento (deepset, SPML, jackhhao): puede no generalizar a dominios o formatos de ataque no representados.
- Licencia MIT, que permite uso comercial, pero sin garantías del autor sobre robustez en producción.
- Modelo con muy pocas descargas (14) y sin likes: ecosistema de validación externa limitado; conviene reproducir la evaluación del repositorio antes de adoptarlo.
- No es un modelo generativo: no puede sustituir a un LLM ni realizar tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShreyashPoddar/llm-firewall-deberta-v3-small
- Repositorio con evaluación completa y limitaciones: https://github.com/ShreyashPoddar/llm-firewall
- Artículo del autor en LessWrong: https://www.lesswrong.com/posts/8oGjCgd5wGTihtuLk/a-small-prompt-injection-detector-that-catches-injections-1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
