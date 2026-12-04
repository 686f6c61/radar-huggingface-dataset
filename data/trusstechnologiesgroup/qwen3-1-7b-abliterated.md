# TrussTechnologiesGroup/Qwen3-1.7B-Abliterated

## Resumen

Qwen3-1.7B-Abliterated es una versión modificada del modelo Qwen3-1.7B de Alibaba Qwen, publicada por TrussTechnologiesGroup. La modificación aplicada es una "abliteración": una técnica de intervención sobre los pesos que identifica la dirección de activación asociada al rechazo de peticiones y la elimina mediante ortogonalización en las proyecciones de atención y MLP. El objetivo es eliminar el comportamiento de rechazo del modelo base sin reentrenar, conservando el resto de capacidades generales.

El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), con soporte de modo de razonamiento mediante etiquetas think y una ventana de contexto nativa de 32.768 tokens extensible hasta 131.072. Esta derivada mantiene la licencia Apache 2.0 del original y se distribuye principalmente en formato GGUF cuantizado, lo que la hace desplegable en hardware de consumo.

Su relevancia es doble: por un lado, ofrece un modelo pequeño y ligero con comportamiento de rechazo reducido para tareas donde las negativas del modelo base resultan un obstáculo (investigación sobre alineación, generación creativa sin restricciones, evaluación de salvaguardas); por otro, sirve como caso de estudio de la técnica de abliteración aplicada a un modelo de la familia Qwen3, con los compromisos de calidad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; extensible a 131.072 (no confirmado en esta derivada) |
| Tipos de cuantizacion | GGUF (Q8_0 mencionado en la model card); otras variantes GGUF no detalladas |
| Idiomas soportados | en (segun la model card; el modelo base Qwen3 es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB); pesos safetensors del modelo base disponibles en el repositorio original |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer decoder-only denso con atención por grupos de consultas (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba Qwen con un corpus multilingüe a gran escala y posteriormente alineado mediante instrucción y preferencias; incorpora un modo de razonamiento que se activa con etiquetas think y que el modelo puede alternar con respuestas directas.

La modificación de esta derivada no implica entrenamiento adicional. El autor identificó la dirección de rechazo contrastando las activaciones del modelo sobre 300 prompts dañinos frente a 300 prompts inocuos, y después ortogonalizó esa dirección en todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down) y en la cabeza de lenguaje (lm_head), aplicándolo sobre 18 capas seleccionadas automáticamente por presentar un tamaño de efecto |d de Cohen| >= 5,0. Al no haber fine-tuning posterior, el modelo conserva el estilo de respuesta y las capacidades del base, pero la intervención puede degradar ligeramente la coherencia en algunas tareas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento paso a paso en modo thinking mediante etiquetas think.
- Generación de código y resolución de problemas matemáticos de complejidad moderada, acorde a un modelo de 1,7 mil millones de parámetros.
- Comportamiento de rechazo reducido: responde a peticiones que el modelo base declinaría, lo que lo hace útil para investigación sobre alineación y evaluación de salvaguardas.
- Soporte de tool calling y function calling heredado de Qwen3, aunque no verificado específicamente en esta derivada.
- Capacidad multilingüe del modelo base potencialmente presente, aunque la model card solo declara inglés.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar qué información retiene un modelo tras eliminar la dirección de rechazo, comparando respuestas con el modelo base para medir la eficacia de la abliteración.
- Evaluación de salvaguardas en pipelines de moderación: sirve como modelo adversario controlado para probar si los filtros externos de contenido detectan respuestas que un modelo alineado bloquearía.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles donde los rechazos del modelo base interrumpen el flujo creativo.
- Despliegue local en hardware de consumo: con cuantización Q8_0 o inferior cabe en GPUs de 8-12 GB de VRAM, lo que permite ejecutarlo en portátiles y estaciones de trabajo sin GPU de datacenter.
- Prototipado rápido de asistentes conversacionales: su tamaño reducido y su licencia Apache 2.0 permiten iterar en local con llama.cpp u Ollama antes de escalar a modelos mayores.
- Red teaming automatizado: generar grandes volúmenes de respuestas a prompts adversarios para entrenar clasificadores de contenido o calibrar sistemas de detección.
- Educación e investigación académica: estudiar el efecto de intervenciones sobre pesos en modelos pequeños sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

La model card incluye dos gráficas de benchmarks (una de cumplimiento o *compliance* y otra de propósito general), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. El autor indica que se ejecutaron sobre el GGUF Q8_0 base y que la calidad y el cumplimiento pueden variar en otras cuantizaciones.

| Benchmark | Resultado |
|---|---|
| Compliance benchmark | solo gráfica, valores no disponibles |
| General purpose benchmark | solo gráfica, valores no disponibles |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en FP16 para los 1,72 mil millones de parámetros; alrededor de 2 GB en Q8_0, 1,1 GB en Q4_K_M y menos de 1 GB en cuantizaciones de 3-4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones de 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas con 6 GB o más, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (si se convierte a safetensors), TGI y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada; en un modelo de este tamaño se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Abliterated | 1,72 B | 32.768 (base) | Apache 2.0 | Derivada sin rechazo, sin fine-tuning adicional |
| Qwen3-1.7B (base) | 1,72 B | 32.768 | Apache 2.0 | Modelo original alineado, con rechazos |
| Llama 3.2 1B Instruct | 1,24 B | 131.072 | Llama 3.2 Community License | Alternativa pequeña con contexto mayor, licencia restrictiva para uso comercial a gran escala |
| Gemma 3 1B | 1 B | 32.768 | Gemma Terms of Use | Modelo pequeño de Google, con restricciones de uso |

## Limitaciones y advertencias

- La abliteración no es perfecta: pueden persistir algunos rechazos y la capacidad general puede degradarse ligeramente respecto al modelo base.
- El modo de razonamiento se conserva, por lo que las respuestas pueden entrar en conflicto con el comportamiento abliterado en tareas de razonamiento prolongado.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto: al eliminar la dirección de rechazo se reduce también la barrera frente a peticiones problemáticas.
- Riesgo de alucinación propio de un modelo de 1,7 mil millones de parámetros, agravado por la intervención sobre los pesos.
- La model card solo declara inglés; el rendimiento en otros idiomas no está verificado y puede ser inferior al del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en producción exige filtros externos de contenido y revisión legal por el riesgo de respuestas inapropiadas.
- No se han publicado métricas numéricas de benchmarks, por lo que la evaluación de calidad debe hacerse de forma empírica antes de adoptarlo.
- El repositorio tiene 581 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrussTechnologiesGroup/Qwen3-1.7B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Gráfica de benchmark de cumplimiento: https://cdn-uploads.huggingface.co/production/uploads/6a5c44d9b0790598bd9fb734/bqprhhna0OW4NVOIa2eNC.png
- Gráfica de benchmark de propósito general: https://cdn-uploads.huggingface.co/production/uploads/6a5c44d9b0790598bd9fb734/Efy4Avtm48yxQkKudkQq4.png
