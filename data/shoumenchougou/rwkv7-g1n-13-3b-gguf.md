# shoumenchougou/RWKV7-G1n-13.3B-GGUF

## Resumen

RWKV7-G1n-13.3B-GGUF es la versión cuantizada en formato GGUF del modelo base RWKV-7 "Goose" G1n de 13.300 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7 es una arquitectura de lenguaje recurrente sin atención (attention-free) que sustituye la caché KV de crecimiento lineal por un estado recurrente de tamano constante, lo que implica un coste de inferencia por token constante independientemente de la longitud de la secuencia previa, manteniendo a la vez un entrenamiento paralelizable.

El paquete está pensado para inferencia local con Ollama (a partir de la versión 0.33.2, que incorpora soporte para RWKV-7) y llama.cpp. Incluye cinco niveles de cuantización, desde Q4_K_M (7,88 GiB) hasta FP16 (24,91 GiB), además de un `Modelfile.ollama` con plantilla de chat explícita y parámetros de muestreo preconfigurados. El modelo base declara contexto de 65.536 tokens y soporte para doce idiomas.

La relevancia actual reside en que RWKV-7 ofrece una alternativa a los transformers con atención para despliegues con memoria acotada y secuencias largas, y este repositorio la hace accesible en el ecosistema GGUF. Conviene subrayar que se trata de un modelo base, no de un asistente alineado por instrucciones: la plantilla conversacional facilita la interacción, pero el seguimiento de instrucciones no está garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), recurrente sin atención (attention-free), causal-LM |
| Parametros totales | 13.270.822.912 (13,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base original en .pth) |

## Arquitectura y entrenamiento

RWKV-7 es un modelo de lenguaje causal recurrente que prescinde del mecanismo de atención. En lugar de mantener una caché KV que crece con la secuencia, conserva un estado recurrente de tamano fijo, de modo que el trabajo de inferencia por token generado es constante. Esta propiedad de estado fijo describe únicamente el estado de secuencia de la arquitectura: el consumo total de memoria sigue dependiendo de los pesos seleccionados, del runtime, de la configuración de contexto, del tamano de lote y del backend de hardware. El entrenamiento, en cambio, sigue siendo paralelizable, lo que permite entrenar estos modelos de forma eficiente pese a su naturaleza recurrente.

El checkpoint G1n corresponde a una revisión concreta del modelo base de BlinkDL, con fecha de instantánea 20261212 y contexto de 65.536 tokens. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. El repositorio solo documenta el proceso de conversión a GGUF y la integración con Ollama y llama.cpp, no el pipeline de entrenamiento del modelo original.

## Capacidades

- Generación de texto autoregresiva en modo causal-LM, con estado recurrente de tamano constante.
- Interfaz conversacional mediante plantilla de chat (Go Bot) incluida en el `Modelfile.ollama` y embebida en `tokenizer.chat_template`.
- Modo de razonamiento con etiquetas think, activable mediante el flag `.Think` de la plantilla de Ollama.
- Soporte multilingüe declarado para doce idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Inferencia local en llama.cpp y Ollama con contexto configurable hasta 65.536 tokens.
- Al ser un modelo base, no se documenta soporte nativo de tool calling ni de function calling.
- No se documentan capacidades de visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de texto local con memoria acotada: gracias al estado recurrente de tamano constante, el modelo mantiene un consumo de memoria estable durante la generación, lo que resulta adecuado para equipos con VRAM limitada que ejecutan sesiones largas.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y coste por token constante, es apto para resumir o analizar documentos extensos sin el crecimiento de memoria típico de la caché KV en transformers.
- Despliegue en estaciones de trabajo de gama alta: la cuantización Q4_K_M (7,88 GiB) permite ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM mediante Ollama.
- Generación multilingüe: el soporte de doce idiomas lo hace utilizable para borradores y generación de contenido en español, francés, alemán y otros idiomas europeos y asiáticos.
- Base para fine-tuning: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado orientado a tareas concretas.
- Experimentación en investigación sobre arquitecturas recurrentes: permite comparar el comportamiento de RWKV-7 frente a transformers con atención en tareas de lenguaje, sin necesidad de infraestructura de entrenamiento.
- Prototipado de asistentes conversacionales: la plantilla Go Bot y los parámetros de muestreo preconfigurados permiten levantar un chatbot local rápidamente con `ollama create` y `ollama run`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M ~8 GiB de pesos, Q5_K_M ~9,3 GiB, Q6_K ~10,8 GiB, Q8_0 ~13,7 GiB, FP16 ~24,9 GiB. A estas cifras hay que sumar el estado recurrente, el contexto configurado y el overhead del runtime.
- GPU recomendadas: para FP16, A100 o H100 de 40-80 GB; para Q8_0, GPUs de 24 GB como RTX 4090 o A10G; para Q4_K_M, GPUs de consumo de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX 4090.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q4_K_M, Q5_K_M y Q6_K en tarjetas de 12 GB o más.
- Opciones de despliegue: Ollama 0.33.2 o superior (soporte RWKV-7), llama.cpp. No se documenta soporte en vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura garantiza coste de inferencia por token constante, pero no se publican cifras concretas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| RWKV7-G1n-13.3B-GGUF | 13,3B | 65.536 | Recurrente sin atención | Apache 2.0 | GGUF |
| Modelos transformer densos de ~13B | ~13B | variable (8K-128K) | Transformer con atención | variable | safetensors, GGUF |
| Modelos MoE de ~13B totales | ~13B totales | variable | MoE | variable | safetensors, GGUF |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas. La diferencia arquitectónica principal frente a los transformers densos es el estado recurrente de tamano constante, que reduce la memoria en secuencias largas a costa de renunciar a la atención completa.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones: puede no seguir instrucciones de forma consistente pese a la plantilla conversacional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El soporte de Ollama requiere la versión 0.33.2 o superior; versiones anteriores no reconocen la arquitectura RWKV-7.
- El tamano de archivo no garantiza el consumo total de RAM o VRAM: hay que sumar estado recurrente, contexto y overhead del runtime.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base conviene evaluar su comportamiento en el dominio concreto antes de producción.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin ajuste previo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-13.3B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original G1n: https://huggingface.co/BlinkDL/rwkv7-g1/blob/36d2dce8510621c13f104f08ac4cb4e881c63d03/rwkv7-g1n-13.3b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial RWKV: https://www.rwkv.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
