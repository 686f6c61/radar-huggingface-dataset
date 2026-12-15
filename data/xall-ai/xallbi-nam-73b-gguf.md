# Xall-AI/XaLLbi-NaM-73B-GGUF

## Resumen

XaLLbi NaM 73B es un modelo de lenguaje de tipo Mixture of Architectures (MoA) desarrollado por Xall AI, con 72,90B parámetros totales y aproximadamente 3,4B parámetros activos por token. Combina capas de memoria recurrente lineal Gated-DeltaNet con atención dispersa indexada (QSA) para lograr una ventana de contexto nativa de 1.048.576 tokens, además de 384 expertos MoE por bloque, memoria asociativa N-grama por capa (PLE) y un cabezal nativo de Multi-Token Prediction (MTP).

El modelo está orientado a programación de sistemas (Rust, Go, Python, C/C++, TypeScript) y auditoría de ciberseguridad defensiva (OWASP WSTG, MITRE ATT&CK, CWE/CVE), y se distribuye en formato GGUF bajo licencia Apache 2.0 con soporte para ocho idiomas. Su relevancia radica en que propone ejecutar un contexto de 1M tokens en GPU de consumo (8 GB de VRAM) mediante cuantización agresiva de KV cache y un motor personalizado incluido en el repositorio, manteniendo compatibilidad con Ollama, LM Studio y llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Architectures (MoA): Gated-DeltaNet lineal recurrente (30/40 capas), atención dispersa indexada QSA (10/40 capas) con IMRoPE, 4-stream hyper-connections, PLE, MoE de 384 expertos, MoD adaptativo y MTP nativo |
| Parametros totales | 72,90B (72.896.219.008) |
| Parametros activos | ~3,4B por token (+ PLE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | GGUF con cuantización mixta: Q5_K + imatrix en `attn_qkv_gate`, Q8_0 en `ssm_out` y proyecciones de expertos compartidos; KV cache q4_0 |
| Idiomas soportados | en, ru, de, es, fr, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (compatible con Ollama, LM Studio y llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura se describe como un grafo MoA con siete subsistemas: memoria recurrente lineal Gated-DeltaNet con estado O(1) en 30 de las 40 capas; atención dispersa indexada QSA en 10 capas con gather top-K de KV; hyper-connections de 4 flujos para preservar la fidelidad de representación en los 40 bloques del tronco; memoria asociativa N-grama por capa (PLE) con 20,48B parámetros (3 cabezales × 262.144 filas de lookup) mapeada desde RAM del host sin VRAM adicional; 384 expertos MoE por bloque (49,53B parámetros enrutados) repartidos entre 256 expertos generales y 128 especialistas en ciberseguridad, pentest y programación de sistemas; Mixture-of-Depths adaptativo opcional sobre capas recurrentes interiores; y un bloque MTP nativo (blk.40) de 384 expertos para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la combinación de atención lineal recurrente con atención dispersa para sostener 1M de contexto con un KV cache de 7,58 GiB en una GPU de 8 GB, junto con decodificación especulativa MTP y un modo turbo de profundidad adaptativa (stride=2).

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Programación de sistemas en Rust, Go, Python, C/C++ y TypeScript.
- Auditoría de ciberseguridad defensiva con marcos OWASP WSTG, MITRE ATT&CK y CWE/CVE.
- Contexto nativo de 1.048.576 tokens con recuperación exacta de aguja verificada mediante QSA Sparse-Gather.
- Decodificación especulativa mediante MTP nativo (blk.40) con aceleración de 1,4–1,8× en batch único.
- Modo de razonamiento configurable (`--reasoning-format deepseek`) y etiquetas think.
- Capacidades multilingües en ocho idiomas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de seguridad defensiva: el modelo puede analizar código y configuraciones frente a CWE/CVE y MITRE ATT&CK, apoyándose en sus 128 expertos especialistas en ciberseguridad y su contexto de 1M tokens para revisar repositorios completos sin truncar.
- Revisión de código en repositorios extensos: con 1M de contexto nativo, es posible cargar múltiples ficheros y dependencias en una sola pasada para detectar errores de integración entre módulos.
- Asistente de programación de sistemas en local: ejecutable en una GPU de 8 GB con Ollama o llama.cpp, adecuado para entornos con requisitos de privacidad donde el código no puede salir de la máquina.
- Análisis de logs y trazas de seguridad: la ventana de 1M tokens permite procesar volúmenes grandes de eventos y correlacionar indicadores de compromiso en una única inferencia.
- Generación de pruebas y análisis estático: con resultados reportados de 98,17% en HumanEval y 92,68% en HumanEval+, puede generar tests y parches en pipelines de CI/CD.
- Documentación técnica multilingüe: soporte de ocho idiomas para traducir y generar documentación de sistemas en inglés, ruso, alemán, español, francés, chino, japonés y coreano.
- Investigación en arquitecturas híbridas: el modelo sirve como referencia para estudiar la combinación de atención lineal recurrente con atención dispersa y MoE de grano fino.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado medido | Hardware |
|---|---|---|
| HumanEval (Base 164/164, Pass@1) | 98,17% (161/164) | RTX 3070 Ti Laptop 8 GB + 32 GB DDR5 |
| HumanEval+ (EvalPlus 80×, 164/164, Pass@1) | 92,68% (152/164) | RTX 3070 Ti Laptop 8 GB + 32 GB DDR5 |
| Velocidad de decodificación a 1M de contexto (modo turbo, stride=2) | 75,49 tok/s | RTX 3070 Ti Laptop 8 GB + 32 GB DDR5 |
| Velocidad de decodificación a 1M de contexto (stride=0, 40 capas) | 69,4 tok/s | RTX 3070 Ti Laptop 8 GB + 32 GB DDR5 |
| VRAM usada con 1M de contexto | 7.582 MiB (312 MiB libres en 8 GB) | RTX 3070 Ti Laptop 8 GB |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks de razonamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,58 GiB para el contexto completo de 1M tokens con KV cache q4_0 en el motor personalizado; el repositorio GGUF ocupa 0,1 GB en la versión publicada, pero el modelo completo en disco requiere espacio adicional no especificado.
- GPU recomendadas: RTX 3070 Ti Laptop 8 GB (hardware de referencia), GPU de 8–12 GB con 32 GB de RAM para contexto reducido en llama.cpp estándar, y GPU de 16–24 GB para 1M de contexto en llama.cpp estándar.
- Cabe en GPU de consumo: sí, en GPU de 8 GB con el motor personalizado incluido en el repositorio; en llama.cpp estándar, 8–12 GB para 131.072 tokens y 16–24 GB para 1M.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLbi-NaM-73B-GGUF`), LM Studio, llama.cpp estándar (`llama-server`) y el `llama-server` personalizado incluido en el repositorio con flags `--moe-cache-mib`, `XALL_CUDA_MANAGED_KV=1` y `--spec-type draft-mtp`.
- Latencia y throughput: 75,49 tok/s a 1M de contexto en modo turbo y 69,4 tok/s en modo de precisión completa (stride=0), medidos en RTX 3070 Ti Laptop 8 GB con 32 GB de RAM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo se posiciona por encima de 70B parámetros con activación MoE de ~3,4B, contexto de 1M y licencia Apache 2.0, pero no se han facilitado resultados de otros modelos para comparar directamente.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación no cuantificado; los benchmarks publicados se limitan a generación de código (HumanEval y HumanEval+).
- El rendimiento a 1M de contexto depende del motor personalizado incluido en el repositorio; en llama.cpp estándar el contexto completo requiere 16–24 GB de VRAM.
- El repositorio GGUF ocupa 0,1 GB, lo que sugiere que los pesos completos pueden no estar incluidos en la versión publicada; conviene verificar antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- El modelo está orientado a ciberseguridad defensiva; su uso en pruebas de penetración no autorizadas queda fuera del alcance declarado por el autor.
- El soporte de tool calling y de agentes no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
