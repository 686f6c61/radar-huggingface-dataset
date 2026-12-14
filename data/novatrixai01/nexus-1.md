# NOVATRIXAI01/Nexus-1

## Resumen

Nexus-1 es un modelo de lenguaje conversacional publicado por NOVATRIXAI01 en Hugging Face, obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B. Se distribuye con licencia Apache 2.0 y está orientado a tareas de asistente conversacional y generación de texto, con soporte declarado para inglés, indonesio, alemán y neerlandés. El repositorio no incluye una model card descriptiva: los metadatos son prácticamente la única información técnica disponible, y el modelo acumula cero descargas en el momento de redactar esta ficha.

El modelo hereda del base una arquitectura transformer de aproximadamente 4.000 millones de parámetros, aunque el autor no publica detalles sobre la longitud de contexto efectiva, el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la lista de fuentes. El ajuste se realizó sobre una mezcla de datasets de instrucciones y preferencias bien conocidos en la comunidad: smoltalk, tulu-3-sft-mixture, ultrachat_200k, oasst1 y ultrafeedback-binarized-preferences. La inclusión de este último sugiere algún tipo de etapa de alineación por preferencias, aunque no se especifica el método.

Su relevancia es limitada en el estado actual: se trata de un fine-tune comunitario sin benchmarks publicados, sin documentación de entrenamiento y con un número de descargas nulo. Resulta útil únicamente como punto de partida para experimentación o como ejemplo de pipeline de ajuste sobre la familia Qwen 3.5, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parámetros totales | ~4.000 millones (según el nombre del modelo base; cifra exacta no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio declara únicamente transformers como librería) |
| Idiomas soportados | inglés (en), indonesio (id), alemán (de), neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (presumiblemente safetensors por compatibilidad con transformers; no confirmado) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen 3.5. El autor no documenta ninguna modificación estructural, por lo que se asume una arquitectura estándar sin innovaciones propias. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni el tipo de atención utilizado (completa, GQA o lineal).

El entrenamiento consiste en un ajuste fino supervisado sobre cinco datasets públicos: HuggingFaceTB/smoltalk (conversaciones sintéticas diversas), allenai/tulu-3-sft-mixture (mezcla SFT de alta calidad para instrucciones), HuggingFaceH4/ultrachat_200k (diálogos multi-turno), OpenAssistant/oasst1 (conversaciones anotadas por humanos) y argilla/ultrafeedback-binarized-preferences (pares de preferencias binarizados). La presencia de este último indica que pudo aplicarse una etapa de optimización por preferencias (DPO o similar), pero el autor no lo confirma ni describe hiperparámetros, número de épocas, tokens vistos ni estrategia de mezcla. Tampoco se documenta el uso de RLHF, decodificación especulativa ni técnicas de atención eficiente.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a rol de asistente.
- Respuesta a instrucciones en inglés, indonesio, alemán y neerlandés (según los metadatos de idioma).
- Alineación parcial con preferencias humanas gracias al dataset ultrafeedback, aunque sin evaluación publicada.
- Compatibilidad con text-generation-inference (TGI) y con la librería transformers, lo que facilita su despliegue en endpoints compatibles.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes o razonamiento multi-paso: no disponible (no declarado).
- Capacidades de visión, audio o modo thinking: no disponibles (no declaradas).

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede mantener diálogos multi-turno básicos y servir como base para validar flujos de producto antes de invertir en modelos mayores, aunque su contexto efectivo no está documentado.
- Experimentación académica con ajuste fino: al estar construido sobre Qwen 3.5-4B y publicarse con Apache 2.0, es útil como referencia para reproducir pipelines SFT con mezclas tipo tulu-3 y smoltalk.
- Evaluación comparativa de datasets de alineación: permite estudiar el efecto de combinar oasst1, ultrachat_200k y ultrafeedback en un modelo de 4B, siempre que se realicen evaluaciones propias.
- Generación de texto en neerlandés o alemán para tareas internas de baja criticidad: los metadatos declaran soporte, aunque sin benchmarks que lo respalden.
- Base para fine-tunes verticales: su tamaño de ~4B permite ajustes posteriores en una sola GPU de 24 GB con cuantización, lo que lo hace manejable para dominios específicos.
- Despliegue en entornos de prueba con TGI: al declarar compatibilidad con text-generation-inference, puede integrarse en un endpoint interno para demos, sin garantías de latencia o throughput documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara métricas (`accuracy`, `perplexity`) en los metadatos, pero no proporciona valores numéricos ni conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un transformer de ~4B parámetros: ~8 GB en FP16, ~4-5 GB en cuantización de 4 bits (estimación general, no confirmada por el autor).
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs consumer tipo RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: probablemente sí en modelos con 8 GB o más en cuantización de 4 bits, aunque no está verificado.
- Opciones de despliegue: transformers y text-generation-inference (declarados). Compatibilidad con vLLM, llama.cpp u Ollama no está confirmada; requeriría conversión a GGUF en su caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| Nexus-1 (NOVATRIXAI01) | ~4B | no disponible | Apache 2.0 | no | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | según Qwen (no confirmado) | no disponible aquí | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | sí (MMLU, GSM8K, HumanEval) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | sí | Hugging Face, ampliamente usado |

La comparativa con Qwen2.5-3B-Instruct y Llama 3.2 3B Instruct es orientativa por rango de tamaño; no se dispone de datos que permitan comparar rendimiento real con Nexus-1.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre datos exactos, hiperparámetros, evaluación ni comportamiento esperado.
- Sin benchmarks publicados: no es posible verificar calidad, precisión ni robustez frente a alucinaciones.
- Riesgo de alucinación no cuantificado: al ser un fine-tune conversacional sin evaluación, se desconoce su tasa de error factual.
- Idiomas declarados sin validación: el soporte de indonesio, alemán y neerlandés no está respaldado por evaluaciones publicadas.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- Cero descargas y un solo "like": no existe validación por parte de la comunidad, lo que aumenta el riesgo de defectos no detectados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo y sobre posibles reclamaciones derivadas del modelo base.
- Fecha de creación anómala (2026-11-22): conviene verificar la integridad del repositorio antes de usarlo en cualquier entorno.
- No recomendado para producción sin evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/NOVATRIXAI01/Nexus-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset ultrafeedback-binarized-preferences: https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences
