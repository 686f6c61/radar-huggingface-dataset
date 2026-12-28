# V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mamba 2 híbrido con mezcla de expertos (MoE) desarrollado por NVIDIA Labs. Cuenta con 31,6 mil millones de parámetros totales y 3 mil millones activos por token, lo que permite una inferencia notablemente más eficiente que un transformer denso equivalente. Su arquitectura combina capas Mamba 2 con atención y expertos especializados, lo que le aporta una ventana de contexto larga con coste de memoria reducido.

Esta ficha se centra en la cuantización GGUF publicada por V3sr, calibrada con imatrix y orientada a su ejecución en GPU de consumo mediante llama.cpp y chonk.cpp. Los dos builds principales reservan en F16 las capas Mamba, atención, expertos compartidos, embeddings y salida, mientras que los routers permanecen en FP32. El objetivo es ofrecer un equilibrio medido entre tamaño de archivo y fidelidad frente al modelo base en BF16.

La relevancia actual radica en que permite ejecutar un MoE de 31,6B con solo 3B activos en tarjetas de 16 y 24 GB, con pérdidas de perplejidad muy contenidas (PPL de 9,4568 frente a 9,4040 del BF16) y una tasa de coincidencia top-1 superior al 93 % frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba 2 híbrido con mezcla de expertos (MoE), familia nemotron-h |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (según la model card: "3B active") |
| Longitud de contexto | No disponible en la información proporcionada (la model card muestra un ejemplo con `--ctx 16384`) |
| Tipos de cuantizacion | Q5_1 (con down projections en F16 y variante con down projections en Q8_0) y Q8_0; calibración imatrix; se descartó Q8_0-MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (license: other / openmdw-1.1) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo combina bloques de espacio de estado del tipo Mamba 2 con atención y una estrategia de mezcla de expertos. Los routers se mantienen en FP32 y las capas sensibles (Mamba, atención, expertos compartidos, embeddings y capa de salida) se conservan en F16 en las cuantizaciones publicadas. Se trata de una arquitectura híbrida de la familia nemotron-h, con anchuras de capa de 2.688 y 1.856 columnas, lo que impide alinearlas con bloques completos de 256 elementos de Q4_K y explica la elección de cuantizaciones alternativas.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El proceso de cuantización sí está documentado: se calibró con `cascade.im.gguf` sobre 128 fragmentos (65.536 tokens) y se evaluó frente a la versión BF16 de NVIDIA en la revisión `69f8b672dd1512d2c3025183798d2276ef400c52`, con un umbral de KLD medio ≤ 0,050. Las variantes no calibradas medían entre 0,067 y 0,114 de KLD, y Q8_0-MXFP4 (18,66 GiB) quedó descartada con 0,113518.

## Capacidades

