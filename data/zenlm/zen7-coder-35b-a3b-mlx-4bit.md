# zenlm/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es una especialización en ingeniería de software del modelo base zenlm/zen7-35b-a3b, distribuida en formato MLX cuantizado a 4 bits para ejecución en Apple Silicon. Lo desarrolla Hanzo AI, Inc. (San Francisco) junto con Zoo Labs Foundation bajo el paraguas del proyecto Zen LM, y se publica con licencia Apache 2.0.

El modelo parte de un maestro BF16 de 35.000 millones de parámetros totales con 3.000 millones activos por token en arquitectura MoE (256 expertos enrutados con top-8 más un experto compartido, 40 capas), y añade módulos densos especializados de código fusionados en las capas L24 a L35. La versión MLX 4-bit mantiene intactos los tensores de expertos enrutados (360/360 `switch_mlp`) y aplica 8 bits a las proyecciones densas, lo que permite desplegar el modelo en Macs con memoria unificada.

Su relevancia actual radica en dos factores: una ventana de contexto nativa de 1.048.576 tokens (1M) que habilita tareas agenticas sobre repositorios completos, y la disponibilidad de pesos MLX listos para `mlx-lm` o `hanzo-engine` en hardware Apple, un nicho tradicionalmente mal cubierto por los modelos MoE grandes. El estado de publicación es pre-release: pendiente de certificación independiente `hanzo-gate` (12/12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrida: atención GDN (Gated DeltaNet) + atención completa, 40 capas, 256 expertos enrutados con top-8 y experto compartido, tablas PLE de n-gramas en Layer-1, encoder de visión y sidecar de recurrencia 1–9x |
| Parametros totales | 35B (según el nombre del modelo; datos declarados por el autor) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings = 1048576`, contexto nativo) |
| Tipos de cuantizacion | Base MLX 4-bit affine (`group_size=64`), proyecciones densas L24–L39 y módulos especialistas L24–L35 en 8-bit (`group_size=64`), expertos enrutados `switch_mlp` preservados bit-exactos, overlay PLE en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards) + sidecar `extras/zen7_loop_weights.safetensors` (55 tensores) y `extras/loop_manifest.json` (`zen7-loop-manifest/v1`) |

## Arquitectura y entrenamiento

La arquitectura es una transformer MoE híbrida. Combinada con la atención completa, emplea capas de atención GDN (Gated DeltaNet), lo que reduce el coste de atención en secuencias largas. El enrutamiento MoE usa 256 expertos con top-8 más un experto compartido, sobre 40 capas, con 35B parámetros totales y 3B activos. Incluye además un encoder de visión, tablas de n-gramas PLE (Position-Lookup Embeddings) en Layer-1 y un sidecar de bucle de recurrencia con 1 a 9 pasos, empaquetado fuera de los shards principales en `extras/zen7_loop_weights.safetensors` con hash `sha256: 96f06c77...`.

En esta variante MLX 4-bit, las capas L24–L39 mantienen sus proyecciones densas en 8 bits para preservar precisión en las capas finales, y se fusionan 57/57 módulos densos especialistas de código en L24–L35 sobre el maestro BF16 `v2g-hardortho-a085`. El overlay de Layer-1 PLE comprende 30.180 buckets sparse de 3-gramas sin colisiones (`zen7_ple_overlay_863_pure_zerocol` con 7.098 + `zen7_ple_overlay_identity_world_2026` con 23.198, con 116 solapamientos sumados en FP32). La publicación garantiza `zero_lora = true`, 0 tensores duplicados y 0 safetensors no indexados en la raíz.

No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en la información disponible. El estado es pre-release, pendiente de las pruebas independientes `hanzo-gate`.

## Capacidades

- Generación de texto y respuesta conversacional orientada a código.
- Especialización en ingeniería de software: generación, edición y refactorización de código.
- Coding agentico: ejecución de tareas multi-paso sobre repositorios, con contexto de 1M tokens y etiquetas think para razonamiento explícito.
- Soporte de tool calling / function calling y flujos de agentes.
- Capacidad de visión declarada a nivel de arquitectura (el maestro incluye vision encoder); no se especifica la cobertura en la variante MLX 4-bit.
- Bucle de recurrencia configurable de 1 a 9 pasos mediante sidecar, orientado a razonamiento iterativo.
- Idiomas: únicamente inglés.
- Overlay PLE de n-gramas de 3 tokens para modelado de patrones léxicos de dominio.

## Casos de uso

- Autocompletado y generación de código en IDE sobre Mac: gracias al formato MLX 4-bit y a los 3B parámetros activos, puede ejecutarse localmente en Apple Silicon con latencia baja y sin enviar código a la nube.
- Agentes de ingeniería sobre repositorios completos: la ventana de 1M tokens permite cargar grandes bases de código en contexto y planificar refactorizaciones multi-archivo con tool calling.
- Revisión de código en pipelines de CI/CD: el modelo puede recibir diffs con contexto amplio y emitir comentarios o parches estructurados integrados mediante function calling.
- Asistente de documentación técnica: generación de docstrings, READMEs y guías a partir del propio código fuente, aprovechando el contexto largo.
- Migración de código legacy: análisis de proyectos extensos y generación de equivalentes idiomáticos con el bucle de recurrencia para tareas iterativas.
- Prototipado local de agentes con tool calling en equipos de desarrollo que exigen privacidad: despliegue en un Mac Studio o MacBook Pro con memoria unificada mediante `mlx-lm` o `hanzo-engine`.
- Generación de tests unitarios para módulos extensos: el contexto de 1M tokens evita el truncado de archivos y dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que solo se reportan métricas respaldadas por receipts de `hanzo-gate` (`eval_receipts/*.json`), y que la certificación independiente 12/12 está pendiente en el estado pre-release.

## Requisitos de hardware

- El modelo está diseñado para Apple Silicon con MLX. Al ser MoE con 3B parámetros activos, la inferencia es viable en memoria unificada de 32 a 64 GB o superior según la longitud de contexto deseada; el repositorio ocupa 125 GB en disco.
- No está destinado a GPUs NVIDIA. Para ejecución en GPU NVIDIA habría que recurrir al maestro BF16 `zenlm/zen7-35b-a3b` con vLLM u otra pila MLX no aplicable; no se dispone de datos de VRAM para ese formato.
- En Mac: Mac Studio con M2 Ultra o M3 Ultra (64–192 GB de memoria unificada) para contexto largo; MacBook Pro con M2/M3 Max (64 GB+) como mínimo recomendable para uso cómodo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado) y `hanzo-engine` (Metal, vía `hanzo model run`). Otras pilas como llama.cpp, Ollama, vLLM o TGI no son compatibles con el formato MLX señalado.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Aspecto | zen7-coder-35b-a3b MLX 4-bit | zen7-35b-a3b (maestro BF16) | Modelos MoE de código en MLX de otros proveedores |
|---|---|---|---|
| Parámetros totales / activos | 35B / 3B | 35B / 3B | no disponible |
| Contexto | 1.048.576 tokens | 1.048.576 tokens | no disponible |
| Formato | MLX 4-bit + 8-bit en capas densas | BF16 | no disponible |
| Especialización | Coder con módulos densos fusionados | Base multimodal con vision encoder | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Hardware | Apple Silicon | GPU NVIDIA / Apple Silicon | no disponible |
| Estado | Pre-release, certificación pendiente | Maestro canónico | no disponible |

No se han identificado en la información proporcionada modelos comparables de terceros; los únicos datos objetivos de comparación son la variante base de la misma familia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay validación declarada en castellano ni otros idiomas.
- Se trata de un estado pre-release: la certificación independiente `hanzo-gate` 12/12 está pendiente, por lo que no hay métricas externalizadas ni validación pública de rendimiento.
- El tamaño de repositorio (125 GB) condiciona seriamente el espacio en disco para descargar los pesos.
- Requiere exclusivamente hardware Apple Silicon con la librería MLX; no hay compatibilidad con GPUs NVIDIA ni con ecosistemas GGUF.
- La cuantización 4-bit en la base, aunque compensada con 8-bit en capas densas, puede degradar tareas sensibles a precisión numérica; conviene validar frente al maestro BF16.
- Riesgo habitual de alucinación de código y APIs inexistentes en modelos de código; las salidas deben ejecutarse o pasar linters y pruebas.
- La capacidad de visión se declara en el maestro; no se especifica cobertura ni calidad en la variante MLX 4-bit.
- No se proporcionan datos de sesgos; la composición del dataset es desconocida.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar `NOTICE` por atribuciones upstream.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base (maestro BF16): https://huggingface.co/zenlm/zen7-35b-a3b
- Proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Instalador de hanzo-engine: https://hanzo.sh
- Perfiles de los responsables: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/
