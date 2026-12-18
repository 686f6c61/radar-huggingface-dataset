# staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin` es una cuantización GGUF en formato Q4_K_XL (Unsloth Dynamic) de un modelo MoE de la familia Qwen4, con 35B de parámetros nominales y 3B activos según el nombre del repositorio, derivada de `unsloth/Qwen4-35B-A3B-GGUF`. El autor, `staccs`, la publica como una "open bake" experimental con edición de 78 tensores para producir una variante "abliterated" (eliminación de la dirección de rechazo) y sin censura, orientada a ejecución local con llama.cpp.

La model card es inusual: el propio autor retira explícitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos, y declara el estado de la "bake" como abierta, con varios criterios de verificación en estado `fail` o `pending`. El repositorio incluye los dos shards GGUF del modelo, dos proyectores de visión (`mmproj-Q8_0` y `mmproj-F16`), una plantilla de chat Jinja personalizada y binarios precompilados de llama.cpp para Windows x64 y Linux x64 con lanzadores.

Es relevante ahora porque ilustra un patrón creciente en el ecosistema open source: cuantizaciones comunitarias de modelos MoE recientes con modificaciones de comportamiento (abliteration) y empaquetado "todo en uno" con runtime incluido, lo que facilita el despliegue local pero introduce riesgos de trazabilidad y de calidad que conviene evaluar antes de usar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de la familia Qwen4; el campo `model_type` declarado en la card es `dflash` y la clase `DflashForCausalLM`, no disponible en transformers estándar |
| Parametros totales | 56.376.690.560 según metadatos del Hub (nombre del repo: 35B) |
| Parametros activos | 3B (según el nombre del repositorio, "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic); proyectores de visión en Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards, `-00001-of-00002` y `-00002-of-00002`), más `mmproj` GGUF para visión |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros nominales y 3B activos por token según la nomenclatura del repositorio. No se dispone de detalles sobre número de capas, dimensión oculta, número de expertos ni mecanismo de enrutamiento. La card declara el `model_type` como `dflash` y la clase `DflashForCausalLM`, que no existe en transformers estándar; el propio autor marca como `fail` la fila `stock-loader` del gate de verificación por este motivo.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. La modificación "abliterated" consiste, según la card, en la edición de 78 tensores en el primer shard; el segundo shard (la tabla n-gram) es idéntico al de Unsloth. El autor indica que la construcción no ha pasado el gate de verificación y que la "bake" está en estado abierto. Se incluye una plantilla de chat Jinja personalizada (`chat_template_sharp-v22.5.0-arrow4.2.2-qwen4.jinja`, "Arrow 4.2.2 for Qwen4"), aunque el gate marca que no se detectó plantilla de chat upstream ni slot nativo de herramientas.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp.
- Soporte de visión mediante los proyectores `mmproj-Q8_0.gguf` y `mmproj-F16.gguf` incluidos en el repositorio.
- Capacidad de razonamiento y matemáticas: no disponible (no hay datos en la información proporcionada).
- Soporte de tool calling / function calling: no disponible; el gate marca `tool-slot` como bloqueante y señala que no se detectó slot nativo de herramientas upstream.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Comportamiento "uncensored" / "abliterated": el autor declara la edición de 78 tensores para eliminar la dirección de rechazo, pero no aporta métricas de evaluación de este comportamiento.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- **Ejecución local en estación de trabajo con llama.cpp**: el repositorio incluye binarios precompilados de llama.cpp para Windows x64 y Linux x64, lanzadores `.ps1` y `.sh`, plantilla de chat Jinja y los dos shards GGUF. El usuario descomprime, coloca los ficheros en una carpeta y arranca `llama-server` en el puerto 8080, con `$Threads` configurable (16 por defecto para un i7-12700H). Es adecuado para pruebas de inferencia local sin dependencias de nube.
- **Investigación sobre abliteration y edición de pesos**: los 78 tensores editados respecto al base de Unsloth permiten estudiar el efecto de la eliminación de la dirección de rechazo en un MoE de 35B. Adecuado para experimentos académicos de seguridad y alineamiento, no para producción.
- **Prototipado de asistentes conversacionales sin filtros**: la variante "uncensored" permite explorar respuestas en dominios donde los modelos alineados rechazan peticiones (por ejemplo, análisis de seguridad ofensiva o redacción creativa con contenido sensible). Requiere revisión humana y políticas de uso claras.
- **Evaluación de cuantizaciones Q4_K_XL en MoE**: permite medir la pérdida de calidad de una cuantización de 4 bits con imatrix frente al modelo base en tareas de generación y razonamiento. Adecuado para benchmark internos de cuantización.
- **Despliegue con visión en local**: los proyectores `mmproj-Q8_0` y `mmproj-F16` permiten usar el modelo como asistente multimodal en llama.cpp para tareas de descripción de imágenes o extracción de información de capturas, siempre que el runtime soporte el pipeline multimodal.
- **Reproducción de entornos de desarrollo con runtime incluido**: el empaquetado con llama.cpp precompilado y lanzadores simplifica la creación de entornos reproducibles para demostraciones o formación, sin necesidad de compilar el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los dos shards GGUF suman 24.719.106.144 + 11.520.258.240 bytes ≈ 36,2 GB en disco. Con Q4_K_XL, la inferencia completa requiere aproximadamente 36-40 GB de VRAM si se cargan todos los pesos en GPU; con offload parcial a CPU (mixto) puede ejecutarse con menos VRAM a costa de latencia.
- **Proyectores de visión**: `mmproj-Q8_0.gguf` ocupa 610.655.360 bytes (≈ 0,61 GB) y `mmproj-F16.gguf` 899.283.200 bytes (≈ 0,90 GB); se suman a la VRAM si se usa visión.
- **GPU recomendadas**: para carga completa en GPU, A100 40/80 GB, H100 80 GB o dos RTX 4090 (24 GB cada una) con tensor parallelism. Una sola RTX 4090 de 24 GB no cabe con carga completa en Q4_K_XL; requeriría offload parcial a CPU.
- **Consumer GPU**: no cabe en una GPU consumer de 24 GB con carga completa; sí es viable con offload parcial (por ejemplo, RTX 4090 con `-ngl` limitado) o en configuraciones con 48 GB o más (RTX A6000, dos 4090).
- **Opciones de despliegue**: llama.cpp (binarios incluidos en el repo, `llama-server` en puerto 8080), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato; se requeriría el modelo en safetensors, no disponible en este repo.
- **Latencia y throughput estimados**: no disponible. El lanzador por defecto usa 16 hilos en un i7-12700H, lo que sugiere ejecución mayoritariamente en CPU en el entorno de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin | 56,4B totales / 3B activos (según nombre) | no disponible | apache-2.0 | GGUF Q4_K_XL | Variante abliterated con 78 tensores editados; gate de verificación incompleto |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos (según nombre) | no disponible | no disponible | GGUF | Modelo base del que deriva; sin edición abliterated |
| Qwen4-35B-A3B (familia Qwen4) | 35B / 3B activos | no disponible | no disponible | safetensors / GGUF | Modelo original de la familia; no disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- **Trazabilidad y verificación incompleta**: el propio autor declara el gate de verificación con filas en `fail` (`stock-loader`, `forward-reads-circuit`) y `pending` (`base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`). La card retira afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos. No hay evidencia de que la construcción haya producido tensores ejecutables.
- **Clase de modelo no estándar**: el `model_type` `dflash` y la clase `DflashForCausalLM` no existen en transformers estándar, lo que impide cargar el modelo con el loader convencional y limita su interoperabilidad.
- **Plantilla de chat y tool calling no verificados**: el gate marca `tool-slot` como bloqueante y señala que no se detectó slot nativo de herramientas upstream; la plantilla Jinja incluida es personalizada ("Arrow 4.2.2 for Qwen4") y no está validada por el autor.
- **Abliteration sin evaluación**: no hay métricas de calidad, seguridad ni de tasa de rechazo tras la edición de 78 tensores. El comportamiento "uncensored" puede degradar la coherencia, aumentar alucinaciones o producir contenido inapropiado.
- **Riesgo de alucinación**: no disponible (sin benchmarks ni evaluaciones publicadas).
- **Idiomas**: el campo de idiomas del Hub está vacío; no se garantiza soporte multilingüe.
- **Contexto**: no disponible; no se puede planificar su uso en tareas de contexto largo.
- **Licencia**: apache-2.0 en el repo, pero el modelo base `unsloth/Qwen4-35B-A3B-GGUF` no declara licencia en la información proporcionada; conviene verificar la licencia del modelo original antes de uso comercial.
- **Tamaño real vs. nombre**: los metadatos del Hub indican 56,4B parámetros totales, mientras que el nombre del repositorio indica 35B; esta discrepancia debe resolverse antes de dimensionar hardware.
- **Repositorio pesado**: 88,7 GB de tamaño total, incluyendo binarios de llama.cpp para Windows y Linux; la descarga completa es costosa y puede no ser necesaria si ya se dispone de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Radio del autor (enlace promocional en la card): https://fullstacc.fun
- Resultados de búsqueda web no relacionados con el modelo (juego de cartas "STACCS"): https://boardgamegeek.com/boardgame/449465/staccs, https://sticcy.cc/products/staccs-card-game-3d-energy, https://sticcy.cc/
