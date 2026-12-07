# yeasah/Ornith-1.5-9B-exl3

## Resumen

Ornith-1.5-9B-exl3 es una colección de cuantizaciones EXL3 del modelo base ornith-ai/Ornith-1.5-9B, un transformer de 9.000 millones de parámetros orientado a generación de texto. La publica el usuario yeasah y no se trata de un modelo entrenado desde cero, sino de una conversión de pesos en formato EXL3 (ExLlamaV3) con distintos regímenes de bits por peso (BPW), desde 3,00 hasta 6,00 BPW, además de los pesos base sin cuantizar de 17,98 GiB.

El interés de esta ficha está en la cuantización en sí: el autor aplica una asignación de bits por tensor basada en la sensibilidad medida del modelo sobre sus propias respuestas, calibración sobre documentos, salidas de herramientas, código y diffs, y redondeo con LDLQ de dos lados con factor de Fisher del lado de salida (tras YAQA). El resultado es que, a igual tamaño total, la distribución de bits no es uniforme y se preserva mejor la memoria factual del modelo original.

La relevancia práctica es doble: por un lado, permite ejecutar un modelo de 9B en GPUs de consumo con pérdidas de perplejidad medidas (+0,11 % a 6,00 BPW, +5,23 % a 3,00 BPW); por otro, incluye un `generation_config.json` con los parámetros de muestreo recomendados por el modelo base, que su repositorio original no incluía. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ornith-ai/Ornith-1.5-9B); cuantización EXL3 |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,00, 3,50, 4,00, 5,00 y 6,00 BPW; pesos base en 17,98 GiB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 (checkpoint cuantizado); pesos base del modelo original en formato no especificado |
| Tamano del repo | 61,1 GB (incluye todas las revisiones) |
| Tamano en disco por revision | 3,00 BPW: 4,47 GiB; 3,50 BPW: 4,87 GiB; 4,00 BPW: 5,39 GiB; 5,00 BPW: 6,32 GiB; 6,00 BPW: 7,12 GiB |
| VRAM en vLLM por revision | 3,00 BPW: 3,02 GiB; 3,50 BPW: 3,43 GiB; 4,00 BPW: 3,95 GiB; 5,00 BPW: 4,75 GiB; 6,00 BPW: 5,56 GiB |
| Commit del modelo base | 489cb97981b8654bcfcf30ce1f94ed1b62e07b53 |
| Libreria | transformers; exllamav3 (>= 1.6.4 por la cuantización del token embedding) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 9B parámetros del que esta ficha solo cubre la cuantización; no se dispone de información sobre su arquitectura interna, composición del dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO. Lo que sí documenta el autor de la cuantización es el procedimiento de conversión: la asignación de bits se hace por tensor, a partir de la sensibilidad medida del modelo sobre sus propias respuestas, manteniendo el mismo tamaño total que una asignación uniforme de bits.

La calibración es amplia y orientada a uso agéntico: documentos y salidas de herramientas dentro de conversaciones, código y diffs, y las propias respuestas del modelo, en lugar de texto web exclusivamente. El redondeo usa LDLQ de dos lados con factor de Fisher del lado de la salida (tras YAQA), lo que afecta solo a cómo se redondean los valores, no al tamaño ni al formato. El token embedding también está cuantizado, lo que exige exllamav3 1.6.4 o superior. Las evaluaciones se midieron con trabajo agéntico y de código como caso de uso principal.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base.
- Trabajo agéntico y de código: la cuantización se calibra y se evalúa específicamente con documentos, salidas de herramientas, código y diffs.
- Memoria factual en preguntas cerradas: se documenta la retención de hechos del modelo original (81,8 % a 3,00 BPW hasta 98,0 % a 6,00 BPW).
- Compatibilidad con servidores que respetan `generation_config.json` (vLLM, TabbyAPI) para aplicar los parámetros de muestreo documentados del modelo base.
- Tool calling, function calling, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada para esta cuantización.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: la revisión de 4,00 BPW ocupa 3,95 GiB de VRAM en vLLM, por lo que cabe en tarjetas de 8 GB o incluso 6 GB junto con espacio para KV cache, con una pérdida de perplejidad del +1,80 %.
- Asistentes de código en local: la calibración incluye código y diffs, y la evaluación se orienta a trabajo de programación, lo que lo hace adecuado para autocompletado y revisión de parches en entornos sin conexión.
- Pipelines agénticos con salidas de herramientas: la calibración sobre documentos y tool output reduce la deriva en conversaciones donde el modelo lee resultados de funciones.
- Servidores de inferencia con vLLM: la integración mediante vllm-exl3-plugin permite servir el modelo con pesos EXL3 y aprovechar el `generation_config.json` incluido para fijar temperatura, top_p y top_k por defecto.
- Evaluación comparativa de cuantizaciones: las métricas publicadas (KLD excedente, delta de perplejidad, retención de hechos, errores confiados) permiten elegir el régimen de BPW según el presupuesto de VRAM y la tolerancia a errores.
- Despliegue con ExLlamaV3 y TabbyAPI: la revisión de 6,00 BPW (5,56 GiB en vLLM, 7,12 GiB en disco) ofrece un +0,11 % de perplejidad y 98,0 % de retención de hechos, adecuada para entornos donde la fidelidad al modelo original es prioritaria.
- Sustitución de cuantizaciones GGUF en flujos existentes: el autor compara directamente con bartowski/Ornith-1.5-9B-GGUF en los mismos ejes de tamaño y KLD, lo que facilita migrar si el stack ya soporta EXL3.

