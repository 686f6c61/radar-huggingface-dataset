# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit es una cuantización en 4 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, empaquetada en formato MLX para su ejecución en Macs con Apple Silicon. El build lo firma netprojects y aplica una receta propia de cuantización sensible a la importancia de cada grupo de pesos, denominada LayerFit v3, con la que busca acercarse a la fidelidad numérica del modelo original sin aumentar el tamaño del archivo.

El modelo de base es un transformer de mezcla de expertos (MoE) con 30B parámetros totales y aproximadamente 3B activos por token, pensado por NVIDIA para codificación agéntica, uso de herramientas y razonamiento. Su ventana de contexto alcanza 1M de tokens. Esta variante pesa 18.9 GB en el repositorio y está pensada para Macs de 32 GB de memoria unificada o superiores; el autor mantiene además builds en 8, 6, 3, 2.5, 2 y 1.75 bits, así como ficheros GGUF para llama.cpp.

Su relevancia radica en que expone localmente en hardware de consumo un modelo agéntico de gran tamaño con soporte de tool calling, y lo hace con un esquema mixto de precisión (expertos en 4 bits, capas de atención, Mamba y expertos compartidos en 8 bits, embeddings en 8 bits, routers y normalizaciones en BF16) documentado con métricas de divergencia respecto al original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con capas Mamba (arquitectura `nemotron_h`), 23 capas de expertos con 128 expertos cada una |
| Parámetros totales | 30B (aproximadamente, según el nombre del modelo) |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 4 bits en expertos; 8 bits en atención, capas Mamba, expertos compartidos, embeddings y capa de salida; BF16 en routers y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en el repositorio) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura de base combina atención, capas Mamba y mezcla de expertos en un esquema híbrido `nemotron_h` de NVIDIA. El modelo contiene 23 capas MoE con 128 expertos en cada una, de los cuales se activa un subconjunto por token para dar unos 3B parámetros activos sobre 30B totales. La model card atribuye al modelo base un entrenamiento orientado a codificación agéntica, uso de herramientas y razonamiento; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable de este build es la receta LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos según la importancia de sus entradas medida sobre texto de muestra. En Cascade 3, cada experto se redondea con el texto que realmente se enruta hacia él y se conserva el redondeo que minimiza la divergencia sobre texto retenido. El texto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluyendo el conjunto de calibración de oMLX (Apache-2.0). El autor reporta que, al mismo tamaño, LayerFit v3 reduce la KL de 0,020 a 0,012 sobre respuestas propias del modelo y de 0,054 a 0,040 sobre documentos, comparado con redondear cada peso por separado. La receta completa está en `layerfit-recipe.json`.

## Capacidades

- Generación de texto conversacional y razonamiento, con etiquetas think para modos de pensamiento extendido según la modelación del modelo base.
- Uso de herramientas (*tool calling*) verificado por el autor en este build.
- Codificación y tareas orientadas a agentes, incluido razonamiento multi-paso, según el propósito declarado del modelo base.
- Ventana de contexto de hasta 1M tokens para diálogos o documentos largos.
- Capacidades multilingües: el conjunto de calibración incluye varios idiomas, pero no se publica la lista de idiomas soportados.
- Ejecución nativa en Apple Silicon mediante mlx-lm, sin necesidad de código remoto en la versión estándar.

## Casos de uso

- Asistente de programación local en Mac: el modelo acepta tool calling y puede integrarse en editores o flujos de terminal del desarrollador, aprovechando su contexto de 1M tokens para analizar repositorios completos sin trocear en exceso.
- Flujos agénticos multi-paso en local: con una ventana de 1M tokens, el modelo mantiene el estado de conversaciones largas con múltiples llamadas a herramientas, útil para tareas tipo automatización de terminal o investigación documental sin exponer datos a la nube.
- Procesamiento de documentos extensos: resúmenes, extracción estructurada y preguntas y respuestas sobre informes, contratos o codebases que superen los 100k tokens, donde los modelos de menor contexto obligan a particionado y pérdida de trazabilidad.
- Atención a desarrolladores y soporte técnico: atención multi-turno con historial largo y consulta a bases de conocimiento mediante llamadas a herramientas, desplegado en un portátil Mac sin GPU dedicada.
- Prototipado de agentes de razonamiento: el modelo soporta modos de pensamiento extendido y es adecuado para iterar en local sobre prompts de razonamiento y evaluación de cadenas de pensamiento antes de pasar a un despliegue en servidor.
- Inferencia en entornos sin conexión: en Macs de 32 GB, este build de 18.9 GB permite ejecutar un modelo de 30B MoE sin conexión a Internet, adecuado para entornos con requisitos de soberanía del dato o trabajo de campo.
- Calibración y estudio de cuantización: las métricas de divergencia publicadas (KL de 0,012 en respuestas propias y 0,040 en documentos, 46/50 en GSM8K) permiten usar este build como referencia en experimentos de cuantización en MLX.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad respecto al modelo original y el resultado en GSM8K que el autor incluye en su tabla comparativa interna de builds. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información proporcionada.

