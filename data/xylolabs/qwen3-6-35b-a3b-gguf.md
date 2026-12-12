# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Qwen3.6-35B-A3B-GGUF es una colección de cuantizaciones GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura "A3B" de su identificador. Xylolabs no entrena el modelo, sino que produce pesos cuantizados de precisión mixta para su uso con llama.cpp y otros motores compatibles con GGUF.

El problema que resuelve esta publicación es el de permitir la inferencia local de un modelo MoE de casi 35.000 millones de parámetros en hardware con memoria limitada, ofreciendo una escalera de cuantizaciones que va desde IQ1_S (7,484 GB) hasta Q8_0 (36,845 GB). Cada variante incluye métricas de divergencia KL frente al modelo BF16 de referencia, lo que permite elegir el compromiso entre tamaño y fidelidad de forma informada.

La relevancia actual reside en la combinación de licencia Apache 2.0, compatibilidad con endpoints y el ecosistema llama.cpp, y una documentación de precisión poco habitual en cuantizaciones de terceros: el autor publica KL media, KL por split (wiki, chat, held) y gráficas de top-1 match frente a tamaño. El repositorio ocupa 317,6 GB en total y acumula 13.640 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), modelo base Qwen3.6 |
| Parámetros totales | 34.660.610.688 |
| Parámetros activos | aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS-Q8_0, IQ4_NL, Q2_K, Q3_K_M, Q4_K_S, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura de mezcla de expertos: de los 34.660 millones de parámetros totales, solo un subconjunto reducido (del orden de 3.000 millones, a partir del sufijo A3B) se activa por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de representación de un modelo denso mucho mayor. La información proporcionada no detalla el número de expertos, la proporción de activación ni la composición del dataset de entrenamiento del modelo base.

La aportación técnica de esta publicación es el proceso de cuantización: Xylolabs emplea Full-Hessian Block-OBS combinado con Intra-Block GPTQ para generar pesos de precisión mixta. Según la model card, las variantes Q8_0, Q6_K e IQ3_XXS se actualizaron con un proceso de dos pasadas, y Q8_0 incorpora salida BF16 y proyecciones densas para garantizar monotonicidad estricta en las tres particiones de evaluación a lo largo de toda la escalera de cuantizaciones. El autor publica además el manifiesto (MANIFEST) y el CSV de precisión por tamaño (accuracy-by-size.csv) para reproducibilidad.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.6.
- Razonamiento multi-paso y matemáticas: capacidades propias de la familia Qwen3, aunque no se detallan en la información disponible para esta variante.
- Generación de código: no confirmado explícitamente en la model card, pero esperable en la familia Qwen3.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Multilingüismo limitado a inglés y coreano según los metadatos del repositorio.
- Modo thinking: no confirmado en la información disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Inferencia local mediante llama.cpp con soporte de offload a GPU (-ngl).

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (22,123 GB) o IQ4_XS-Q8_0 (19,536 GB) permite ejecutar un MoE de 35B en GPUs con 24 GB de VRAM, como la RTX 4090, manteniendo una KL media de 0,014858 y 0,019853 respectivamente.
- Despliegue en servidores con memoria muy limitada: las variantes IQ2_M (11,523 GB) e IQ2_S (9,421 GB) permiten servir el modelo en entornos con 12-16 GB de VRAM, aceptando una degradación medible (KL media de 0,141775 y pendiente respectivamente).
- Evaluación comparativa de cuantizaciones: los datos de KL por split (wiki, chat, held) y las gráficas de top-1 match permiten a un equipo de I+D seleccionar la cuantización óptima para su carga de trabajo concreta antes de desplegar.
- Atención al cliente automatizada en inglés y coreano: el modelo puede gestionar conversaciones multi-turno; la ventana de contexto no está documentada en la información disponible, por lo que debe validarse empíricamente antes de producción.
- Generación de texto y asistentes conversacionales autoalojados: la licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales, lo que facilita integraciones en productos propietarios.
- Prototipado rápido con llama.cpp: el comando `llama-cli -m Qwen3.6-35B-A3B-Q4_K_M.gguf -ngl 99` permite arrancar el modelo en minutos sin infraestructura de serving compleja.
- Pipelines de CI/CD para pruebas de regresión de modelos: la escalera de cuantizaciones con métricas KL publicadas permite integrar verificaciones de fidelidad en procesos automatizados de validación.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de cuantización frente al modelo BF16 de referencia. Se reproducen a continuación los datos disponibles:

