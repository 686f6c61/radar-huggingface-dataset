# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF es un paquete de cuantizaciones GGUF de precisión mixta publicadas por el usuario Yanyun233 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con unos 3.000 millones activos por token. El paquete fusiona en BF16 el LoRA Pi-Agent v3.0 de jamesarslan (orientado a function calling y uso como agente) antes de cuantizar, y ofrece cuatro niveles de compresión (IQ3_S, Q4_K_M, Q4_K_L y Q6_K) con asignación de bits no uniforme por capa y por rol de tensor, guiada por divergencia KL en tres dominios (wiki, código y STEM).

La relevancia de esta publicación radica en su metodología de cuantización: mantiene en BF16 o Q8_0 los tensores estructuralmente sensibles (hyper-connections, parámetros de control GDN, indexadores de atención dispersa y proyecciones PLE) y degrada únicamente los expertos enrutados, consiguiendo una reducción del 16,8 % en KL ponderada respecto a una receta previa con solo 0,47 GiB adicionales. Los GGUF de texto omiten la tabla PLE y la cabeza MTP, por lo que deben emparejarse con una tabla PLE externa del repositorio strata-engine.

El modelo está pensado para despliegue local en llama.cpp y Strata, con soporte para function calling, modo agente y una variante v4.2-Uncensored obtenida mediante fusión ortogonal en FP32 de dos ediciones de desbloqueo. La licencia es Apache 2.0 y los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDN / atención completa con MoE, 40 capas (según la model card) |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, Q4_K_M, Q4_K_L, Q6_K (GGUF de precisión mixta); también MLX 4-bit mixto y NVFP4.basalt en repositorios hermanos |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Strata), MLX, .basalt (NVFP4) en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que combina GDN (atención lineal de tipo gated delta network) con capas de atención completa, todo ello en configuración MoE. Sobre ese base se ha fusionado el LoRA Pi-Agent v3.0 (r=32, alpha=64, 310 objetivos densos) en FP32 y redondeado una sola vez a BF16 antes de cuantizar. La matriz de importancia (`imatrix/v4_golden_final.imatrix.gguf`) registró conteos distintos de cero en 10.235 de los 10.240 expertos enrutados a lo largo de las 40 capas.

La cuantización se realizó con asignación de bits no uniforme por capa y por rol de tensor, seleccionada mediante barrido de divergencia KL ponderada en tres dominios (0,25 wiki + 0,35 código + 0,40 STEM) frente al modelo BF16 fusionado. Los tensores estructurales (hyper-connections, `ssm_beta_alpha`, indexadores de atención dispersa y proyecciones PLE) permanecen en BF16; atención, GDN, expertos compartidos y `ple_key` se mantienen en Q8_0 o Q6_K. Los expertos enrutados se degradan de forma diferenciada: los de frontera (capas 0-2 y 37-39) reciben bits superiores a los centrales (capas 3-36), con sobrescrituras específicas en las capas 18-22, 3-7 y 28-32 para `Q4_K_M`. La receta `Q4_K_M` reduce la KL ponderada de 0,02453 (17,75 GiB) a 0,02041 (18,22 GiB).

La variante v4.2-Uncensored aplica una fusión ortogonal de dos vías en FP32 sobre los mismos pesos BF16→Q4_K_M, combinando dos ediciones de desbloqueo Apache 2.0 (OS-Software Heretic-v3 y una segunda edición no detallada en el fragmento disponible).

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento y resolución de problemas, con modo de pensamiento (etiquetas think) según la nomenclatura de la model card.
- Soporte de function calling y tool calling, reforzado por el LoRA Pi-Agent.
- Uso como agente y razonamiento multi-paso (harness-adapter).
- Capacidades de visión en las variantes MLX y Basalt (la model card indica "MTP + Vision included" para MLX y "MTP, Vision" para Basalt).
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) opcional, incluida en MLX y Basalt y omitida en los GGUF de texto.
- Variante abliterated/uncensored (v4.2-Uncensored) con reducción de rechazos dañinos.

## Casos de uso

