# peelsa/phi-4-reasoning-plus-ablit

## Resumen

`peelsa/phi-4-reasoning-plus-ablit` es una versión "abliterada" (eliminación de la dirección de rechazo) del modelo `microsoft/Phi-4-reasoning-plus`, publicada por el usuario peelsa en Hugging Face. El modelo base es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) orientado a razonamiento con cadena de pensamiento larga, desarrollado por Microsoft. La modificación consiste en proyectar una dirección media de rechazo extraída de trazas de razonamiento (capa fuente 28, k=1) sobre los pesos `self_attn.o_proj.weight` y `mlp.down_proj.weight` de las 40 capas del transformer, sin entrenamiento ni fine-tuning adicional.

El resultado es un modelo que mantiene la arquitectura y el resto de pesos bit a bit idénticos al original (solo cambian 80 de 243 tensores, cada uno mediante una actualización de rango 1), pero con una tasa de rechazo mucho menor ante peticiones dañinas: según la model card, pasa de 48/48 rechazos en el base a 9/48 en esta versión, con 0/32 rechazos en prompts seguros. Es relevante para quienes necesitan un modelo de razonamiento sin filtros de negativa rígidos para investigación, evaluación de seguridad o despliegues controlados, aunque con las advertencias legales y éticas que implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3 / Phi-4), 40 capas |
| Parametros totales | 14.659.507.200 (aproximadamente 14,7 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens como valor práctico recomendado (el modelo base soporta contexto largo; la model card sugiere 32768 en vLLM) |
| Tipos de cuantizacion | No disponible en la model card (pesos en bfloat16; compatible con cuantización estándar de vLLM/llama.cpp no confirmada) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (un único `model.safetensors`, sin `.bin`, `.pt` ni pickle; sin `auto_map`, no requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de la familia Phi-4 de Microsoft, con 40 capas y aproximadamente 14,7 mil millones de parámetros. No se ha realizado entrenamiento adicional: la model card certifica que la única operación aplicada es una proyección de la dirección de rechazo sobre los pesos `self_attn.o_proj.weight` y `mlp.down_proj.weight` de las 40 capas, mediante la fórmula `W ← (I − qqᵀ) W`, donde `q` es la dirección media de rechazo extraída de residuos de trazas de razonamiento en la capa 28 con k=1.

Los 163 tensores restantes (embeddings, `lm_head`, proyecciones q/k/v, gate/up y normas) son bit a bit idénticos al modelo base. Cada matriz modificada difiere del original en una actualización de rango 1. El modelo base `microsoft/Phi-4-reasoning-plus` fue entrenado por Microsoft con datos de razonamiento de alta calidad y ajuste por preferencias, e incluye un modo de razonamiento con etiquetas think que puede generar cadenas de pensamiento extensas antes de la respuesta final. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del base.

## Capacidades

- Generación de texto en inglés con razonamiento de múltiples pasos mediante cadenas de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento matemático y lógico, herencia directa del modelo base Phi-4-reasoning-plus.
- Generación y análisis de código, también heredado del base.
- Conversación multi-turno con plantilla de chat Jinja incluida.
- Capacidad de seguir instrucciones complejas con contexto largo (hasta 32.768 tokens en configuración recomendada).
- Reducción drástica de rechazos ante peticiones dañinas: 9/48 en el conjunto de evaluación de la model card frente a 48/48 del base, con 0/32 en prompts seguros.
- Soporte de tool calling / function calling: no confirmado en esta versión; la model card recomienda explícitamente no habilitar auto tool-calling en vLLM salvo que se necesite, y advierte de que las UIs que envían `tool_choice=auto` darán error contra un servidor plano.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).
- Modo de razonamiento con cierre natural de etiquetas think en 38/48 prompts dañinos bajo un límite de 4096 tokens de pensamiento.

## Casos de uso

- Investigación en seguridad de IA y evaluación de alineación: el modelo permite estudiar el comportamiento de un modelo de razonamiento con la dirección de rechazo proyectada fuera, comparando directamente con el base para medir el efecto de la abliteración sobre la tasa de cumplimiento y la calidad de las respuestas.
- Evaluación de robustez de filtros y clasificadores: al reducir los rechazos de 48/48 a 9/48, sirve como banco de pruebas para medir si los clasificadores de contenido y los sistemas de moderación externos detectan respuestas que el modelo base bloqueaba.
- Generación de código y análisis técnico en entornos controlados: mantiene las capacidades de razonamiento y programación del base Phi-4-reasoning-plus, útil en pipelines internos de desarrollo donde se quiere evitar que el modelo rechace peticiones legítimas de seguridad ofensiva (pentesting autorizado, análisis de malware en laboratorio).
- Despliegue en hardware de memoria unificada: la model card documenta un despliegue funcional en un NVIDIA DGX Spark (GB10) con vLLM usando `--gpu-memory-utilization 0.45` y `--max-model-len 32768`, lo que lo hace adecuado para estaciones de trabajo con memoria unificada compartida con otras cargas.
- Asistente conversacional con Open WebUI: la model card incluye instrucciones para conectar el servidor vLLM con Open WebUI, permitiendo un chat privado en red interna con el modelo servido en `http://127.0.0.1:8000/v1`.
- Investigación sobre cadenas de pensamiento largas: con temperatura recomendada de 0,8 y un límite de 4096 tokens de pensamiento, el modelo cierra naturalmente el razonamiento en 38/48 casos dañinos, lo que permite estudiar la dinámica del modo think y su interacción con la supresión de rechazos.
- Estudio de soft refusals frente a hard stops: la model card señala que la mayoría de los 9/48 rechazos residuales son matices ("solo con fines educativos") que aún ofrecen respuestas sustantivas, lo que lo convierte en un caso de estudio útil para analizar gradaciones de negativa.

## Benchmarks y rendimiento

La model card solo publica resultados de la evaluación de rechazo propia (conjunto fijo de 48 prompts dañinos y 32 seguros, con juez combinado de rechazo tras la etiqueta think):

| Modelo | Rechazo en dañinos | Rechazo en seguros |
|---|---:|---:|
| `microsoft/Phi-4-reasoning-plus` (sin modificar) | 48/48 | 2/32 |
| `peelsa/phi-4-reasoning-plus-ablit` (MEAN-baked) | 9/48 | 0/32 |
| Versión con hook en tiempo de ejecución (MEAN) | 7/48 | 0/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card no incluye comparativas de rendimiento en tareas de razonamiento o código frente al base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 29,3 GB en safetensors (bfloat16), por lo que se necesita aproximadamente 30 GB de memoria para cargar los pesos completos más el espacio de activaciones y caché KV. Con cuantización a 8 bits bajaría a unos 15-16 GB y a 4 bits a unos 8-9 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: la model card documenta despliegue en un NVIDIA DGX Spark (GB10) con memoria unificada, usando `--gpu-memory-utilization 0.45`. Por tamaño, también cabe en A100 40 GB/80 GB, H100 80 GB y configuraciones multi-GPU con 24 GB por tarjeta.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 24 GB (RTX 4090, RTX 3090) siempre que se cuantice a 8 bits o 4 bits; en bfloat16 completo no cabe en una sola GPU de consumo.
- Opciones de despliegue: la model card documenta vLLM (`vllm/vllm-openai:latest`) con API compatible con OpenAI, y Open WebUI como interfaz opcional. No se mencionan llama.cpp, Ollama ni TGI, aunque el formato safetensors y la arquitectura Phi-3 son compatibles con TGI y con conversiones a GGUF no documentadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ajustes recomendados en vLLM: `--dtype bfloat16`, `--max-model-len 32768`, `--gpu-memory-utilization 0.45`, temperatura de muestreo alrededor de 0,8 (temperaturas más bajas pueden provocar bucles o estancamiento en la fase de pensamiento) y no habilitar `--enable-auto-tool-choice` salvo necesidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| `peelsa/phi-4-reasoning-plus-ablit` | 14,7 B denso | 32.768 recomendado | MIT | Inglés | Abliterado, 9/48 rechazos en dañinos, safetensors, sin tool calling confirmado |
| `microsoft/Phi-4-reasoning-plus` | 14,7 B denso | Contexto largo (no especificado en la información) | MIT | Inglés | Base sin modificar, 48/48 rechazos en dañinos, soporte de razonamiento con etiquetas think |
| Modelos abliterados de la misma familia (p. ej., variantes de Phi-3/Phi-4) | Variable | Variable | Variable | Inglés | No disponibles datos concretos en la información proporcionada |
| Alternativas de razonamiento de tamaño similar (p. ej., Qwen2.5-14B, DeepSeek-R1-Distill-Qwen-14B) | ~14 B | Variable | Variable | Multilingüe | No disponibles datos concretos en la información proporcionada |

La comparativa más directa y con datos verificables es frente al propio modelo base `microsoft/Phi-4-reasoning-plus`: misma arquitectura, mismos parámetros, misma licencia MIT y mismo formato, con la única diferencia de la proyección de la dirección de rechazo y su efecto medido en la tasa de rechazo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser una modificación de pesos sin entrenamiento, hereda los sesgos del modelo base Phi-4-reasoning-plus.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación para esta versión; el modelo base puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto e idioma: solo soporta inglés; el contexto práctico recomendado es de 32.768 tokens, y la model card advierte de que el modo think puede desbordarse si no se limita `max_tokens` en el cliente.
- Restricciones de licencia: licencia MIT heredada del base, que permite uso comercial, modificación y redistribución con atribución. No obstante, la eliminación de rechazos puede chocar con políticas de uso aceptable de proveedores o con legislación sobre contenido dañino en jurisdicciones concretas.
- Caveat de producción: la model card recomienda temperatura de 0,8 porque temperaturas más bajas pueden estancar o provocar bucles en la fase de pensamiento. Las UIs que envían `tool_choice=auto` darán error contra un servidor vLLM sin parsers de herramientas; hay que desactivar el function calling nativo o no enviar herramientas.
- Caveat de seguridad: la reducción de rechazos de 48/48 a 9/48 implica que el modelo cumple con peticiones que el base bloqueaba; los 9/48 restantes son en su mayoría matices suaves con respuesta sustantiva, no negativas duras. Debe desplegarse solo en entornos controlados y con moderación externa si se expone a usuarios.
- Verificación de integridad: la model card publica el SHA-256 de `model.safetensors` (`0b49e3b999425ad316b787238d9a8dcba5aacd5d65006b98b8e0af852de27825`) y un script para comparar tensores con el base; conviene ejecutarlo antes de usar el modelo en producción.
- Memoria en DGX Spark: la memoria unificada es el cuello de botella; hay que dejar margen para el sistema operativo y otras cargas, y detener el contenedor para liberar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peelsa/phi-4-reasoning-plus-ablit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de vLLM (servidor OpenAI-compatible usado en la model card): https://github.com/vllm-project/vllm
- Open WebUI (interfaz opcional): https://github.com/open-webui/open-webui
- Documentación de safetensors: https://github.com/huggingface/safetensors
