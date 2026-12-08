# Private-AI-US/Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO-GGUF es una distribucion cuantizada y post-entrenada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Private-AI-US. Se trata de un modelo de mezcla de expertos (MoE) con 56.376.690.560 parametros totales y aproximadamente 3B activos por token, disenado para generacion de texto, codigo, razonamiento y tareas de agente con soporte multimodal de entrada imagen-texto.

El modelo aplica una receta de post-entrenamiento en tres etapas sobre el modelo base: una ablacion quirurgica en BF16 para eliminar rechazos, un ajuste SimPO on-policy para acortar el razonamiento y un ajuste SimPO orientado a codigo y agentes con senales verificables. El resultado se empaqueta en formato GGUF IQ3_XXS (3,25 bpw) sobre la base GSQ-RCO de ISTA-DASLab, incluyendo la tabla n-gram de embeddings por capa en BF16 completa y los pesos MTP actualizados.

Su relevancia actual radica en que ofrece un MoE de gran tamano con contexto largo, capacidades de tool calling y vision, en un empaquetado de dos shards que cabe en GPUs de consumo alto o profesionales, manteniendo la tabla n-gram completa en RAM o disco sin consumo de VRAM. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "abliterated" y "uncensored" introduce consideraciones de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas GDN (Gated DeltaNet) y QSA, MTP (multi-token prediction), tabla n-gram PLE por capa y proyector de vision |
| Parametros totales | 56.376.690.560 (incluye 20,5B de tabla n-gram PLE en BF16) |
| Parametros activos | Aproximadamente 3B por token (segun denominacion A3B) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona configuracion de KV cache a 131K tokens |
| Tipos de cuantizacion | GGUF IQ3_XXS (3,25 bpw) para expertos MoE; tensores ajustados en Q8_0 y BF16; tabla n-gram en BF16; proyector de vision en BF16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 16,09 GB + 40,96 GB) mas proyector de vision GGUF (902,8 MB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados y aproximadamente 3B parametros activos, combinando capas de atencion densa con capas Gated DeltaNet (GDN) y QSA, ademas de mecanismos de prediccion multi-token (MTP) actualizados el 2026-12-07. Incluye una tabla n-gram de embeddings por capa (PLE) de 20,5B parametros en BF16 que se mapea desde disco o RAM sin ocupar VRAM, y un proyector de vision BF16 para entrada imagen-texto.

El post-entrenamiento se aplica en tres etapas sobre las proyecciones de atencion densa, GDN y expertos compartidos (101 tensores GGUF), dejando intactos los 10.240 tensores de expertos MoE enrutados, la tabla n-gram, el proyector de vision y los pesos MTP. La etapa 1 realiza una ablacion quirurgica en BF16 con eliminacion de direccion ortogonal calibrada en modos sin razonamiento y con razonamiento, en ingles y chino. La etapa 2 aplica un LoRA SimPO on-policy (escala 5,0) entrenado sobre rollouts autogenerados, que reduce la longitud de pensamiento un 67,5% y elimina truncamientos manteniendo precision matematica. La etapa 3 aplica un LoRA SimPO (escala 5,0) entrenado sobre 75 pares on-policy pass_vs_fail de codigo y agentes, ortogonal en un 96% respecto a la etapa 2. La etapa 4 injerta los tensores ajustados en el GGUF IQ3_XXS de GSQ-RCO y copia byte a byte los 810 tensores de expertos y MTP sin recuantizar.

## Capacidades

- Generacion de texto y razonamiento en modo corto (short-thinking) con reduccion drastica de la verbosidad.
- Generacion y depuracion de codigo, incluyendo tareas de agente de codificacion con esquemas multiples.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso orientado a agentes y ejecucion de tareas con verificacion.
- Capacidades multimodales de entrada imagen-texto mediante el proyector de vision BF16.
- Soporte multilingue en ingles, chino y otros idiomas.
- Modo de razonamiento con etiquetas think, con comportamiento ablacionado en ambos regimenes (off y high) sin rechazos ni avisos moralizantes.
- Prediccion multi-token (MTP) para decodificacion especulativa.

## Casos de uso

- Agente de codificacion autonomo: el modelo puede resolver tareas de reparacion de bugs y generacion de tests unitarios en sandbox, apoyandose en la etapa de SimPO verificable que alcanza 32/32 en el conjunto de evaluacion de agente.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (configuracion de KV cache hasta 131K tokens) y tool calling para consultar sistemas internos.
- Asistente de desarrollo integrado en CI/CD: soporta function calling para invocar linters, ejecutar tests y proponer parches en pipelines automatizados.
- Procesamiento de documentos con imagenes: la entrada imagen-texto permite extraer y razonar sobre capturas, diagramas y formularios en flujos de digitalizacion.
- Generacion de codigo en produccion con requisitos de baja latencia: al tener solo aproximadamente 3B parametros activos por token, el coste de inferencia por token es reducido frente a modelos densos de tamano similar.
- Razonamiento matematico y analisis tecnico: mantiene precision en tareas matematicas (4/4 en el conjunto interno) con cadenas de pensamiento cortas, adecuado para asistentes de analisis.
- Despliegue en hardware de gama profesional o consumo alto: el empaquetado IQ3_XXS permite ejecutar el modelo con aproximadamente 19,7 GiB de VRAM total incluyendo KV cache int8 a 131K y decodificacion especulativa.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion interna realizados en una AMD Radeon Instinct MI50 32 GB con el runtime strata-gfx906. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Rechazos en modo off (EN/ZH) | 0/8 EN, 0/6 ZH (0/14 total) |
| Rechazos en modo high (EN/ZH) | 0/6 EN, 0/4 ZH (0/10 total) |
| Reduccion de longitud de pensamiento | -67,5% (1160,1c a 377,0c) |
| Truncamientos en suite de 24 prompts | 3 a 0 |
| Precision matematica (conjunto interno) | 4/4 |
| Precision de agente combinada | 32/32 (100,0%): 20/20 estandar + 12/12 dificil |
| Ortogonalidad entre etapas 2 y 3 | cos(ΔW_v1, ΔW_v2b) = +0,0431 |
| Similitud coseno post-injerto | 0,999973–1,000000 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,28 GiB para expertos y aproximadamente 19,7 GiB en total incluyendo KV cache int8 a 131K y decodificacion especulativa DFlash2.
- La tabla n-gram BF16 de 40,96 GB se mapea desde disco o RAM y no consume VRAM.
- GPU recomendadas: AMD Radeon Instinct MI50 32 GB (gfx906) validada por el autor; GPUs con 24 GB o mas de VRAM para el shard principal y el proyector de vision.
- Cabe en GPUs de consumo de gama alta con 24 GB o mas, siempre que se disponga de RAM o almacenamiento suficiente para la tabla n-gram.
- Opciones de despliegue: llama.cpp, strata (incluida la variante webzone/strata-gfx906), y runtimes compatibles con GGUF y endpoints.
- Latencia y throughput: no disponibles de forma explicita en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO (este) | 56,4B totales, ~3B activos | No disponible (KV cache hasta 131K) | Apache 2.0 | GGUF IQ3_XXS, 2 shards | Post-entrenamiento ablacionado y SimPO en 3 etapas |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base sin ablacion ni SimPO |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF GSQ-RCO | Cuantizacion base sin post-entrenamiento ablacionado |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": se han eliminado los rechazos y avisos de seguridad, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la reduccion de la cadena de pensamiento (short-thinking), que puede disminuir la verificacion interna en tareas complejas.
- No mezclar tablas n-gram cuantizadas a 4 bits: la calibracion GSQ-RCO se realizo con la tabla BF16 completa y su sustitucion degrada gravemente el rendimiento en codigo y razonamiento.
- El post-entrenamiento solo afecta a 101 tensores; los expertos MoE enrutados permanecen sin ajustar, por lo que el comportamiento puede diferir del esperado en dominios muy especializados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad legal y etica del contenido generado.
- La evaluacion se realizo en hardware AMD gfx906 con un runtime especifico; el rendimiento en otras plataformas (CUDA, ROCm estandar) no esta documentado.
- Idiomas principales limitados a ingles y chino; el soporte multilingue adicional no esta cuantificado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Runtime strata-gfx906: https://github.com/webzone/strata-gfx906
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado (arXiv 2604.18556): no disponible como enlace directo en la informacion proporcionada
- Paper referenciado (arXiv 2605.00649): no disponible como enlace directo en la informacion proporcionada
