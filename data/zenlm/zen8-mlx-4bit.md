# zenlm/zen8-mlx-4bit

## Resumen

Zen 8 Genesis MLX 4-bit (zenlm/zen8-mlx-4bit) es el checkpoint cuantizado en 4 bits para Apple Silicon del modelo Zen 8, desarrollado por Hanzo AI, Inc. (San Francisco) junto con Zoo Labs Foundation. Se distribuye como formato MLX con cuantizacion afina de 4 bits (group_size=64) y esta pensado para inferencia local en hardware Apple, con un peso en disco de 29,43 GiB repartidos en 7 shards safetensors mas un artefacto de bucle de recurrencia.

El modelo parte del checkpoint BF16 canonico zenlm/zen8 y declara linaje directo desde zenlm/zen7-35b-a3b (Zen 7 a Zen 8 Genesis). Su arquitectura es un MoE hibrido multimodal con 256 expertos enrutados y 8 activos por token, mas una capa PLE en el indice 2 y 1.048.576 posiciones maximas segun config.json. El pipeline declarado es image-text-to-text, con soporte conversacional y multilingue (ingles, chino y multilingue).

Es relevante ahora porque introduce un esquema de investigacion abierta ("Public Live Research") con evolucion federada opt-in sobre zoo.network, firmas post-cuanticas ML-DSA-65, agregacion bizantina-resistente y tres pistas de evaluacion separadas (weight_only, system_track y adaptive_zen8). La licencia Apache-2.0 facilita su adopcion comercial y academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido multimodal (256 expertos enrutados, 8 activos por token; PLE en capa 2) |
| Parametros totales | No disponible (el recuento del hub es sin verificar; no se infiere tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 posiciones maximas (config.json) |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64; existe checkpoint BF16 canonico zenlm/zen8 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards indexados) mas artefacto companion de bucle de recurrencia (extras/loop_manifest.json, extras/zen7_loop_weights.safetensors) |

## Arquitectura y entrenamiento

Zen 8 usa una arquitectura multimodal de tipo Mixture-of-Experts hibrida: 256 expertos enrutados, de los que 8 se activan por token, combinada con una capa PLE (ple_layer_ids = [2]) y una ventana de hasta 1.048.576 posiciones. El checkpoint MLX incluido cuantiza los pesos principales a 4 bits afines con group_size=64 a partir del checkpoint BF16 canonico zenlm/zen8. Ademas incluye un artefacto de bucle de recurrencia (extras/zen7_loop_weights.safetensors) heredado experimentalmente del linaje zen7.

El entrenamiento declara tecnicas de RLVR (reinforcement learning with verifiable rewards) y federated evolution sobre zoo.network mediante el stack hanzo-evo en Rust puro. En la modalidad federada, los nodos intercambian solo deltas comprimidos y telemetria verificable, sin salida de datos en crudo; las actualizaciones primarias se entrenan en BF16 y se recuantizan a MLX. La agregacion incorpora firmas ML-DSA-65 (NIST FIPS 204), recorte de norma de tensores, filtrado por similitud coseno y medias recortadas o medianas geometricas. No hay informacion detallada del dataset de preentrenamiento, numero de tokens o composicion.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana muy larga (hasta 1.048.576 posiciones declaradas).
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones, con soporte multilingue (en, zh, multilingue).
- Inferencia en Apple Silicon via MLX y servidor via hanzo-engine.
- Capacidad de aprendizaje continuo opt-in mediante "adaptive_zen8" (HMEM + PLE + TTT con banco de memoria `.plebank` firmado con ML-DSA-65 y 1-bit BitDelta).
- Participacion en evolucion federada sobre zoo.network con seguridad post-cuantica.
- Evaluacion separada por pistas (weight_only, system_track, adaptive_zen8) para comparaciones controladas.
- Descarga verificable con SHA256SUMS y fijacion por revision (--revision <commit-sha>).

## Casos de uso

- Asistente local en macOS con privacidad por diseno: sirve el modelo en Apple Silicon via MLX o hanzo-engine, manteniendo prompts y datos en el dispositivo; el contexto de 1.048.576 posiciones permite gestionar conversaciones y ficheros largos sin perder hilo.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text permite extraer informacion de capturas, paginas escaneadas o capturas de pantalla e integrarse en un flujo de resumen o QA sobre documentos.
- Investigacion reproducible en modelos MoE: los tres tracks de evaluacion (weight_only, system_track, adaptive_zen8) y SHA256SUMS permiten comparaciones academicas con configuracion controlada y verificable.
- Aprendizaje continuo federado en redes privadas: los operadores que optan por unirse a zoo.network pueden afinar el modelo con datos propios sin exponerlos, aportando deltas firmados a la agregacion bizantina-resistente.
- Despliegue edge con memoria NVMe-mmap: segun la documentacion, hanzo-engine puede servir pesos MoE con extraccion `.plebank` via mmap y offload a RAM del host, declarando 0,0 GiB de VRAM adicional para los bancos adaptativos en GPUs de consumo por debajo de 4 GB u 8 GB.
- Prototipado en el ecosistema Apple: integrar MLX en apps Swift/Python para experimentacion rapida y validacion en portatiles y equipos de escritorio Apple Silicon.
- Evaluacion de seguridad y diagnostico matematico: la model card enlaza el explorador de testigos Satori (Cl(4,1) y Cayley-Dickson) y pruebas formales verificadas por maquina en proofs.hanzo.ai, utiles para investigacion de propiedades estructurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a zenlm.io/benchmarks (HIP-0311 SEI v1.0 y RSI Bench), pero las cifras no figuran en la informacion proporcionada.

