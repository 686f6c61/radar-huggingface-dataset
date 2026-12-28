# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit es el checkpoint listo para ejecutar de la familia DeepSeek-V4.1-Flash-1214, publicado por el usuario zerozik sobre el cuantizado de Mia-AiLab y con una capa de abliteración preinjertada procedente de drowzeys. Se distribuye en formato EXL3 v3 a 2,9 bits por peso con código de libro `mul1`, pensado para servirse con exllamav3 sobre dos NVIDIA DGX Spark (GB10, 256 GB de memoria unificada) en configuración de doble carril 200GbE. El modelo es multimodal (image-text-to-text), usa arquitectura MoE con 256 expertos enrutados y un experto compartido, soporta tool calling con gramáticas XGrammar y mantiene 1M de contexto nativo con un drafter MTP (DSpark).

Su relevancia reciente radica en que permite ejecutar en mesa de escritorio con dos nodos lo que típicamente exige un clúster de H100, gracias a un cuantizado agresivo de 2,9 bpw que ocupa unos 199 GiB en disco (41 shards EXL3) más las tablas Engram externas. La variante abliterallada elimina el rechazo sistemático de determinadas respuestas mediante una modificación quirúrgica de 104 tensores (las proyecciones `wo_b` de las capas 10 a 35), menos del 0,25 % de los pesos totales, requantizadas a 5,0 bpw. El resto del modelo (expertos, torre de visión BF16, drafter MTP, embeddings, LM head y tokenizer) permanece idéntico bit a bit al cuantizado original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (256 expertos enrutados + 1 compartido), torre de visión BF16, drafter MTP DSpark, tablas Engram |
| Parámetros totales | 106.379.293.010 (~106,4 mil millones) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantización | EXL3 v3 a 2,9 bits por peso (`mul1`, 41 shards); `wo_b` de capas 10-35 en EXL3 5,0 bpw `mul1`; visión en BF16 |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso de mezcla de expertos con 256 expertos enrutados y un experto compartido por capa, complementado con tablas de memoria Engram externas (shards 47 y 48) que deben empaquetarse a partir del modelo original de DeepSeek. Incluye además una torre de visión en BF16 para entrada image-text-to-text y un drafter de predicción multi-token (DSpark MTP) que habilita decodificación especulativa. El pipeline de cuantización utiliza EXL3 v3 con código de libro `mul1` y redondeo controlado; la capa de abliteración procede de `drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo` con parámetro λ=3,5 y anclaje de rango 1 sobre `wo_b`.

Los detalles sobre el dataset de pretraining del modelo base (número de tokens, composición, fase de RLHF o DPO) no están disponibles en la información proporcionada; la model card del cuantizado no los documenta. La innovación destacable de esta variante es la modificación quirúrgica exclusiva de 104 tensores (menos del 0,25 %), requantizando las proyecciones `wo_b` de las capas 10 a 35 desde MXFP8 anclado a EXL3 5,0 bpw con `mean_roundtrip_nmse = 0,001152`, de modo que el resto del checkpoint queda bit a bit idéntico al cuantizado original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana nativa de 1M tokens.
- Razonamiento y matemáticas en conversación, con modo de pensamiento gestionado por etiquetas think cuando el stack lo habilita.
- Generación de código y soporte de tool calling / function calling mediante gramática DSML con XGrammar, incluyendo los modos `tool_choice: "auto"`, `"required"` y `"none"` con supresión estricta.
- Capacidades multimodales image-text-to-text vía torre de visión BF16 (descripción de imágenes, preguntas sobre contenido visual).
- Multilingüe en inglés, chino y ruso.
- Decodificación especulativa DSpark MTP con poda no sesgada del drafter (`DS_EXPERT_TOPP=0,85`).
- Gestión avanzada de sesiones: rewind granular a nivel de página sobre prefijos KV editados y parking asíncrono en NVMe de sesiones largas.
- Routing MoE completo con 256 expertos sin truncado por top-p en prefill y verificación.

## Casos de uso