## Benchmarks y rendimiento

| BPW | Tamano en disco | VRAM (vLLM) | KLD excedente | Delta de perplejidad | Hechos retenidos | Errores confiados |
|---|---|---|---|---|---|---|
| 3,00 | 4,47 GiB | 3,02 GiB | 0,0470 | +5,23 % | 81,8 % | 3,46 % |
| 3,50 | 4,87 GiB | 3,43 GiB | 0,0278 | +2,95 % | 87,8 % | 2,36 % |
| 4,00 | 5,39 GiB | 3,95 GiB | 0,0163 | +1,80 % | 91,2 % | 1,42 % |
| 5,00 | 6,32 GiB | 4,75 GiB | 0,0053 | +0,51 % | 95,9 % | 0,35 % |
| 6,00 | 7,12 GiB | 5,56 GiB | 0,0018 | +0,11 % | 98,0 % | 0,04 % |
| Base (sin cuantizar) | 17,98 GiB | no disponible | 0 (referencia) | 0 % | 100 % (referencia) | no disponible |

Las métricas de retención de hechos provienen de 2544 preguntas cerradas que el modelo sin cuantizar responde correctamente, puntuadas token a token. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (vLLM con vllm-exl3-plugin): entre 3,02 GiB (3,00 BPW) y 5,56 GiB (6,00 BPW) solo para pesos; hay que añadir espacio para KV cache. El tamaño en disco es mayor que la VRAM consumida porque la tabla de embeddings de entrada reside en memoria host por defecto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las revisiones bajas; A100, H100 o RTX 4090 para servir varias instancias o contextos largos.
- Cabe en GPU de consumo: sí, desde 3,00 BPW en tarjetas de 6 GB y con holgura a partir de 4,00 BPW en tarjetas de 8 GB.
- Opciones de despliegue: exllamav3 (>= 1.6.4) y vLLM mediante vllm-exl3-plugin; TabbyAPI respeta el `generation_config.json` incluido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| yeasah/Ornith-1.5-9B-exl3 (esta ficha) | 9B | no disponible | EXL3 3,00-6,00 BPW | MIT | Calibración agéntica y de código; KLD y retención de hechos publicados |
| bartowski/Ornith-1.5-9B-GGUF | 9B | no disponible | GGUF | MIT (heredada) | Misma base, cuantización GGUF; comparado por el autor en los mismos ejes de tamaño y KLD |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | Pesos sin cuantizar (17,98 GiB) | MIT | Modelo de referencia; sin `generation_config.json` en el repositorio original |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de tarea entre estas variantes; la comparación disponible se limita a métricas de fidelidad de cuantización.

## Limitaciones y advertencias

- La pérdida de fidelidad no es uniforme: el modelo cuantizado retiene lo que el original sabía con seguridad y pierde más lo que apenas conocía; a 3,00 BPW se pierde un 18,2 % de los hechos correctos y un 3,46 % de las respuestas son errores confiados (al menos 70 % de probabilidad en un token incorrecto).
- El KLD excedente no detecta por sí solo la pérdida de corrección factual; hay que consultar también la métrica de retención de hechos y de errores confiados.
- Las diferencias de uno o dos puntos entre revisiones consecutivas de BPW tienen poca significación estadística según el propio autor.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni capacidades de tool calling del modelo base en la documentación disponible.
- La licencia MIT se hereda del modelo base; conviene verificar el archivo LICENSE del repositorio original antes de uso comercial.
- Requiere exllamav3 1.6.4 o superior por la cuantización del token embedding; versiones anteriores no cargarán correctamente los pesos.
- El repositorio completo ocupa 61,1 GB porque incluye todas las revisiones; descargar solo la revisión de BPW deseada.
- El `generation_config.json` añadido fija temperatura 1,0, top_p 0,95, top_k 20, min_p 0,0, presence_penalty 1,5 y repetition_penalty 1,0; los clientes que envían sus propios parámetros de muestreo no se ven afectados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Commit del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Plugin vLLM para EXL3: https://github.com/yeasah/vllm-exl3-plugin
- Cuantización GGUF comparable: https://huggingface.co/bartowski/Ornith-1.5-9B-GGUF
- Documentación técnica de la cuantización: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3/blob/main/TECHNICAL.md
- Revisión 3,00 BPW: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3/tree/3.00bpw-H5
- Revisión 3,50 BPW: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3/tree/3.50bpw-H5
- Revisión 4,00 BPW: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3/tree/4.00bpw
- Revisión 5,00 BPW: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3/tree/5.00bpw
- Revisión 6,00 BPW: https://huggingface.co/yeasah/Ornith-1.5-9B-exl3/tree/6.00bpw
