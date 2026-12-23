# Trecto/Qwen4-35B-A3B-BCQ-M

## Resumen

Qwen4-35B-A3B-BCQ-M es una cuantizacion de precision media (tier "M") del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Trecto el 17 de diciembre de 2026. No es un GGUF generico: emplea el formato propietario BCQ-M, disenado especificamente para GPUs AMD BC-250 de 16 GB, y solo funciona con el runtime PreonStar (`p36`) compilado con soporte Vulkan. El paquete ocupa 48,1 GB en el Hub, pero el modelo residente en GPU consume 12,43 GiB, lo que deja margen para contexto largo y vision opcional.

El modelo base es un transformer MoE de Qwen con 35B parametros nominales y 3B activos; los metadatos del Hub reportan 20.480.458.752 parametros efectivos de pesos. La cuantizacion BCQ-M sube el presupuesto de los expertos enrutados a 2,836 bits por peso (bpw) frente a los 2,7 aproximados de BCQ-S v3.0, mejorando la KL de asistente de 0,0631 a 0,0539 en la evaluacion `eval6` con el runtime `p36`.

Es relevante porque demuestra una via practica de servir un MoE de 35B en hardware AMD de gama de consumo/integradora (BC-250) con decodificacion MTP y contexto de hasta 214K tokens mediante cuantizacion selectiva de Key/Value (SealKV) y una tabla PLE mmap en host. No obstante, al estar atado a PreonStar y a un formato no estandar, su portabilidad frente a GGUF o safetensors convencionales es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion/GDN, hyper-connection, router y MTP draft head |
| Parametros totales | 35B nominales (20.480.458.752 pesos en metadatos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta ~214K tokens con SealKV K2V2 en BC-250 de 16 GB; ~160K con K4V2; ~131K con Q4/Q4 sin MTP |
| Tipos de cuantizacion | BCQ-M nativo (expertos ~2,836 bpw, codecs XCOAL, escalas u8); trunk q8r/q6r; `lm_head` bucketed q8r (72.700 filas) + nf4b (175.620 filas); PLE en q4 o Q8_0; embedding en BF16 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ-M nativo (safetensors por capa en `experts/` + `trunk.safetensors` + `head.safetensors` + `mtp.safetensors`); PLE en `.bin` o `.gguf`; el tag `gguf` del repo aplica solo a la tabla PLE opcional y al mmproj de vision |
| Tamano del repositorio | 48,1 GB |
| Huella en GPU | 12,43 GiB residentes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token. La ficha de BCQ-M menciona explicitamente componentes GDN (matrices Gated Delta Net/linear attention), hyper-connection, router por capa y una cabeza MTP (multi-token prediction) opcional de 259,6 MiB. La tabla PLE (per-layer embedding) es un n-gram modular separado en dos variantes: `ple_ngram.bin` (10,13 GiB, cuantizacion q4) y `ple_ngram_q8_0.gguf` (20,27 GiB, Q8_0), ambas mapeadas en memoria del host para no consumir VRAM.

El proceso de cuantizacion BCQ-M parte del modelo en BF16 y utiliza GPTQ con `--bs 2` sobre el corpus de calibracion `cal4a` y pesos de enrutado por dominio (`--lam 0.60 --alpha 0.70`), con una escalera de precision `pv2,pv25,pv3,nf4b` y escalas de expertos en u8. El presupuesto se fijo en `--bpw 2.836164`, el mayor tamano empaquetado que mantiene el modelo (mas trunk y head v3.0) por debajo de 12,5 GiB. Las matrices GDN del trunk se recalibraron con GPTQ usando las nuevas salidas de los expertos y las filas del router se reordenaron segun el nuevo orden de expertos. La model card indica que se probo anadir 36 filas de un segundo conjunto de calibracion y se descarto por no mejorar la KL de asistente.

## Capacidades

- Generacion de texto multilingue en en, zh, pt, es, ja, ko, ru y ar.
- Razonamiento y matematicas, con dominio `math` evaluado en la tabla de calidad (PPL 1,837 frente a 1,846 del BF16).
- Codigo y tareas agenticas, con dominio `agentic_code` evaluado (Top-1 93,01 %).
- Tool calling / function calling, con dominio `tools` evaluado (KL 0,0252, Top-1 97,12 %).
- Vision opcional mediante un mmproj BCQ-nativo (`q6r` de 338 MiB o `q8r` de 444 MiB) o un mmproj GGUF existente.
- Decodificacion especulativa con MTP draft head, controlada por `--mtp-draft` y `--mtp-margin` en `p36-server`.
- Contexto largo mediante SealKV (K4V2, K2V2) para alcanzar hasta ~214K tokens dentro de 16 GB.
- Memoria modular PLE (q4 o Q8_0) en host mmap que reduce la VRAM requerida en GPU.

## Casos de uso

- Despliegue en clústeres de BC-250: el modelo cabe en 12,43 GiB de los 16 GB disponibles, por lo que se puede ejecutar en GPUs integradas AMD BC-250 con 100,1 t/s de decodificacion (MTP off, mediana 2K), ideal para laboratorios con hardware no NVIDIA.
- Atencion al cliente multi-turno con histórico largo: gracias a ~160K tokens de contexto seguros con SealKV K4V2, el modelo puede gestionar hilos conversacionales extensos sin recortar.
- Agentes de codigo y automatizacion de repositorios: el dominio `agentic_code` obtiene 93,01 % de Top-1 frente al BF16, y el soporte de tool calling lo hace adecuado para pipelines que generan parches, ejecutan pruebas y encadenan herramientas.
- Analisis de documentos extensos on-premise: con la tabla PLE mmap en host, se puede procesar documentacion larga (contratos, informes regulatorios) sin salida a la nube, respetando la licencia Apache-2.0.
- Prototipado de aplicaciones con vision: cargando el mmproj `q6r`, se anaden capacidades multimodales con 338 MiB adicionales y compresion de imagen aproximadamente 2x mas rapida que el mmproj GGUF equivalente.
- Evaluacion de tecnicas de cuantizacion MoE: la model card expone la receta completa (cal4a, `--lam 0.60 --alpha 0.70`, escalera `pv2,pv25,pv3,nf4b`, `--preset bcq-m` en bcq-quant), lo que convierte este paquete en una referencia reproducible para investigacion en compresion de MoE.
- Sustitucion de modelos 70B en entornos con VRAM limitada: frente a servir un denso 70B en Q4 (~40 GB), este MoE con 3B activos ofrece latencia mucho menor y menor huella.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K; reporta una evaluacion propia (`eval6`) sobe tokens de turno de asistente, con BF16 como profesor y top-4096, comparando BCQ-M y BCQ-S.

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL BCQ-M | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,453 | 0,0252 | 97,12 % | 99,98 % | 0,0291 |
| agentic_code | 10.013 | 2,382 | 2,431 | 0,0474 | 93,01 % | 99,68 % | 0,0525 |
| math | 14.916 | 1,846 | 1,837 | 0,0607 | 95,20 % | 99,85 % | 0,0663 |
| chat | 17.080 | 3,048 | 3,054 | 0,0608 | 91,29 % | 99,78 % | 0,0773 |
| Todos los tokens de asistente | 47.398 | 2,268 | 2,279 | 0,0539 | 93,55 % | 99,80 % | 0,0631 |

Mediciones de rendimiento citadas: 100,1 t/s en BC-250 con MTP off y contexto de 2K (mediana). La model card indica que no se han medido en esta build la comprobacion del head en 7 idiomas ni la calidad en lengua no inglesa de los nuevos expertos.

## Requisitos de hardware

- VRAM residente en GPU: 12,43 GiB con BCQ-M y head v3.0.
- GPU objetivo: AMD BC-250 de 16 GB (unica plataforma validada en la ficha).
- Contexto seguro en 16 GB: ~160K con SealKV K4V2, ~214K con K2V2, ~131K con Q4/Q4 sin MTP.
- Memoria de host adicional: la tabla PLE q4 ocupa 10,13 GiB (mmap); la Q8_0 ocupa 20,27 GiB (mmap); `embed_tokens` en BF16 tambien se mapea en host.
- Vision opcional: 338 MiB (q6r) o 444 MiB (q8r) adicionales.
- MTP draft head opcional: 259,6 MiB.
- No cabe en GPUs consumer NVIDIA de 8-12 GB en este formato; para esas plataformas hara falta esperar una version GGUF o exportar con bcq-quant a otro runtime, algo no documentado.
- Runtime: exclusivamente PreonStar (`p36`) con Vulkan; commit minimo `4882b3d` para el bucketed head y `9c7d94e` para Q8_0 PLE.
- Latencia/throughput: 100,1 t/s de decodificacion en BC-250 (MTP off, mediana 2K).
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en formato BCQ-M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ-M | 35B totales / 3B activos | Hasta ~214K (BC-250, 16 GB) | eval6 KL 0,0539; 100,1 t/s en BC-250 | Apache-2.0 | BCQ-M; PreonStar solo |
| Qwen4-35B-A3B-BCQ (v3.0, BCQ-S) | 35B / 3B | No documentado en la ficha | eval6 KL 0,0631 | Apache-2.0 | BCQ; PreonStar solo |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | No disponible | Profesor de referencia (KL 0) | Apache-2.0 | Safetensors; motores habituales |
| Otros MoE de tamano similar | No disponible | No disponible | No disponible | Apache-2.0 | Segun autor |

La comparativa directa frente a otros MoE cuantizados (por ejemplo variantes GGUF de modelos 30-40B con 3B activos) no esta documentada en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de PreonStar (`p36`) y su commit minimo: sin ese runtime, el modelo no carga.
- Formato propietario BCQ-M: no es GGUF pese al tag `gguf`, lo que impide usar herramientas estandar como llama.cpp, Ollama o vLLM.
- Plataforma unica validada (AMD BC-250 de 16 GB): en otras GPUs no hay numeros de rendimiento ni garantias.
- Riesgo de alucinacion inherente al modelo base y a la cuantizacion a 2,836 bpw en expertos; los dominios math y chat tienen KL algo mayor (0,0607 y 0,0608).
- La ficha no mide la calidad multilingue de los nuevos expertos ni la comprobacion del head en 7 idiomas en esta build; los resultados verbatim de v3.0 solo cubren ese head, no los expertos.
- La tabla PLE q4 cuesta aproximadamente +0,0008 de KL de asistente frente a Q8_0 (segun medicion de v3.0).
- El repositorio ocupa 48,1 GB porque contiene tanto la tabla q4 como la Q8_0; hay que excluir `ple/ple_ngram_q8_0.gguf` si se opta por la version ligera.
- Requiere kalibrar correctamente `--mtp-draft` y `--mtp-margin` para aprovechar la decodificacion especulativa; sin MTP la ganancia de contexto maxima cae a ~131K con Q4/Q4.
- Licencia Apache-2.0 del modelo base: permite uso comercial, pero conviene verificar los terminos de PreonStar y bcq-quant que no se detallan aqui.
- Solo 239 descargas y 0 likes en el Hub a fecha de actualizacion (2026-12-21); el ecosistema de validacion es muy pequeno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BCQ-S (v3.0): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantizacion bcq-quant: https://github.com/Trecto34/bcq-quant
