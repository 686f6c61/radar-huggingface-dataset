# randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama

## Resumen

BeastLlama-dsv41-1214-v1 es un checkpoint cuantizado en EXL3 del modelo DeepSeek V4.1 Flash 1214, publicado por el usuario randomllama. Se trata de una build experimental (SuperV2 StageB, build `c66a`) pensada para ejecutarse en dos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con enlace RDMA y almacenamiento NVMe local, mediante un runtime EXL3 específico de DeepSeek V4.1, un empaquetador de rangos en tensor-parallel y las tablas Engram originales.

El checkpoint conserva los 384 expertos enrutados de cada capa objetivo, selecciona seis por token más el experto compartido e incluye pesos de visión y de predicción multi-token nativa. La longitud de contexto configurada es de 1.048.576 tokens. El repositorio ocupa 214,1 GB y los 41 ficheros safetensors suman 213.737.416.248 bytes; los metadatos del Hub indican 106.816.389.330 parámetros.

Su relevancia radica en que demuestra la viabilidad de servir un modelo MoE de gran escala con cuantización de ~3 bits por peso en hardware de escritorio de gama alta (dos DGX Spark), con resultados medidos de decodificación y recuperación de largo contexto, aunque con limitaciones explícitas de latencia y de uso autónomo de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v41), con pesos de visión y predicción multi-token nativa |
| Parámetros totales | 106.816.389.330 (metadatos del Hub) |
| Parámetros activos | No disponible (se seleccionan 6 de 384 expertos enrutados por token más el experto compartido) |
| Longitud de contexto | 1.048.576 tokens (configurada) |
| Tipos de cuantización | EXL3 mixta con codebook `mul1`; `avg_bits=2.9988` en config; 2,95694 bits por peso medidos en expertos enrutados (incluyendo escalas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (41 shards, 213.737.416.248 bytes) + tokenizer, template, índice, config, dos ficheros de draft-head y manifiestos de checksums |

## Arquitectura y entrenamiento

El modelo base es DeepSeek V4.1 Flash 1214, un transformer de tipo Mixture-of-Experts con 384 expertos enrutados por capa objetivo y un experto compartido; en inferencia se activan seis expertos por token. El checkpoint incorpora además cabezas de visión y de predicción multi-token nativa (multi-token prediction), lo que permite decodificación especulativa con los dos ficheros de draft-head incluidos en el repositorio.

Esta release no es un entrenamiento nuevo, sino una cuantización EXL3 (SuperV2 StageB, build `c66a`) del modelo base. La cuantización usa precisión fraccionaria mixta con el codebook `mul1`, con un promedio configurado de 2,9988 bits y 2,95694 bits por peso medidos en los expertos enrutados incluyendo escalas. El despliegue requiere un runtime EXL3 de DeepSeek V4.1, un tensor-parallel rank packer (TP=2) y las dos tablas Engram originales del modelo base (203.073.077.576 bytes por nodo). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo con etiquetas think (Thinking) y sin ellas (No-Think), según las pruebas Tool-Eval del autor.
- Capacidades de visión, gracias a los pesos de visión incluidos (requiere mantener el checkpoint completo en el nodo head).
- Predicción multi-token nativa con draft-heads incluidas, orientada a decodificación especulativa.
- Recuperación de largo contexto: 24/24 en recuperación de dos saltos a profundidades de 16K a 128K tokens.
- Soporte de tool calling simulado: 197/218 en Thinking y 207/218 en No-Think en pruebas Tool-Eval de cuatro vías.
- Generación de código, prosa y salida estructurada (medidos en el benchmark del autor).
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos con contexto de hasta 1M tokens: el modelo mantiene recuperación de dos saltos fiable hasta 128K en las pruebas publicadas, lo que permite resumir o consultar contratos, informes o bases de código completas en una sola pasada.
- Asistente de código en local sobre dos DGX Spark: con 72,72 tokens/s en decodificación de código, es adecuado para autocompletado y generación de parches en entornos con requisitos de privacidad donde no se puede usar API externa.
- Procesamiento de documentos con visión: al incluir pesos de visión, puede extraer información de capturas, diagramas o páginas escaneadas en flujos de digitalización internos.
- Generación de salida estructurada (JSON, formularios): los 127,31 tokens/s en decodificación estructurada lo hacen apto para pipelines de extracción de datos y rellenado de esquemas.
- Evaluación de agentes con tool calling en entorno simulado: las pruebas Tool-Eval indican que puede encadenar llamadas a herramientas, siempre con permisos y confirmación para acciones de escritura.
- Inferencia batch de larga duración en infraestructura propia: con dos nodos GB10 y TP=2, permite servir un MoE de ~107B parámetros sin depender de GPUs de centro de datos.
- Investigación sobre cuantización extrema (~3 bits): sirve como referencia reproducible para estudiar el impacto de EXL3 en calidad y latencia en modelos MoE grandes.

## Benchmarks y rendimiento

Resultados publicados por el autor en SparkModelBench (dos DGX Spark, TP=2, 22 de diciembre de 2026, relojes de GPU de serie, RoCE de doble raíl, esfuerzo `xhigh`):

| Medida | Resultado |
|---|---|
| SparkIndex 2.2 (global) | 75,4402 (25/25 calidad, 20/20 fidelidad; 1.º de 7 entradas en el tablero two-Spark DeepSeek V4.1 Flash) |
| RigMark Quality | 12/12 comprobaciones de trabajo, 11/12 conversaciones finalizadas |
| Finalización de decodificación | 15/15 |
| Recuperación de dos saltos | 24/24 a profundidades de 16K a 128K |
| Prompt NLL | 1,302225 corto; 0,558421 largo 32K; 54.957 tokens puntuados, cero valores no finitos |
| Decodificación mediana (código / prosa / estructurado) | 72,72 / 48,66 / 127,31 tokens/s |
| Primera salida en frío 32K / 256K | 8,142 / 61,449 segundos |
| Cuatro peticiones largas escalonadas | 12/12 completadas en tres rondas; 33,93 s de mediana de tiempo total, 17,04 s de primer token más lento, 485,17 ms de pausa visible más larga |
| Tool-Eval simulado (Thinking / No-Think) | 197/218 con 2 avisos / 207/218 sin avisos |

La conversación `statement-redact` alcanzó el límite de 300 segundos (304,6 s registrados con la evaluación), aunque superó la comprobación pública y las dos ocultas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: dos NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada cada uno; el pack de rango 0 ocupa 107.756.449.056 bytes y el de rango 1, 107.756.876.241 bytes.
- Almacenamiento: 214,1 GB para el checkpoint, más 203.073.077.576 bytes por nodo para las tablas Engram, más espacio temporal para packs, imágenes de runtime y build.
- Red: enlace RDMA rápido (el benchmark usó RoCE de doble raíl) y NVMe local.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.); el diseño está específicamente orientado a dos DGX Spark con TP=2.
- Despliegue: runtime EXL3 de DeepSeek V4.1, tensor-parallel rank packer y las tablas Engram originales; no es posible cargarlo con Transformers estándar. El repositorio GitHub del autor incluye fuentes del motor, scripts de lanzamiento y GPU kit.
- Latencia y throughput: 72,72 / 48,66 / 127,31 tokens/s medianos (código / prosa / estructurado); primera salida en frío de 8,142 s a 32K y 61,449 s a 256K; primer token más lento de 17,04 s en peticiones largas escalonadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeastLlama-dsv41-1214-v1 (este) | 106,8B totales (MoE, 6+1 expertos activos) | 1.048.576 | SparkIndex 75,4402; 72,72 tok/s código en 2x DGX Spark | MIT | Hugging Face, build experimental |
| DeepSeek V4.1 Flash 1214 (base) | 106,8B+ (incluye tablas Engram) | 1.048.576 | No disponible | No disponible | Hugging Face (deepseek-ai) |
| Otras entradas del tablero two-Spark DeepSeek V4.1 Flash | No disponible | No disponible | Por debajo de BeastLlama en SparkIndex (1.º de 7) | No disponible | SparkModelBench |

