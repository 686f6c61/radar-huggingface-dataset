# TensorFu/Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN es una cuantización mixta de precisión realizada por TensorFu sobre el modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un derivado de Qwen/Qwen4-35B-A3B refinado con DPO on-policy y sin capa de rechazo (uncensored). El checkpoint está diseñado específicamente para Apple Silicon con 48 GB o más de memoria unificada y para agentes de programación con contextos de 500K o más tokens.

La arquitectura es un transformer híbrido MoE que combina Gated DeltaNet (GDN), atención completa y Hyper-Connection, con un total de 56,8B parámetros lógicos y aproximadamente 3B activos por token (según la nomenclatura A3B). La cuantización emplea una ablación de sensibilidad de 7 vías para asignar precisión Q4_g64 a los expertos enrutados, Q6_g64 a las proyecciones principales de GDN, Q8_g64 a capas sensibles (hyper_connection, self_attn, shared_expert) y BF16 al encoder de visión, logrando una media efectiva de 4,742 bits/peso en el backbone de lenguaje.

Su relevancia radica en que demuestra una cuantización quirúrgica que evita el colapso de perplejidad del 4-bit uniforme (+14,25%) manteniendo un peso activo de solo 19,27 GB en GPU, con safetensors alineados a 16 bytes para cargas SIMD uint4 en Apple Silicon y soporte completo de multimodalidad, cabeza MTP especulativa y tabla PLE de n-gramas de 20B con offload a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Gated DeltaNet + Full Attention + Hyper-Connection) con MTP |
| Parametros totales | 56,823B lógicos (incluye 20,48B de tabla PLE y 0,447B de vision) |
| Parametros activos | Aproximadamente 3B (denominación A3B; no se detalla el desglose exacto) |
| Longitud de contexto | 500K+ (verificado a 506,8K en Apple M4 Pro 48 GB) |
| Tipos de cuantizacion | Mixta: Q4_g64 (expertos enrutados), Q6_g64 (GDN main y lm_head), Q8_g64 (capas sensibles), Q4_g32 (PLE), BF16 (visión y normas) |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 100% alineados a 16 bytes, 7 shards, 3.260 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa tradicional, más conexiones Hyper-Connection entre bloques. Sobre esta base, nokeepai/Qwen4-35B-A3B-Unbound v1.3 aplica DPO on-policy ligero para uso agéntico de herramientas, programación y pureza de idioma, además de restaurar la cabeza de salida de v1.0 sobre el cuerpo de v1.2 para eliminar fugas de caracteres cirílicos y contaminación del inglés. No se añade capa de rechazo, por lo que el modelo es uncensored.

La cuantización de TensorFu se realizó directamente desde el BF16 de v1.3 (commit 1cb3961cd5) mediante una ablación de sensibilidad de 7 vías. Los 256 expertos enrutados por capa (41 capas, 123 tensores switch_mlp) se cuantizaron a Q4_g64 con imatrix adaptativo de MoE de 1.024×512 y refinamiento Hessiano MACaQ, cubriendo el 99,962% de los expertos activos (31.476/31.488) con 722 tensores refinados y una reducción del error Hessiano del 8,7%. Las 30 proyecciones principales de GDN (in_proj_qkv, in_proj_z, out_proj; 90 tensores) se cuantizaron a Q6_g64, lo que reduce el ancho de banda del tronco denso en unos 240 MB por paso (19,27 GB activos frente a 19,51 GB). Las capas sensibles (hyper_connection, self_attn, shared_expert con g64 mejorado, in_proj_a/b, index_qk_proj, embed, ple, mtp) se mantuvieron en Q8_g64. El encoder de visión se preserva en BF16 (893 MB) con carga perezosa nativa en el parche mometal, sin sobrecoste de RAM en modo solo texto.

## Capacidades

- Generación de texto y razonamiento en contextos largos de más de 500K tokens.
- Programación y uso agéntico de herramientas (tool calling) gracias al DPO on-policy de v1.3.
- Razonamiento matemático y de múltiples pasos.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, encoder de visión BF16).
- Decodificación especulativa mediante cabeza MTP (Lightning MTP) para acelerar la inferencia.
- Tabla PLE de n-gramas de 20B con offload a SSD por mmap, que reduce el peso en RAM.
- Multilingüe con foco en inglés y chino.
- Modo uncensored sin capa de rechazo.
- Ejecución nativa en oMLX, mlx-vlm y el motor mometal (fork acelerado).
- Requiere trust_remote_code por los archivos Python del tokenizador y procesador multimodal (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py).

