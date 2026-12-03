# rakutens/Spark-X2.6-4B-quantized-noloop-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) desarrollado originalmente por XHToken, diseñado para agentes en dispositivo, generación de código y uso de herramientas. Esta ficha concreta corresponde a la variante publicada por el usuario rakutens, que parte del modelo cuantizado de abenzerps y aplica una corrección del bucle de razonamiento ("noloop") sobre la conversión GGUF de graydini. El resultado es una versión en formato GGUF que reduce drásticamente la longitud de las cadenas de pensamiento sin degradar de forma significativa el throughput.

El modelo emplea una arquitectura propietaria denominada `Spark2_5ForCausalLM` (arquitectura GGUF `spark2_5`), con un diseño de atención híbrida que, según la model card del autor original, permite ventanas de contexto de hasta 1 millón de tokens y presupuestos de pensamiento controlables en dos niveles (`low` / `high`). Está pensado para ejecutarse en hardware modesto manteniendo un rendimiento comparable a modelos de 9B–12B en tareas de agente y código.

La relevancia de esta variante concreta reside en la corrección del bucle de razonamiento: las pruebas del autor muestran reducciones de la longitud de pensamiento de entre el 29 % y el 70,9 % según la cuantización, manteniendo un throughput de 79–101 tokens por segundo. La licencia Apache 2.0 facilita su adopción comercial, y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer con atención híbrida, arquitectura GGUF `spark2_5`) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | hasta 1M tokens según la model card original; en el ejemplo de llama-server se usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (variantes quantized y noloop publicadas) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,4 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Spark2_5ForCausalLM`, descrita por el autor original como un diseño de atención híbrida con ventana de contexto de hasta 1M tokens. No se detalla en la información disponible la composición exacta de las capas (número de cabezas, dimensiones ocultas, proporción entre atención local y global) ni el número de tokens de entrenamiento. Tampoco se documenta si hubo fases de RLHF o DPO, ni la composición del dataset.

La innovación destacable de esta variante es la corrección del bucle de razonamiento ("noloop"), que actúa sobre las cadenas de pensamiento para evitar repeticiones. Según las mediciones del autor, la longitud media de pensamiento pasa de 244 tokens (Q8_0 quantized) a 71 tokens (Q8_0 noloop), una reducción del 70,9 %; en Q6_K baja de 329 a 233 (−29 %) y en Q4_K_M de 515 a 242 (−53 %). El modelo también soporta presupuestos de pensamiento controlables mediante el parámetro `--reasoning-effort` (valores `low` / `high`) en llama-server. La conversión y cuantización se realizaron con llama.cpp y comfy-kitchen.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con cadena de pensamiento (etiquetas think) y presupuesto de pensamiento configurable (`low` / `high`).
- Generación de código y tareas de programación.
- Uso de herramientas (tool use / function calling), orientado a agentes.
- Ejecución en dispositivo (on-device) gracias a su tamaño de 4B.
- Soporte multilingüe limitado a inglés y chino.
- Compatible con endpoints estilo OpenAI (`/v1/chat/completions`) vía llama-server.

## Casos de uso

- Agentes locales en dispositivo: el modelo puede ejecutarse en un portátil o estación de trabajo con GPU de consumo y gestionar flujos de agente con tool calling, aprovechando su tamaño de 4B y su compatibilidad con llama-server.
- Asistentes de código en IDE: su capacidad de generación de código y su bajo requisito de VRAM permiten integrarlo en extensiones de editor que necesiten autocompletado y explicación de código sin depender de la nube.
- Automatización de tareas con razonamiento acotado: gracias al modo `low` y a la corrección noloop, es adecuado para pipelines donde la latencia importa y las cadenas de pensamiento largas penalizan el throughput.
- Chat de atención al cliente en inglés o chino: con contexto configurable (el ejemplo usa 8192 tokens) puede mantener conversaciones multi-turno con historial amplio.
- Prototipado rápido de aplicaciones LLM: la licencia Apache 2.0 y el formato GGUF permiten desplegar en local con Ollama o llama.cpp sin coste de licencia.
- Investigación sobre control de razonamiento: la variante noloop sirve como caso de estudio para medir el efecto de la poda de bucles de pensamiento sobre throughput y calidad en modelos pequeños.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, útil en sectores regulados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de throughput (tokens por segundo) y longitud de pensamiento, no benchmarks de calidad tipo MMLU o HumanEval.

| Variante | seed1 | seed2 | seed3 | Media (t/s) | Longitud de pensamiento |
|---|---:|---:|---:|---:|---:|
| Q8_0-XHToken | 81,9 | 80,7 | 81,1 | 81,2 | 244 |
| Q8_0-quantized | 81,5 | 80,5 | 81,8 | 81,3 | 244 |
| Q8_0-noloop | 78,4 | 78,3 | 80,5 | 79,1 | 71 (−70,9 %) |
| Q6_K-quantized | 86,3 | 91,2 | 94,3 | 90,6 | 329 |
| Q6_K-noloop | 89,0 | 87,2 | 90,6 | 88,9 | 233 (−29 %) |
| Q4_K_M-quantized | 103,3 | 100,1 | 104,2 | 102,5 | 515 |
| Q4_K_M-noloop | 101,5 | 99,1 | 103,5 | 101,4 | 242 (−53 %) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5–5 GB en Q8_0, 3,5–4 GB en Q6_K y 2,5–3 GB en Q4_K_M (estimación a partir del tamaño de parámetros y la cuantización; no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 en adelante con cuantizaciones Q4_K_M o Q6_K.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF y la arquitectura `spark2_5`; el autor documenta llama-server con parámetros `--temp 0 --top-p 0.95 --top-k 20 --min-p 0.0 --reasoning-effort low`.
- Throughput estimado: 79–103 t/s según cuantización, medido por el autor (ver tabla de benchmarks).
- Latencia: no disponible de forma explícita; el throughput de 100 t/s en Q4_K_M sugiere respuestas interactivas en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B (esta variante) | 4,1B | hasta 1M (declarado) | Apache 2.0 | GGUF | Corrección noloop, 79–101 t/s |
| Spark-X2.6-4B (XHToken original) | 4,1B | hasta 1M (declarado) | Apache 2.0 | safetensors/GGUF | Sin corrección noloop, pensamiento más largo |
| Spark-X2.6-4B-Quantized (abenzerps) | 4,1B | hasta 1M (declarado) | Apache 2.0 | GGUF | Base de esta variante, sin noloop |
| Modelos de 9B–12B (referencia del autor) | 9–12B | no disponible | variable | variable | El autor afirma que Spark iguala o supera a estos en benchmarks de agente y código, sin datos concretos publicados |

No se dispone de datos de benchmarks de calidad para establecer una comparación numérica con alternativas concretas; la afirmación de paridad con modelos de 9B–12B proviene de la model card del autor original y no está respaldada por cifras en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a modelos de 4B; no se han publicado evaluaciones de factualidad.
- La corrección noloop reduce la longitud de pensamiento, lo que puede degradar la calidad en tareas que requieran razonamiento extenso; el autor no publica métricas de calidad comparativas entre variantes.
- El contexto de 1M tokens está declarado por el autor original, pero el ejemplo de despliegue usa solo 8192 tokens; no se confirma el rendimiento real a contextos muy largos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de las conversiones intermedias (XHToken, abenzerps, graydini).
- La arquitectura `spark2_5` requiere runtimes que la soporten; la compatibilidad con vLLM o TGI no está confirmada en la información disponible.
- Repo de 10,4 GB con múltiples cuantizaciones; verificar checksums SHA256SUMS antes de usar en producción.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/rakutens/Spark-X2.6-4B-quantized-noloop-GGUF
- Modelo base de esta variante: https://huggingface.co/abenzerps/Spark-X2.6-4B-Quantized
- Conversión GGUF de origen: https://huggingface.co/graydini/Spark-X2.6-4B-heretic-noloop-headrow-GGUF
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Autor original: https://huggingface.co/XHToken
- llama.cpp: https://github.com/ggml-org/llama.cpp
- comfy-kitchen: https://github.com/comfyanonymous/comfy-kitchen
