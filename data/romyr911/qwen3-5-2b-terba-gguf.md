# RomyR911/Qwen3.5-2B-Terba-GGUF

## Resumen

Terba es un modelo de lenguaje orientado al indonesio que se distribuye como cuantización GGUF Q4_K_M de Qwen3.5-2B, empaquetada junto a un system prompt de identidad. Lo desarrolla Romy Rianata (usuario RomyR911) y su particularidad es que no incorpora pesos ajustados propios: el artefacto publicado es idéntico a la cuantización de Unsloth del modelo base Qwen/Qwen3.5-2B, con licencia Apache-2.0. La identidad "Terba" se inyecta exclusivamente mediante un mensaje de sistema contenido en `serve/identidad.txt`.

El modelo resuelve el caso de uso de inferencia local en CPU para habla indonesia, con un peso de 1,19 GB en disco y un consumo de RAM de aproximadamente 2,0 GB RSS. Sobre una máquina AMD Ryzen 7 5700G sin GPU alcanza 29,9 tok/s en decodificación y 194 tok/s en prefill a 512 tokens, lo que lo sitúa como una opción viable para despliegues de bajo coste en hardware de consumo.

Su relevancia actual es doble: por un lado demuestra un patrón de empaquetado (modelo base cuantizado más prompt de identidad más scripts de servicio) que evita el coste de un fine-tuning; por otro, documenta con mediciones propias los límites de esta aproximación, incluyendo que la identidad no reside en los pesos y que el conocimiento no se puede ampliar sin continued pretraining. El modelo base tiene 1.881.825.088 parámetros y un contexto nativo declarado de 262.144 tokens, aunque las pruebas publicadas solo llegan a 10.240.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 nativo; evaluado hasta 10.240 |
| Tipos de cuantizacion | GGUF Q4_K_M (1,28 GB el archivo, 1,19 GB en memoria) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer decoder-only de 1.881.825.088 parámetros. Terba no modifica ni reentrena estos pesos: el repositorio contiene la cuantización Q4_K_M realizada por Unsloth sobre el modelo base, y la única capa de personalización es un system prompt que define la identidad del asistente. No hay datos publicados sobre el corpus de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información corresponde a la model card de Qwen y no se reproduce en la ficha de Terba.

La innovación destacable no es arquitectónica sino metodológica: el autor documenta un protocolo de evaluación reproducible sobre IndoMMLU (1.000 preguntas, `--acak --seed 1337`) y advierte sobre el sesgo de posición de letras, con una tasa base del 8,5% para la opción E que contamina la métrica agregada. También mide el efecto de la plantilla de chat frente al prompt crudo: 5,36 puntos de diferencia bruta (p=0,000186) que se invierten tras calibrar el prior de letras, lo que indica que la plantilla no aporta conocimiento sino que desplaza el sesgo de respuesta. El autor incluye además un modo de decodificación especulativa por n-gramas (`--spec-type ngram-mod`) que alcanza 29,9 tok/s, y reporta que la decodificación especulativa con draft model empeora el rendimiento (MTP `draft-mtp` con n_max=1: 28,80 tok/s; draft de 0,8B: 15,94, 12,35 y 8,66 tok/s con n_max 3, 5 y 8), coherente con un cuello de botella de ancho de banda de memoria en CPU.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con plantilla de chat.
- Razonamiento en modo thinking: el modelo base puede emitir contenido en el canal de razonamiento, pero en el despliegue de Terba se desactiva con `-rea off` porque, de lo contrario, el campo `content` queda vacío y todos los tokens se consumen en `reasoning_content`.
- Conocimiento factual evaluado mediante IndoMMLU (0,4984 con plantilla de chat en la partición non-E).
- Identidad de asistente "Terba" cuando el cliente envía el system prompt correspondiente; sin él, el modelo responde como Qwen.
- Inferencia local en CPU sin GPU mediante llama.cpp, con soporte de `llama-server`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistente conversacional local en indonesio: el modelo puede mantener diálogos multi-turno en una máquina sin GPU, con 2,0 GB de RAM RSS y sin swap, lo que lo hace adecuado para portátiles y equipos de gama media.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local mediante llama.cpp, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles donde no se permite enviar texto a una API externa.
- Evaluación de modelos en indonesio: el repositorio incluye un protocolo reproducible sobre IndoMMLU con semilla fija y calibración de prior de letras, útil como referencia metodológica para comparar modelos pequeños en esta lengua.
- Prototipado rápido de chatbots con identidad propia: el patrón de system prompt más scripts de servicio permite lanzar un asistente con personalidad definida sin entrenar pesos, reutilizando el modelo base Apache-2.0.
- Servicio de bajo coste en CPU para tareas de generación de texto no críticas: con 26,5 tok/s end-to-end incluyendo prefill, es suficiente para respuestas conversacionales de longitud media en un único servidor.
- Base para experimentos de cuantización y despliegue: el paquete incluye flags documentados (`-rea off`, `--cache-ram 0`, `prlimit --memlock=unlimited`) que sirven como plantilla para configurar llama-server correctamente en producción.
- Educación e investigación sobre límites del prompting: el modelo ilustra de forma medible que la identidad en prompt no modifica el conocimiento del modelo, útil para formar criterio sobre qué esperar de un fine-tuning frente a un system prompt.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| IndoMMLU non-E, 1.000 preguntas, plantilla de chat | 0,4984 |
| IndoMMLU non-E, prompt crudo | 0,4448 |
| IndoMMLU non-E, tras calibracion de prior de letras (plantilla / crudo) | 0,4656 / 0,4820 |
| Azar en IndoMMLU | 0,2346 |
| Predictor constante "A" | 0,2473 |
| Decodificacion (`--spec-type ngram-mod`) | 29,9 tok/s |
| Chat end-to-end, incluyendo prefill | 26,5 tok/s |
| Prefill a 512 tokens | 194 tok/s |
| Tamano del modelo en memoria | 1,19 GB |
| RAM del servidor | 2,0 GB RSS, VmSwap 0 |

