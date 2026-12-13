# Scotland/Defender-1.0-27B-GGUF

## Resumen

Defender-1.0-27B-GGUF es una colección de cuantizaciones en formato GGUF v3 del modelo `blackboxai-org/defender-1.0-27b`, publicado por el usuario Scotland. El modelo original lo desarrolla BLACKBOX AI y está especializado en análisis de seguridad defensiva de software: reproducción de fallos (crashes), verificación de parches y razonamiento de largo horizonte con uso de herramientas dentro de entornos sandbox aislados. La relevancia de esta ficha concreta es que ofrece pesos cuantizados listos para `llama.cpp`/Ollama, con métricas de fidelidad medidas contra los safetensors F32 de origen.

El modelo base se construye sobre `Qwen/Qwen3.8-27B` y presenta una arquitectura híbrida denominada qwen35, que combina Gated DeltaNet (atención lineal) con atención completa, MLP SwiGLU y una cabeza LM separada. Cuenta con 26.895.998.464 parámetros (aproximadamente 26,9B) y una ventana de contexto declarada de 256K tokens. El entrenamiento declarado incluye SFT y DPO.

La aportación del repositorio es la matriz de cuantización (Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0), generada en una sola pasada GPU desde F32 mediante la herramienta `llmrs` (Rust + CUDA), evitando el redondeo intermedio a BF16. El autor publica métricas de SQNR, RMSE relativo y coseno medio por componente, además de cifras de rendimiento medidas en una RTX 5080 de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen35 híbrida (Gated DeltaNet + atención completa), MLP SwiGLU |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 256K tokens (según la model card) |
| Tipos de cuantización | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF v3 (origen F32 safetensors) |
| Modelo base | blackboxai-org/defender-1.0-27b (sobre Qwen/Qwen3.8-27B) |
| Cuantizador | llmrs (Rust + CUDA), una pasada F32 → GGUF |
| Tamaño del repositorio | 102,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido etiquetado como qwen35, con 64 capas que alternan Gated DeltaNet (atención lineal) y atención completa, junto con bloques MLP SwiGLU y una cabeza LM (`output.weight`) tratada de forma independiente en el análisis de fidelidad. El checkpoint original se distribuye en F32 (100,2 GiB), y las cuantizaciones se generan directamente desde esos pesos en GPU, sin paso intermedio a BF16, lo que según el autor evita la doble cuantización antes de la optimización por bloques de las K-quants.

En cuanto al entrenamiento, la model card indica SFT y DPO sobre el modelo base, orientado a uso de herramientas de largo horizonte y a tareas de seguridad defensiva. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de preferencias. Las cuantizaciones Q4_K_M y Q5_K_M aplican reglas de precisión mixta de `llama.cpp` (`use_more_bits`): elevan `ffn_down` y `attn_v` en capas iniciales, finales y cada tercera capa intermedia, `attn_qkv_gate` a Q5_K/Q6_K y `ssm_beta_alpha` a Q8_0.

## Capacidades

- Generación de texto conversacional y razonamiento de largo horizonte.
- Uso de herramientas (tool calling / function calling) y comportamiento de agente multi-paso.
- Análisis de seguridad defensiva: reproducción de vulnerabilidades y verificación de parches en sandbox.
- Razonamiento sobre trazas de fallo (crashes) y código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado explícitamente en la información disponible.
- Visión: no disponible en esta variante GGUF; el autor remite a un pack separado con visión (Defender-1.0-27B-Basalt).

## Casos de uso

- Reproducción de crashes en sandbox: el modelo puede orquestar llamadas a herramientas de ejecución y depuración para reproducir un fallo de forma controlada, aprovechando su entrenamiento específico en reproducción de vulnerabilidades.
- Verificación de parches: dado un parche candidato, el modelo razona sobre su corrección y posibles regresiones dentro de un pipeline de revisión automatizada.
- Triaje de alertas de seguridad: clasificación y priorización de hallazgos de análisis estático o dinámico, con contexto largo para abarcar informes extensos.
- Asistente de análisis de código defensivo: revisión de fragmentos y trazas para identificar patrones de riesgo, apoyándose en tool calling para consultar repositorios o bases de datos.
- Agente de CI/CD de seguridad: integración como paso de verificación que ejecuta pruebas y valida resultados con contexto de hasta 256K tokens.
- Documentación técnica de hallazgos: generación de informes estructurados a partir de evidencias recogidas por herramientas.
- Despliegue local en estaciones de trabajo: las variantes Q4 permiten ejecución parcial en GPU de 16 GB con `llama.cpp` u Ollama para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización y de rendimiento en hardware concreto:

