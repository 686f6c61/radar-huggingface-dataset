# xabarquti/Qwen2.5-1.5B-Instruct-zLLM

## Resumen

Qwen2.5-1.5B-Instruct-zLLM es una conversión cuantizada del modelo instructivo Qwen2.5-1.5B-Instruct (desarrollado por Alibaba Qwen) al formato propietario `.zllm` v1, un archivo único de checkpoint pensado para el motor de inferencia `zllm-run`, escrito en C11 con OpenMP y CUDA Driver/NVRTC sin dependencias externas. El autor de la conversión es el usuario `xabarquti` (repositorio `MuhammadSadiyev/zllm` en GitHub) y el modelo se publica bajo licencia Apache 2.0.

El checkpoint recomendado, `qwen2.5-1.5b-h128-gptq-bp3.zllm`, ocupa 775,22 MiB y combina SmoothQuant sin QAT, una transformada Walsh-Hadamard por bloques de 128 elementos (H_128) y GPTQ en modo bit-plane de 3 planos (3,125 bits en las capas FFN) junto con atención INT4 con grupos de 32. Su principal atractivo es la relación entre calidad y eficiencia: mantiene una perplejidad de 14,04 en WikiText-2 (frente a 12,35 en BF16) y alcanza 189,8 tok/s en una RTX 4050 de 6 GB con solo 772 MiB de VRAM, superando en un 31,3 % a `llama.cpp Q4_K_M`.

