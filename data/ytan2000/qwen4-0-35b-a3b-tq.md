# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantización del modelo base Qwen/Qwen4-35B-A3B realizada por el usuario YTan2000, publicada en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato GGUF con tipos de tensor propietarios (TurboQuant TQT, tipo 306, y FNT-512) que requieren el motor tqLLM 2.0.0 o superior y no son compatibles con llama.cpp, Ollama o LM Studio estándar. El modelo base es un MoE híbrido Gated DeltaNet + atención completa de 40 capas, con 256 expertos (8 activos más un experto compartido) y 262.144 tokens de contexto nativo.

La relevancia de esta ficha radica en que empaqueta el modelo en dos variantes (TQ_XS de 27,19 GB a ~3,1 bpw y TQT de 31,36 GB a 4,125 bpw) con la cabeza MTP (Multi-Token Prediction) IQ4 embebida en el propio GGUF (`blk.40.*`, `nextn_predict_layers=1`), lo que permite decodificación especulativa sin descargar un drafter separado. Incluye además un vocabulario de borrador podado de 40.960 tokens y soporte de atención dispersa cuantizada (`--qsa-from 4096`) para ejecutar hasta 256K tokens en una única GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + atención completa, 40 capas, 256 expertos (8 activos + 1 compartido), 1 capa MTP |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | 262.144 tokens nativos; ejecución verificada hasta 256K con `--qsa-from 4096` en 24 GB |
| Tipos de cuantizacion | TQ_XS (FNT-512, ~3,1 bpw), TQT (tipo 306, 4,125 bpw), MTP IQ4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (standalone, con MTP embebido) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (atención lineal) con capas de atención completa, organizadas en 40 capas. Es un MoE con 256 expertos por capa, de los cuales 8 se activan más un experto compartido, lo que da lugar a los 35B totales y 3B activos que indica el nombre. El contexto nativo es de 262.144 tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable de esta publicación es el empaquetado de la cabeza MTP (Multi-Token Prediction) directamente en el GGUF como bloque `blk.40.*` con `nextn_predict_layers=1`, junto con un vocabulario de borrador podado de 248.320 a 40.960 tokens (`mtp-vocab/qwen4_40960.txt`). Esto habilita decodificación especulativa con el propio modelo como drafter, sin necesidad de un GGUF separado ni de manifiesto `.tqfn`. La actualización del 7 de diciembre de 2026 sustituye la cabeza MTP por la versión 1207 de Qwen (commit `e45bb952`), manteniendo idénticos el resto de tensores y la salida greedy con `--exact on`. Según el autor, el cambio aporta +24-27 % en decodificación de código en GB10 y +4-8 % en prosa.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso y modo thinking (la model card menciona "thinking off" en los benchmarks de velocidad).
- Decodificación especulativa mediante cabeza MTP embebida, con vocabulario de borrador de 40.960 tokens.
- Contexto largo: hasta 262.144 tokens nativos y 256K verificados con atención dispersa cuantizada (`--qsa-from 4096`).
- Atención lineal Gated DeltaNet combinada con atención completa, orientada a eficiencia en secuencias largas.
- Soporte de cuantización TurboQuant (TQT, FNT-512) específica de tqLLM.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Generación de código en producción: el autor reporta 161,0 tok/s en decodificación de código con TQT en una RTX 5060 Ti de 16 GB, lo que lo hace adecuado para autocompletado y generación asistida en pipelines de desarrollo con latencia interactiva.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo y `--qsa-from 4096`, permite analizar repositorios completos, contratos extensos o libros técnicos en una sola pasada sobre una GPU de 24 GB.
- Asistente conversacional local: el pipeline es text-generation con tag `conversational`; puede desplegarse en estaciones de trabajo con 16-24 GB de VRAM para atención al cliente o asistencia interna sin depender de la nube.
- Inferencia en Apple Silicon: la model card indica que TQT ofrece "highest fidelity on 24 GB GPUs with host PLE or GB10 / Apple Silicon", lo que lo hace apto para Mac con memoria unificada.
- Despliegue en GPUs de gama media: TQ_XS cabe en una V100 de 16 GB o una RTX 3090 de 24 GB con offload parcial de PLE a host, útil para entornos con hardware limitado.
- Experimentación con decodificación especulativa: la cabeza MTP embebida y el vocabulario podado permiten investigar y medir ganancias de speculative decoding sin infraestructura adicional.
- Servicio de inferencia con tqLLM: el motor incluye la UI `tqChat` y despliegue vía Docker (`ytan2000/tqllm:latest`), adecuado para prototipos y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización y velocidad:

