# Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF

## Resumen

CYBER-FROST-3.8-122726-GGUF es la distribucion en formato GGUF del modelo Blackfrost-AI/CYBER-FROST-3.8-122726, cuantizada y publicada por Zapdev-Labs para su uso con llama.cpp. El modelo subyacente es un transformer de tipo Mixture-of-Experts (`Qwen4ExpForConditionalGeneration`) con 48 capas (36 de atencion lineal y 12 de atencion completa), 512 expertos enrutados con top-10 mas un experto compartido, unos 180.000 millones de parametros totales y unos 6.000 millones activos por token, ademas de soporte multimodal con un codificador visual ViT-G/14 intacto de 27 bloques.

La relevancia de esta publicacion radica en que el autor ofrece una escalera completa de cuantizaciones (8 rungs, de 45,2 GB a 137,5 GB) generadas con imatrix de 500 chunks sobre un backbone BF16 sin perdidas, con tensores de normalizacion, router, bias y convolucion preservados en F32. El contexto nativo es de 262.144 tokens, lo que permite aplicaciones de razonamiento extendido, analisis forense y tareas de seguridad (red team, blue team, purple team) sobre documentos y trazas muy largas. Los tags indican especializacion declarada en ciberseguridad, ingenieria inversa, investigacion de seguridad y tool use.

El modelo se distribuye bajo licencia Qwen Community License 1.0 y solo declara soporte de ingles. Incluye una capa MTP (Multi-Token Prediction) nativa en BF16 dentro de cada fichero de tronco, lo que habilita decodificacion especulativa sin ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`Qwen4ExpForConditionalGeneration`), 48 capas: 36 de atencion lineal + 12 de atencion completa; 1 capa MTP nativa (EAGLE-style) |
| Parametros totales | ~180B (tronco) + tabla n-gram compartida (`per_layer_token_embd.weight`, 320.001.536 filas x 160, 16 hash heads) |
| Parametros activos | ~6B |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, Q4_K_M, UD-IQ4_XS, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XS |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp); vision en `mmproj-CYBER-FROST-3.8-BF16.gguf`; tabla n-gram en `ple/` (Q8_0 / BF16) |

## Arquitectura y entrenamiento

El tronco es un transformer Mixture-of-Experts de 48 capas, con arquitectura hibrida de atencion: 36 capas usan atencion lineal y 12 usan atencion completa, combinacion orientada a reducir el coste computacional en contextos largos de hasta 262.144 tokens. El enrutador selecciona top-10 de entre 512 expertos enrutados, con un experto compartido adicional, lo que explica la relacion entre parametros totales (~180B) y activos (~6B). La capa MTP nativa en BF16 actua como cabezal de borrador para decodificacion especulativa.

El proceso de cuantizacion lo documenta Zapdev-Labs en la ficha: cada cuantizacion del tronco se genero desde el backbone BF16 sin perdidas del modelo base usando llama.cpp `master` (commit `a08d6ab`, con soporte `qwen4exp`) y una imatrix de 500 chunks multicampo (razonamiento, codigo y seguridad) sobre el split `train` de WikiText-2, con flags `--parse-special`, `--process-output` y `--nextn`. Los tensores de norm, router, bias y convolucion de profundidad se conservaron en F32 exacto. La tabla n-gram de 102,4 GB en BF16 se exporta una sola vez a `ple/` y la comparten todas las cuantizaciones del tronco, asignandose mediante `--shard` / `--ple` con mapeo en memoria perezoso (aproximadamente 0 GB de VRAM).

No se dispone de informacion sobre el dataset de entrenamiento original del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo, con especializacion declarada en ciberseguridad, ingenieria inversa, red team, blue team y purple team.
- Vision multimodal: codificador ViT-G/14 de 27 bloques intacto (333/333 tensores, patch 16, proyeccion a 2560, sin deepstack), verificado en vivo con `llama-mtmd-cli` y `llama-server` sobre la imagen banner del repositorio.
- Tool use / function calling segun los tags del repositorio.
- Decodificacion especulativa nativa mediante capa MTP incluida en cada fichero de tronco.
- Contexto largo de 262.144 tokens para analisis de documentos extensos y trazas de seguridad.
- Soporte linguistico limitado a ingles.

## Casos de uso

