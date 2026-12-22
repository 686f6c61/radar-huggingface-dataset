# OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF

## Resumen

NemoChonk-Nano-95B-Q3K-GPTQ-GGUF es una cuantizacion GGUF de Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), un modelo MoE de 95.000 millones de parametros con aproximadamente 6.700 millones activos, publicada por OrtariaCore. El objetivo del repositorio es ofrecer una version comprimida (45,68 GB, 42,54 GiB) que quepa en una unica GPU consumer de 24 GB de VRAM combinada con 32 GB de RAM del sistema, manteniendo una calidad cercana al modelo de referencia en BF16.

La cuantizacion combina tensores densos en `Q8_0` con los expertos enrutados del MoE en `Q3_K`, aplicando GPTQ con Hessian completo, dos pasadas de descenso por coordenadas y compensacion asimetrica GPTAQ. El autor reporta una KLD exacta de 0,03619 frente a la referencia BF16+MXFP4, con un 93,95 % de coincidencia top-1 y una velocidad de 100+ tok/s hasta 128K de contexto y 89 tok/s a 256K en una RTX 3090.

Es relevante porque demuestra que un modelo MoE de casi 100.000 millones de parametros puede ejecutarse en hardware de consumo mediante cuantizacion agresiva de expertos, aunque requiere un motor especifico (`ds4` de NemoChonk-3090) y no es compatible con llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE, 512 expertos enrutados por capa) |
| Parametros totales | 95B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~6,7B (A7B, segun nombre del modelo) |
| Longitud de contexto | Hasta 256K segun el autor (128K a 100+ tok/s, 256K a 89 tok/s) |
| Tipos de cuantizacion | Dense `Q8_0`, expertos enrutados `Q3_K`; vision encoder opcional en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF v3 (1.139 tensores, 41 entradas KV) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano, un MoE con 95B de parametros totales y ~6,7B activos. La version publicada por OrtariaCore no es un entrenamiento nuevo sino una cuantizacion del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, cuyo entrenamiento original (datos, tokens, RLHF/DPO) no se detalla en la informacion proporcionada.

La innovacion tecnica del repositorio esta en el metodo de cuantizacion. Los 14.336 expertos enrutados (28 capas x 512) se optimizan frente a activaciones reales mediante GPTQ con Hessian completo (768x768 para UP, 4096x4096 para DOWN), calibrado con 350.000 tokens de 923 prompts que cubren el 99,83 % de los expertos. Se aplican dos pasadas de descenso por coordenadas y compensacion asimetrica GPTAQ (`alpha=0,65` para expertos con N>=2048) para corregir el error introducido por la proyeccion UP en la DOWN. El resultado en el conjunto held-out es `E2E_relMSE=0,004506` frente a `0,061221` del ajuste solo de escalas.

## Capacidades

- Generacion de texto autoregresiva con ventana de hasta 256K tokens segun el autor.
- Razonamiento y generacion de codigo (capacidades propias del modelo base Mistral 5 Nano, no detalladas en la informacion).
- Soporte de vision mediante un encoder opcional (`mistral5-nano-vision-q8_0.gguf`, 1,66 GiB).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en una RTX 3090: el modelo esta disenado para ejecutarse en una GPU de 24 GB + 32 GB de RAM del sistema, lo que permite usar un MoE de 95B en un equipo de escritorio sin servidores.
- Procesamiento de documentos largos: con contexto de hasta 256K tokens, puede analizar contratos, informes o codebases completos en una sola pasada.
- Asistentes de codigo locales: al ser un modelo Mistral con ventana amplia, encaja en tareas de autocompletado y revision de codigo en entornos donde no se puede enviar codigo a la nube.
- Pipelines de investigacion con presupuesto limitado: permite experimentar con un modelo de ~95B sin alquilar GPUs A100/H100.
- Analisis multimodal ligero: con el encoder de vision opcional se puede procesar imagenes junto a texto, aunque el autor no detalla las capacidades visuales.
- Evaluacion de cuantizaciones y tecnicas GPTQ: el repositorio documenta el metodo con metricas reproducibles (KLD exacta, paridad de dequantizacion), util para investigadores que estudian compresion de MoE.
- Despliegue en entornos air-gapped: al ejecutarse localmente con un motor especifico, es adecuado para instalaciones sin acceso a internet.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion (KLD exacta frente a la referencia BF16+MXFP4, 4.960 posiciones teacher-forced, vocabulario 262.144):

