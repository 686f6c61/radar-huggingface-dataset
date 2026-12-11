# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario YTan2000. El modelo base es un transformer híbrido de tipo MoE (mezcla de expertos) con 40 capas, 256 expertos de los cuales 8 están activos más un experto compartido, y una ventana de contexto nativa de 262.144 tokens. La arquitectura combina Gated DeltaNet con atención completa (denominada "qwen4exp" en la model card) y añade una cabeza de Multi-Token Prediction (MTP) para decodificación especulativa.

La aportación de esta ficha no es el modelo en sí, sino el formato de cuantización: el autor distribuye dos variantes GGUF propietarias, TQ_XS (FNT-512, aproximadamente 3,1 bits por peso, 27,19 GB) y TQT (4,125 bpw, tipo 306, 31,36 GB), que solo pueden cargarse con el motor tqLLM (versión 2.0.0 o superior, recomendada la 3.0.0). Estas variantes no son compatibles con llama.cpp estándar, Ollama ni LM Studio, lo que limita su uso a un ecosistema de inferencia muy concreto.

El modelo integra de forma nativa la capa MTP (bloque `blk.40.*`, `nextn_predict_layers=1`) y un vocabulario de borrador podado de 40.960 tokens, de modo que no requiere un drafter separado. La relevancia actual radica en que permite ejecutar un MoE de gran tamaño con contexto largo (hasta 256K con atención dispersa cuantizada) en GPUs de 16-24 GB mediante offload parcial de embeddings posicionales (PLE) a host.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Gated DeltaNet + atención completa), 40 capas, 256 expertos / 8 activos + 1 compartido |
| Parámetros totales | 35B (modelo base); el tensor safetensors reportado en el repo es de 858.624.768 |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; ejecución verificada hasta 256K con `--qsa-from 4096` |
| Tipos de cuantización | TQ_XS (FNT-512, ~3,1 bpw) y TQT (4,125 bpw, tipo 306); MTP sidecar en IQ4 |
| Idiomas soportados | Inglés (según la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF propietario (TQT y TQ_XS), no compatible con llama.cpp estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (un tipo de atención lineal con estado recurrente) con capas de atención completa, organizadas en 40 capas. Es un MoE con 256 expertos, de los que se activan 8 por token más un experto compartido, lo que da lugar a una denominación A3B (aproximadamente 3B parámetros activos sobre 35B totales). La ventana de contexto nativa es de 262.144 tokens. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica destacable de esta distribución es la integración de la cabeza MTP (Multi-Token Prediction) directamente en el GGUF, con un vocabulario de borrador podado de 248.320 a 40.960 tokens. Esto habilita decodificación especulativa autocontenida sin drafter externo. El autor actualizó la cabeza MTP a la release 1207 de Qwen (commit `e45bb952`), que mejora la velocidad de decodificación en código entre un 24 % y un 27 % en GB10 y un 24 % en RTX 5060 Ti, sin alterar la salida greedy. Además, la opción `--qsa-from 4096` conmuta las capas de atención completa a atención dispersa cuantizada a partir de 4.096 tokens, lo que permite ejecutar contexto largo en GPUs de 24 GB.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso y soporte de modo thinking (la model card menciona benchmarks con "thinking off", lo que implica etiquetas think).
- Generación de código, con mejoras específicas de velocidad en decodificación de código gracias a la cabeza MTP actualizada.
- Decodificación especulativa nativa mediante MTP y vocabulario de borrador podado.
- Contexto largo: hasta 262.144 tokens nativos y 256K verificados con atención dispersa cuantizada.
- Ejecución en GPUs de consumo mediante offload parcial de PLE a host.
- Idiomas: inglés (único idioma declarado).

## Casos de uso

- Asistencia de código en local: el modelo puede generar código en un flujo de decodificación especulativa con MTP, alcanzando 135,5 tok/s en GB10 y 161,0 tok/s en RTX 5060 Ti para respuestas de 512-2.048 tokens, lo que lo hace viable para autocompletado interactivo en un equipo de desarrollo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo y la opción `--qsa-from 4096`, se puede analizar un repositorio completo o un corpus documental extenso en una sola pasada sobre una RTX 3090 de 24 GB.
- Despliegue en estación de trabajo con GPU de 16 GB: la variante TQ_XS (27,19 GB) cabe en una V100 de 16 GB mediante offload parcial de PLE a host, lo que permite prototipar con un MoE de 35B en hardware modesto.
- Investigación en cuantización: el repo sirve como referencia para evaluar el impacto de FNT-512 y TQT frente a BF16, con valores de KLD publicados (0,1074 para TQ_XS y 0,0580 para TQT).
- Experimentación con decodificación especulativa: la cabeza MTP integrada y el vocabulario podado permiten estudiar el rendimiento de la especulación sin infraestructura adicional de drafter.
- Servicio de inferencia autocontenido: mediante el contenedor `ytan2000/tqllm:3.0.0` o el binario `tqserve`, se puede levantar un endpoint compatible con la API de endpoints en una máquina con GB10 o Apple Silicon.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad de cuantización y de velocidad:

| Métrica | TQ_XS | TQT |
|---|---|---|
| KLD vs BF16 | 0,1074 | 0,0580 |
| Tamaño | 27,19 GB (25,32 GiB) | 31,36 GB (29,21 GiB) |
| Bits por peso | ~3,1 bpw | 4,125 bpw |

Velocidad de decodificación con tqLLM 3.0.0, una stream, greedy, thinking off, solo decode:

| Hardware | Configuración | Código (tok/s) | Prosa (tok/s) |
|---|---|---|---|
| GB10, 2.048 tokens, TQT | Cabeza MTP nueva | 135,5 | 88,8 |
| GB10, 2.048 tokens, TQT | Cabeza MTP antigua | 106,6 | 85,3 |
| RTX 5060 Ti 16 GB, 512 tokens, TQT | Cabeza MTP nueva | 161,0 | 126,5 |
| RTX 5060 Ti 16 GB, 512 tokens, TQT | Cabeza MTP antigua | 129,3 | 121,2 |

Mejoras relativas de tqLLM 3.0.0 frente a versiones anteriores: hasta 2,97x en V100, 2,36x en 3090 y 1,40x en 5060 Ti, con paridad total con `--exact on`.

## Requisitos de hardware

- VRAM estimada: TQ_XS requiere 27,19 GB de pesos; TQT requiere 31,36 GB. En GPUs de 16-24 GB se usa offload parcial de PLE a host.
- GPUs validadas: V100 16 GB (TQ_XS con offload), RTX 3090 24 GB (ambas variantes, contexto largo con `--qsa-from 4096`), RTX 5060 Ti 16 GB (TQT con offload), GB10 y Apple Silicon (TQT con PLE en host).
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y RTX 5060 Ti (16 GB) con offload; también en Apple Silicon.
- Motor de despliegue: exclusivamente tqLLM 2.0.0+ (recomendado 3.0.0). No es compatible con llama.cpp estándar, Ollama ni LM Studio. Instalación mediante script (`curl -fsSL https://tqllm.com/install.sh | bash`), Docker (`ytan2000/tqllm:3.0.0` o `ghcr.io/turbo-tan/tqllm:3.0.0`) o compilación de `tqserve` desde el repositorio.
- Latencia y throughput: ver tabla de benchmarks. En RTX 5060 Ti con TQT y MTP nuevo se alcanzan 161,0 tok/s en código y 126,5 tok/s en prosa para respuestas de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (esta ficha) | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF propietario, solo tqLLM | Cuantización TQ_XS / TQT con MTP integrado |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Safetensors (BF16) | Modelo original, sin cuantizar |
| Unsloth UD-IQ4_XS de Qwen4-35B-A3B | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF estándar, llama.cpp | Compatible con llama.cpp, Ollama y LM Studio; la model card lo menciona como referencia de comparación de la cabeza MTP |
| NVFP4 de Qwen4-35B-A3B | 35B totales / 3B activos | 262.144 | Apache 2.0 | NVFP4 | Formato de cuantización alternativo mencionado en la model card |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada, salvo la mención de que el sidecar MTP fue probado junto a TQT, UD-IQ4_XS y NVFP4.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor TQT (tipo 306) y FNT-512 (TQ_XS) no pueden cargarse en llama.cpp estándar, Ollama ni LM Studio. El modelo queda atado al motor tqLLM, lo que supone un riesgo de dependencia de un proyecto mantenido por un único autor.
- Idioma: solo se declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación; el KLD frente a BF16 (0,0580 en TQT y 0,1074 en TQ_XS) indica cierta degradación respecto al modelo original, mayor en TQ_XS.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Contexto largo: la ejecución por encima de 4.096 tokens requiere activar `--qsa-from 4096`, que introduce atención dispersa cuantizada; el autor la describe como "verificada" pero no detalla la degradación de calidad asociada.
- Licencia: Apache 2.0 permite uso comercial, pero las condiciones del motor tqLLM (licencia del software, no del modelo) deben verificarse por separado antes de un despliegue en producción.
- El tensor safetensors reportado en el repo (858.624.768 parámetros) no coincide con los 35B del modelo base; conviene tratar ese dato con cautela, ya que probablemente corresponda a un componente auxiliar y no al modelo completo.
- La cabeza MTP se actualizó el 2026-12-07; las revisiones anteriores del repo conservan la cabeza antigua con hashes distintos, lo que puede provocar confusión al verificar integridad.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor tqLLM: https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Release tqLLM 3.0.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.0.0
- Instalación: `curl -fsSL https://tqllm.com/install.sh | bash`
- Docker: `ytan2000/tqllm:3.0.0` y `ghcr.io/turbo-tan/tqllm:3.0.0`
- Commit de actualización MTP 1207 del modelo base: `e45bb952`