- Analisis de trazas y logs de seguridad: el modelo puede procesar ventanas de hasta 262.144 tokens para correlacionar eventos, detectar patrones de intrusion y resumir incidentes, aprovechando el contexto nativo sin troceado agresivo.
- Asistente de red team en entornos controlados: generacion de hipotesis de ataque, tecnicas de reconocimiento y explicacion de vectores, con tool calling para orquestar scripts en un laboratorio propio.
- Triaje de blue team: clasificacion y enriquecimiento de alertas SIEM, redaccion de informes de incidente y propuesta de reglas de deteccion, apoyandose en el contexto extendido para incluir telemetria historica.
- Ingenieria inversa asistida: analisis de fragmentos de trazas, pseudocodigo y documentacion tecnica con vision para leer diagramas o capturas de herramienta, usando el codificador ViT-G/14 incluido.
- Despliegue en estacion de trabajo con un solo fichero GGUF: con `UD-IQ2_XS` (45,2 GB) o `UD-Q2_K_XL` (50,9 GB) se puede servir el modelo en una GPU de 24 GB con offload de expertos a CPU, util para laboratorios de seguridad sin infraestructura de centro de datos.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la capacidad MTP para decodificacion especulativa permiten integraciones que reducen latencia en tareas de revision automatizada de codigo.
- Investigacion con documentos extensos: el contexto de 262.144 tokens facilita resumen y preguntas sobre informes tecnicos, RFC o documentacion de arquitectura sin reordenar el material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion del tronco (sin contar tabla n-gram, que se mapea en memoria perezosamente y no ocupa VRAM): de 45,2 GB (`UD-IQ2_XS`) a 137,5 GB (`Q8_0`).
- `Q8_0` (137,5 GB): recomendado para 2x 80 GB (H100/A100) o Mac de 128-192 GB; alternativa con offload de expertos por streaming.
- `UD-Q6_K_XL` (116,6 GB): 1x 48 GB mas KV en offload o Mac de 128 GB.
- `UD-Q5_K_XL` (92,1 GB): 1x 48 GB con KV profundo o Mac de 96 GB.
- `Q4_K_M` (86,3 GB): 1x 48 GB (RTX 6000 / L40) o Mac de 64-96 GB.
- `UD-IQ4_XS` (76,9 GB): 1x 48 GB o Mac de 64 GB.
- `UD-IQ3_XXS` (64,6 GB): 1x 32 GB (RTX 5090) con offload o Mac de 48-64 GB.
- `UD-Q2_K_XL` (50,9 GB): 1x 24 GB con offload de expertos a CPU o Mac de 32 GB.
- `UD-IQ2_XS` (45,2 GB): 1x 24 GB (RTX 3090/4090) o Mac de 32 GB.
- Componentes auxiliares: `mmproj-CYBER-FROST-3.8-BF16.gguf` ocupa 0,90 GB; la tabla `ple/` en Q8_0 ocupa 54,40 GB y se carga con `--shard` / `--ple`.
- Opciones de despliegue: llama.cpp (master `a08d6ab` con soporte `qwen4exp`), `llama-mtmd-cli` y `llama-server` para multimodal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni caracteristicas de modelos comparables; la tabla siguiente recoge solo los datos disponibles del propio modelo frente a alternativas de la misma categoria de MoE de gran tamano, con campos marcados como no disponibles cuando no se dispone de ellos.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| CYBER-FROST-3.8-122726-GGUF | ~180B / ~6B | 262.144 | Qwen Community License 1.0 | GGUF, mmproj BF16, ple Q8_0/BF16 | No disponible |
| Alternativa MoE equivalente | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La licencia Qwen Community License 1.0 impone condiciones de atribucion y restricciones de uso; debe revisarse el documento `LICENSE` antes de cualquier despliegue comercial.
- El modelo esta etiquetado para ciberseguridad y red team: su uso en produccion debe someterse a controles de acceso y politicas de uso responsable.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran tamano; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Las cuantizaciones agresivas (`UD-IQ2_XS`, `UD-Q2_K_XL`) implican perdida de calidad respecto al backbone BF16, aunque el autor las haya verificado con imatrix.
- La tabla n-gram `ple/` (54,4 GB en Q8_0) es un requisito funcional; omitirla o no pasarla con `--shard` / `--ple` degrada el comportamiento.
- El modelo depende de llama.cpp `master` con soporte `qwen4exp`; versiones estables anteriores no cargaran la arquitectura.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad independientes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre esta distribucion GGUF.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- Licencia: `LICENSE` en el repositorio de Hugging Face (Qwen Community License 1.0)
- Ficheros auxiliares en el repositorio: `mmproj-CYBER-FROST-3.8-BF16.gguf`, `ple/CYBER-FROST-3.8-122726-ple-Q8_0.gguf`
