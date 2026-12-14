# veripazari/Mecellem-Qwen3-1.7B-TR

## Resumen

Mecellem-Qwen3-1.7B-TR es un modelo de lenguaje especializado en el dominio juridico turco, desarrollado originalmente por newmindai y archivado en Hugging Face por VeriPazari. Se construye sobre Qwen3-1.7B mediante un proceso de preentrenamiento continuado (continual pre-training, CPT) de aproximadamente 225 mil millones de tokens estructurado en cuatro fases de curriculum learning, disenado para adaptar el modelo al turco juridico sin perder sus capacidades generales. La arquitectura es un transformer decoder-only de 1.700 millones de parametros con Grouped Query Attention (GQA), 28 capas y una ventana de contexto maxima de 40.960 tokens, segun la model card.

El modelo aborda un problema concreto: los modelos multilingues genericos rinden por debajo de lo deseable en terminologia juridica turca, un dominio con vocabulario tecnico denso y estructuras normativas largas y complejas. El CPT con curriculum progresivo (de textos generales cortos a documentos normativos largos) logra, segun el autor, una reduccion del 36,2 % en perplejidad sobre texto juridico turco respecto al Qwen3-1.7B base. El entrenamiento se ejecuto en el supercomputador MareNostrum 5 del BSC con GPUs NVIDIA H100 de 64 GB, usando NVIDIA NeMo con Megatron-Core en precision BF16.

Es relevante ahora porque demuestra que un modelo pequeno (1.7B) puede especializarse en un dominio vertical mediante CPT a gran escala de tokens, manteniendo licencia Apache 2.0 y un coste de inferencia contenido. Su tamano permite desplegarlo en GPUs de consumo, lo que lo hace atractivo para prototipos de asistentes juridicos en turco sin depender de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con Grouped Query Attention (GQA), SwiGLU, RoPE y RMSNorm |
| Parametros totales | 1.700 millones (2.031.739.904 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (max position embeddings) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors BF16) |
| Idiomas soportados | Turco (tr) e ingles (en); datos adicionales de espanol, arabe, ruso y chino durante el CPT |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 28 |
| Hidden size | 2.048 |
| FFN hidden size | 6.144 |
| Cabezas de atencion | 16 |
| Cabezas KV (GQA) | 8 |
| Longitud de secuencia en entrenamiento | 4.096 tokens |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 decoder-only: 28 capas transformer con atencion de consultas agrupadas (16 cabezas de atencion y 8 cabezas KV), SwiGLU en la FFN con tamano oculto de 6.144, normalizacion RMSNorm y codificacion posicional rotatoria (RoPE) con un maximo de 40.960 posiciones. Sobre esta base, el CPT se ejecuta en cuatro fases de curriculum learning con un total de 250.739.476.454 tokens. La fase 1 (~3,7B tokens) usa textos academicos cortos y generales con deduplicacion semantica y filtrado de calidad FineWeb para estabilizar el cambio de idioma; la fase 2 (~57B) introduce contenido juridico con terminologia especifica y replay de datos academicos; la fase 3 (~165B) se centra en textos normativos largos y estructuralmente complejos (sentencias completas, legislacion, tesis); y la fase 4 (~24,9B) consolida el conocimiento con documentos de complejidad mixta.

El corpus combina fuentes juridicas turcas (Yargitay: 10,3M secuencias y ~3,43B tokens; Danistay: 151K secuencias y ~0,11B tokens; YOKTEZ: 21,1M secuencias y ~9,61B tokens tras procesamiento DocsOCR) con datos generales turcos (FineWeb2 y CulturaX, 212M secuencias y ~96,17B tokens), mas categorias adicionales de ingles, matematicas, codigo Python y contenido multilingue. El entrenamiento uso NVIDIA NeMo con Megatron-Core, optimizador Adam con schedule coseno (learning rate maximo 5e-5, minimo 5e-6), weight decay 0,01, warmup dependiente de fase (200-2.340 pasos) y precision BF16 mixta. La infraestructura fue MareNostrum 5 ACC (BSC) con nodos de 4x H100 64GB SXM, 80 nucleos CPU y 512 GB DDR5, interconexion InfiniBand de 800 Gb/s y NVLink intra-nodo; la fase 3 escalo a 100 nodos y 400 GPUs con 7,35M tokens/s y un MFU mediano del 20,3 %. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en turco e ingles, con especial refuerzo en registro juridico y administrativo turco.
- Comprension y redaccion sobre terminologia legal: sentencias, legislacion, dictamenes y textos academicos juridicos.
- Razonamiento sobre documentos largos y estructuralmente complejos gracias a la ventana de contexto de 40.960 tokens.
- Capacidades generales de lenguaje preservadas del Qwen3 base (el CPT incluye datos generales, ingles, matematicas y codigo Python).
- Soporte de conversacion multi-turno (el modelo se etiqueta como conversational en el Hub).
- Capacidades multilingues limitadas a turco e ingles como idiomas declarados, con exposicion secundaria a espanol, arabe, ruso y chino durante el entrenamiento.
- Tool calling y function calling: no se documenta soporte explicito en la informacion disponible.
- Modo thinking o razonamiento extendido: no se documenta en la informacion disponible.
- Vision y audio: no soportados.