| Modelo | KLD media | Mediana | p90 | p99 | Max | Top-1 | Top-1 en top-5 | Overlap top-5 | Paridad prefijo greedy (media / mediana token) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline imatrix (`nano-q8d-q3k-imx.gguf`) | 0,05101 | 0,00424 | 0,14111 | 0,58495 | 4,01299 | 92,78 % | 99,86 % | 87,81 % | 18,81 % (30,1 / 24) |
| Esta release (`nano-q8d-q3k-opt.gguf`) | 0,03619 | 0,00290 | 0,10291 | 0,41976 | 2,12772 | 93,95 % | 99,86 % | 89,51 % | 25,85 % (41,4 / 37) |

Rendimiento declarado por el autor en una RTX 3090: 100+ tok/s hasta 128K, 89 tok/s a 256K, ~2.800 tok/s de prefill. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor indica que cabe en 24 GB de VRAM junto con 32 GB de RAM del sistema (el GGUF pesa 42,54 GiB, por lo que parte de los pesos se descargan a RAM).
- GPU recomendada: RTX 3090 (24 GB), que es el objetivo declarado del repositorio; no se especifican otras.
- GPU consumer: si, en RTX 3090 y presumiblemente en GPUs con 24 GB o mas, aunque el autor solo menciona la 3090.
- Despliegue: requiere el fork `ds4` del proyecto NemoChonk-3090 (rama `jarvis/m5-mtp`, commit `3f375ae` o posterior con `e909557`). No es compatible con llama.cpp ni Ollama.
- Vision: el encoder opcional anade 1,66 GiB.
- Latencia y throughput: 100+ tok/s hasta 128K, 89 tok/s a 256K, ~2.800 tok/s de prefill segun el autor.
- Tiempo de conversion: 14.336 expertos en 3.408 s (56,8 min) con RAM <= 14 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Q3K-GPTQ-GGUF | 95B MoE (~6,7B activos) | hasta 256K | GGUF (Q8_0 dense + Q3_K expertos) | mistral-5-ecosystem-open-weight-license | Hugging Face, motor `ds4` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B MoE (~6,7B activos) | no disponible | BF16/MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Baseline imatrix (`nano-q8d-q3k-imx.gguf`) | 95B MoE | hasta 256K | GGUF | misma licencia | mismo repositorio (release anterior) |

No se dispone de comparativas con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- No es compatible con llama.cpp ni Ollama: requiere el fork `ds4` de NemoChonk-3090, lo que limita la portabilidad y el ecosistema de herramientas.
- Motores antiguos pueden dividir numeros de varios digitos de forma distinta y fallar comprobaciones en contexto de 256K (corregido en el commit `e909557`).
- Cuantizacion con perdida: KLD media de 0,03619 frente a la referencia BF16, con un maximo de 2,12772 en algunas posiciones; la paridad de prefijo greedy es del 25,85 % (41,4 tokens de media), lo que implica divergencias en generaciones largas.
- El recuento de parametros no esta verificado por Hugging Face; el tamano real de pesos debe tomarse del archivo GGUF (42,54 GiB).
- Idiomas soportados no disponibles en la informacion: no se puede confirmar el rendimiento en castellano.
- Licencia `mistral-5-ecosystem-open-weight-license` con etiqueta `other`: es necesario revisar los terminos en `LICENSE-MISTRAL.md` antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplican los del modelo base Mistral 5 Nano.
- Requiere 32 GB de RAM adicionales a la VRAM de 24 GB; no cabe integramente en una GPU de 24 GB.
- La model card incluye emojis y afirmaciones de rendimiento no verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF
- Proyecto NemoChonk-3090 (motor, builds, benchmarks): https://github.com/OrtariaCore/NemoChonk-3090
- Guia de instalacion para agentes: https://github.com/OrtariaCore/NemoChonk-3090/blob/main/AGENT_SETUP.md
- Licencia Mistral 5: https://github.com/OrtariaCore/NemoChonk-3090/blob/main/LICENSE-MISTRAL5.md
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
