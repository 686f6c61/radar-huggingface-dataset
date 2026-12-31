# Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF

## Resumen

CYBER-FROST-3.8-122726-GGUF es una escalera de cuantizaciones en formato GGUF para llama.cpp del modelo Blackfrost-AI/CYBER-FROST-3.8-122726, un modelo multimodal de tipo Mixture of Experts (MoE) orientado a ciberseguridad, ingenieria inversa, investigacion de seguridad y equipos rojos, azules y morados. Lo publica Zapdev-Labs y esta pensado para ejecutarse en hardware local o en un unico archivo GGUF, sin necesidad de sharding.

El modelo base emplea la arquitectura Qwen4ExpForConditionalGeneration: 48 capas (36 de atencion lineal y 12 de atencion completa), 512 expertos enrutados con Top-10 mas 1 experto compartido, y una ventana de contexto nativa de 262.144 tokens. Los metadatos del Hub indican 51.200.245.760 parametros totales (unos 51,2 B), mientras que la model card del autor afirma "~180B totalparameters, ~6B active"; esta discrepancia debe tenerse en cuenta. Incluye una capa MTP nativa para decodificacion especulativa y un encoder de vision ViT-G/14 de 27 bloques.

Es relevante ahora porque ofrece una via practica de desplegar un MoE multimodal de contexto muy largo en GPU de 24 GB a 80 GB mediante cuantizacion agresiva con imatrix, manteniendo intacta la parte de vision y con licencia Qwen Community 1.0. El repo ocupa 863,7 GB por incluir todas las variantes de cuantizacion y las tablas n-gram compartidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration: transformer MoE hibrido con atencion lineal y completa (48 capas: 36 lineales + 12 completas), 512 expertos enrutados Top-10 + 1 experto compartido, 1 capa MTP nativa |
| Parametros totales | 51.200.245.760 segun metadatos del Hub (la model card del autor indica "~180B total, ~6B active") |
| Parametros activos | ~6B segun la model card del autor |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, Q4_K_M, UD-IQ4_XS, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XS, UD-IQ1_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision y tablas n-gram ple en Q8_0 o BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 48 capas que combina 36 capas de atencion lineal con 12 capas de atencion completa, 512 expertos enrutados con seleccion Top-10 y un experto compartido, lo que permite un coste de inferencia bajo (~6B activos) sobre un total de parametros mucho mayor. Incorpora una capa MTP (Multi-Token Prediction) nativa de estilo EAGLE que actua como cabeza de decodificacion especulativa, retenida y cuantizada junto con el tronco en cada rung, sin necesidad de sidecar separado. Incluye ademas un encoder de vision ViT-G/14 de 27 bloques intacto, exportado como `mmproj-CYBER-FROST-3.8-BF16.gguf` (0,91 GB).

Las cuantizaciones se generaron con llama.cpp master (commit a08d6ab, con soporte qwen4exp) a partir del backbone BF16 nativo sin perdida (`--no-ple`) para los rungs Q8_0 a UD-IQ4_XS, y re-cuantizado desde el tronco Q8_0 (`--allow-requantize`) para los rungs UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XS y UD-IQ1_S. Todas usan una imatrix de WikiText-2 `train` (1.996 chunks de 512 tokens), recetas `--tensor-type-file` deterministas por rung y preservan en F32 exacto las normas, routers, bias y convoluciones depthwise. La tabla n-gram BF16 de 102,4 GB (`per_layer_token_embd.weight`, 16 cabezas hash, 320.001.536 filas de ancho 160) se exporta una sola vez a `ple/` y se comparte entre todos los rungs. No hay informacion disponible sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el material proporcionado.

## Capacidades

- Generacion de texto en conversaciones multi-turno con contexto muy largo (262.144 tokens nativos).
- Razonamiento multimodal: entrada image-text-to-text mediante el encoder ViT-G/14 de 27 bloques.
- Especializacion en ciberseguridad: investigacion de seguridad, ingenieria inversa, roles de red team, blue team y purple team.
- Soporte de tool calling y uso de herramientas (tag tool-use).
- Decodificacion especulativa mediante capa MTP nativa (1 capa, integrada en el tronco).
- Modo MoE con activacion Top-10 sobre 512 expertos, con ~6B parametros activos segun el autor.
- Compatible con endpoints y llama.cpp (endpoints_compatible).
- Capacidades multilingues limitadas: solo ingles.

## Casos de uso