| Quant | Tamaño | BPW | Coseno medio | RMSE rel. | SQNR | VRAM (RTX 5080) | Capas en GPU | Prefill | Decode |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| Q4_K_S | 14,51 GiB | 4,63 | 0,99749 | 7,15% | 22,9 dB | 12,53 GB | 51/64 | 11,0 tok/s | 11,2 tok/s |
| Q4_K_M | 15,59 GiB | 4,98 | 0,99806 | 5,97% | 24,5 dB | 12,70 GB | 48/64 | 8,0 tok/s | 8,1 tok/s |
| Q5_K_M | 18,26 GiB | 5,83 | 0,99949 | 3,05% | 30,3 dB | 12,63 GB | 40/64 | 4,0 tok/s | 5,0 tok/s |
| Q6_K | 20,57 GiB | 6,57 | 0,99984 | 1,81% | 34,8 dB | no disponible | no disponible | no disponible | no disponible |
| Q8_0 | 26,63 GiB | 8,51 | 0,99999 | 0,55% | 45,2 dB | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: Q4_K_S ~12,5 GB en uso real (RTX 5080, 51/64 capas en GPU); Q4_K_M ~12,7 GB (48/64 capas); Q5_K_M ~12,6 GB (40/64 capas). Q6_K y Q8_0 requieren más VRAM, no medida en la información disponible.
- GPU recomendadas por el autor: 16 GB (RTX 4080/5080) para Q4_K_S o Q4_K_M; 24 GB (RTX 3090/4090/RTX Pro) para Q5_K_M o Q6_K; 32 GB (RTX 5090/RTX Pro 4500) para Q6_K o Q8_0; 48+ GB o multi-GPU para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4080/5080 con Q4 y en RTX 3090/4090 con Q5_K_M/Q6_K.
- Despliegue: `llama.cpp`, Ollama y entornos compatibles con GGUF v3; existe un pack nativo NVFP4 para Blackwell (`sm_120`) con visión en el repositorio Basalt del mismo autor.
- Rendimiento medido (RTX 5080, 16 GB): decode entre 5,0 y 11,2 tok/s según cuantización; prefill entre 4,0 y 11,0 tok/s. El rendimiento cae al reducir el número de capas en GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks de tareas que permitan una comparación rigurosa con modelos de tamaño o propósito equivalentes; además, la licencia del modelo base no está declarada, lo que impide comparar condiciones de uso.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial; debe verificarse en el repositorio del modelo base antes de producción.
- Idiomas soportados no declarados: el rendimiento multilingüe es incierto.
- No hay benchmarks de tareas publicados; las métricas del autor miden fidelidad de cuantización, no calidad funcional.
- El modelo está orientado a seguridad defensiva y reproducción de vulnerabilidades en sandbox; su uso fuera de entornos aislados conlleva riesgo de doble uso.
- Riesgo de alucinación inherente a modelos generativos, especialmente en razonamiento sobre código y trazas de fallo; requiere verificación humana.
- Las cuantizaciones Q4 introducen pérdida medible (RMSE relativo del 6-7%); para verificación de parches crítica conviene Q6_K o Q8_0.
- El rendimiento medido es bajo en GPU de 16 GB (5-11 tok/s), lo que limita su uso interactivo con contexto largo.
- La fecha de creación del repositorio (2026-12-13) y el nombre del modelo base Qwen3.8 deben tratarse con cautela; no hay verificación independiente en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Scotland/Defender-1.0-27B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/defender-1.0-27b
- Pack NVFP4 + Vision para Blackwell: https://huggingface.co/Scotland/Defender-1.0-27B-Basalt
- Paper, blog o demo oficial: no disponible en la información proporcionada.
