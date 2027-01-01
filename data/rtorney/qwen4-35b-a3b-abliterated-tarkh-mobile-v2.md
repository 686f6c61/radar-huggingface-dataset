# RTorney/Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2

## Resumen

Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2 es una cuantizacion en formato nativo `TARKH001` del modelo MoE `Qwen/Qwen4-35B-A3B`, publicada por RTorney (Ruben Torney) para su runtime Tarkh. El paquete combina una cuantizacion sub-4-bit orientada a dispositivos moviles (ARM64 con NEON, SDOT e i8mm, x86-64 con AVX2, Raspberry Pi 5 de 16 GB) con una "abliteracion" de rechazo (eliminacion de la direccion de rechazo en el espacio residual) que persigue un modelo sin censura manteniendo el resto del comportamiento.

El modelo conserva los 256 expertos enrutados completos en las 40 capas (0 % de poda de expertos), conexiones hiperbolicas `HC=4`, atencion Gated DeltaNet + QSA y embeddings por capa externos (`qwen4_ple.tarkh`). Se ofrece en cuatro niveles de precision (`v2-M`, `v2`, `v2-L`, `v2-XL`) entre 7,959 GiB y 14,837 GiB, mas un sidecar de 144 KiB que permite activar o desactivar la uncensura en tiempo de ejecucion.