- Agente de código en local: el modelo soporta function calling y razonamiento multi-paso, por lo que puede integrarse en un bucle de agente que edita archivos, ejecuta comandos y consulta herramientas mediante llama.cpp o Strata, con pesos cuantizados a Q4_K_M (18,22 GiB) que caben en GPUs de consumo alto o en configuraciones híbridas CPU/GPU.
- Asistente de terminal para portátiles con GPU modesta: la guía Strata CPU/GPU MoE permite ejecutar el modelo en un RTX 4060 Laptop de 8 GB con 32 GB de RAM manteniendo los expertos residentes en CPU, lo que habilita un asistente de código y shell offline.
- Automatización de atención al cliente en chino e inglés: el modelo es conversacional y multilingüe en zh/en, y su naturaleza MoE con ~3B activos reduce el coste por token en despliegues con muchas peticiones concurrentes.
- Generación y revisión de código en pipelines de CI/CD: la receta de cuantización está optimizada con peso 0,35 en código, y el LoRA Pi-Agent refuerza el uso de herramientas, lo que permite invocar al modelo como paso de revisión estática o generación de parches.
- Evaluación de modelos y experimentos de cuantización: el repositorio incluye recetas por capa (`recipes/v4/`), matriz de importancia y registros de evaluación, útiles para investigadores que estudien el impacto de la precisión mixta en MoE.
- Despliegue en Apple Silicon: las variantes MLX 4-bit (35,22 GB mixtos, con visión y MTP) permiten ejecutar el modelo en Macs con memoria unificada suficiente mediante `mlx-lm`.
- Despliegue en NVIDIA Blackwell: el paquete `.basalt` NVFP4 (32,02 GiB) con expertos NVFP4, densos INT8 y PLE IQ4_NL está orientado a GPUs Blackwell con `jesdga95/basalt`.
- Investigación sobre alineación y rechazos: la variante v4.2-Uncensored, con ablación de 7 vías documentada en `eval/refusal/v42/`, sirve para estudiar modos de fallo complementarios entre ediciones de desbloqueo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de cuantización: divergencia KL ponderada de 0,02041 para `Q4_K_M` frente a 0,02453 de una receta previa (reducción del 16,8 %), y una ablación de rechazos en la que OS-Software Heretic-v3 elimina la mayoría de rechazos dañinos (0/64 en inglés) pero retiene 10/24 en modo no-thinking para adultos.

## Requisitos de hardware

- VRAM estimada: los tamaños en disco de los GGUF son 15,43 GiB (IQ3_S), 18,22 GiB (Q4_K_M), 20,58 GiB (Q4_K_L) y 26,15 GiB (Q6_K); a ellos se suma la tabla PLE externa Q4 de 11,52 GB. La model card advierte explícitamente que son tamaños de disco, no requisitos de VRAM.
- Configuración mínima documentada: Windows con RTX 4060 Laptop de 8 GB y 32 GB de RAM, usando la guía Strata CPU/GPU MoE que mantiene los expertos en RAM y en la ruta de CPU.
- GPUs recomendadas: no se especifican modelos concretos más allá del ejemplo de RTX 4060 Laptop; para Linux se remite a llama.cpp/ROCm en GPUs de mayor tamaño.
- Apple Silicon: variante MLX 4-bit de 35,22 GB mixtos para memoria unificada.
- NVIDIA Blackwell: paquete `.basalt` NVFP4 de 32,02 GiB.
- Opciones de despliegue: llama.cpp, Strata (incluida la guía Windows CPU/GPU MoE), `mlx-lm` en Apple Silicon y `jesdga95/basalt` en Blackwell.
- Latencia y throughput: no disponibles. La model card indica que el barrido de velocidad mencionado aplica solo a configuraciones concretas de v4.2 y no garantiza resultados para v4-Standard ni para otras máquinas.
- Nota de despliegue: los GGUF de texto omiten la tabla PLE y la cabeza MTP (`--no-ple --no-nextn`); hay que emparejar cada GGUF con una tabla PLE upstream y elegir el nombre exacto de archivo, ya que los fragmentos automáticos del Hub con `:Q4_K_M` no distinguen Standard de v4.2 ni descargan la tabla PLE externa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF (este) | 35B totales / ~3B activos | no disponible | Sin benchmarks publicados; KL 0,02041 en Q4_K_M | Apache 2.0 | Hugging Face, GGUF/MLX/Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | LoRA sobre el base (r=32, alpha=64) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Strata (strata-engine) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (provee la tabla PLE) |

No se dispone de datos de benchmarks ni de contexto para establecer una comparación cuantitativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo es de tipo conversacional y no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en castellano no está documentado.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un LoRA de terceros (jamesarslan) cuya licencia no se detalla en la información disponible; conviene verificar la licencia del LoRA antes de uso comercial.
- La variante v4.2-Uncensored reduce rechazos dañinos, lo que implica un mayor riesgo de generar contenido sensible o inapropiado; no es adecuada para despliegues sin filtros adicionales.
- Los GGUF de texto no incluyen la tabla PLE ni la cabeza MTP; un emparejamiento incorrecto con la tabla PLE provoca fallos de carga o degradación de calidad.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y está marcado como no verificado en los metadatos del Hub; no debe inferirse VRAM a partir de él.
- Los tamaños en disco no equivalen a requisitos de VRAM; el despliegue en GPU modesta requiere rutas híbridas CPU/GPU.
- La cuantización IQ3_S y Q4_K_M degrada los expertos centrales a IQ3_XXS y Q3_K respectivamente; para tareas sensibles a precisión se recomienda Q6_K o Q4_K_L.
- El barrido de velocidad documentado aplica solo a configuraciones concretas de v4.2 y no es extrapolable a v4-Standard ni a otras máquinas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Tabla PLE externa (strata-engine): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Variante MLX 4-bit Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Variante MLX 4-bit Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- Variante Basalt NVFP4: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Repositorio GitHub con documentación, recetas y scripts: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Guía Windows Strata CPU/GPU MoE: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/WINDOWS.md
- Guía Linux llama.cpp / ROCm: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/RUNTIME.md
- Matriz de importancia: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF/blob/main/imatrix/v4_golden_final.imatrix.gguf