- Analisis de ciberseguridad asistido por LLM: informes de vulnerabilidades, triaje de alertas y correlacion de logs con contexto largo, aprovechando la ventana de 262.144 tokens para ingerir incidentes completos.
- Ingenieria inversa asistida: explicacion de binarios y trazas junto a capturas o diagramas de arquitectura, usando la entrada multimodal de vision.
- Red team asistido: generacion de hipotesis de ataque y revisión de configuraciones en entornos controlados, aprovechando la especializacion del modelo y el soporte de tool calling para encadenar pasos con scripts.
- Blue team y deteccion: resumen y clasificacion de hallazgos de sensores y SIEM con tool calling para consultar APIs internas; el contexto de 256K permite mantener historicos de sesion largos.
- Investigacion de seguridad con documentación tecnica extensa: analisis de RFC, papers y manuales de producto con una ventana de contexto amplia y vision para diagramas.
- Despliegue en entornos locales o air-gapped: ejecucion con llama.cpp en un solo GGUF, adecuado para laboratorios de seguridad sin acceso a la nube, con cuantizaciones desde UD-IQ1_S hasta Q8_0.
- Agentes multi-paso para tareas de reconocimiento y clasificacion: la capa MTP nativa permite decodificacion especulativa que reduce la latencia en flujos de agente con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Rungs disponibles y tamano del tronco (sin la tabla `ple` compartida): UD-IQ1_S 39,11 GB, UD-IQ2_XS 44,77 GB, UD-Q2_K_XL 50,29 GB, UD-IQ3_XXS 64,29 GB, UD-IQ4_XS 76,45 GB, Q4_K_M 85,86 GB, UD-Q5_K_XL 91,58 GB, UD-Q6_K_XL 115,90 GB, Q8_0 136,60 GB.
- Companions obligatorios: `mmproj-CYBER-FROST-3.8-BF16.gguf` (0,91 GB) y tabla `ple/` compartida en Q8_0 o BF16.
- GPU de 24 GB (RTX 3090/4090): UD-IQ1_S (39,11 GB) y UD-IQ2_XS (44,77 GB) con offload de expertos a CPU; UD-Q2_K_XL (50,29 GB) con offload de expertos en GPU de 24 GB.
- GPU de 32 GB (RTX 5090): UD-IQ3_XXS (64,29 GB) con offload.
- GPU de 48 GB (RTX 6000, L40): Q4_K_M (85,86 GB) y UD-IQ4_XS (76,45 GB); UD-Q5_K_XL (91,58 GB) con KV profundo.
- 2x GPUs de 80 GB (A100/H100) o Mac de 128-192 GB: Q8_0 (136,60 GB) y UD-Q6_K_XL (115,90 GB).
- Mac de 32-64 GB: rungs UD-IQ1_S a UD-IQ3_XXS; Mac de 64-96 GB: Q4_K_M y UD-IQ5_K_XL.
- Opciones de despliegue: llama.cpp master (commit a08d6ab, soporte qwen4exp); los tags incluyen compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento en el material proporcionado para comparar contra modelos equivalentes; la comparativa se limita a datos estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CYBER-FROST-3.8-122726-GGUF (este) | 51,2 B segun Hub / autor indica ~180B total y ~6B activos | 262.144 | Qwen Community 1.0 | GGUF en llama.cpp |
| Blackfrost-AI/CYBER-FROST-3.8-122726 (base) | Segun model card del base: ~180B total, ~6B activos | 262.144 | Qwen Community 1.0 | Pesos originales del modelo base |
| Modelos MoE de la familia Qwen4Exp | No disponible en la informacion | No disponible | Qwen Community 1.0 | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles de forma oficial, por lo que no es adecuado para produccion en castellano sin evaluacion adicional.
- Optimizado para dominios de ciberseguridad y seguridad; puede ofrecer respuestas de menor calidad en tareas generales o creativas.
- Riesgo de alucinacion no medido: no hay benchmarks publicados.
- La discrepancia entre los 51,2 B de parametros del Hub y los "~180B total" de la model card del autor debe aclararse antes de planificar presupuesto de memoria.
- La cuantizacion UD-IQ1_S puede degradar notablemente la calidad respecto a Q8_0; las pruebas de evaluacion indican que los rungs bajos requieren offload de expertos y verificacion de calidad previa a produccion.
- La tabla n-gram `ple/` compartida y el `mmproj` son obligatorios para el funcionamiento completo, por lo que hay que descargar al menos tres archivos.
- Licencia Qwen Community 1.0: revisar los terminos de uso comercial del texto de licencia antes de desplegar en produccion.
- Uso en ciberseguridad: revisar politicas legales y de responsabilidad antes de emplear el modelo en actividades ofensivas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- Licencia: archivo LICENSE referenciado en la model card
- Degradado de cuantizaciones en el repo: Q8_0/, UD-Q6_K_XL/, UD-Q5_K_XL/, Q4_K_M/, UD-IQ4_XS/, UD-IQ3_XXS/, UD-Q2_K_XL/, UD-IQ2_XS/, UD-IQ1_S/
- Companions: `mmproj-CYBER-FROST-3.8-BF16.gguf` y tabla `ple/` en el raiz del repo