## Casos de uso

- Agentes de programación con contexto largo: el modelo puede mantener conversaciones y estado de repositorio de más de 500K tokens, con 282 tok/s medidos en una tarea real de programación de 19,5K y 0,16 s de TTFT a 506,8K, lo que lo hace adecuado para asistentes de IDE en Apple Silicon.
- Automatización de refactorizaciones multiarchivo: con tool calling y ventanas de 500K, puede analizar un repositorio completo y proponer cambios coordinados entre archivos sin perder contexto.
- Atención al cliente multi-turno en inglés y chino: el soporte multilingüe y la ventana extensa permiten gestionar conversaciones largas con historial completo, aunque la ausencia de capa de rechazo exige filtros externos.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto largo.
- Generación de código asistida con decodificación especulativa: la cabeza MTP reduce la latencia en producción, con 108,9 tok/s en caliente medidos en M4 Pro 48 GB.
- Investigación en modelos uncensored: útil para estudiar comportamientos sin capa de rechazo, evaluar sesgos y comparar con versiones alineadas, siempre en entornos controlados.
- Despliegue local en estaciones Apple Silicon: con 19,27 GB de pesos activos en GPU y offload de PLE a SSD, cabe en equipos de 48 GB de memoria unificada sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de inferencia y de calidad de cuantización:

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput en programación real | 282 tok/s | Tarea de 19,5K, Apple M4 Pro 48 GB, motor mometal |
| Throughput en caliente | 108,9 tok/s | Apple M4 Pro 48 GB |
| TTFT a 506,8K | 0,16 s | Apple M4 Pro 48 GB |
| Perplejidad 4-bit uniforme | +14,25% de colapso | 2.048 tokens evaluados, code + prose + math |
| Reducción de error Hessiano | -8,7% | 722 tensores refinados |
| Cobertura de expertos activos | 99,962% | 31.476 / 31.488 |
| Precisión media efectiva | 4,742 bits/peso (backbone) / 4,923 bits/peso (total) | Excluye PLE y visión en el primer valor |

## Requisitos de hardware

- VRAM/RAM estimada: 34,97 GB en disco o RAM completa; 22,17 GB con offload de PLE a SSD por mmap; 19,27 GB de pesos activos en GPU en modo texto con mometal.
- GPU recomendadas: Apple Silicon con 48 GB o más de memoria unificada (verificado en Apple M4 Pro 48 GB). No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no hay datos para GPU de consumo NVIDIA; el diseño está orientado a Apple Silicon de 48 GB o más.
- Opciones de despliegue: oMLX, mlx-vlm y el motor mometal (fork propio del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 282 tok/s en programación real de 19,5K, 108,9 tok/s en caliente y 0,16 s de TTFT a 506,8K en Apple M4 Pro 48 GB.
- Requisito de carga: trust_remote_code=True obligatorio por los archivos Python del tokenizador y procesador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia interna es la comparación con la cuantización 4-bit uniforme (MLX-4bit), que colapsa la perplejidad un +14,25% frente a la cuantización mixta de este checkpoint. Como alternativas de la misma categoría podrían considerarse el modelo base sin cuantizar (nokeepai/Qwen4-35B-A3B-Unbound v1.3 en BF16) y Qwen/Qwen4-35B-A3B, pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Modelo uncensored sin capa de rechazo: puede generar contenido sensible o inapropiado; requiere filtros y moderación externos en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que midan la tasa de alucinación tras la cuantización.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se centra en inglés y chino, con cobertura multilingüe no detallada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base uncensored y la carga con trust_remote_code implican ejecutar código Python del repositorio, lo que exige revisión de seguridad.
- Dependencia de Apple Silicon: el checkpoint está optimizado para MLX y mometal; no se garantiza funcionamiento en otros backends.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La tabla PLE de 20B requiere offload a SSD por mmap para caber en 48 GB; sin él, el peso completo es de 34,97 GB.
- El contexto de 500K+ se verificó en hardware concreto (M4 Pro 48 GB); el rendimiento en otros equipos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFu/Qwen4-35B-A3B-Unbound-oQ4e-Q6GDN
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