| Metrica | Valor |
|---|---|
| KLD de TQ_XS vs BF16 | 0,1074 |
| KLD de TQT vs BF16 | 0,0580 |
| Decode TQT en GB10 (código, 2.048 tokens) | 106,6 -> 135,5 tok/s (cabeza MTP antigua -> 1207) |
| Decode TQT en GB10 (prosa, 2.048 tokens) | 85,3 -> 88,8 tok/s |
| Decode TQT en RTX 5060 Ti 16 GB (código, 512 tokens) | 129,3 -> 161,0 tok/s |
| Decode TQT en RTX 5060 Ti 16 GB (prosa, 512 tokens) | 121,2 -> 126,5 tok/s |
| Aceleración tqLLM v3.0.0 vs versión anterior | hasta 2,97x en V100, 2,36x en 3090, 1,40x en 5060 Ti |

## Requisitos de hardware

- VRAM estimada para inferencia: TQ_XS ocupa 27,19 GB (25,32 GiB) en disco y cabe en 16 GB V100 / 24 GB 3090 con offload parcial de PLE a host; TQT ocupa 31,36 GB (29,21 GiB) y requiere 24 GB con host PLE o GB10 / Apple Silicon.
- GPU recomendadas: V100 16 GB (TQ_XS), RTX 3090 24 GB (ambas variantes), RTX 5060 Ti 16 GB (TQT con offload), GB10, Apple Silicon con memoria unificada.
- Cabe en consumer GPU: sí, en RTX 3090 de 24 GB y RTX 5060 Ti de 16 GB (con offload parcial). El autor anuncia variantes TQX_M para 16 GB y TQX_mini para 8 GB en un repositorio separado.
- Opciones de despliegue: exclusivamente tqLLM 2.0.0+ (v3.0.0 recomendada), instalable vía script `curl`, Docker (`ytan2000/tqllm:latest` o `ghcr.io/turbo-tan/tqllm:latest`) o compilando `tqserve`. No compatible con llama.cpp, Ollama ni LM Studio estándar.
- Latencia y throughput: decodificación de 135,5 tok/s en código y 88,8 tok/s en prosa sobre GB10 con TQT; 161,0 tok/s en código sobre RTX 5060 Ti 16 GB. No se reportan métricas de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (esta ficha) | 35B totales / 3B activos | 262.144 | Apache 2.0 | tqLLM 2.0.0+ | Hugging Face, GGUF con MTP embebido |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Cualquiera compatible con el formato original | Hugging Face |
| Unsloth UD-IQ4_XS (mencionado en la model card) | 35B totales / 3B activos | 262.144 | Apache 2.0 | llama.cpp y derivados | Hugging Face (referenciado como comparación de MTP) |
| NVFP4 (mencionado en la model card) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Motores con soporte NVFP4 | Referenciado como comparación de MTP |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos de otros autores de categoría equivalente.

## Limitaciones y advertencias

- Los tipos de tensor TQT (tipo 306) y FNT-512 son propietarios de tqLLM; el modelo no carga en llama.cpp, Ollama ni LM Studio estándar.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no evaluado: no se publican benchmarks de calidad ni tasas de alucinación.
- La cuantización introduce pérdida de fidelidad medible: KLD de 0,1074 (TQ_XS) y 0,0580 (TQT) frente a BF16.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y está marcado como "sin verificar" por Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La ejecución de contexto largo en 24 GB depende de `--qsa-from 4096` y de atención dispersa cuantizada, lo que puede degradar la calidad en secuencias muy largas.
- El offload parcial de PLE a host en GPUs de 16-24 GB introduce latencia adicional dependiente del ancho de banda PCIe.
- La cabeza MTP solo propone borradores que el modelo principal verifica; con `--exact on` la salida greedy es idéntica, pero el rendimiento depende del motor y de la versión de tqLLM.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un motor específico (tqLLM) condiciona el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TQX: https://huggingface.co/YTan2000/Qwen4-35B-A3B-TQX
- Motor tqLLM (web): https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Release tqLLM v3.0.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.0.0
- Release tqLLM v3.2.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.2.0
- Miniatura: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ/resolve/main/thumbnail.png
