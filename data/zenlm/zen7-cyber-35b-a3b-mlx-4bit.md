# zenlm/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B MLX 4-bit es una especialización en ciberseguridad y AppSec del modelo base `zenlm/zen7-35b-a3b` (versión `v20261222-v2g-hardortho-a085`), distribuida en formato MLX cuantizado a 4 bits para ejecución en Apple Silicon. Lo desarrollan Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation bajo el paraguas del proyecto Zen LM, y se publica con licencia Apache-2.0.

El modelo emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, atención híbrida GDN más atención completa, tablas PLE de n-gramas en la capa 1 y un codificador de visión. Su relevancia actual radica en que ofrece una ventana de contexto nativa de 1.048.576 tokens (1M) en un paquete cuantizado que cabe en hardware Apple Silicon, lo que permite análisis de código y trazas de seguridad de gran longitud de forma local.

La cuantización es mixta: base afín a 4 bits (`group_size=64`), proyecciones densas `L24..39` a 8 bits, expertos enrutados en `switch_mlp` bit-exactos y módulos especialistas en ciberseguridad (57/57 en `L24..35`) fusionados a 8 bits. Se trata de una versión de pre-lanzamiento, pendiente de certificación independiente completa `hanzo-gate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: GDN + atención completa, 40 capas, 256 expertos enrutados (top-8) + experto compartido, PLE de n-gramas, codificador de visión, sidecar de recurrencia 1-9x |
| Parametros totales | 35B (según modelo base `zenlm/zen7-35b-a3b`) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings = 1048576`) |
| Tipos de cuantizacion | 4-bit afín (`group_size=64`) en base; 8-bit (`group_size=64`) en proyecciones densas `L24..39` y módulos especialistas `L24..35`; expertos enrutados bit-exactos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards), más `extras/zen7_loop_weights.safetensors` y `extras/loop_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte del maestro BF16 `zenlm/zen7-35b-a3b`, un MoE de 35B totales / 3B activos con 40 capas, 256 expertos enrutados con enrutamiento top-8 y un experto compartido, combinando capas de atención lineal GDN con capas de atención completa. Incluye además tablas PLE (*positional/layer embeddings*) de n-gramas en la capa 1, un codificador de visión y un sidecar de bucle de recurrencia 1-9x empaquetado en `extras/zen7_loop_weights.safetensors` (55 tensores, `sha256: 96f06c77...`) con manifiesto `zen7-loop-manifest/v1`.

La especialización en ciberseguridad se implementa mediante dos mecanismos. Primero, 57/57 módulos especialistas *Cyber* en las capas `L24..35`, fusionados a 8 bits sobre el maestro BF16. Segundo, alineamiento autorizado de ciberseguridad (`hanzoai/align`) con 64/64 orthogonalizaciones de *residual-writer* en `L8..39` (`alpha=1.3`), sin modificar ningún experto enrutado MoE. Se añade un overlay PLE de OSS de capa 1 con 7.098 buckets de 3-gramas dispersos sin colisión (`ngram_embedding.8..15`, archivo `zen7_ple_overlay_863_pure_zerocol.safetensors`). No se detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés con ventana de contexto nativa de 1M tokens.
- Especialización en ciberseguridad y seguridad de aplicaciones (AppSec): análisis de código y trazas orientado a vulnerabilidades.
- Capacidades heredadas del base: razonamiento, generación de código y uso general de texto.
- Codificador de visión integrado en el modelo base (capacidad multimodal heredada; no se detalla su alcance en este paquete cuantizado).
- Bucle de recurrencia interno 1-9x mediante sidecar, orientado a razonamiento iterativo.
- Soporte de tool calling, agentes y modo *thinking*: no disponible en la información proporcionada.
- Multilingüismo: únicamente inglés según la metadata de idioma.

## Casos de uso

- Revisión de código de seguridad (SAST/AppSec): el modelo puede analizar repositorios o ficheros completos de gran extensión gracias a su contexto de 1M tokens, señalando patrones de vulnerabilidad en código fuente y diffs.
- Triaje de alertas de seguridad: procesar trazas, logs y salida de escáneres en una sola pasada de contexto para clasificar y priorizar hallazgos.
- Asistencia en auditorías locales: al ejecutarse en Apple Silicon con MLX, permite análisis de material sensible sin salida de datos a la nube.
- Generación de parches y explicaciones de remediación: combinar la capacidad de código del base con la especialización Cyber para proponer correcciones a vulnerabilidades detectadas.
- Documentación y formación en seguridad: redacción de informes de hallazgos, descripciones de CVE internos y guías de mitigación a partir de contexto extenso.
- Integración en pipelines de desarrollo: uso como asistente en revisiones de pull requests, con prompts largos que incluyan el contexto del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la versión está en estado de pre-lanzamiento y pendiente de certificación completa `hanzo-gate`, y que solo se reportan métricas respaldadas por *receipts* medidas directamente.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX (`mlx-lm` o `hanzo-engine` con Metal). El paquete es un cuantizado MLX 4-bit, no pensado para GPUs NVIDIA.
- VRAM/ memoria unificada estimada: no disponible de forma fiable; la model card advierte que el recuento de parámetros no debe usarse para inferir el tamaño de pesos ni la VRAM. El repo ocupa 119,4 GB, pero ese tamaño incluye shards y ficheros adicionales, no solo los pesos activos.
- GPU recomendadas: hardware Apple Silicon; modelos concretos (M2/M3/M4, cantidad de memoria unificada) no especificados en la información disponible.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `hanzo-engine` (Metal), y ejecución local vía `hanzo model run`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de alternativas comparables documentadas en la información proporcionada; la comparativa cuantitativa no está disponible. Como referencia estructural, este modelo es un MoE de 35B/3B con contexto de 1M en formato MLX 4-bit; no se ofrecen cifras de benchmark frente a otros modelos.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M | MLX 4-bit | Apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado pre-lanzamiento: pendiente de certificación independiente completa `hanzo-gate`; no debe tratarse como métrica validada.
- Idioma: solo inglés (`en`); el rendimiento en castellano u otros idiomas no está soportado ni documentado.
- Formato exclusivo MLX: no es directamente ejecutable en vLLM, llama.cpp, Ollama o TGI en GPU; requiere Apple Silicon o conversión adicional.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable a modelos generativos de texto.
- Sesgos: no documentados en la información proporcionada.
- Especialización Cyber aplicada mediante módulos y orthogonalizaciones en capas concretas; su efecto real no está respaldado por benchmarks publicados.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para atribuciones de terceros.
- El tamaño del repo (119,4 GB) no debe interpretarse como requisito de memoria de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Instalación de hanzo-engine: https://hanzo.sh
