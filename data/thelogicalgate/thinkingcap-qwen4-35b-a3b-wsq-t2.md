# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-T2 es una cuantización de tipo WSQ (tier T2) del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con razonamiento acortado, visión BF16 completa y cabeza MTP de 8 bits. Lo publica el usuario thelogicalgate y está empaquetado específicamente para Apple Silicon mediante MLX-Serve, con el objetivo de reducir el consumo de memoria activa a unos 19,1-19,5 GiB a 64K de contexto, aproximadamente la mitad que una cuantización MLX de 8 bits.

El modelo mantiene la arquitectura MoE del original (120 bancos de expertos enrutados) y aplica cuantización selectiva: los expertos MoE se comprimen a 3,15 bits, mientras que las capas densas, atención, GDN, expertos compartidos, `lm_head` y la cabeza MTP se mantienen en 8 bits (g64); el codificador de visión, embeddings, routers y normas permanecen en BF16. El resultado es un tronco efectivo de 4,05 bits por peso con 31,5 GB en disco.

Su relevancia actual radica en que permite ejecutar un modelo multimodal MoE de ~35B parámetros totales en Macs de 24-32 GB de RAM unificada, algo inviable con cuantizaciones convencionales de mayor precisión. El principal caveat es que requiere un plugin nativo cerrado (`wsq.dylib`) para decodificar los bancos de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con atención lineal (GDN) y codificador de visión Qwen3-VL; arquitectura `qwen4_moe` |
| Parametros totales | ~35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (3B activos, según nombre del modelo) |
| Longitud de contexto | 64K (referencia de memoria activa); contexto máximo no disponible |
| Tipos de cuantizacion | WSQ-T2: 3,15 bits en expertos MoE enrutados, 8 bits g64 en capas densas/atención/MTP, BF16 en visión/embeddings/routers/normas, 4 bits g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base es bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con razonamiento acortado ("shorter-thinking"). La arquitectura es un transformer MoE con 120 bancos de expertos enrutados y atención lineal GDN (Gated Delta Network), más un codificador de visión Qwen3-VL en BF16 y una cabeza de decodificación especulativa MTP (Multi-Token Prediction) nativa en 8 bits. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

La innovación principal de esta ficha es la cuantización WSQ (Weight-Scaled Quantization) aplicada de forma selectiva: los expertos MoE se comprimen a 3,15 bits mientras las capas sensibles se preservan en 8 bits g64, logrando 4,05 bpw efectivos en el tronco. Incluye además una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda que no consume VRAM de GPU salvo que se active PLE en GPU. La decodificación especulativa se apoya en la cabeza MTP incluida.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento acortado (etiquetas think).
- Generación de código (verificado con generación de código Python en pruebas de humo).
- Matemáticas y recuperación en contexto largo (needle retrieval verificado a 64K).
- Salida JSON estricta (verificado).
- Capacidades multimodales de imagen a texto: OCR y comprensión de imágenes mediante el ViT Qwen3-VL en BF16.
- Decodificación especulativa nativa mediante cabeza MTP de 8 bits.
- Soporte multilingüe: no disponible (idiomas no declarados en la model card).
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente local en Mac para desarrolladores: ejecutar generación de código y razonamiento técnico en un Mac de 24-32 GB sin depender de la nube, aprovechando los ~19,5 GiB de RAM activa a 64K de contexto.
- Procesamiento de documentos con OCR: extraer texto y estructura de imágenes o capturas mediante el codificador de visión BF16, útil en flujos de digitalización local.
- Recuperación en contexto largo: analizar repositorios, contratos o documentación extensa de hasta 64K tokens con needle retrieval verificado.
- Generación de JSON estructurado para integraciones: producir respuestas en formato estricto para pipelines de datos o APIs internas.
- Razonamiento con presupuesto controlado: el modo "shorter-thinking" del modelo base reduce tokens de pensamiento, adecuado para tareas interactivas donde la latencia importa.
- Prototipado multimodal en Apple Silicon: validar aplicaciones imagen-texto en MLX-Serve antes de desplegar en infraestructura mayor.
- Inferencia con decodificación especulativa: acelerar la generación mediante la cabeza MTP incluida en entornos MLX-Serve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona benchmarks de referencia WSQ de 376 ítems en la arquitectura `qwen4_moe` publicados en el repositorio github.com/thelogicalgate/wsq-mlx-serve, pero no se incluyen sus cifras en la información proporcionada. Se cita un KL de 0,076 en 40 capas retenidas para la variante calibrada WSQ-Cal-T2, no para esta variante.

## Requisitos de hardware

- RAM activa estimada a 64K de contexto: ~19,1-19,5 GiB para el tronco LM más caché KV; añadir 0,83 GiB si se carga el codificador de visión BF16.
- Hardware objetivo: Macs Apple Silicon de 24-32 GB o más (tier T2, máxima precisión).
- La tabla n-gram de 12,8 GB se mapea en CPU bajo demanda y no consume VRAM de GPU por defecto.
- En Macs de 16 GB se recomienda `--no-vision` o usar el tier T0 (~15,4 GiB activos).
- Despliegue: exclusivamente MLX-Serve (v26.12.4 o v26.12.2, macOS arm64) con el plugin nativo `wsq.dylib v1.0.3` instalado; sin el plugin no se pueden decodificar los bancos de expertos WSQ.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI (formato MLX y plugin propietario).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RAM activa @ 64K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 | ~35B (3B activos) | 64K (referencia) | ~19,1-19,5 GiB | Apache-2.0 | MLX-Serve + plugin wsq.dylib |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T1 | ~35B (3B activos) | 64K (referencia) | ~17,4-18,7 GiB | Apache-2.0 | MLX-Serve + plugin wsq.dylib |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 | ~35B (3B activos) | 64K (referencia) | ~15,4 GiB | Apache-2.0 | MLX-Serve + plugin wsq.dylib |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2 | ~35B (3B activos) | 64K (referencia) | ~19,1-19,5 GiB | Apache-2.0 | MLX-Serve + plugin wsq.dylib (calibrado, KL 0,076) |

## Limitaciones y advertencias

- Requiere un plugin nativo cerrado y precompilado (`wsq.dylib v1.0.3`) que se ejecuta en proceso con permisos de usuario; el autor recomienda verificar SHA-256, librerías enlazadas y símbolos antes de habilitarlo.
- Sin el plugin correspondiente a la versión de MLX-Serve, el modelo no puede cargarse.
- Exclusivo para Apple Silicon con MLX-Serve; no hay ruta de despliegue en GPUs NVIDIA ni en servidores Linux estándar.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de lenguaje.
- La cuantización a 3,15 bits en expertos MoE puede degradar la precisión frente al modelo base BF16; no se publican métricas comparativas en esta ficha.
- Licencia Apache-2.0 heredada del modelo base, pero el plugin de decodificación es de código cerrado, lo que puede afectar a la auditabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante calibrada WSQ-Cal-T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2
- Variante WSQ-T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Variante WSQ-T0: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- MLX-Serve: https://github.com/ddalcu/mlx-serve
