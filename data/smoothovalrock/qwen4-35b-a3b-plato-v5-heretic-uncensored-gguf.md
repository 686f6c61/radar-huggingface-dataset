# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF es una cuantizacion GGUF derivada de Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos. El trabajo lo firma el usuario smoothovalrock (Clifford Swartz) y aplica ajustes quirurgicos propios orientados a eliminar los mecanismos de rechazo (abliteration/decensoring) y a mejorar el comportamiento agentico y el uso de herramientas. El repositorio acumula 14.433 descargas desde su creacion el 17 de diciembre de 2026.

El modelo parte de los pesos base de Qwen y construye encima un conjunto de deltas bajo la marca "Plato" (v5.5 Heretic-F16 y v5.6 Agentic-Unlooped), distribuidas sobre la escalera de cuantizacion Unsloth Dynamic v3.5. Se ofrecen variantes Q4_K_XL, IQ4_XS, IQ3_XXS e IQ2_XXS, con promocion a F16 en los escritores residuales modificados y un LoRA de 2,09 MiB para activar o desactivar el efecto "Heretic". El objetivo declarado es un modelo de codigo y agentes que consuma pocos tokens de razonamiento y quepa en GPU de consumo de 16 GB o 24 GB mediante lectura perezosa por NVMe y offload de embeddings al host.

