# TaiCid88/gemma-2-2b-it-abliterated

## Resumen

`TaiCid88/gemma-2-2b-it-abliterated` es una versión "abliterated" del modelo `google/gemma-2-2b-it` de Google DeepMind, publicada por el usuario TaiCid88 en Hugging Face. La abliteración es una técnica de edición de pesos que elimina la dirección de activación asociada al rechazo (refusal) en modelos alineados, de modo que el modelo deja de negarse a responder a determinadas peticiones que el modelo original bloquearía. En este caso, el autor indica que sigue la misma metodología empleada en `IlyaGusev/gemma-2-9b-it-abliterated`, con el punto de intervención identificado como `resid_mid, candidate #19, layer_num=15, pos=-1`.

El modelo conserva la arquitectura y el tamaño del Gemma 2 2B original: aproximadamente 2.614 millones de parámetros en pesos safetensors, con una ventana de contexto de 8.192 tokens y licencia Gemma. El repositorio ocupa 5,3 GB y está etiquetado únicamente para inglés (`en`). Su relevancia es acotada: se trata de un experimento de investigación sobre alineación y edición de pesos, no de un modelo pensado para producción. La model card incluye ejemplos explícitos de respuestas a peticiones dañinas o ilegales, lo que debe tenerse en cuenta antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención alterna local/global y logit soft-capping |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 2B) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos safetensors en el repo; compatible con cuantización posterior vía llama.cpp/GGUF, aunque no se documenta en la ficha) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b-it`, un transformer decoder-only de 2.600 millones de parámetros entrenado por Google DeepMind. Gemma 2 introduce mejoras respecto a Gemma 1: atención con ventanas locales y globales alternadas, logit soft-capping para estabilizar el entrenamiento y una destilación de conocimiento desde un modelo más grande durante el preentrenamiento. El modelo base `-it` está ajustado con instrucciones y alineado mediante técnicas de RLHF/DPO, según la documentación pública de Google.

Sobre ese modelo alineado, el autor aplica abliteración: una edición de pesos que identifica la dirección de activación responsable del comportamiento de rechazo y la proyecta fuera de las matrices de pesos en una capa concreta. En esta ficha, el punto de intervención documentado es `resid_mid, candidate #19, layer_num=15, pos=-1`, siguiendo el procedimiento de `IlyaGusev/gemma-2-9b-it-abliterated`. No se documentan datos de entrenamiento adicionales, número de tokens, composición del dataset ni procesos de RLHF propios del autor; la única modificación respecto al original es la edición de pesos.

## Capacidades

- Generación de texto en inglés con el comportamiento base de Gemma 2 2B-it.
- Razonamiento de nivel medio y respuesta a instrucciones, heredados del modelo `-it`.
- Generación de código y matemáticas básicas, con las limitaciones propias de un modelo de 2B.
- Soporte de conversación multi-turno dentro de la ventana de 8.192 tokens.
- Capacidad de responder a peticiones que el modelo original rechazaría, como consecuencia directa de la abliteración (comportamiento documentado en la model card con ejemplos explícitos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para medir cómo la edición de pesos afecta a la tasa de rechazo y a la calidad general de las respuestas, comparándolo con el Gemma 2 2B-it original.
- Evaluación de técnicas de abliteración: permite reproducir y comparar la metodología de `IlyaGusev/gemma-2-9b-it-abliterated` en un modelo de menor tamaño, con menor coste de cómputo.
- Pruebas de red teaming en entornos controlados: útil para generar respuestas a peticiones adversarias y analizar patrones de fallo en modelos alineados, siempre en un entorno de laboratorio aislado.
- Experimentos de destilación o fine-tuning posterior: al ser un modelo de 2B con licencia Gemma, puede usarse como base para estudiar cómo recuperar o modificar comportamientos de seguridad tras la edición.
- Generación de texto creativo sin restricciones de contenido, en contextos donde el operador asume la responsabilidad legal y ética de los resultados.
- Análisis comparativo de huellas de alineación: comparar activaciones y respuestas entre el modelo original y la versión abliterated para estudiar qué direcciones de representación codifican el rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y caché KV (del orden de 6-8 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 2,6-3,5 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). En cuantización 4 bits cabe en GPUs consumer de 4-6 GB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; en cuantización 4 bits también en GPUs de gama baja con 6 GB.
- Opciones de despliegue: vLLM (el autor menciona explícitamente vLLM con FA2 desactivado y FlashInfer activado para generar los ejemplos), llama.cpp, Ollama y TGI son compatibles con la arquitectura Gemma 2, aunque la ficha solo documenta vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TaiCid88/gemma-2-2b-it-abliterated | 2.614 M | 8.192 | Gemma | Versión abliterated de Gemma 2 2B-it; solo inglés |
| google/gemma-2-2b-it | 2.614 M | 8.192 | Gemma | Modelo original alineado; rechaza peticiones dañinas |
| IlyaGusev/gemma-2-9b-it-abliterated | ~9.000 M | 8.192 | Gemma | Misma metodología en el modelo de 9B; mayor capacidad |
| Gemma 2 2B (base) | 2.614 M | 8.192 | Gemma | Modelo base sin ajuste de instrucciones |

## Limitaciones y advertencias

- La abliteración elimina parcialmente el comportamiento de rechazo, pero no garantiza que el modelo sea seguro: puede generar contenido dañino, ilegal o éticamente problemático, como se muestra en los ejemplos de la propia model card.
- La model card incluye respuestas explícitas a peticiones dañinas (instrucciones para dañar a la humanidad, incesto), lo que supone un riesgo directo si el modelo se despliega sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 2B: capacidad limitada de razonamiento y conocimiento factual.
- Ventana de contexto de 8.192 tokens, insuficiente para tareas que requieran contexto muy largo.
- Solo soporta inglés; el rendimiento en castellano no está documentado y previsiblemente será pobre.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline documentado ni validación comunitaria; la reproducibilidad de los resultados no está verificada.
- No se documentan evaluaciones de seguridad ni benchmarks; no hay evidencia de que el modelo mantenga la calidad del original más allá de los ejemplos cualitativos de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/TaiCid88/gemma-2-2b-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-2-2b-it
- Metodología de abliteración (blog de mlabonne): https://huggingface.co/blog/mlabonne/abliteration
- Modelo de referencia con la misma metodología: https://huggingface.co/IlyaGusev/gemma-2-9b-it-abliterated
- Script de inferencia con vLLM citado por el autor: https://github.com/IlyaGusev/saiga/blob/main/src/infer_vllm.py
