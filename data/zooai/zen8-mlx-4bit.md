# zooai/zen8-mlx-4bit

## Resumen

Zen 8 Genesis · MLX 4-bit (Public Live Research) es una version cuantizada en MLX affine 4-bit (`group_size=64`) de un checkpoint genesis de Zen 8, desarrollado por Hanzo AI, Inc. y distribuido por Zoo Labs Foundation como edicion de investigacion abierta. Se publica en el repositorio `zooai/zen8-mlx-4bit` y deriva del checkpoint canonico `zenlm/zen8` en BF16 de 16 bits, con relacion de finetune. El modelo esta etiquetado como multimodal (`image-text-to-text`) y utiliza una arquitectura MoE hibrida con 256 expertos enrutados y 8 activos por token.

Su relevancia inmediata radica en que ofrece una implementacion diseñada para Apple Silicon (libreria MLX) con pesos de 4 bits que reducen la huella en disco a 29,43 GiB totales, incluyendo el artefacto complementario de bucle de recurrencia. Ademas, el proyecto propone un marco de evaluacion separado en tres pistas (`weight_only`, `system_track`, `adaptive_zen8`) y un mecanismo opt-in de evolucion federada sobre `zoo.network` con agregacion tolerante a fallos bizantinos y firmas post-cuanticas ML-DSA-65.