No se dispone de datos detallados de las seis entradas restantes del tablero para una comparación cuantitativa completa.

## Limitaciones y advertencias

- Release experimental: el autor indica que los objetivos internos para peticiones largas escalonadas (10 s de primer token más lento, 26 s de mediana de tiempo total, 200 ms de pausa máxima) no se cumplieron (17,04 s, 33,93 s y 485,17 ms respectivamente).
- Precisión en contexto completo no verificada: las pruebas de recuperación a 128K usaron prompts renderizados de 72.325 tokens de mediana; la precisión al límite configurado de 1M tokens queda sin probar.
- Uso de herramientas no certificado: en pruebas simuladas el modelo puede actuar antes de recibir el resultado de una herramienta requerida; hay que exigir permisos y confirmación para escrituras, mensajes y transacciones.
- La puntuación de SparkModelBench no certifica uso autónomo de herramientas, cargas de trabajo de día completo ni equivalencia con cuatro Sparks.
- Despliegue no estándar: requiere runtime EXL3, rank packer, tablas Engram por nodo y un procedimiento de preparación propio; una carga con Transformers no reproduce el entorno.
- Sesgos, idiomas soportados y riesgo de alucinación: no disponible en la información proporcionada.
- Licencia MIT en el checkpoint, pero conviene verificar las condiciones del modelo base DeepSeek V4.1 Flash 1214 antes de uso comercial.
- La cuantización a ~3 bits por peso puede degradar la calidad respecto al modelo base; no hay comparación publicada frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1214-BeastLlama
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio GitHub (receta, motor y scripts): https://github.com/random-llama/DeepSeek-V4.1-Flash-1214-BeastLlama
- Envío de benchmark: https://github.com/Enntity/sparkmodelbench/pull/164
- Resultados originales: https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/result.json
- Configuración de servicio: https://github.com/Enntity/sparkmodelbench/blob/13805ee71e384d45d202e584f51c7bc9cb9d4488/leaderboard/runs/deepseek-v41-flash-1214-beastllama-c66a-tp2/RECIPE.md
- Tablero SparkModelBench: https://enntity.github.io/sparkmodelbench/?tier=tp2-256gb&model=DeepSeek-V4.1-Flash
