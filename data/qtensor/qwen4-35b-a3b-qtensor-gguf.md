# Qtensor/Qwen4-35B-A3B-qtensor-GGUF

## Resumen

Qwen4-35B-A3B-qtensor-GGUF es una cuantización GGUF publicada por Qtensor del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El paquete está diseñado específicamente para encajar en GPUs consumer de 16 GB de VRAM bajo Windows WDDM (verificado en una RTX 5080), combinando una parte del modelo en la GPU con una tabla Engram mapeada en RAM del sistema.

La cuantización se ha generado con la herramienta propietaria QTensor Role-Constrained Fisher-MILP a 2,69 bits por peso (esquema "All-256"), sin poda de expertos y preservando componentes críticos en mayor precisión: `output.weight` en Q6_K, `ple_conv1d` en BF16 y el cabezal de borrador MTP (`blk.40`) intacto. Incluye soporte multimodal (visión) mediante un proyector `mmproj-Q8_0` y una tabla Engram opcional en Q8_0 para equipos con más RAM.

Es relevante porque demuestra que un MoE de 35B con contexto de 32K, tool calling y visión puede ejecutarse a velocidades interactivas (258,85 tok/s en decodificación con MTP-2) en hardware de consumo, algo habitualmente reservado a GPUs de centro de datos. La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabezal MTP y tabla Engram |
| Parametros totales | 20.480.458.752 (según metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | ~3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (preset verificado) |
| Tipos de cuantizacion | GGUF a 2,69 bpw ("All-256"), `IQ2_XS` prohibido; `output.weight` Q6_K, `ple_conv1d` BF16, `v.patch_embd.weight` F32, tabla Engram IQ4_NL (por defecto) u Q8_0 (opcional), KV cache q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards + `mmproj-Qwen4-35B-A3B-Q8_0.gguf` opcional + Engram Q8_0 opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos. La model card de esta cuantización no detalla el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta publicación reside en el proceso de cuantización: QTensor Role-Constrained Fisher-MILP asigna precisión según la importancia de cada componente (Fisher), prohibiendo `IQ2_XS` y manteniendo en precisión alta pesos críticos como la cabeza de salida, las convoluciones del módulo Engram y el parche de visión. Además se conserva intacto el cabezal de borrador MTP (`blk.40`), lo que habilita decodificación especulativa MTP-2 con una tasa de aceptación del 85,19 %. La tabla Engram se separa en un segundo shard mapeado en RAM del host con `mmap` y carga diferida (`--lazy-mode on`), permitiendo que el tronco del modelo quepa en 12,799 GiB de VRAM. Todo el paquete está firmado criptográficamente mediante un archivo `.qcert` (Ed25519, `pki-local`) que cubre hashes de shards, LICENSE, NOTICE, README, plan.json, runtime_fp.json y metrics.json.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y modo no-thinking, con parámetros de muestreo diferenciados.
- Tool calling / function calling: suite `tool_calls_v1` con 91,25 % en modo no-thinking y 86,67 % en modo thinking.
- Razonamiento matemático: 80/100 en MATH-500 (nivel L3-L5) verificado con SymPy.
- Generación de código: 98 % en HumanEval.
- Visión (image-text-to-text) mediante proyector `mmproj-Q8_0` con offload en CPU (`--no-mmproj-offload`), latencia de 0,62-1,14 s por imagen.
- Recuperación en contexto largo: 10/10 en prueba de retrieval fresco a 23,5K tokens con caché vacía.
- Decodificación especulativa MTP-2 con 85,19 % de aceptación.
- Soporte de plantilla Jinja (`--jinja`) para agentes y razonamiento multi-paso.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes locales con tool calling: el modelo alcanza 91,25 % en `tool_calls_v1` en modo no-thinking, por lo que puede orquestar llamadas a APIs y funciones en flujos agénticos ejecutados íntegramente en una RTX 5080 de 16 GB.
- Asistente de código en IDE: con 98 % en HumanEval y soporte de plantilla Jinja, puede integrarse en extensiones tipo Continue o Cline para autocompletado y refactorización sin depender de la nube.
- Análisis de documentos e imágenes: el preset multimodal con `--no-mmproj-offload` permite procesar capturas, diagramas o PDFs escaneados a 0,62-1,14 s por imagen, adecuado para extracción de información en escritorio.
- Razonamiento matemático asistido: 80/100 en MATH-500 con verificación SymPy lo hace útil para tutores o validadores de ejercicios de nivel universitario ejecutados localmente.
- Recuperación sobre contexto largo: 10/10 en retrieval a 23,5K tokens con ventana de 32K, apto para resumir contratos, informes o bases de código extensas en una sola pasada.
- Automatización de escritorio con privacidad: al ejecutarse en hardware local con licencia Apache 2.0, encaja en entornos con requisitos de soberanía de datos (sanidad, legal, administración pública) donde no se permite enviar información a APIs externas.
- Investigación en cuantización: el paquete incluye certificación `.qcert` con métricas de fidelidad (KLD, top-1 agreement), útil como referencia reproducible para estudiar el impacto de cuantizaciones agresivas en MoE.

## Benchmarks y rendimiento

Resultados de la suite de certificación en vivo (648 llamadas, RTX 5080 16 GB, Windows WDDM):

| Suite | Modo | Resultado | IC 95 % Wilson | Loops / NaNs |
|---|---|---|---|---|
| tool_calls_v1 (240/240) | No-thinking | 219/240 (91,25 %) | [86,99 %, 94,21 %] | 0 / 0 |
| tool_calls_v1 (120 estratificado) | Thinking | 104/120 (86,67 %) | [79,44 %, 91,62 %] | 0 / 0 |
| forensic_qa_v1 (45/45) | Thinking | 43/45 (95,56 %) | [85,17 %, 98,77 %] | 0 / 0 |
| MATH-500 (100, L3-L5) | Thinking | 80/100 SymPy (58/100 estricto) | [71,12 %, 86,66 %] | 0 / 0 |
| HumanEval (50) | Thinking | 49/50 (98,00 %) | [89,50 %, 99,65 %] | 0 / 0 |
| Retrieval 32K (23,5K ptok, cached=0) | No-thinking | 10/10 (100,0 %) | [72,25 %, 100,0 %] | 0 / 0 |
| 5× 4K CoT (max_tokens=4096) | Thinking | 2/5 (40,0 % cerrados bajo 4K) | [11,76 %, 76,93 %] | 0 / 0 |
| Vision sanity (--no-mmproj-offload) | No-thinking | 2/3 (66,7 %) | [20,77 %, 93,85 %] | 0 / 0 |

Fiabilidad `pass^k` (3 ensayos a T=1,0, 26 tareas difíciles): `targeted_edits_6` con `pass^1 = 0,8333`, `pass^2 = 0,8333`, `pass^3 = 0,8333`.

Métricas de fidelidad frente al modelo original: `kld_mean = 0,268952`, `top1_agreement = 0,81642`, `token0_margin_min = 0,2782`, `tool_calls_v1 wilson_95.lower = 0,869945`, `forensic_qa_v1 wilson_95.lower = 0,851725`. Estas métricas no superan los umbrales de las políticas `default_agent_policy.yaml` y `strict_enterprise_policy.yaml` (exit 2, POLICY_FAIL), aunque sí pasan la verificación de integridad y runtime.

Rendimiento medido: 258,85 tok/s en decodificación con MTP-2 (85,19 % de aceptación) y contexto lleno de 32.163 tokens. Pico de VRAM: 15.461 MiB (517 MiB libres) en modo texto; 15.517 MiB (461 MiB libres) con visión y `--no-mmproj-offload`.

## Requisitos de hardware

- VRAM: 12,799 GiB para el tronco del modelo en GPU; pico de 15.461 MiB con contexto de 32K lleno (KV q8_0 + MTP-2). Con visión y proyector en CPU, pico de 15.517 MiB.
- RAM del sistema: mínimo 32 GB (RSS medido de 26.756 MiB / ~26,1 GiB con Engram IQ4_NL mapeada); recomendado 48-64+ GB si se usa la tabla Engram Q8_0 opcional (20,266 GiB).
- GPU recomendadas: RTX 5080 16 GB (verificada). Cualquier GPU con 16 GB o más de VRAM bajo Windows WDDM debería encajar; no se han publicado pruebas en otras GPU.
- Cabe en GPU consumer de 16 GB (RTX 5080, RTX 4080, RTX 4090 con margen amplio). No cabe en GPUs de 12 GB o menos.
- Despliegue: `llama-server` de llama.cpp (versión >= bin_b13559) con `-ngl 99 -ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on -fa on -c 32768 -ctk q8_0 -ctv q8_0 --fit on --jinja --spec-type draft-mtp --spec-draft-n-max 2`. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: 258,85 tok/s en decodificación con MTP-2 sobre RTX 5080; 0,62-1,14 s por imagen en codificación visual con CPU de escritorio (varía según CPU).

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de la misma categoría (MoE de ~35B cuantizados para 16 GB de VRAM). Los datos disponibles solo permiten comparar esta cuantización con el modelo base Qwen/Qwen4-35B-A3B en términos de fidelidad (KLD 0,269, top-1 agreement 81,6 %), sin cifras del base para contrastar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-qtensor-GGUF | 20,48B (metadatos) / 35B (nombre) | 32.768 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (nombre) | No disponible | Apache 2.0 | Pesos BF16 en Hugging Face |
| Alternativas de mismo tamaño | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización a 2,69 bpw introduce degradación medible: KLD de 0,269 y top-1 agreement de 81,6 % frente al base. No supera las políticas de calidad `default_agent_policy.yaml` ni `strict_enterprise_policy.yaml` (POLICY_FAIL en `qtensor verify`).
- El modo thinking muestra inestabilidad en cadenas de razonamiento largas: solo 2 de 5 pruebas de 4K CoT cerraron bajo el límite de 4096 tokens.
- La prueba de visión sanity obtuvo 2/3 (66,7 %), con intervalo de confianza amplio; el rendimiento multimodal no está plenamente validado.
- Requiere al menos 32 GB de RAM del sistema además de la VRAM; con aplicaciones de escritorio abiertas el margen es ajustado.
- Dependencia de una versión concreta de llama.cpp (>= bin_b13559) y de opciones específicas (`--ot per_layer_token_embd=CPU`, `--lazy-mode on`, `--spec-type draft-mtp`); no se garantiza funcionamiento en otros motores de inferencia.
- La verificación `.qcert` usa una clave `pki-local` (Ed25519) generada por el autor; no es una autoridad de certificación externa.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación inherente a modelos de este tamaño y a la cuantización agresiva; no se han publicado evaluaciones de sesgo.
- Aunque la licencia Apache 2.0 permite uso comercial, las métricas de fidelidad por debajo de umbrales empresariales desaconsejan su uso en producción sin validación adicional por caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/Qwen4-35B-A3B-qtensor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base citado: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- Certificado de integridad: `Qwen4-35B-A3B-QTensor-16G.qcert` (incluido en el repositorio)
- Tabla Engram Q8_0 opcional: `optional/Qwen4-35B-A3B-engram-Q8_0.gguf` (SHA-256: `f1ff5ab69df9530bbb40f7a534550e861a1d7acc10c3358c06c486273bf069c6`)
- Proyector multimodal: `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (incluido en el repositorio)
