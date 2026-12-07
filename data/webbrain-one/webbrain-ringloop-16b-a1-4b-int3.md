# webbrain-one/WebBrain-RingLoop-16B-A1.4B-INT3

## Resumen

WebBrain-RingLoop-16B-A1.4B-INT3 es una edición cuantizada a 3 bits del modelo base webbrain-one/WebBrain-RingLoop-16B-A1.4B, un transformer con arquitectura MoE de tipo "looped" (dos pasadas sobre las mismas capas) desarrollado por webbrain-one en el contexto de su agente de navegador open source WebBrain. El objetivo declarado es comprimir el modelo completo (nominalmente 16.4B parámetros, con 1.4B activos por token) hasta 7.01 GiB para que pueda ejecutarse en GPUs de consumo con 8 GB de VRAM mediante transformers con `trust_remote_code=True`.

La innovación principal no está en el modelo en sí, sino en la estrategia de cuantización selectiva: los expertos enrutados de las capas 1-19 (256 expertos) se comprimen a NF3 (NormalFloat de 3 bits, códec simétrico Group-64), mientras que embeddings y LM head se almacenan en INT8 por fila, y se mantienen en BF16/FP32 los pesos críticos para la precisión (atención, routers, expertos compartidos, MLP densa de la capa 0, normas y los 10.53M pesos del puente entre pasadas del bucle). El resultado es un modelo que, según el autor, mantiene paridad exacta de precisión sin CoT frente a la referencia FP8 (35.00% en dev_80) a costa de una ligera caída en modo Short-CoT (57.50% → 50.00%).

Es relevante ahora porque demuestra que es viable servir un MoE de ~7B parámetros reales (6.94B según safetensors) en hardware de gama media-baja, lo que abre la puerta a agentes conversacionales locales con capacidad de razonamiento y tool calling sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 2 pasadas (looped_bailing_moe_int3), 20 capas (0-19), 256 expertos enrutados |
| Parametros totales | 6.942.546.688 (~6.94B, segun safetensors del repo cuantizado); el modelo base nominal se describe como 16.4B |
| Parametros activos | ~1.4B por token (A1.4B en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF3 (3 bits NormalFloat, Group-64) en expertos enrutados; INT8 por fila en embeddings y LM head; BF16 en atención, routers, expertos compartidos, MLP densa de capa 0 y normas; FP32 en pesos puente del bucle (10.53M) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7.5 GB, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture-of-Experts con bucle ("looped transformer"): las capas 1-19 contienen 256 expertos enrutados, y el bloque se recorre dos veces (2-pass loop) con un conjunto de pesos puente entre pasadas (10.53M parámetros en FP32) que conectan la salida de la primera pasada con la entrada de la segunda. La capa 0 es una MLP densa que actúa como proyección inicial. La cuantización INT3 preserva en BF16 los componentes sensibles a la precisión (atención, routers, expertos compartidos, normas) y descomprime los expertos enrutados por chunks activos, lo cual es clave para que el modelo quepa en 8 GB de VRAM sin perder calidad en la ruta de enrutamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. La model card no documenta el proceso de entrenamiento del modelo base, solo el de cuantización. Tampoco se detalla la innovación de decodificación especulativa ni atención lineal; la única innovación técnica destacable documentada es la propia estrategia de cuantización selectiva NF3 + INT8 con descompresión por chunks activos.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de roles explícito (`<role>SYSTEM</role>`, `<role>HUMAN</role>`, `<role>ASSISTANT</role>`).
- Razonamiento con modo "thinking" mediante etiquetas think en el prompt, tal como muestra el ejemplo de quickstart.
- Razonamiento matemático y resolución de problemas aritméticos (el ejemplo oficial plantea un cálculo modular: resto de 7^100 entre 10).
- Capacidad de tool calling / function calling: no documentada explícitamente en la model card, pero el modelo base está orientado a un agente de navegador, lo que sugiere soporte, aunque no se confirma.
- Soporte de agentes y razonamiento multi-paso: inferido del contexto del producto WebBrain (agente de navegador), no verificado en la ficha.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con GPU de 8 GB: el modelo se carga en 7.01 GiB y permite conversaciones multi-turno sin conexión, útil para prototipos de agentes personales o entornos con requisitos de privacidad.
- Razonamiento matemático y lógico con modo thinking: el ejemplo de quickstart (cálculo de resto modular) muestra que el modelo puede emplearse para resolver problemas paso a paso activando las etiquetas think, adecuado para tutores educativos o asistentes de estudio.
- Agente de navegador integrado en WebBrain: dado que el modelo base pertenece al proyecto WebBrain (agente de navegador open source), esta edición cuantizada permite ejecutar el agente completo en hardware de consumo, automatizando tareas de navegación y lectura de páginas/PDF.
- Prototipado de aplicaciones de chat con roles: el formato de prompt con etiquetas `<role>` facilita integrar el modelo en pipelines conversacionales existentes sin reentrenamiento.
- Evaluación de técnicas de cuantización extrema: investigadores pueden usar esta edición para estudiar el impacto de NF3 + INT8 selectivo frente a FP8 (los benchmarks dev_80 del autor sirven de referencia).
- Despliegue en entornos con VRAM limitada para tareas de generación de texto de baja latencia: con BS=1 y 2 pasadas el pico es de 7.31 GiB, lo que lo hace apto para inferencia interactiva en una RTX 4060/4070 de 8 GB.
- Fine-tuning ligero o experimentación con LoRA (si el framework lo permite): el repo usa transformers con código custom, lo que facilita adaptaciones sobre la versión cuantizada, aunque no está documentado por el autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación `dev_80`, decodificación greedy, medida en RTX 5090):