## Requisitos de hardware

- Tamano en disco del checkpoint: 29,43 GiB (incluyendo el artefacto companion), en 7 shards safetensors.
- VRAM estimada para inferencia: no disponible como dato oficial; el checkpoint esta cuantizado en 4 bits y usa el runtime MLX, orientado a Apple Silicon (memoria unificada).
- GPU recomendadas: Apple Silicon (familias M-series) con memoria unificada; la model card menciona soporte de servicio en GPUs de consumo con menos de 4 GB y menos de 8 GB de VRAM via hanzo-engine y offload a RAM del host.
- Cabe en consumer GPU: si, segun la documentacion, en GPUs con menos de 4 GB o 8 GB de VRAM usando hanzo-engine, aunque el checkpoint MLX esta principalmente destinado a Apple Silicon.
- Opciones de despliegue: MLX LM (`mlx_lm.generate`), hanzo-engine (`hanzo-engine serve -m zenlm/zen8-mlx-4bit --port 36900`) y auto-hospedaje con offload NVMe-mmap.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Cuantizacion distribuida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen8-mlx-4bit | MoE hibrido multimodal | 1.048.576 posiciones | 4-bit affine MLX (group_size=64) | Apache-2.0 | Hugging Face (mlx) |
| zenlm/zen8 | MoE hibrido multimodal | 1.048.576 posiciones (segun linaje configurado) | BF16 canonico | Apache-2.0 (indicado en el repo) | Hugging Face |
| zenlm/zen7-35b-a3b | MoE (modelo base declarado) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

No se han identificado comparativas publicadas con otros modelos de la misma categoria dentro de la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros del hub no esta verificado; no se debe inferir el tamano de pesos ni el consumo de VRAM a partir de esa cifra.
- No hay datos publicados de dataset de entrenamiento, numero de tokens ni composicion, lo que limita la evaluacion de riesgos de sesgo.
- La evaluacion de capacidades se separa en tres pistas (weight_only, system_track, adaptive_zen8); comparar resultados entre pistas sin tener en cuenta la configuracion del runtime (HMEM/PLE/TTT activo o desactivado) no es valido.
- La funcion de evolucion federada requiere opt-in explicito y el stack hanzo-evo; no es un uso por defecto ni esta garantizada su interoperabilidad con otras herramientas.
- Las capacidades adaptativas (aprendizaje continuo) dependen de artefactos `.plebank` firmados con ML-DSA-65, que anaden complejidad operativa y superficie de seguridad.
- La cuantizacion a 4 bits (group_size=64) implica una perdida de precision frente al checkpoint BF16 canonico para tareas sensibles (matematicas exactas, codigo extenso).
- El soporte de idiomas se limita a ingles, chino y multilingue generico; no hay garantia cuantificada para espanol.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar NOTICE y cumplir con atribuciones de terceros.
- El formato de pesos es MLX, lo que en la practica limita el despliegue nativo fuera del ecosistema Apple; para GPUs no-Apple se depende de herramientas externas (hanzo-engine) segun la documentacion.
- No hay resultados de benchmarks verificables en la informacion proporcionada; no debe asumirse rendimiento competitivo sin datos externos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zenlm/zen8-mlx-4bit)
- [Checkpoint BF16 canonico zenlm/zen8](https://huggingface.co/zenlm/zen8)
- [Modelo base declarado zenlm/zen7-35b-a3b](https://huggingface.co/zenlm/zen7-35b-a3b)
- [SHA256SUMS](https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/SHA256SUMS)
- [Historial de commits](https://huggingface.co/zenlm/zen8-mlx-4bit/commits/main)
- [Licencia Apache-2.0](https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/LICENSE)
- [NOTICE](https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/NOTICE)
- [Zen LM](https://zenlm.io)
- [Benchmarks](https://zenlm.io/benchmarks)
- [Satori Witness Explorer](https://zenlm.io/witness)
- [Hanzo AI](https://hanzo.ai)
- [Pruebas formales verificadas](https://proofs.hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [zoo.network](https://zoo.network)
- [hanzo.network](https://hanzo.network)