Las mediciones se realizaron en un AMD Ryzen 7 5700G (8C/16T, AVX2, sin AVX-512), 16 GB DDR4-3200 dual-channel, sin GPU, con llama.cpp commit `0a59041`, 5 hilos y configuración `-c 10240 -fa on -ctk f16 -ctv f16`. El autor señala que la partición non-E se usa porque la columna "todas" está contaminada por el sesgo de la opción E. No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el despliegue de referencia, que es CPU-only. En GPU, el peso Q4_K_M de 1,19 GB cabe holgadamente en cualquier GPU con 2 GB o más de memoria.
- RAM: aproximadamente 2,0 GB RSS para el servidor con contexto de 10.240 tokens; el autor recomienda `prlimit --memlock=unlimited` para que `-lm mmap+mlock` tenga efecto, ya que el `ulimit -l` por defecto de 8 MB permite que el kernel descarte páginas del modelo.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo documenta ejecución en CPU.
- GPU de consumo: por tamaño, cabría en cualquier GPU de consumo moderna con al menos 2 GB de VRAM, aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con los scripts `serve/terba.sh` incluidos; el tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo OpenAI, aunque no se detalla.
- Latencia y throughput: 29,9 tok/s en decodificación y 194 tok/s en prefill a 512 tokens en el hardware de referencia. El autor advierte que la velocidad está limitada por el ancho de banda de memoria de la CPU, ya que el modelo lee aproximadamente 1,19 GB por token generado.
- Nota operativa: `llama-server` presenta una fuga de aproximadamente 3 MB por petición; el autor midió 8,4 GB de VmSwap tras unas 1.000 peticiones y recomienda `--cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Terba (Qwen3.5-2B-Terba-GGUF) | 1.881.825.088 | 262.144 nativo; evaluado a 10.240 | Apache-2.0 | GGUF Q4_K_M | Identidad por system prompt; mediciones CPU propias |
| Qwen/Qwen3.5-2B | 1.881.825.088 | 262.144 nativo (segun modelo base) | Apache-2.0 | safetensors y GGUF (via Unsloth) | Modelo base sin identidad Terba; responde como Qwen |
| Sahabat-AI (Gemma2-9B con CPT) | no disponible en detalle | no disponible | no disponible | no disponible | Citado por el autor: 50.000 millones de tokens de CPT sobre Gemma2-9B para +1,2 puntos en IndoMMLU |

La comparación más directa es con el propio Qwen3.5-2B: Terba no añade pesos, por lo que sus capacidades de conocimiento son las del modelo base, y la diferencia práctica es la identidad inyectada por prompt. El autor usa Sahabat-AI como referencia externa para argumentar que el continued pretraining con 50.000 millones de tokens sobre un modelo de 9B solo aportó +1,2 puntos en IndoMMLU, lo que respalda su decisión de no reentrenar. No se dispone de datos de benchmarks de estos modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La identidad de Terba reside en el system prompt, no en los pesos: cualquier cliente que no envíe `serve/identidad.txt` como mensaje de sistema obtendrá respuestas como Qwen.
- El conocimiento no se puede ampliar sin continued pretraining; el autor lo respalda con la evidencia de Sahabat-AI (+1,2 puntos tras 50.000 millones de tokens de CPT).
- RAG no mejora el benchmark en este caso: sobre un índice de 847.408 fragmentos de Wikipedia en indonesio, el recall de recuperación fue del 15,4%, de modo que el 84,6% de las preguntas no tenían respuesta en el índice; la ablación sobre 461 preguntas non-E dio baseline 0,5076, `rag` 0,5033 y `rag-shuffled` 0,4859, sin significación estadística.
- El modo thinking debe desactivarse explícitamente (`-rea off`) en el despliegue de Terba; de lo contrario, el contenido visible queda vacío.
- Fuga de memoria conocida en `llama-server` de aproximadamente 3 MB por petición, con 8,4 GB de VmSwap medidos tras unas 1.000 peticiones; requiere `--cache-ram 0` y monitorización.
- El contexto nativo es de 262.144 tokens, pero solo se ha validado hasta 10.240; no hay evidencia publicada del comportamiento más allá de esa longitud.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación en la información disponible.
- Sesgos conocidos: el autor documenta un sesgo de posición de letras en IndoMMLU (tasa base del 8,5% para la opción E) que afecta a la interpretación de las métricas de accuracy bruta.
- Idiomas limitados a indonesio e inglés; no se documenta soporte de otras lenguas, incluido el castellano.
- Licencia Apache-2.0, que permite uso comercial, pero al derivar de Qwen3.5-2B conviene verificar los términos del modelo base y de la cuantización de Unsloth antes de un despliegue en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RomyR911/Qwen3.5-2B-Terba-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Peso cuantizado referenciado en la model card: https://huggingface.co/RomyR911/Terba/blob/main/Qwen3.5-2B-Q4_K_M.gguf
- Repositorio de scripts y system prompt: https://huggingface.co/RomyR911/Terba
- llama.cpp: https://github.com/ggml-org/llama.cpp
