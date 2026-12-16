# thelogicalgate/Qwen4-35B-A3B-WSQ-T2

## Resumen

Qwen4-35B-A3B-WSQ-T2 es una cuantizacion del modelo multimodal Qwen4-35B-A3B de Qwen, preparada por el usuario thelogicalgate para ejecutarse en Macs con Apple Silicon mediante MLX-Serve. El modelo base es un transformer MoE (Mixture of Experts) con vision, y esta version aplica una cuantizacion propietaria denominada WSQ (Weight-Sparsity Quantization) en su variante T2, que comprime los 120 bancos de expertos enrutados a 3,15 bits mientras mantiene capas sensibles en 8 bits.

El resultado es un paquete de 31,5 GB en disco con un tronco efectivo de 4,05 bits por peso, que segun el autor retiene el 101,5 % de la calidad de la referencia MLX 8-bit con aproximadamente la mitad de RAM activa (19,1 GiB a 64K de contexto). Incluye el codificador de vision BF16 completo, cabezal MTP nativo para decodificacion especulativa y una tabla n-gram de 12,8 GB mapeada desde CPU. Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en Macs de 24-32 GB con un rendimiento de 167 tok/s en decodificacion y 2.893 t/s en prefill de 16K, aunque requiere un plugin binario cerrado (wsq.dylib) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (qwen4_moe) |
| Parametros totales | 35B (segun nombre; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos) |
| Longitud de contexto | 64K (segun la model card) |
| Tipos de cuantizacion | WSQ-T2: 3,15 bits MoE, 8 bits g64 denso, BF16 vision/embeddings/routers/norms, 4 bits g32 n-gram table |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token. Incluye un codificador de vision tipo Qwen3-VL ViT en BF16 y un cabezal MTP (multi-token prediction) nativo de 8 bits g64 para decodificacion especulativa. La cuantizacion WSQ-T2 del autor mantiene en alta precision las capas criticas (atencion densa, GDN, expertos compartidos, lm_head, cabezal MTP, embeddings y routers) y comprime los 120 bancos de expertos enrutados a 3,15 bits, con una tabla n-gram de 4 bits g32 de 12,8 GB mapeada desde CPU bajo demanda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion WSQ es una tecnica propietaria del autor que no se detalla en la model card mas alla de los bits por peso y los resultados de calidad retenida.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes mediante el codificador de vision BF16 Qwen3-VL ViT.
- Decodificacion especulativa nativa mediante el cabezal MTP de 8 bits.
- Modo de ahorro de memoria: la tabla n-gram se mapea desde CPU y la vision se puede desactivar con `--no-vision`.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible para esta cuantizacion.
- Capacidades multilingues: no disponibles (idiomas no especificados).

## Casos de uso

- Inferencia local en Macs de 24-32 GB: el modelo cabe en 19,1 GiB de RAM activa a 64K de contexto, lo que permite ejecutar un MoE de 35B en equipos Apple Silicon sin GPU dedicada.
- Asistentes multimodales de escritorio: el codificador de vision BF16 integrado permite procesar imagenes y texto en conversaciones locales con 64K de contexto.
- Desarrollo de agentes con decodificacion especulativa: el cabezal MTP nativo acelera la generacion en MLX-Serve, util en tareas de razonamiento multi-paso.
- Prototipado de pipelines de vision-lenguaje: la cuantizacion T2 mantiene el 101,5 % de calidad frente a MLX 8-bit, adecuada para evaluar modelos multimodales antes de desplegar en produccion.
- Servicio de inferencia local con MLX-Serve: el rendimiento de 167 tok/s en decodificacion y 2.893 t/s en prefill de 16K permite servir peticiones interactivas en un solo Mac.
- Investigacion de tecnicas de cuantizacion: el paquete documenta la comparativa T0/T1/T2 con metricas de calidad retenida, RAM activa y throughput, util para estudiar el compromiso precision-memoria en MoE.

## Benchmarks y rendimiento

| Metrica | WSQ-T2 | MLX 8-bit (referencia) |
|---|---|---|
| Calidad retenida (376 items) | 101,5 % (+1,4 pp) | 100 % |
| MMLU-Pro | 81,2 % | no disponible |
| RAM activa @ 64K | 19,1 GiB | 38,4 GiB |
| Decodificacion (M5 Max 40-GPU) | 167 tok/s | no disponible |
| Prefill 16K | 2.893 t/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de la model card del autor y se basan en 376 items propios.

## Requisitos de hardware

- RAM activa estimada: 19,1 GiB a 64K de contexto sin vision; +0,83 GiB con el codificador de vision activo.
- Tamano en disco: 31,5 GB (17,8 GB tronco LM + 0,89 GB vision BF16 + 12,8 GB tabla n-gram 4-bit).
- GPU recomendadas: Apple Silicon; el autor reporta mediciones en un M5 Max de 40 nucleos GPU.
- Cabe en Macs de 24-32 GB; el autor recomienda T2 para 24 GB-32 GB+ y sugiere `--no-vision` en Macs de 16 GB.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo wsq.dylib v1.0.3 (binario cerrado precompilado, macOS arm64).
- Latencia y throughput: 167 tok/s en decodificacion y 2.893 t/s en prefill de 16K segun el autor en M5 Max.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato WSQ requiere MLX-Serve y el plugin propietario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad retenida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-T2 | 35B (3B activos) | 64K | 101,5 % vs MLX 8-bit | Apache-2.0 | MLX-Serve + wsq.dylib |
| Qwen4-35B-A3B-WSQ-T1 | 35B (3B activos) | 64K | 102,2 % vs MLX 8-bit | Apache-2.0 | MLX-Serve + wsq.dylib |
| Qwen4-35B-A3B-WSQ-T0 | 35B (3B activos) | 64K | 100,2 % vs MLX 8-bit | Apache-2.0 | MLX-Serve + wsq.dylib |
| Qwen4-35B-A3B (MLX 8-bit) | 35B (3B activos) | 64K | 100 % (referencia) | Apache-2.0 | MLX-Serve estandar |

La comparativa con modelos de otros fabricantes (Llama, Mistral, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un plugin binario cerrado precompilado (wsq.dylib v1.0.3) que se ejecuta en proceso con permisos de usuario; el autor advierte explicitamente de instalarlo bajo responsabilidad propia y verificar su SHA-256.
- Solo funciona en macOS arm64 con MLX-Serve en versiones concretas (v26.12.4 o v26.12.2); no hay soporte para otras plataformas ni runtimes.
- La cuantizacion a 3,15 bits en los expertos MoE puede degradar tareas sensibles a precision; la calidad retenida del 101,5 % se mide sobre 376 items propios del autor, no sobre benchmarks estandar.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingue.
- La licencia Apache-2.0 del modelo base aplica al paquete, pero el plugin wsq.dylib es de codigo cerrado y su licencia no se detalla.
- El recuento de parametros del repositorio no esta verificado; el tamano de 35B proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante calibrada WSQ-Cal-T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T2
- Variante T1: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Variante T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guia de instalacion para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Analisis VirusTotal de wsq.dylib v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