Es relevante ahora porque demuestra que es posible ejecutar un modelo de 1.500 millones de parámetros con cuantización agresiva de 3 bits en GPUs de consumo muy modestas y también en CPU, con una ventaja medible sobre las implementaciones estándar de cuantización, y con un motor mínimo sin dependencias pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) cuantizado en formato zLLM v1 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Bit-plane GPTQ de 3 planos (3,125 bits) en FFN, atención INT4 con group-32, SmoothQuant sin QAT, Walsh-Hadamard bloque-128 (H_128) |
| Idiomas soportados | inglés (según metadatos del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | `.zllm` v1 (archivo único), compatible con `zllm-run` |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. La conversión a `.zllm` no reentrena el modelo: aplica una transformada Walsh-Hadamard por bloques de 128 elementos para decorrelacionar los pesos, SmoothQuant sin QAT para equilibrar las escalas de activación y pesos, y GPTQ en el formato bit-plane de 3 planos (3,125 bits) en las capas feed-forward junto con atención INT4 con grupos de 32. El checkpoint recomendado tardó 6,8 minutos en convertirse en una única RTX 4050 de 6 GB.

El repositorio conserva además un checkpoint heredado (`qwen2.5-1.5b-qat-dense3-s3000.zllm`, 775,22 MiB, PPL 24,43) obtenido mediante 3.000 pasos de QAT en A100, que se mantiene solo por compatibilidad de enlaces. El motor `zllm-run` soporta decodificación especulativa usando un modelo borrador de 0,5B (`--draft`), con resultado bit-exacto al 100 %, y prefill con Tensor Cores por bloques de 8 (`Chunk-8`).

## Capacidades

- Generación de texto instructivo en inglés, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a preguntas; el autor no documenta capacidades específicas de razonamiento matemático o programación en este repositorio.
- Modo chat mediante el flag `--chat` de `zllm-run`.
- Decodificación especulativa con el modelo borrador de 0,5B (hasta 206,6 tok/s en RTX 4050).
- Ejecución en CPU (i5-13420H, 12 hilos: 50,4–51,2 tok/s) o en GPU CUDA (RTX 4050 6 GB: 189,8 tok/s, 772 MiB VRAM; prefill 653–863 tok/s con Chunk-8 Tensor Core).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia en hardware de consumo muy modesto:** el checkpoint cabe en 772 MiB de VRAM y funciona en una RTX 4050 de 6 GB, por lo que es adecuado para portátiles o equipos de escritorio sin GPU dedicada de gama alta.
- **Ejecución en CPU para prototipos y demos:** los 50–51 tok/s en un i5-13420H permiten desplegar un asistente de chat local sin dependencias de frameworks de Python, útil para entornos con restricciones de instalación.
- **Integración embebida con motor C11 sin dependencias:** `zllm-run` se compila con `make build` y no requiere Python, PyTorch ni bibliotecas externas más allá de OpenMP y CUDA Driver, lo que facilita su distribución en contenedores mínimos o aplicaciones nativas.
- **Decodificación especulativa con modelo borrador 0,5B:** combinado con `xabarquti/Qwen2.5-0.5B-Instruct-zLLM`, acelera la generación hasta 206,6 tok/s manteniendo resultados bit-exactos, útil en aplicaciones interactivas con baja latencia percibida.
- **Prefill rápido para prompts moderados:** el prefill Chunk-8 Tensor Core alcanza 653–863 tok/s, adecuado para tareas con prompts de varios cientos de tokens donde la latencia de partida importa.
- **Estudio de métodos de cuantización:** el repositorio incluye una comparativa con `llama.cpp Q4_K_M` (PPL 13,06 frente a 14,04 del zLLM bp3), útil para investigadores que evalúen el intercambio entre compresión (3,125 bits en FFN) y perplejidad.

## Benchmarks y rendimiento

| Métrica | Qwen2.5-1.5B-Instruct-zLLM bp3 | Qwen2.5-1.5B-Instruct BF16 | llama.cpp Q4_K_M |
|---|---|---|---|
| Perplejidad WikiText-2 (64×512, no solapado) | 14,04 | 12,35 | 13,06 |
| Delta PPL frente a BF16 | +1,70 | — | +0,71 |
| Generación en RTX 4050 6 GB (lm=512, pin=8192) | 189,8 tok/s (pico 197,2) | — | 144,6 tok/s |
| Generación en RTX 4050 con draft 0,5B | 206,6 tok/s | — | — |
| Prefill Chunk-8 Tensor Core en RTX 4050 | 653–863 tok/s | — | — |
| VRAM en RTX 4050 | 772 MiB | — | — |
| CPU Intel i5-13420H (12 hilos) | 50,4–51,2 tok/s | — | 39,5 tok/s |

El checkpoint heredado `qwen2.5-1.5b-qat-dense3-s3000.zllm` registra una perplejidad de 24,43, claramente inferior en calidad al recomendado.

## Requisitos de hardware

- **VRAM estimada:** 772 MiB en GPU para el checkpoint recomendado de 775,22 MiB.
- **GPU probadas por el autor:** RTX 4050 (6 GB), con 189,8 tok/s en generación y 653–863 tok/s en prefill Chunk-8 Tensor Core.
- **CPU probada:** Intel i5-13420H con 12 hilos, 50,4–51,2 tok/s.
- **Cabe en GPUs de consumo:** sí, al tratarse de menos de 1 GB de VRAM, cabe en cualquier GPU CUDA con al menos 6 GB; no se documentan pruebas en otras GPUs.
- **Despliegue:** motor `zllm-run` (C11 + OpenMP + CUDA Driver/NVRTC) compilado con `make build` desde `https://github.com/MuhammadSadiyev/zllm`; los flags usados son `--gpu` o CPU por defecto, `--chat`, `--steps`, `--lm-tiles 512`, `--pin-tokens 8192` y `--draft` opcional. No se documenta integración con vLLM, llama.cpp, Ollama o TGI en la información disponible (el formato `.zllm` es específico del autor).
- **Latencia y throughput conocidos:** 189,8 tok/s (pico 197,2) en RTX 4050; 206,6 tok/s con borrador de 0,5B; 653–863 tok/s de prefill; 50,4–51,2 tok/s en CPU. No se reportan latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-zLLM bp3 | 1,5B (3,125 bits FFN, INT4 atención) | no disponible | 14,04 | apache-2.0 | HF (formato .zllm) |
| Qwen2.5-1.5B-Instruct BF16 (original) | 1,5B | no disponible en esta búsqueda | 12,35 | apache-2.0 | HF (safetensors) |
| Qwen2.5-1.5B-Instruct en llama.cpp Q4_K_M | 1,5B (≈4 bits) | no disponible en esta búsqueda | 13,06 | apache-2.0 | HF (GGUF) |
| Qwen2.5-1.5B-Instruct-zLLM QAT dense3 | 1,5B | no disponible | 24,43 | apache-2.0 | HF (formato .zllm) |

## Limitaciones y advertencias

- El modelo está etiquetado como inglés únicamente en los metadatos del repositorio; el soporte multilingüe del modelo base Qwen2.5 no está garantizado en esta conversión.
- La perplejidad es 1,70 puntos superior a la versión BF16, y un 0,98 puntos superior a `llama.cpp Q4_K_M`; la cuantización a 3,125 bits en FFN degrada la calidad respecto al modelo original y a la cuantización estándar de 4 bits.
- El checkpoint heredado QAT registra PPL 24,43, casi el doble que el recomendado; no debería usarse en producción.
- Riesgo de alucinación y sesgos: no hay documentación específica en la información disponible más allá de las características del modelo base Qwen2.5-1.5B-Instruct.
- El formato `.zllm` v1 es propietario del autor; no es compatible con vLLM, llama.cpp, Ollama, TGI ni con los formatos safetensors o GGUF. La licencia Apache 2.0 del modelo base aplica, pero el motor `zllm-run` tiene su propia licencia en el repositorio de GitHub (no disponible en la información proporcionada).
- La longitud de contexto y el soporte de tool calling no están documentados en la model card, lo que dificulta su uso en tareas de agentes o contextos largos.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni pruebas de terceros documentadas.
- Para uso comercial, la licencia Apache 2.0 permite la explotación comercial, pero conviene revisar también la licencia del motor `zllm-run` y la del modelo base Qwen2.5-1.5B-Instruct.

## Enlaces

- Hugging Face — https://huggingface.co/xabarquti/Qwen2.5-1.5B-Instruct-zLLM
- Motor zllm-run (GitHub) — https://github.com/MuhammadSadiyev/zllm
- Modelo base — https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante borrador 0.5B — https://huggingface.co/xabarquti/Qwen2.5-0.5B-Instruct-zLLM
- Variante 3B — https://huggingface.co/xabarquti/Qwen2.5-3B-Instruct-zLLM
- Variante 7B — https://huggingface.co/xabarquti/Qwen2.5-7B-Instruct-zLLM