Es relevante por su enfoque en eficiencia: el autor reporta MTP (multi-token prediction) integrado, modo de pensamiento "efficient-thinking" con etiquetas think gestionadas por tres puertas, y cifras verificadas de rendimiento y benchmarks propios en configuraciones de hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (correspondiente al base Qwen4-35B-A3B; detalles finos no disponibles) |
| Parametros totales | 35B (segun tag y titulo; cifra no verificada) |
| Parametros activos | 3B (segun tag y titulo; cifra no verificada) |
| Longitud de contexto | No disponible en la model card; los comandos de ejemplo usan 8192 y 16384 tokens |
| Tipos de cuantizacion | Unsloth Dynamic v3.5: Q4_K_XL, IQ4_XS, IQ3_XXS, IQ2_XXS; promocion a F16 en 63 residual writers modificados (Rank-2); LoRA FP32 de 2,09 MiB |
| Idiomas soportados | Ingles (en) |
| Licencia | other / MITNC-1.0 (MIT + No Claude) para deltas y model card; pesos base Apache-2.0; layout de cuantizacion derivado de unsloth/Qwen4-35B-A3B-GGUF |
| Formato de pesos | GGUF (archivos shardeados; repositorio de 249,6 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del base Qwen4-35B-A3B (35B totales, 3B activos), de la que la model card no detalla capas, dimensiones ni mecanismos de atencion. Sobre esos pesos, el autor aplica lo que describe como "deltas quirurgicos": una extraccion clean-basis de tres puertas sobre etiquetas think (Pre-RL 3-Gate), un escudo de capacidad SVD benigno de 20 dimensiones, proyeccion de rechazo y promocion streaming a GGML_TYPE_F16 en 63 escritores residuales modificados con rango 2 (+262,5 MiB en IQ4_XS, +322,6 MiB en IQ2_XXS).

El entrenamiento original de Qwen4-35B-A3B (numero de tokens, composicion del dataset, uso de RLHF/DPO) no figura en la informacion proporcionada. Si se menciona el uso de "draft-mtp" (multi-token prediction) como mecanismo de decodificacion especulativa, con un incremento medido de 82,7 a 135,7 tok/s en una RX 7900 XTX con lectura perezosa NVMe. Tambien se describe un "modo de pensamiento eficiente" orientado a reducir el gasto de tokens.

## Capacidades
- Generacion de texto y razonamiento, con etiquetas think gestionadas por tres puertas.
- Razonamiento eficiente en tokens ("efficient-thinking" / "token-efficient").
- Generacion de codigo y tareas de matemáticas (el autor reporta HumanEval+ y MATH-500 sobre esta variante).
- Uso de herramientas y function calling; el autor reporta entre el 96,88 % y el 100 % de exito en pruebas de herramientas multi-turno segun configuracion.
- Comportamiento agentico en varios pasos ("Agentic-Unlooped").
- Modelo "uncensored"/abliterated: los deltas suprimen mecanismos de rechazo.
- Capacidades multilingues no documentadas: el campo `language` indica unicamente ingles.
- Sin soporte declarado de vision, audio ni otras modalidades.
- Integracion declarada con llama.cpp, Ollama y LM Studio.

## Casos de uso
- **Pipelines de codigo en produccion**: el modelo esta etiquetado como coding y agentic, con uso de herramientas y benchmarks de HumanEval+ reportados por el autor, lo que permite integrarlo en flujos de revision o generacion asistida de codigo desde entorno local.
- **Agentes con uso de herramientas multi-paso**: el autor reporta hasta un 100 % de exito en pruebas de herramientas multi-turno en configuraciones de 24 GB, lo que encaja con orquestacion de funciones y cadenas agente-herramienta.
- **Despliegue local en GPU de consumo**: las variantes IQ2_XXS e IQ4_XS permiten servir el modelo en GPUs de 16 GB o 24 GB, con offload de embeddings al host y lectura perezosa NVMe, util para entornos sin A100/H100.
- **Inferencia de baja latencia con decodificacion especulativa**: el uso de MTP (draft-mtp) da hasta 244 tok/s en configuraciones con PLE en RAM y 135,7 tok/s con lectura perezosa NVMe, adecuado para asistentes interactivos.
- **Reduccion de costes de tokens en razonamiento**: el modo "efficient-thinking" con etiquetas think en tres puertas reduce el gasto de tokens de razonamiento en tareas de codigo y matematicas.
- **Investigacion sobre desbloqueo de modelos**: la disponibilidad de deltas, del LoRA Toggle de 2,09 MiB y de checkpoints v5.5 y v5.6 side-by-side permite estudios reproducibles sobre proyeccion de rechazo y sus efectos en capacidades.
- **Uso en entornos sin restricciones corporativas de filtrado**: el modelo esta explicitamente decensored, util para tareas de red teaming o generacion de contenido que otros modelos rechazarian, con la cautela de licencia y sesgos que se indica abajo.

## Benchmarks y rendimiento
El autor publica cifras parciales en las descripciones de configuracion, sin la metodologia completa y marcadas como "Verified" en sus propias pruebas. Se reserva la tabla con la cautela de que no hay comparativa oficial con otros modelos.

| Configuracion | Benchmark reportado | Valor |
|---|---|---|
| UD3.5-IQ2_XXS | Multi-turn tools | 96,88 % (la descripcion de 16 GB) |
| UD3.5-IQ2_XXS | MATH-500 | 92,40 % |
| UD3.5-IQ2_XXS | HumanEval+ | 85,37 % |
| UD3.5-IQ4_XS | Multi-turn tools (strict) | 100,00 % (32/32) |
| UD3.5-IQ4_XS | HumanEval+ | 87,20 % |
| UD3.5-IQ4_XS | MATH-500 | 94,60 % (cifra parcial por truncado de la model card) |

No se han publicado resultados de benchmarks oficiales ni comparativas con terceros en la informacion disponible. Las cifras anteriores son declaraciones del autor y no cuentan con validacion independiente.

## Requisitos de hardware
- **VRAM estimada**: 13,03 GiB en IQ2_XXS a 8K de contexto (96,88 % multi-turn tools verificado segun el autor); ~20,6 GiB en IQ4_XS a 8K; el autor menciona un "trunk" de 19,36 GiB en IQ4_XS y de 11,86 GiB en IQ2_XXS, con PLE de 10,73 GiB adicionales.
- **GPU recomendadas**: RX 7900 XTX (verificada por el autor), GPU de 24 GB en general, y configuraciones de 16 GB con offload.
- **Consumer GPU**: si, en GPU de 24 GB con IQ4_XS; en 16 GB con IQ2_XXS y lectura perezosa NVMe o PLE en RAM; el autor enlaza un repo separado dedicado a 16 GB y a macOS de 24 GB y 36-64 GB.
- **Opciones de despliegue**: llama.cpp (llama-server), Ollama, LM Studio. No se mencionan vLLM ni TGI.
- **Latencia y throughput**: 135,7 tok/s en RX 7900 XTX con MTP y lectura perezosa NVMe (frente a 82,7 tok/s sin MTP); hasta 244 tok/s con MTP integrado y PLE en RAM a 8K de contexto.
- **RAM del host**: con `--load-mode mmap --lazy-mode on` el autor reporta que VmRSS baja de 4464 MiB a 1799 MiB.
- **Comando de referencia**: incluido en la model card (`llama-server ... -ot per_layer_token_embd=CPU --spec-type draft-mtp --spec-draft-n-max 2 -ngl 999 -fa on -ctk f16 -ctv f16 --jinja -c 8192`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF | 35B totales / 3B activos (segun tag) | No disponible (ejemplos a 8K-16K) | MITNC-1.0 + Apache-2.0 base | GGUF cuantizado de Qwen4-35B-A3B con ablation de rechazo y deltas propios |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 (segun la model card) | Modelo upstream sin deltas; la model card de esta ficha no ofrece sus benchmarks |
| Qwen4-35B-A3B-Plato-v5-Coding-GGUF (sibling) | 35B totales / 3B activos | No disponible | no disponible | Variante "stock-safety" orientada a codigo y agentes del mismo autor |
| Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF (sibling) | 35B totales / 3B activos | No disponible | no disponible | Repo slim para 16 GB VRAM con la misma familia de cuantizaciones |

No hay comparativas con modelos de otras familias (por ejemplo, otros MoE de ~30-40B) en la informacion disponible; no es posible presentar cifras oficiales de rendimiento frente a ellos.

## Limitaciones y advertencias
- Sesgos: no hay evaluacion publicada de sesgos; al ser una variante "uncensored"/abliterated, cabe esperar mayor probabilidad de contenido sensible o inapropiado en comparacion con el modelo base.
- Alucinacion: no se reportan tasas de alucinacion; los benchmarks del autor se centran en codigo, matematicas y herramientas, sin medir veracidad factual.
- Idioma y contexto: el campo `language` solo declara ingles; el contexto efectivo no se especifica, aunque los ejemplos usan 8K y 16K tokens.
- Licencia: MITNC-1.0 (MIT + No Claude) para los deltas originales, evaluaciones y model card; los pesos base siguen bajo Apache-2.0 y el layout de cuantizacion deriva de Unsloth. Hay que revisar restricciones de uso comercial y la clausula "No Claude" antes de produccion.
- Cifras "verificadas" por el autor sin validacion independiente ni metodologia publicada.
- Las fracciones cuantizadas agresivas (IQ2_XXS, IQ3_XXS) pueden degradar calidad en tareas complejas respecto a IQ4_XS, aunque el autor reporte buenos resultados en su configuracion.
- El pipeline de desbloqueo (projection, shield SVD, clean-basis) es propietario del autor y no se documenta en profundidad; dificultad para reproducir o auditar.
- El repositorio ocupa 249,6 GB, lo que puede dificultar la descarga y el almacenamiento.
- La ablacion de rechazo puede afectar al cumplimiento de politicas de uso en entornos corporativos o regulados.
- No hay soporte multilingue declarado, por lo que su uso en castellano no esta garantizado.

## Enlaces
- [Hugging Face: smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF](https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF)
- [Repo de deltas y harvester: smoothovalrock/Qwen4-35B-A3B-Plato-v5](https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5)
- [Sibling Coding: smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF](https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF)
- [Sibling 16 GB: smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF](https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Cuantizacion de referencia: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Fichero de licencia MITNC-1.0](https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF/blob/main/LICENSE)