El contexto maximo declarado en `config.json` es de 1.048.576 posiciones, lo que posiciona al modelo en la categoria de ventanas de contexto muy largas. Los idiomas declarados son ingles, chino y multilingue, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida multimodal (256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | no disponible (el recuento del repositorio esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones (segun `config.json`) |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (7 shards indexados) + artefacto complementario `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

La arquitectura declarada es un MoE hibrido multimodal con 256 expertos enrutados, de los cuales se activan 8 por token, y una capa de embeddings posicionales denominada `ple_layer_ids = [2]`. El modelo se distribuye en 7 shards `.safetensors` en formato MLX affine 4-bit con `group_size=64`, acompanados de un manifiesto de bucle de recurrencia (`extras/loop_manifest.json`) y un archivo de pesos complementario (`extras/zen7_loop_weights.safetensors`). La huella total en disco es de 29,43 GiB. La linea declarada procede de `zenlm/zen7-35b-a3b`, lo que sugiere una continuidad desde la generacion Zen 7 hacia Zen 8 Genesis.

El entrenamiento se enmarca en un esquema de investigacion federada con RLVR (reinforcement learning with verifiable rewards) y evolucion federada sobre `zoo.network`. Los nodos que optan por participar ejecutan `hanzo-evo federate --network zoo.network --model zenlm/zen8 --opt-in`; los pesos primarios se actualizan sobre el checkpoint canonico BF16 y se cuantizan posteriormente a MLX. Las garantias de integridad incluyen firmas ML-DSA-65 (NIST FIPS 204) por cada delta y shard `.plebank`, agregacion con recorte de normas, filtrado por similitud coseno, media recortada o mediana geometrica por coordenadas y pruebas de regresion en conjuntos reservados. No se han declarado detalles sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Soporte de ventanas de contexto muy largas, hasta 1.048.576 posiciones.
- Capacidad multilingue con foco declarado en ingles y chino.
- Modo de investigacion adaptativa (`adaptive_zen8`) con `HMEM`, `PLE` y `TTT` activados, orientado a aprendizaje continuo.
- Participacion opt-in en evolucion federada mediante deltas firmados y verificables.
- Integracion con herramientas y MCP en la pista de evaluacion `system_track`.
- Decodificacion especulativa contemplada en las comparativas de evaluacion (configuracion identica entre pares).
- No se declara soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contextos de hasta 1.048.576 posiciones, lo que permite resumir o consultar corpus tecnicos, normativos o legales sin fragmentacion agresiva.
- Descripcion y consulta de imagenes: al estar etiquetado como `image-text-to-text`, es adecuado para tareas de captioning, respuesta visual a preguntas y extraccion de informacion de capturas o diagramas.
- Asistentes conversacionales en ingles y chino: la combinacion bilingue declarada permite desplegar agentes de atencion al cliente en mercados angloparlantes y sinoparlantes.
- Investigacion en aprendizaje continuo: la pista `adaptive_zen8` con `HMEM`, `PLE` y `TTT` esta pensada para experimentar con actualizacion adaptativa del modelo sin reentrenamiento completo.
- Experimentos de evolucion federada: investigadores pueden unirse a `zoo.network` y contribuir deltas firmados con ML-DSA-65 manteniendo los datos privados en local.
- Evaluacion reproducible de MoE: la separacion en tres pistas (`weight_only`, `system_track`, `adaptive_zen8`) facilita comparar el efecto de herramientas y adaptacion frente a la linea base estatica.
- Despliegue en Apple Silicon: al estar empaquetado en MLX 4-bit, encaja en flujos de desarrollo y prototipado sobre Mac con `mlx_lm.generate` o `hanzo-engine serve`.
- Servido en GPU de consumo o edge: la documentacion menciona despliegue de pesos cuantizados con `.plebank` mapeado en NVMe y offloading a RAM del host mediante `hanzo-engine`, con 0,0 GiB de VRAM adicional para los bancos de memoria adaptativos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` (diagnosticos `Cl(4,1)` y Cayley-Dickson) y `proofs.hanzo.ai` (pruebas formales verificadas por maquina), pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- Huella en disco: 29,43 GiB totales incluyendo el artefacto complementario (`extras/zen7_loop_weights.safetensors`).
- La model card indica que el servido en GPU de consumo y edge esta pensado para entornos con menos de 4 GB o menos de 8 GB de VRAM, apoyandose en `.plebank` mapeado en NVMe y offloading a RAM del host via `hanzo-engine` (0,0 GiB de VRAM extra para bancos de memoria adaptativos).
- No se especifican modelos de GPU recomendados (A100, H100, RTX 4090) en la informacion disponible.
- La libreria objetivo es MLX, orientada a Apple Silicon.
- Opciones de despliegue declaradas: `hanzo-engine serve -m zooai/zen8-mlx-4bit --port 36900` y `mlx_lm.generate --model zooai/zen8-mlx-4bit`.
- No se han publicado cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zooai/zen8-mlx-4bit` | no disponible (MoE, 256 expertos, 8 activos) | 1.048.576 | MLX affine 4-bit, `.safetensors` | Apache-2.0 | Hugging Face |
| `zenlm/zen8` | no disponible | no disponible en la informacion | BF16 16-bit canonico | Apache-2.0 (segun NOTICE referenciado) | Hugging Face |
| `zenlm/zen8-mlx-4bit` | no disponible | no disponible en la informacion | MLX 4-bit | Apache-2.0 | Hugging Face |
| `zenlm/zen7-35b-a3b` | no disponible (denominacion sugiere 35B-A3B) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia Zen, ya que no se han proporcionado datos de modelos de terceros de categoria equivalente.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni requisitos de VRAM a partir de ese dato.
- No existe informacion publicada sobre sesgos del modelo en la documentacion disponible.
- Riesgo de alucinacion no cuantificado: no se aportan tasas de error ni evaluaciones de fidelidad factual.
- La cobertura multilingue declarada se limita a ingles, chino y una etiqueta generica `multilingue`; no hay detalle sobre el rendimiento en castellano.
- La pista `adaptive_zen8` depende de componentes (`hanzo-engine`, `.plebank`, `BitDelta`) que no son parte del checkpoint MLX estandar; su reproducibilidad fuera de ese ecosistema no esta documentada.
- La participacion en evolucion federada requiere opt-in explicito y el uso de `hanzo-evo`; sin ese paso, el modelo funciona como checkpoint estatico.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones recogidas en `NOTICE`.
- El modelo esta etiquetado como `public-live-research`, lo que implica que los pesos pueden evolucionar en el tiempo; se recomienda fijar `--revision <commit-sha>` y verificar `SHA256SUMS` para reproducibilidad.
- No hay cifras publicadas de latencia, throughput ni calidad en benchmarks dentro del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen8-mlx-4bit
- Repositorio canonico de referencia: https://huggingface.co/zenlm/zen8-mlx-4bit
- Checkpoint BF16 canonico: https://huggingface.co/zenlm/zen8
- Linea declarada: https://huggingface.co/zenlm/zen7-35b-a3b
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Sitio Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
- Hanzo Network: https://hanzo.network
- SHA256SUMS: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/SHA256SUMS
- Historial de commits: https://huggingface.co/zenlm/zen8-mlx-4bit/commits/main
- Licencia: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/NOTICE
- Perfil de liderazgo: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/