| Métrica | LayerFit 4-bit (este build) | Plain 4-bit (mismo tamaño) | oQ4e (build público de dsif2012) |
|---|---|---|---|
| Tamaño | 18.9 GB | 18.9 GB | 18.9 GB |
| Mismo siguiente token, respuestas propias | 96,7% | 95,6% | 96,7% |
| Mismo siguiente token, documentos | 92,2% | 90,8% | 92,1% |
| KL respuestas propias | 0,012 | 0,020 | 0,012 |
| KL documentos | 0,040 | 0,054 | 0,040 |
| GSM8K (50 preguntas) | 46/50 | 48/50 | No disponible |
| Memoria pico en las pruebas | 20,8 GB | 20,8 GB | No disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el autor indica que el build de 4 bits está pensado para Macs de 32 GB. En las pruebas publicadas, la memoria pico medida es de 20,8 GB, lo que deja margen para contexto y sistema.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (series M1/M2/M3/M4 Pro, Max o Ultra según configuración). Para builds de mayor precisión, el autor recomienda 48 GB (6 bits, 26,2 GB) y 64 GB o más (8 bits, 33,6 GB).
- Cabe en GPU de consumo en el ámbito Apple Silicon: sí, en Macs de 32 GB. No es un formato MLX ejecutable en GPUs NVIDIA o AMD consumer; para esas plataformas el autor publica ficheros GGUF en el repositorio Nemotron-Labs-Cascade-3-30B-A3B-GGUF.
- Opciones de despliegue: mlx-lm (versión estándar, sin `--trust-remote-code` para este build de 4 bits); los builds TCQ (2,5 y 1,75 bits) sí requieren `--trust-remote-code`. Para llama.cpp, usar la variante GGUF.
- Latencia y throughput estimados: no disponible; la información proporcionada no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Fidelidad/tamaño | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 4-bit (este build) | 30B totales, ~3B activos | 1M tokens | openmdw-1.1 | KL 0,012 / 0,040; GSM8K 46/50; 20,8 GB pico | MLX, Apple Silicon |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 8-bit | 30B totales, ~3B activos | 1M tokens | openmdw-1.1 | KL 0,0058 / 0,0155; GSM8K 47/50; 35,5 GB pico | MLX, Macs de 64 GB o más |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 3-bit | 30B totales, ~3B activos | 1M tokens | openmdw-1.1 | KL 0,026 / 0,083; GSM8K 47/50; 17,2 GB pico | MLX, Macs de 24 GB |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 2-bit | 30B totales, ~3B activos | 1M tokens | openmdw-1.1 | KL 0,090 / 0,221; GSM8K 47/50; 13,5 GB pico | MLX, Macs de 18 GB |
| Nemotron-Labs-Cascade-3-30B-A3B oQ4e (dsif2012) | 30B totales, ~3B activos | 1M tokens | No disponible | KL 0,012 / 0,040; GSM8K no disponible | MLX |
| Nemotron-Labs-Cascade-3-30B-A3B oQ3.5e (masaomi346) | 30B totales, ~3B activos | 1M tokens | No disponible | KL 0,032 / 0,084 | MLX, 15,2 GB |
| Nemotron-Labs-Cascade-3-30B-A3B GGUF | 30B totales, ~3B activos | 1M tokens | openmdw-1.1 según base | No disponible | llama.cpp |

## Limitaciones y advertencias

- La cuantización en 4 bits introduce divergencia respecto al original: el propio autor mide una KL de 0,012 en respuestas propias y 0,040 en documentos, y el resultado en GSM8K (46/50) es ligeramente inferior al de los builds en 6 y 8 bits (47-48/50). Para tareas sensibles a la precisión numérica conviene valorar los builds de mayor precisión.
- La pareja de nuestra comparativa con el build público oQ4e sugiere métricas muy cercanas (KL idénticos), lo que indica que el margen de mejora a este tamaño es reducido; no debe esperarse una fidelidad equivalente a la de 8 bits.
- No se publica la lista de idiomas soportados ni los sesgos conocidos del modelo base; el conjunto de calibración incluye varios idiomas, pero eso no equivale a una evaluación multilingüe.
- Riesgo de alucinación inherente a modelos de lenguaje de esta escala; no hay evaluación específica de tasas de alucinación en la información disponible.
- Restricciones de licencia: la licencia openmdw-1.1 debe consultarse en el enlace del autor (https://openmdw.ai/license/1-1/) antes de uso comercial; el repositorio la etiqueta como `other`.
- Ejecución limitada a Apple Silicon con mlx-lm; en otras plataformas hay que recurrir a los GGUF del autor.
- Los builds TCQ (2,5 y 1,75 bits) requieren `--trust-remote-code`, lo que implica ejecutar código del repositorio; este build de 4 bits no lo requiere.
- El tamaño de 18.9 GB y la memoria pico de 20,8 GB medidos en pruebas dejan poco margen en Macs de 24 GB; en esos equipos el autor recomienda los builds de 3 o 2.5 bits.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Build LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Build LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit TCQ 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build LayerFit TCQ 1.75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Repositorio GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build oQ8e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Catálogo de builds para Mac de netprojects: https://huggingface.co/netprojects