- Atención al cliente multilingüe: el modelo sostiene conversaciones largas en inglés, chino y ruso con hasta 1M tokens de contexto, permitiendo consultar historiales completos en una única ventana sin fragmentar.
- Generación de código con tool calling: se integra con pipelines que requieran invocar herramientas externas mediante gramática DSML y XGrammar (`tool_choice: "auto"` o `"required"`), devolviendo llamadas estructuradas fiables.
- Análisis documental largo con imagen y texto: gracias a la torre de visión BF16 y al contexto de un millón de tokens puede procesar informes extensos con figuras y responder preguntas cruzadas.
- Despliegue en investigación local de gran escala: dos DGX Spark de 256 GB unificados ofrecen una alternativa sin clúster GPU para explorar un MoE de 106B con cuantización EXL3 de 2,9 bpw.
- Evaluación de modelos abliterados: útil para estudiar la eficacia de la técnica de abliteración sobre proyecciones `wo_b` en capas 10-35, midiendo el impacto con el dataset de benchmarks publicado por el autor.
- Servicio conversacional con gestión de sesiones largas: las propiedades de rewind granular y parking en NVMe permiten servir múltiples sesiones simultáneas con prompts editados sin recomputar el prefijo entero.
- Razonamiento asistido con modo de pensamiento: indicado para tareas de análisis multietapa cuando el stack habilita la gestión de etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor referencia el dataset `zerozik/dsv41-1214-dgx-spark-benchmarks` en Hugging Face, pero los valores concretos no están reflejados en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa ~199 GiB en disco (41 shards EXL3) más las tablas Engram externas; diseñado para 2× NVIDIA DGX Spark (GB10, 256 GB de memoria unificada LPDDR5X) con doble carril 200GbE ConnectX-7 RoCEv2.
- GPU recomendadas: específicamente 2× DGX Spark para el perfil Full-IQ sin aproximación. No está documentado su funcionamiento en A100, H100, RTX 4090 u otras configuraciones en la información disponible.
- Cabida en GPU de consumo: no disponible. El tamaño del modelo (~199 GiB) descarta GPUs de consumo individuales; la configuración de doble DGX Spark es la documentada.
- Despliegue: exllamav3 con el stack MiaAI-Lab v1.6.1+ y parches 0160-0165, o bien el toolkit `npushkarev/dsv41-1214-dgx-spark-toolkit`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no están documentados para este checkpoint.
- Pool KV: FP8 MLA compartido de 2×1M tokens (`POOL_TOKENS=2097152`).
- Caché: `ENGRAM_CACHE=1468000` (2M tabla hash al 70 % de carga), `GRAPHS_MAX=48`, `PROGRAMS_MAX=128`, `SESSION_RAM_MIB=768`, `SESSION_DISK_KEEP=4`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor menciona pruebas de carga sostenidas de 9+ horas con ventanas de 49K-256K en múltiples sesiones, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit (zerozik) | 106,4B | 1M | EXL3 2,9 bpw + abliteración | MIT | safetensors / ExLlamaV3 |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | 106,4B | 1M | EXL3 2,9 bpw | MIT (presumiblemente, no disponible en detalle) | safetensors / ExLlamaV3 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~106B | 1M | BF16/MXFP8 original | No disponible en detalle | No disponible |

La diferencia principal respecto al cuantizado de Mia-AiLab está en la capa de abliteración preinjertada sobre 104 tensores y el dataset adicional de benchmarks sobre DGX Spark; el resto de pesos es idéntico bit a bit. Frente al modelo original de DeepSeek, esta variante reduce el peso a 2,9 bpw, sacrificando fidelidad numérica para permitir ejecución en 2× DGX Spark.

## Limitaciones y advertencias

- El modelo está abliterallado: se han eliminado las direcciones de rechazo en las proyecciones `wo_b` de las capas 10-35, por lo que puede producir contenido que el modelo base rechazaría. Debe usarse con filtros de seguridad externos en producción.
- Sesgos: heredados del pretraining del modelo base; la información disponible no documenta análisis de sesgos específicos.
- Riesgo de alucinación: sin datos de benchmarks en la información, no se puede caracterizar; es un riesgo estándar en modelos conversacionales locales.
- Limitaciones de idioma: solo se declaran inglés, chino y ruso; el castellano no está entre los idiomas soportados oficialmente.
- Requisitos de despliegue muy específicos: exige entrenamiento/ajuste de stack MiaAI-Lab v1.6.1+ con parches 0160-0165, tablas Engram externas (shards 47 y 48) y verificación de arranque sobre coincidencia bit a bit (`ENGRAM_X8=1`); un byte distinto aborta el arranque.
- Restricciones de licencia: licencia MIT, uso comercial permitido. No consta restricción adicional por parte de los autores del cuantizado o abliterado.
- Caveat de producción: el modelo no está documentado ni optimizado para GPUs distintas de la configuración dual DGX Spark; la revisión de requisitos de memoria detallados es obligatoria antes de invertir en infraestructura.
- La cuantización a 2,9 bpw puede degradar la precisión numérica frente al modelo base en tareas de código o matemáticas; conviene validar con la propia suite antes de sustituir un modelo de referencia.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Modelo base cuantizado: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay de abliteración: https://huggingface.co/drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo
- Overlay ligero (651 MB): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Toolkit de configuración: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
- Stack MiaAI-Lab: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
