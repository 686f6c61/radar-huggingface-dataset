# willfalco/Amazon-Ergo-TrellisMX-3.61bpw-FLARE-gb202

## Resumen
Amazon-Ergo-TrellisMX-3.61bpw-FLARE-gb202 es un paquete de pesos cuantizados para el runtime Hyperflare/Flare de NVIDIA, derivado del modelo Ergo de Amazon FMR (1,1 billones de parámetros totales y 55.000 millones activos, arquitectura MoE). Lo publica el usuario willfalco en Hugging Face como artefacto de inferencia específico para seis GPUs NVIDIA Blackwell GB202 de 96 GB (RTX PRO 6000), no como un modelo entrenado desde cero.

El paquete aplica una cuantización propietaria TrellisMX P8 con mezcla k3=E2M1/k4=E4M3 a las 63 capas MoE enrutadas (3,4578 bpw efectivos) y MXFP8 a las proyecciones de atención, con un tamaño total de 477,30 GiB. Incluye un borrador especulativo DSpark de 8 tokens y caché KV en FP8, y está pensado para despliegue completamente residente en VRAM con 1.048.576 tokens de contexto.

Su relevancia es limitada y muy específica: solo funciona en Flare v0.7.11 o superior sobre hardware Blackwell configurado como TP=6/EP=6, y no es cargable por Transformers, vLLM, SGLang ni llama.cpp. Es un caso de estudio de compresión extrema para inferencia de modelos MoE de frontera en clúster de seis GPUs profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 63 capas MoE enrutadas con 256 expertos por capa, activación ungated ReLU², dimensiones H=8192, I=4096 |
| Parametros totales | 1,1 billones (1,1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Mezcla TrellisMX P8 (k3=E2M1 con pg=1,40 y k4=E4M3) en MoE enrutadas; MXFP8 [1, 32] en atención, capa 0 y expertos compartidos; BF16/FP32 en embeddings, lm_head, routers y normas; caché KV FP8 E4M3 híbrida SWA/Global |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | Paquete de runtime Flare (416 archivos, 477,30 GiB), no compatible con safetensors estándar ni GGUF |

## Arquitectura y entrenamiento
El modelo base Amazon-FMR/Ergo es un MoE de 1,1 billones de parámetros con 55B activos y ventana de contexto de 1M tokens; la arquitectura emplea 63 capas MoE enrutadas con 256 expertos cada una, activación ungated ReLU² y dimensiones H=8192/I=4096. Lo publica Amazon FMR (Foundation Model Research).

Esta variante concreta es un artefacto de cuantización post-entrenamiento, no un reentrenamiento. Las 63 capas MoE enrutadas se comprimen directamente desde BF16 mediante GPTQ secuencial con una mezcla híbrida TrellisMX (k3=E2M1, k4=E4M3) más CSF inline sin pérdida, logrando 3,421875 bpw de carga útil más 0,036 bpw de CSF, es decir, 3,4578 bpw efectivos y 435,69 GiB totales (72,62 GiB por GPU con desequilibrio inferior a 0,015 GiB).

La decodificación especulativa usa el borrador DSpark de Amazon-FMR/Ergo-dspark (3,24B en BF16, 8 tokens por ronda). El paquete se exporta pre-QAD (sin cuantización adaptativa del activado), con TP=6 para atención y EP=6 para MoE, 4.096 tokens de chunk de prefill, hasta 16 peticiones concurrentes y 630 grafos CUDA (105 por rango).

## Capacidades
- Generación de texto en inglés con ventana de 1.048.576 tokens.
- Razonamiento y edición de código: evaluado en Aider Polyglot sobre C++, Go, Java, JavaScript, Python y Rust.
- Decodificación especulativa en la variante: incorpora el borrador DSpark de 8 tokens por ronda, con tasa de aceptación d1 del 68-81 % según carga.
- Caché KV FP8 con escalado estático por capa, que reduce el consumo de memoria en contexto largo.
- Servicio concurrente hasta 16 peticiones con prefill por chunks de 4.096 tokens.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la información disponible.

## Casos de uso
- Evaluación de la calidad de cuantización de Ergo a baja precisión: el paquete está pensado para medir divergencia KL respecto a BF16 en un clúster de seis GB202, lo que permite comparar métodos de compresión (TrellisMX frente a MXFP4 oficial) en condiciones reproducibles.
- Asistente de edición de código en producción en inglés: el modelo obtiene 90,4 de pass_rate_2 en Aider Polyglot, por lo que es adecuado para refactorizaciones multiarchivo en C++, Go, Java, JavaScript, Python y Rust sobre un servidor con 6× RTX PRO 6000 Blackwell.
- Procesamiento de repositorios grandes o documentos extensos: la ventana de 1.048.576 tokens permite analizar árboles de código completos o bases de documentación sin chunking manual, siempre que la caché KV en FP8 tenga cabida (unos 10,9 GiB por GPU libres para la caché).
- Investigación sobre decodificación especulativa de baja precisión: la integración DSpark de 8 tokens y los datos de aceptación por ronda (d1 y tasas por petición) permiten estudiar el impacto de la cuantización en la aceptación de borradores.
- Benchmarking de kernels Blackwell sm_120: los grafos CUDA precompilados (105 por rango) y el reparto TP=6/EP=6 sirven para medir rendimiento real de prefill (2.112,6 tok/s) y decodificación en hardware GB202.
- Punto de partida para despliegues internos de Ergo en clúster propio: dado que el paquete reduce el modelo a unos 512,50 GB en seis GPUs de 96 GB, puede servir como referencia para dimensionar otros despliegues de Ergo cuantizado antes de pasar al formato oficial MXFP4.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL FP64 frente a Ergo-bf16 (24.576 tokens) | 0,018009 |
| Top-1 y top-5 agreement | 95,89 % / 99,94 % |
| Aider Polyglot pass_rate_1 (225 casos, 5 ejecuciones) | 58,0 ± 1,1 |
| Aider Polyglot pass_rate_2 | 90,4 ± 0,5 |
| Decodificación C1-code greedy | 114,2 tok/s (2,30/ronda, d1=75 %) |
| Decodificación C1-math greedy | 138,1 tok/s (3,15/ronda, d1=80 %) |
| Decodificación C1-json greedy | 134,7 tok/s (3,19/ronda, d1=81 %) |
| Decodificación C4-code greedy (4×512) | 193,9 tok/s (48-52 tok/petición, 1,38/petición/ronda, d1=69 %) |
| Prefill (aprox. 4k tokens) | 2.112,6 tok/s |

Desglose por lenguaje en Aider Polyglot pass_rate_2 (TrellisMX-3.61bpw-FLARE frente a MXFP4 oficial de Amazon): C++ 96,2 frente a 97,7; Go 86,7 frente a 85,6; Java 80,9 frente a 83,8; JavaScript 93,5 frente a 92,7; Python 93,5 frente a 94,1; Rust 96,7 frente a 94,0.

## Requisitos de hardware
- VRAM: 477,30 GiB totales para los pesos (unos 72,62 GiB por GPU en reparto EP=6); residencia fija de aproximadamente 84,7 GiB por GPU, dejando unos 10,9 GiB por GPU (unos 65 GiB en clúster) para la caché KV en FP8.
- GPUs objetivo: seis NVIDIA RTX PRO 6000 Blackwell de 96 GB (arquitectura GB202, sm_120) con PCIe Gen5 P2P; el rango 5 puede ir en un slot x8 sin afectar la ejecución.
- No cabe en GPU de consumo: el paquete requiere hardware Blackwell profesional de 96 GB y seis unidades.
- Despliegue: solo mediante Flare v0.7.11 o superior (repositorio NVIDIA/hyperflare-inference). No es cargable con Transformers, vLLM, SGLang ni llama.cpp.
- Rendimiento observado en 6× RTX PRO 6000 Blackwell: 114-194 tok/s en decodificación con decodificación especulativa greedy y 2.112,6 tok/s de prefill a unos 4k tokens; con muestreo por defecto (temperature=1.0, top_p=0.99) se miden 94,6 tok/s en C1-code y 198,5 tok/s en C4-code.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aider Polyglot pass_rate_2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | 90,6 ± 0,7 | amazon-ergo-open-weight-license | Hugging Face (formato oficial) |
| Amazon-Ergo-TrellisMX-3.61bpw-FLARE-gb202 | 1,1T totales / 55B activos | 1M | 90,4 ± 0,5 | amazon-ergo-open-weight-license | Hugging Face, solo runtime Flare |
| Ergo-dspark (borrador) | 3,24B | no disponible | no disponible (es borrador especulativo) | no disponible | Hugging Face (Amazon-FMR) |

## Limitaciones y advertencias
- El paquete es experimental y de autor individual (willfalco), con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no tiene soporte oficial de Amazon FMR.
- Solo funciona en Flare v0.7.11 o superior sobre hardware Blackwell GB202/sm_120 configurado como TP=6/EP=6; fuera de ese entorno es inservible.
- La licencia amazon-ergo-open-weight-license impone condiciones adicionales; hay que revisar LICENSE.md antes de cualquier uso comercial.
- Solo cubre inglés; no hay evaluación multilingüe.
- La ventana de 1M tokens queda acotada por los aproximadamente 10,9 GiB por GPU disponibles para caché KV en FP8, de modo que sesiones largas y concurrentes pueden agotar la caché antes que el límite nominal.
- No se documentan capacidades de tool calling, agentes ni multimodalidad en la información disponible.
- Como en todo modelo cuantizado, existe riesgo de degradación en tareas fuera de las evaluadas (divergencia KL de 0,018 frente a BF16 y caída de 2,2 puntos en pass_rate_1 respecto a Ergo MXFP4); el pico de KLD por shard llega a 0,057654.
- No se publican datos de sesgos ni de alucinación; en producción conviene validar específicamente los dominios de uso.
- El tamaño de 477,30 GiB en 416 archivos hace que la distribución y verificación de pesos requieran infraestructura de almacenamiento sustancial.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/willfalco/Amazon-Ergo-TrellisMX-3.61bpw-FLARE-gb202
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Borrador especulativo DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Release oficial de Ergo MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Runtime Hyperflare/Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Release Flare v0.7.11: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.11
- Evaluaciones Aider Polyglot de Local Inference Lab: https://evals.local-inference-lab.ai/aider?model=ergo