| Metrica | FP8 referencia (`phase2_2pass`) | WebBrain-RingLoop-16B-A1.4B-INT3 |
|---|---:|---:|
| VRAM del modelo cargado | 16.25 GiB | 7.01 GiB |
| VRAM pico (BS=1, 2 pasadas) | no disponible | 7.31 GiB |
| VRAM pico (BS=8, 2 pasadas) | no disponible | 15.10 GiB |
| Precision `dev_80` sin CoT | 35.00% | 35.00% |
| Precision `dev_80` Short-CoT-192 | 57.50% | 50.00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son los de `dev_80` del propio autor, que no es un benchmark público reconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: 7.01 GiB de modelo cargado; 7.31 GiB pico con batch size 1 y 2 pasadas; 15.10 GiB pico con batch size 8.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BS=1 (RTX 4060 Ti 8 GB, RTX 4070, RTX 3070 Ti, RTX 5090 para BS=8). El autor midió en RTX 5090.
- Cabe en GPU de consumo: sí, en modelos de 8 GB o más (RTX 3060 Ti 8 GB, RTX 4060 Ti 8 GB, RTX 4070, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (única vía documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos safetensors con código custom probablemente no sea compatible con llama.cpp sin conversión adicional.
- Latencia y throughput: no disponibles. El autor no publica tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | VRAM minima | Notas |
|---|---|---|---|---|---|---|
| WebBrain-RingLoop-16B-A1.4B-INT3 | ~6.94B (nominal 16.4B) | ~1.4B | no disponible | MIT | ~7.3 GiB (BS=1) | MoE looped, cuantización NF3/INT8 selectiva |
| WebBrain-RingLoop-16B-A1.4B (base) | 16.4B nominal | ~1.4B | no disponible | MIT | ~16.25 GiB (FP8) | Referencia sin cuantizar |
| Qwen2.5-7B-Instruct | 7.6B | denso | 128K | Apache 2.0 | ~4-5 GiB (INT4) | Denso, ampliamente soportado en vLLM/llama.cpp |
| Mistral-7B-Instruct-v0.3 | 7.2B | denso | 32K | Apache 2.0 | ~4-5 GiB (INT4) | Denso, ecosistema maduro |

La comparativa con modelos densos de ~7B es la más directa en términos de VRAM, aunque la arquitectura MoE con 1.4B activos implica un perfil de cómputo distinto (más memoria total, menos FLOPs por token). No se dispone de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NF3 a 3 bits introduce pérdida de precisión medible: el autor reporta una caída de 57.50% a 50.00% en Short-CoT-192 frente a FP8, aunque mantiene paridad en modo sin CoT.
- El modelo base tiene 16.4B parámetros nominales pero solo 6.94B en el repo cuantizado; la discrepancia sugiere que el conteo nominal incluye parámetros no presentes en el checkpoint o que el nombre comercial no refleja el tamaño real.
- No hay información sobre sesgos conocidos, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación y cobertura lingüística.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- El formato safetensors con código custom limita la compatibilidad con herramientas estándar de serving (vLLM, TGI, llama.cpp); el despliegue está atado a transformers.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento no están documentados, por lo que la cadena de licencias no es verificable.
- No se publican tokens/s ni latencia, lo que impide estimar costes de serving en producción.
- El benchmark `dev_80` es propietario del autor y no permite comparación con el estado del arte.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-INT3
- Modelo base: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B
- Sitio del proyecto WebBrain: https://webbrain.one/
- Repositorio GitHub de WebBrain: https://github.com/webbrain-one/webbrain
- Banner/asset del proyecto: https://raw.githubusercontent.com/webbrain-one/webbrain/main/assets/store-icon-128.png