- Generación de texto conversacional con pipeline `text-generation`.
- Razonamiento y respuesta multi-turno, con etiquetas de control tipo plantilla Jinja (`--jinja` en llama-server).
- Ejecución eficiente de un MoE con 3B activos, útil para despliegues con presupuesto de cómputo reducido.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte en llama.cpp y chonk.cpp con decodificación por GPU (`-ngl 99`) y caché de expertos (`-cmoe --moe-cache-mib`).
- Gestión de contexto amplio con cuantización de caché K y V (`-ctk q8_0 -ctv q8_0`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio, tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia conversacional en GPU de 24 GB: ejecutar el build Q5_1-F16p con `--moe-cache-mib 12288` y caché KV en q8_0 permite servir un MoE de 31,6B con calidad cercana al BF16 (KLD 0,026), adecuado para chat interactivo de un usuario por tarjeta.
- Prototipado de investigación sobre modelos híbridos Mamba 2 + MoE: emplear el build Q8_0 (KLD 0,017) como referencia cuantizada reproducible con checksums SHA-256 verificables.
- Servicio de generación de texto en endpoints con llama-server y plantilla Jinja: usar los flags documentados para exponer un servidor HTTP local compatible con clientes de API.
- Evaluación comparativa frente al BF16 original: reproducir el protocolo de WikiText 2 (8 x 512 tokens) con `cascade3_receipt.json` para validar la pérdida de fidelidad en un entorno propio.
- Despliegue en GPU de 16 GB: según la model card, es viable con el build Q5_1 y caché de expertos activada, reduciendo el contexto para ajustar la memoria.
- Análisis de documentos largos: aunque la longitud de contexto no está publicada, la combinación de Mamba 2 y atención permite manejar ventanas extensas; el ejemplo oficial usa 16.384 tokens.
- Integración en pipelines de CI para regresión de calidad: automatizar la comparación de PPL y KLD frente a BF16 usando los datos publicados como referencia.

## Benchmarks y rendimiento

Resultados de cuantización frente a NVIDIA BF16 (WikiText 2, 8 x 512 tokens, revisión `69f8b672dd1512d2c3025183798d2276ef400c52`):

| Archivo | Tamaño | KLD medio vs BF16 | PPL | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| Q5_1-F16p | 24,65 GiB | 0,026284 ± 0,001394 | 9,4568 (base 9,4040) | 93,48 % |
| Q5_1-Q8_0-F16p | 28,92 GiB | 0,022101 ± 0,001158 | 9,4694 (base 9,4040) | 93,63 % |
| Q8_0 | 33,20 GiB | 0,017355 ± 0,001041 | 9,4993 (base 9,4040) | 94,66 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~24,65 GiB para Q5_1-F16p, ~28,92 GiB para Q5_1-Q8_0-F16p y ~33,20 GiB para Q8_0 (tamaños de archivo; el estado del modelo puede requerir algo más con caché KV).
- GPU de 24 GB: recomendado Q5_1-F16p con caché de expertos activada (`--moe-cache-mib 12288`) y caché KV en q8_0; es la configuración principal documentada.
- GPU de 16 GB: la model card indica compatibilidad con Q5_1 y caché de expertos; habrá que reducir el contexto respecto a 16.384 tokens.
- GPU de 32 GB o más: permiten cargar Q8_0 completo sin caché de expertos.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -cmoe`), chonk.cpp (`chonk_launch.py`) y cuantización imatrix incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 31,6B | ~3B | no disponible | no especificada aquí (el GGUF usa OpenMDW 1.1) | safetensors nativos |
| V3sr q5_1 (esta ficha) | 31,6B | ~3B | no disponible | OpenMDW 1.1 | GGUF |
| V3sr q8_0 (esta ficha) | 31,6B | ~3B | no disponible | OpenMDW 1.1 | GGUF |

No se dispone de modelos comparables con los mismos datos de arquitectura Mamba 2 + MoE cuantificados en GGUF en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K queda descartada por desalineación de anchuras (2.688 y 1.856 columnas no dividen en bloques de 256); la cuantización Q8_0-MXFP4 obtenida (18,66 GiB) presenta un KLD de 0,113518, superior al umbral recomendado.
- La model card fija como umbral aceptable un KLD medio ≤ 0,050; cualquiera de los builds publicados cumple este criterio.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial: es una licencia abierta atípica y requiere verificar términos en https://openmdw.ai/license/1-1/.
- No hay datos sobre sesgos, idiomas o seguridad del modelo base; se recomienda auditoría propia.
- Riesgo de alucinación no cuantificado en la información disponible; tratándose de un modelo base con fine-tuning conversacional, es esperable.
- La longitud máxima de contexto no está publicada; el ejemplo oficial usa 16.384 tokens y las cachés KV se cuantifican a q8_0.
- Requiere builds recientes de llama.cpp con soporte `-cmoe` y caché de expertos; no funcionará en versiones antiguas.
- Verificar los checksums SHA-256 publicados al descargar los archivos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusión asociada: https://github.com/V3sr/chonk.cpp/discussions/18
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
