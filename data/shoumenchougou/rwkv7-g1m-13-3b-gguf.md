# shoumenchougou/RWKV7-G1m-13.3B-GGUF

## Resumen

RWKV7-G1m-13.3B-GGUF es la versión cuantizada en formato GGUF del modelo base RWKV-7 "Goose" G1m de 13.300 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7 es una arquitectura de lenguaje recurrente sin atención (attention-free) que sustituye la caché KV de los transformers por un estado recurrente de tamaño constante, lo que permite un coste de inferencia por token también constante independientemente de la longitud del contexto. Esta característica lo hace especialmente atractivo para despliegue local y para escenarios de generación de secuencias largas con memoria acotada.

El repositorio ofrece cinco variantes de pesos (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16), con el archivo Q4_K_M de 7,88 GiB como opción recomendada y predeterminada para Ollama. El modelo soporta una ventana de contexto de 65.536 tokens según el nombre del archivo FP16 y la configuración del Modelfile, y declara soporte para doce idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.

Es relevante ahora porque RWKV-7 representa una alternativa práctica a los transformers para inferencia local con requisitos de memoria predecibles, y porque la disponibilidad de GGUF con integración en Ollama 0.33.2 o superior y llama.cpp facilita su adopción sin necesidad de infraestructura GPU de gran escala. Conviene subrayar que se trata de un modelo base, no de un asistente alineado por instrucciones, por lo que su seguimiento de instrucciones puede ser inconsistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, sin atención, causal-LM) |
| Parámetros totales | 13.270.822.912 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 71,5 GB |
| Librería | rwkv |
| Modelo base | BlinkDL/rwkv7-g1 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

RWKV-7, denominado "Goose", es un modelo de lenguaje causal recurrente que prescinde del mecanismo de atención. En lugar de mantener una caché KV que crece linealmente con la secuencia precedente, conserva un estado recurrente de tamaño fijo, lo que se traduce en un coste computacional constante por token generado y en un uso de memoria que no escala con la longitud del contexto. El entrenamiento, no obstante, sigue siendo paralelizable, lo que permite aprovechar la eficiencia de entrenamiento de los transformers sin heredar sus costes de inferencia. El paper asociado es arXiv:2503.14456v2.

Esta ficha corresponde a una cuantización del checkpoint G1m, identificado como revisión del modelo base. El archivo original en formato .pth tiene 26.540.868.485 bytes y SHA-256 `56ce1a484523606c163387b9b7d6f00a56a19999adb5d1661110d9e244702a02`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. La model card indica explícitamente que se trata de un modelo base sin alineación de seguridad ni ajuste por instrucciones.

## Capacidades

- Generación de texto causal en doce idiomas declarados (en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar).
- Inferencia con estado recurrente de tamaño constante, adecuada para secuencias largas con memoria acotada.
- Plantilla de chat integrada en el GGUF mediante `tokenizer.chat_template` (Jinja NAS G1m), que proporciona una interfaz conversacional pese a ser un modelo base.
- Modo de razonamiento con etiquetas think, activable mediante el flag `.Think` en Ollama.
- Compatibilidad con llama.cpp y Ollama 0.33.2 o superior para inferencia local.
- Soporte de plantilla "Go Bot" incluida en el Modelfile para conversaciones de bot.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- El seguimiento de instrucciones puede ser inconsistente al no estar alineado por instrucciones.

## Casos de uso

- Generación de texto local en equipos de sobremesa: con la cuantización Q4_K_M (7,88 GiB), el modelo puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM o en CPU con RAM suficiente, lo que permite experimentar con un modelo de 13.300 millones de parámetros sin infraestructura dedicada.
- Procesamiento de documentos largos: la ventana de 65.536 tokens combinada con el estado recurrente de tamaño constante permite resumir o analizar documentos extensos sin que el consumo de memoria crezca con la longitud de la entrada, a diferencia de un transformer con caché KV.
- Generación creativa y continuación de texto multilingüe: al ser un modelo base, es adecuado para tareas de continuación y escritura libre en los doce idiomas declarados, sin las restricciones de un asistente alineado.
- Experimentación e investigación en arquitecturas recurrentes: sirve para comparar el comportamiento de RWKV-7 frente a transformers de tamaño similar en tareas de modelado de lenguaje, gracias a su disponibilidad en GGUF y su integración con llama.cpp.
- Despliegue en entornos con memoria limitada: el coste de inferencia constante por token y la ausencia de caché KV creciente lo hacen adecuado para servicios donde la latencia y la memoria deben ser predecibles con contextos variables.
- Prototipado de chatbots conversacionales: la plantilla de chat integrada y el Modelfile de Ollama permiten levantar un bot conversacional local de forma rápida, asumiendo que la calidad de seguimiento de instrucciones será inferior a la de un modelo ajustado por instrucciones.
- Evaluación de cuantizaciones: el repositorio ofrece cinco niveles de cuantización con hashes SHA-256 verificables, lo que facilita estudios comparativos de calidad frente a tamaño en un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q4_K_M 7,88 GiB, Q5_K_M 9,31 GiB, Q6_K 10,83 GiB, Q8_0 13,72 GiB, FP16 24,91 GiB. El tamaño del archivo no garantiza el uso total de RAM o VRAM, que depende además del runtime, la configuración de contexto, el tamaño de lote y el backend de hardware.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño de pesos, la variante Q4_K_M puede caber en GPUs de consumo con 8-12 GB de VRAM; las variantes Q8_0 y FP16 requieren GPUs de mayor capacidad (por ejemplo, gama profesional con 16-24 GB o superior).
- Cabe en GPU de consumo: sí, al menos la cuantización Q4_K_M en GPUs con 8-12 GB de VRAM; el resto depende de la VRAM disponible.
- Opciones de despliegue: Ollama 0.33.2 o superior (con Modelfile incluido), llama.cpp y cualquier runtime compatible con GGUF y RWKV-7.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura garantiza un coste de inferencia constante por token generado, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| RWKV7-G1m-13.3B-GGUF (este) | 13,3 B | 65.536 | RWKV-7 recurrente | Apache 2.0 | GGUF |
| Modelo transformer denso de ~13 B (referencia genérica) | ~13 B | variable según modelo | Transformer con atención | variable | safetensors, GGUF |
| Modelo recurrente/SSM de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks ni de modelos comparables concretos con datos verificables, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones: puede no seguir instrucciones de forma consistente y no incorpora alineación de seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos en la información disponible, pero al ser un modelo base entrenado con datos web es previsible que los herede.
- El soporte multilingüe se declara para doce idiomas, pero no se aportan evaluaciones por idioma; la calidad puede variar notablemente entre ellos.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un modelo base sin alineación, el despliegue en producción requiere evaluación y posibles capas de moderación adicionales.
- La integración con Ollama requiere la versión 0.33.2 o superior con soporte para RWKV-7; versiones anteriores no son compatibles.
- La model card advierte de que la importación y la generación deben verificarse sobre los artefactos G1m reales en ambos modos de razonamiento antes de su publicación.
- El tamaño del archivo no garantiza el uso total de memoria; el consumo real depende del runtime, contexto, lote y backend.
- No se documenta soporte de tool calling, agentes ni visión, lo que limita su uso en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1m-13.3B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/a79a118228992324f270ec7325e20e7baf41f5c1/rwkv7-g1m-13.3b-20261130-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Web oficial RWKV: https://www.rwkv.com/
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Documentación CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