Su relevancia radica en que propone una via para ejecutar un MoE de 35B parametros totales con ~3B activos en telefonos de 12-16 GB y placas como la Raspberry Pi 5 sin GPU, algo inusual en modelos de esa escala, y ademas publica auditorias cuantitativas de la deriva de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con Gated DeltaNet + QSA attention, HC=4 Hyper-Connections y Per-Layer Embeddings externos (`qwen4_ple.tarkh`) |
| Parametros totales | 35B (segun nombre del modelo y modelo base `Qwen/Qwen4-35B-A3B`) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ1.5, TVQ2, TVQ2.5, TVQ3, TVQ4 (formato nativo `TARKH001`, cuantizacion sub-4-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.tarkh` (formato nativo TARKH001 con empaquetado por hardware para ARM64/x86-64) y sidecar `.steer` (`TSTEER01`) |

Tamanos de los archivos publicados (GiB binarios):

| Archivo | Tamano | Nivel |
|---|---:|---|
| `Qwen4-35B-A3B-Abliterated-Tarkh-v2-M.tarkh` | 7,959 GiB | `v2-M` (TVQ1.5 / TVQ2) |
| `Qwen4-35B-A3B-Abliterated-Tarkh-v2.tarkh` | 8,791 GiB | `v2` (TVQ2 / TVQ2.5) |
| `Qwen4-35B-A3B-Abliterated-Tarkh-v2-L.tarkh` | 11,326 GiB | `v2-L` (TVQ2.5 / TVQ3) |
| `Qwen4-35B-A3B-Abliterated-Tarkh-v2-XL.tarkh` | 14,837 GiB | `v2-XL` (TVQ3 / TVQ4) |
| `Qwen4-35B-A3B-Tarkh-v2.steer` | 144 KiB | Sidecar de activacion en vivo (18/40 capas) |

Ademas, todos los niveles comparten el archivo sin modificar `qwen4_ple.tarkh` (5,07 GiB) y un `mmproj` opcional del repositorio `RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2`.

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un MoE disperso de 35B parametros totales y ~3B activos, con 40 capas y 256 expertos enrutados por capa. La arquitectura incorpora atencion Gated DeltaNet combinada con QSA attention, conexiones hiperbolicas `HC=4` y embeddings por capa (Per-Layer Embeddings) almacenados en un archivo externo `qwen4_ple.tarkh`. Segun la model card, el checkpoint upstream se distribuye en BF16 puro (105,842 GiB, 33 shards de safetensors, sin tensores cuantizados).

Sobre esa base, RTorney aplica un proceso en tres fases documentado en la model card: (1) extraccion de una direccion de rechazo por capa a partir de medias residuales sobre 24+24 prompts de calibracion (daninos frente a inofensivos), con biproyeccion contra la media inofensiva y un barrido Pareto de 32 ensayos con guarda de rechazo retardado de 28 tokens, seleccionando `biproj_L24_to_end x0.85` en 18 de 40 capas (L22-L39), con SNR maximo de capa 9,50 y reduccion de probabilidad de rechazo de calibracion de 77,6 % a 0,5 %; (2) ortogonalizacion de los 10.321 pesos que escriben en el residual (todas las capas mas `embed_tokens`) mediante un solver Augmented Lagrangian (`ALM-TVQ`) ejecutado en GPU, que elimina entre el 94,5 % y el 98,4 % de `||r^T W||` manteniendo intactos los codebooks PV-Tuned v2.1 y las escalas de fila; y (3) copia bit a bit de los 11.854-11.856 tensores no residuales. Los cuatro archivos pasan verificacion SHA-256 con `--verify-tarkh`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto en modo autoregresivo (pipeline `text-generation`), con etiquetas `text-generation` y `mmproj` opcional que sugiere soporte multimodal en el paquete base, aunque no se documenta en detalle.
- Razonamiento multi-paso y generacion de codigo: heredadas del modelo base Qwen4-35B-A3B, no documentadas de forma especifica en la model card.
- Operacion sin GPU: inferencia en CPU ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux y Raspberry Pi 5 de 16 GB.
- Modo uncensored: dos mecanismos, baked weights (abliteracion fija en los pesos residuales) o sidecar `TSTEER01` que permite alternar el modo uncensored en caliente con `--steer --steer-strength 1.0`.
- Cuantizacion multinivel seleccionable: cinco niveles TVQ (1.5 a 4) repartidos en cuatro tamanos de paquete, permitiendo ajustar precision y huella de memoria.
- Ejecucion en dispositivos de 12-16 GB y escritorio, con empaquetado de pesos especifico por arquitectura.
- Capacidades de tool calling, agentes, vision o audio: no documentadas en la informacion disponible.

## Casos de uso

- Inferencia local en moviles de 12 GB: el nivel `v2-M` (7,959 GiB mas `qwen4_ple.tarkh` de 5,07 GiB) esta diseñado para telefonos Android/iOS con esos recursos, permitiendo un asistente personal con el modelo en dispositivo sin depender de la nube.
- Investigacion en Raspberry Pi 5 de 16 GB: los niveles `v2-M` y `v2` caben en una placa de bajo consumo para prototipos de laboratorio o despliegues educativos, aprovechando SDOT e i8mm del ARM64.
- Despliegue en portatiles sin GPU: el nivel `v2-L` (11,326 GiB) permite ejecutar un MoE de 35B en portatiles de 16 GB o Mac con AVX2/NEON, util para tareas de procesamiento de texto offline.
- Estaciones de trabajo de 24-32 GB: el nivel `v2-XL` (14,837 GiB) con cuantizacion TVQ3/TVQ4 esta orientado a equipos de escritorio y Mac Studio, apuntando a la mayor fidelidad del paquete.
- Estudio de cuantizacion sub-4-bit: el repositorio incluye auditorias de deriva de logits (KL directo e inverso, JSD, acuerdo Top-1/Top-5) frente a stock, util para investigadores que quieran evaluar el impacto de TVQ sin GPU.
- Evaluacion de la tecnica de abliteracion: la model card documenta el metodo ALM-TVQ y el sidecar de 144 KiB, lo que permite a investigadores reproducir y auditar la eliminacion de la direccion de rechazo por capa.
- Experimentacion con modelos sin censura: pensado para importantes de contenido no filtrado en entornos con politica interna clara, mediante la bajada de los pesos baked o el sidecar `--steer`.

## Benchmarks y rendimiento

La model card publica metricas de deriva de cuantizacion con teacher forcing (1-step logit drift) comparadas contra el pack stock Tarkh v2.1 del mismo tamano, medidas sobre 386 posiciones x 248.320 tokens de vocabulario completo:

| Nivel | Modo | Proj removidos | Cos. repack medio | Fwd KL (media / p95 / p99) | Rev KL / JSD | Top-1 / Top-5 | High-conf flips (p>=0.90 / p>=0.80) | Delta PPL |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `v2-M` | Live `.steer=ON` | runtime | exact stock | 0,00421 / 0,01681 / 0,05322 | 0,00419 / 0,00104 | 96,89 % / 100,00 % | 0,00 % (0/166) / 0,00 % (0/197) | -0,40 % (4,551 vs 4,569) |
| `v2-M` | Baked `ALM-TVQ` | 94,52 % | 0,99758 | no disponible (corto en la informacion) | no disponible | no disponible | no disponible | no disponible |

El resto de niveles (`v2`, `v2-L`, `v2-XL`) y las metricas de rollouts cerrados (N=140 x 3) y verificacion en Raspberry Pi 5 se mencionan en la model card pero los valores numericos no estan disponibles en la informacion proporcionada. Tampoco hay cifras de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/RAM: cada nivel requiere cargar el archivo `.tarkh` correspondiente mas `qwen4_ple.tarkh` (5,07 GiB). Estimaciones aproximadas de memoria total: `v2-M` ~13 GB, `v2` ~13,9 GB, `v2-L` ~16,4 GB, `v2-XL` ~19,9 GB, sin contar overhead del runtime ni KV cache.
- Dispositivos objetivo explicitos: telefonos de 12 GB (v2-M), flagships de 12-16 GB (v2), flagships de 16 GB y portatiles (v2-L), portatiles de 24-32 GB y Mac Studio (v2-XL).
- Sin GPU: soporte explicito de ejecucion en CPU (`cpu-only`, `no-gpu`) en ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2).
- Raspberry Pi 5 de 16 GB: soportado en los niveles `v2-M` y `v2`.
- Opciones de despliegue: runtime Tarkh (CLI y app) de `RubenTorney/tarkh`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI por ser un formato propietario TARKH001.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2 | 35B totales / ~3B activos | no disponible | TVQ1.5 a TVQ4 (`.tarkh`) | apache-2.0 | Hugging Face (202 descargas, 1 like) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | BF16 nativo | no disponible en la informacion | Hugging Face, upstream oficial |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 (stock) | 35B totales / ~3B activos | no disponible | TVQ (`.tarkh`) sin abliteracion | apache-2.0 | Hugging Face, mismo autor |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La diferencia principal frente al modelo base es el formato nativo Tarkh y la abliteracion; frente al stock Tarkh, la ortogonalizacion de la direccion de rechazo en los pesos residuales.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo de forma mecanica y puede degradar la coherencia en dominios sensibles; no existen evaluaciones publicadas de seguridad (red-teaming, toxicidad) en la informacion disponible.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad o hallucination rate para el paquete cuantizado; la cuantizacion sub-4-bit (TVQ1.5 en `v2-M`) incrementa la deriva respecto al BF16.
- Sesgos: no se documenta analisis de sesgos; hereda los del modelo base y no hay informacion sobre su mitigacion.
- Longitud de contexto e idiomas soportados: no disponibles; no se debe asumir cobertura multilingue.
- La licencia apache-2.0 cubre el paquete del repositorio, pero la model card no aclara la licencia del modelo base Qwen4-35B-A3B ni las condiciones de uso comercial derivadas del upstream.
- Formato `TARKH001` propietario: solo ejecutable con el runtime Tarkh; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el servido en produccion.
- El sidecar `Qwen4-35B-A3B-Tarkh-v2.steer` (144 KiB) es necesario si se quiere alternar uncensored en tiempo de ejecucion; los pesos baked no permiten volver al comportamiento stock sin descargar el modelo original.
- Repositorio pequeno en medidas de adopcion (202 descargas, 1 like) y creado en diciembre de 2026; sin comunidad que valide el empaquetado fuera del autor.
- Advertencia: algunos archivos .tarkh no son legibles por herramientas estandar de safetensors/GGUF; la inspeccion de pesos y la conversion requieren utilidades del propio proyecto Tarkh.
- La auditoria de deriva publicada es de teacher forcing (1-step) y no prueba calidad en generacion cerrada; los rollouts (N=140 x 3) se mencionan pero no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2
- Stock Tarkh Mobile v2 (base cuantizada): https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Tarkh: https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
