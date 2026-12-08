# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 (35B-A3B) es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Hanzo AI en colaboración con Zoo Labs Foundation. Se presenta como el modelo insignia de pesos abiertos de la familia Zen, orientado a razonamiento, generación de código agéntico y ejecución de herramientas mediante el protocolo MCP (Model Context Protocol) de Hanzo. La variante documentada aquí es la suite de cuantizaciones GGUF, pensada para inferencia local con llama.cpp y motores compatibles.

La arquitectura combina 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, mediante un MoE disperso de 256 expertos enrutados con top-8 más un experto compartido denso. Incorpora 40 capas híbridas con atención lineal Gated DeltaNet y atención completa dispersa QSA en proporción 3:1, sobre una estructura de hiperconexión de 4 flujos, además de una recurrencia interna de núcleo de tres pasadas entre las capas 12 y 27.

El modelo incluye de forma nativa identidad sin system prompt, alineamiento de rechazo calibrado y soporte de tool calling sobre 19 herramientas MCP canónicas, junto con un modo de ejecución minimalista denominado Freehand. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está disponible en cuantizaciones desde Q2_K (13,46 GB) hasta Q8_0 (38,22 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con capas híbridas (Gated DeltaNet linear attention + QSA sparse full attention), hiperconexión de 4 flujos y recurrencia de núcleo de 3 pasadas (capas 12-27) |
| Parametros totales | 20.480.458.752 (según safetensors); la model card declara 35B totales |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, PLE-Q8_0 (shared), Q4_K_M, Q6_K, Q8_0; también MLX 4-bit en repo separado |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors y MLX 4-bit en repos asociados |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8, complementada por un experto compartido denso que se activa en todos los tokens. El backbone consta de 40 capas híbridas que alternan atención lineal Gated DeltaNet con atención completa dispersa QSA en una proporción 3:1, montadas sobre una vía de hiperconexión de 4 flujos. Adicionalmente, el modelo incorpora una recurrencia de núcleo de tres pasadas aplicada entre las capas 12 y 27, definida en el archivo `zen7_loop_weights.safetensors` y en la clave `zen7_loop` de `config.json`.

La model card indica que las capacidades del modelo están integradas directamente en los pesos, sin adaptadores externos: identidad nativa sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y un alineamiento de rechazo calibrado (`zen7_align`) que reduce los rechazos excesivos en tareas técnicas y de seguridad benignas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La inferencia nativa se apoya en `hanzo-engine`, con kernels Metal generados por DSL, prefill MoE con binning por GPU, decodificación especulativa por difusión de bloques DFlash 2 y Latent Sparse Attention (LSA).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de recurrencia interna que refuerza el cómputo en capas intermedias.
- Codificación agéntica: soporte nativo de tool calling mediante etiquetas tool_call sobre 19 herramientas MCP canónicas (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Ejecución en modo Freehand: prompt de runtime mínimo (~165 palabras), timeouts gestionados por el modelo, contexto autogestionado y medición por turno.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento de rechazo calibrado: menor tasa de falsos rechazos en tareas técnicas y de seguridad legítimas, manteniendo bloqueo ante peticiones dañinas.
- Capacidades multilingües en inglés, chino y otros idiomas (etiqueta multilingual).
- Despliegue nativo en Metal, CUDA y ROCm mediante hanzo-engine, con decodificación especulativa DFlash 2.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp para GGUF.

## Casos de uso

- Asistente de codificación en IDE: el modelo puede leer archivos, ejecutar comandos y aplicar parches usando las herramientas fs, code y exec del protocolo MCP, integrándose en flujos de edición asistida sin adaptadores adicionales.
- Automatización de pipelines CI/CD: mediante las herramientas git y exec, el modelo puede inspeccionar el estado del repositorio, lanzar tests y proponer correcciones dentro de un bucle agéntico acotado por los timeouts que gestiona el propio modelo.
- Agente de investigación técnica: combinando las herramientas fetch, browser y research, el modelo puede recopilar documentación, contrastar fuentes y sintetizar informes con memoria persistente entre turnos.
- Atención al cliente técnica: su identidad nativa sin system prompt y su alineamiento calibrado permiten desplegarlo como agente conversacional multi-turno con menor tasa de rechazos erróneos en consultas legítimas de seguridad o configuración.
- Orquestación de tareas de escritorio: las herramientas computer y ui habilitan la automatización de interfaces gráficas y flujos de trabajo de escritorio dentro de un agente supervisado.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M (21,98 GB) permite ejecutar el modelo en GPUs de consumo de gama alta con llama.cpp, manteniendo capacidades agénticas completas.
- Generación de código multilingüe: con soporte de inglés y chino, resulta adecuado para equipos que trabajan con bases de código y documentación en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~13,46 GB; Q3_K_M ~17,39 GB; Q4_K_M ~21,98 GB; Q6_K ~29,53 GB; Q8_0 ~38,22 GB. La cuantización PLE-Q8_0 (21,76 GB) es un shard compartido que debe cargarse junto al backbone.
- GPU recomendadas: A100 (40/80 GB) o H100 para Q6_K y Q8_0 con contexto amplio; RTX 4090 (24 GB) para Q4_K_M; GPUs con 16 GB para Q3_K_M con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 para Q4_K_M y en GPUs de 16 GB para Q3_K_M; Q2_K permite GPUs de 12-16 GB con margen limitado.
- Opciones de despliegue: llama.cpp (con flag `--ple` para el shard compartido), hanzo-engine (Metal/CUDA/ROCm, MLX 4-bit), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B / ~3B (MoE) | no disponible | Apache 2.0 | GGUF, MLX 4-bit, safetensors |
| zen6-nano (2B/4B/9B) | 2B, 4B, 9B (densos) | no disponible | no disponible en la informacion | MLX en hanzoai |
| zen7-coder | no disponible | no disponible | no disponible | anunciado, próximamente |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan validar el rendimiento frente a modelos comparables.
- El número de parámetros declarado en la model card (35B) no coincide con el recuento de safetensors (20.480.458.752); conviene verificar la cifra antes de dimensionar el despliegue.
- La longitud de contexto no está especificada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El soporte de idiomas declarado se limita a inglés, chino y multilingüe genérico; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- El alineamiento de rechazo calibrado reduce falsos positivos de seguridad, pero puede aumentar la permisividad en tareas técnicas sensibles; se recomienda supervisión en producción.
- El uso de herramientas MCP con capacidades de ejecución (exec, computer, browser) requiere sandboxing y control de permisos para evitar acciones no deseadas.
- La cuantización Q2_K degrada la calidad de forma notable; para uso agéntico se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, la model card no detalla condiciones adicionales sobre los datos de entrenamiento ni sobre marcas del ecosistema Hanzo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Familia zen6-nano: https://huggingface.co/hanzoai/zen6-nano-2b-mlx, https://huggingface.co/hanzoai/zen6-nano-4b-mlx, https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Motor de inferencia hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Documentación HIP: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo y https://zips.zoo.ngo