## Casos de uso

- Asistencia en redaccion juridica: generar borradores de escritos, demandas o dictamenes en turco aprovechando el vocabulario tecnico aprendido en el CPT; adecuado porque el modelo ha visto millones de secuencias de Yargitay y Danistay.
- Resumen de sentencias y resoluciones: condensar documentos judiciales largos dentro de la ventana de 40.960 tokens, util para despachos que necesitan sintesis rapida de expedientes.
- Busqueda y respuesta sobre legislacion: construir un asistente RAG que recupere articulos normativos y use el modelo para explicarlos o relacionarlos, apoyandose en su familiaridad con el lenguaje normativo turco.
- Analisis de tesis academicas: procesar textos de YOKTEZ (fuente principal del corpus) para extraer argumentos, citas o comparativas entre doctrinas juridicas.
- Prototipado de chatbots legales en entornos con recursos limitados: su tamano de 1.7B permite desplegarlo en una sola GPU de consumo para demos y pruebas de concepto antes de escalar a modelos mayores.
- Traduccion tecnica turco-ingles en contexto juridico: apoyar la traduccion de contratos o documentos administrativos, con la cautela de revisar terminologia especializada.
- Generacion de codigo auxiliar y automatizacion de pipelines: aunque no es su foco, el corpus incluye Python y el modelo conserva capacidades del Qwen3 base para tareas de scripting en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento reportado por el autor es una reduccion del 36,2 % en perplejidad sobre texto juridico turco respecto al Qwen3-1.7B base. No se dispone de comparaciones numericas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4 GB solo para pesos (2.031.739.904 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,5-3,5 GB; en 4 bits: aproximadamente 1,5-2,5 GB (estimaciones a partir del numero de parametros; no confirmadas en la model card).
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion con contexto largo; RTX 4090, RTX 4080 o RTX 3090 para uso en consumer.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp u Ollama mediante conversion a GGUF (la conversion no esta confirmada en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mecellem-Qwen3-1.7B-TR | 1,7B | 40.960 | Juridico turco (CPT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | 40.960 (segun arquitectura Qwen3) | Generalista multilingue | Apache 2.0 | Hugging Face |
| Modelos juridicos turcos de mayor tamano | No disponible | No disponible | Juridico turco | No disponible | No disponible |

La comparacion cuantitativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada. El Qwen3-1.7B base es la referencia directa, ya que el modelo se obtiene de el por CPT y el autor reporta una mejora del 36,2 % en perplejidad juridica.

## Limitaciones y advertencias

- Riesgo de alucinacion juridica: el modelo puede generar citas, articulos o jurisprudencia inexistentes; en un dominio legal esto es critico y exige verificacion humana obligatoria.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse con corpus judicial y web turco, puede heredar sesgos presentes en esas fuentes.
- Cobertura linguistica limitada: los idiomas declarados son turco e ingles; el rendimiento en espanol, arabe, ruso o chino, aunque presentes en el corpus, no esta garantizado.
- Contexto: la ventana maxima es de 40.960 tokens, pero el entrenamiento uso secuencias de 4.096 tokens; el rendimiento en contextos muy largos puede degradarse y no esta evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las obligaciones de atribucion y las condiciones de la licencia del modelo base Qwen3.
- Estado del repositorio: es un archivo de terceros (VeriPazari) con 0 descargas y 0 likes en el momento de la consulta; la fuente original es newmindai/Mecellem-Qwen3-1.7B-TR.
- Despliegue en produccion: no hay datos publicados de latencia, throughput ni evaluaciones de robustez; conviene validar con un conjunto de prueba propio antes de usar en entornos reales.
- Ausencia de datos de benchmarks estandar: no se puede comparar objetivamente con otros modelos en tareas generales.

## Enlaces

- Modelo en Hugging Face (archivo): https://huggingface.co/veripazari/Mecellem-Qwen3-1.7B-TR
- Modelo original: https://huggingface.co/newmindai/Mecellem-Qwen3-1.7B-TR
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper: https://arxiv.org/abs/2601.16018
- Repositorio de codigo: https://github.com/newmindai/mecellem-models
- Plataforma del archivo: https://veripazari.com.tr