| Cuantización | Tamaño (GB) | KL media | KL wiki | KL chat | KL held |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 7,484 | pendiente | pendiente | pendiente | pendiente |
| IQ1_M | 8,239 | pendiente | pendiente | pendiente | pendiente |
| IQ2_XXS | 9,497 | pendiente | pendiente | pendiente | pendiente |
| IQ2_S | 9,421 | pendiente | pendiente | pendiente | pendiente |
| IQ2_XS | 10,507 | pendiente | pendiente | pendiente | pendiente |
| IQ2_M | 11,523 | 0,141775 | 0,134445 | 0,086403 | 0,204478 |
| Q2_K | 12,291 | 0,117136 | 0,107824 | 0,071933 | 0,171652 |
| IQ3_S | 13,002 | pendiente | pendiente | pendiente | pendiente |
| IQ3_XXS | 13,211 | 0,081447 | 0,068922 | 0,043709 | 0,131711 |
| IQ3_M | 15,440 | pendiente | pendiente | pendiente | pendiente |
| Q3_K_M | 16,839 | 0,035828 | 0,030494 | 0,022506 | 0,054484 |
| Q4_K_S | 16,490 | pendiente | pendiente | pendiente | pendiente |
| IQ4_NL | 18,029 | pendiente | pendiente | pendiente | pendiente |
| IQ4_XS-Q8_0 | 19,536 | 0,019853 | 0,017360 | 0,012276 | 0,029922 |
| Q4_K-Q8_0 | 20,543 | 0,018408 | 0,015488 | 0,011777 | 0,027959 |
| Q4_K_M | 22,123 | 0,014858 | 0,012551 | 0,011227 | 0,020796 |
| Q5_K_M | 26,456 | 0,008724 | 0,007332 | 0,006504 | 0,012336 |
| Q6_K | 29,308 | 0,006908 | 0,006163 | 0,004780 | 0,009782 |
| Q8_0 | 36,845 | 0,004220 | 0,003856 | 0,003284 | 0,005521 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,5 GB (IQ1_S) y 36,8 GB (Q8_0) solo para los pesos; debe añadirse la memoria para KV cache y overhead del runtime, no cuantificada en la información disponible.
- GPU recomendadas:
  - RTX 4090 (24 GB): IQ4_XS-Q8_0 (19,536 GB) o Q4_K_M (22,123 GB) con margen limitado; Q3_K_M (16,839 GB) con margen amplio.
  - A100 40 GB / H100 80 GB: Q8_0 (36,845 GB) y Q6_K (29,308 GB) sin problemas.
  - GPUs de 12-16 GB: IQ2_M (11,523 GB), Q2_K (12,291 GB) o IQ3_XXS (13,211 GB).
  - GPUs de 8 GB: IQ1_S (7,484 GB) o IQ1_M (8,239 GB), con degradación notable (KL pendiente de publicación).
- Cabe en GPU de consumo: sí, desde IQ1_S hasta Q4_K_M en RTX 4090; Q5_K_M y superiores requieren GPU profesional o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por el tag endpoints_compatible, servicios compatibles con la API de endpoints. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parámetros activos, el throughput esperado es sustancialmente mayor que el de un denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B-GGUF | 34,66B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | 19 cuantizaciones, KL publicada |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de terceros del mismo base | 34,66B totales | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la información disponible |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE de ~35B con ~3B activos) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a cuantizaciones genéricas de terceros.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Alucinación: no se aportan datos específicos sobre tasas de alucinación del modelo base ni de las cuantizaciones.
- Degradación por cuantización: las variantes por debajo de 4,5 bits por peso (IQ1_S, IQ2_*, IQ3_*) presentan KL media entre 0,08 y 0,14, lo que implica una divergencia sustancial frente al BF16; el autor las etiqueta explícitamente como "for memory-limited use".
- Datos pendientes: diez de las diecinueve cuantizaciones (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_S, IQ3_M, IQ4_NL, Q4_K_S) no tienen métricas KL publicadas, por lo que su fidelidad no está verificada.
- Contexto: la longitud de contexto del modelo base no se documenta en la información disponible; debe consultarse la model card de Qwen/Qwen3.6-35B-A3B antes de desplegar en cargas con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B, que pueden incluir términos adicionales no reflejados en esta ficha.
- Repositorio de 317,6 GB: la descarga completa es costosa; se recomienda descargar solo el archivo GGUF de la cuantización elegida.
- Sin likes ni validación comunitaria: el repositorio tiene 0 likes pese a 13.640 descargas, lo que sugiere poca revisión por parte de la comunidad; conviene validar la calidad de las cuantizaciones de forma independiente.
- Fecha de creación futura (2026-11-14): el repositorio presenta marcas temporales posteriores a la fecha actual, lo que puede indicar metadatos inconsistentes o un entorno de prueba; verificar antes de confiar en las actualizaciones anunciadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
