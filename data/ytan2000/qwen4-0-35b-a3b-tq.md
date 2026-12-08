# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantizacion GGUF del modelo Qwen4-35B-A3B desarrollada por el usuario YTan2000. El modelo base es un transformer hibrido MoE (Mixture of Experts) de Qwen que combina capas Gated DeltaNet con capas de atencion completa, 40 capas y 256 expertos con 8 activos mas un experto compartido, con una longitud de contexto nativa de 262.144 tokens. La cuantizacion emplea los formatos propietarios TurboQuant TQT (4,125 bpw) y TQ_XS (FNT-512, ~3,1 bpw), disenados especificamente para el motor tqLLM 2.0.0+.

La relevancia de esta ficha radica en que el autor ha integrado la capa de decodificacion especulativa MTP (Multi-Token Prediction) directamente en el GGUF, eliminando la necesidad de un drafter separado. Ademas, la actualizacion del 7 de diciembre de 2026 sustituye la cabeza MTP por la version retrenada de Qwen (commit 1207), con mejoras de velocidad de hasta un 25 % en generacion de codigo sin alterar la salida greedy ni la fidelidad respecto a BF16.

El modelo esta pensado para despliegue en GPUs de 16-24 GB, incluyendo consumer como la RTX 3090 o la RTX 5060 Ti, y permite contexto largo verificado de hasta 256K tokens mediante atencion dispersa cuantizada (`--qsa-from 4096`). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet + atencion completa, 40 capas, 256 expertos (8 activos + 1 compartido) |
| Parametros totales | 35B (modelo base); el tensor safetensors reportado en el repo es de 858.624.768 (corresponde a un artefacto auxiliar, no al modelo completo) |
| Parametros activos | No disponible con precision (8 de 256 expertos + compartido) |
| Longitud de contexto | 262.144 tokens nativos; 256K verificados con `--qsa-from 4096` |
| Tipos de cuantizacion | TQT (4,125 bpw, type 306) y TQ_XS (FNT-512, ~3,1 bpw); MTP head en IQ4 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (custom TurboQuant TQT / FNT-512), MTP head IQ4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna capas Gated DeltaNet (un tipo de atencion lineal con estado recurrente) con capas de atencion completa, organizadas en 40 capas. Es un MoE con 256 expertos por capa, de los cuales 8 se activan por token mas un experto compartido, lo que reduce el coste computacional manteniendo la capacidad total. La ventana de contexto nativa es de 262.144 tokens.

La cuantizacion de YTan2000 introduce dos innovaciones tecnicas: los tipos de tensor TurboQuant TQT (4,125 bits por peso) y FNT-512 (~3,1 bpw), que no son compatibles con llama.cpp, Ollama ni LM Studio estandar y requieren el motor tqLLM 2.0.0+. Ademas, integra la cabeza MTP (Multi-Token Prediction) del propio Qwen dentro del GGUF como bloque `blk.40.*` con `nextn_predict_layers=1`, junto con un vocabulario de borrador podado de 248.320 a 40.960 tokens. Esto habilita decodificacion especulativa sin drafter externo. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de prosa en ingles.
- Generacion de codigo, con mejoras de velocidad especificas en decodificacion de codigo gracias a la cabeza MTP actualizada (+24-27 % en GB10, +24,5 % en RTX 5060 Ti).
- Razonamiento multi-paso y contexto largo (hasta 256K tokens verificados con atencion dispersa cuantizada).
- Decodificacion especulativa integrada mediante MTP head con vocabulario de borrador de 40.960 tokens.
- Modo de ejecucion dual: plano o con MTP (`--mtp --draft-vocab`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo decodifica codigo a 135,5 tok/s en GB10 con TQT y cabeza MTP nueva, lo que lo hace adecuado para asistentes de programacion integrados en IDE o pipelines de CI/CD donde la latencia de generacion es critica.
- Analisis de repositorios y documentos largos: con 256K tokens de contexto verificado en una sola RTX 3090 de 24 GB mediante `--qsa-from 4096`, permite procesar bases de codigo completas o expedientes extensos sin fragmentacion.
- Atencion al cliente automatizada: la ventana de 262K tokens nativos permite mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos en una sola pasada.
- Despliegue en hardware consumer: la variante TQ_XS (27,19 GB) cabe en GPUs de 16 GB (V100) y 24 GB (RTX 3090) con offload parcial de PLE a host, lo que habilita prototipado e inferencia local en estaciones de trabajo no especializadas.
- Servicio de inferencia de alta fidelidad: la variante TQT (KLD 0,0580 vs BF16) ofrece la mayor fidelidad numerica para tareas donde la precision de la salida es prioritaria, como generacion de documentacion tecnica o traduccion asistida.
- Investigacion en decodificacion especulativa: el repositorio incluye la cabeza MTP como sidecar independiente (0,51 GB) y un manifiesto `.tqfn`, lo que facilita experimentar con tecnicas de drafting y verificacion sobre modelos MoE cuantizados.
- Actualizacion incremental de despliegues existentes: el sidecar MTP1207-IQ4 permite actualizar la cabeza de decodificacion sin volver a descargar los 27-31 GB del modelo completo, util en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

Datos de velocidad publicados en la model card (tqLLM, un solo stream, greedy, thinking off, solo decodificacion, cabeza MTP antigua -> nueva):

| Plataforma | Configuracion | Tipo de respuesta | Antes (tok/s) | Despues (tok/s) | Mejora |
|---|---|---|---|---|---|
| GB10 | TQT, 2.048 tokens | Codigo | 106,6 | 135,5 | +27 % |
| GB10 | TQT, 2.048 tokens | Prosa | 85,3 | 88,8 | +4 % |
| RTX 5060 Ti 16 GB | TQT, 512 tokens | Codigo | 129,3 | 161,0 | +24,5 % |
| RTX 5060 Ti 16 GB | TQT, 512 tokens | Prosa | 121,2 | 126,5 | +4,4 % |

Metricas de fidelidad de cuantizacion (KLD vs BF16):

| Variante | KLD vs BF16 |
|---|---|
| TQT (4,125 bpw) | 0,0580 |
| TQ_XS (FNT-512, ~3,1 bpw) | 0,1074 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: TQ_XS ocupa 27,19 GB (25,32 GiB) y TQT 31,36 GB (29,21 GiB); ambos requieren offload parcial de PLE a host en GPUs de 16-24 GB.
- GPUs validadas: GB10, RTX 5060 Ti 16 GB, RTX 3090 24 GB, V100 16 GB (TQ_XS), Apple Silicon Mac.
- Cabe en GPU consumer: si, en RTX 3090 (24 GB) y RTX 5060 Ti (16 GB) con las variantes correspondientes y offload de PLE.
- Motor de despliegue obligatorio: tqLLM 2.0.0+ (instalacion via script, Docker `ytan2000/tqllm:2.0.0` o `ghcr.io/turbo-tan/tqllm:2.0.0`, o compilacion de `tqserve`). No compatible con llama.cpp, Ollama ni LM Studio estandar.
- Contexto largo: `--qsa-from 4096` activa atencion dispersa cuantizada en capas de atencion completa para superar 4.096 tokens hasta 256K en una sola GPU de 24 GB.
- Throughput: 135,5 tok/s en codigo (GB10, TQT, 2.048 tokens) y 161,0 tok/s en codigo (RTX 5060 Ti, TQT, 512 tokens).
- MTP opcional: requiere `--mtp --draft-vocab mtp-vocab/qwen4_40960.txt`; sin estos flags el modelo corre en modo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (TQT) | 35B MoE (8+1 activos de 256) | 262.144 nativo / 256K verificado | TQT 4,125 bpw, TQ_XS ~3,1 bpw | Apache 2.0 | tqLLM 2.0.0+ |
| Qwen4.0-35B-A3B-TQ (TQ_XS) | 35B MoE | 262.144 nativo | FNT-512 ~3,1 bpw | Apache 2.0 | tqLLM 2.0.0+ |
| Unsloth UD-IQ4_XS (Qwen4-35B-A3B) | 35B MoE | 262.144 nativo | IQ4_XS | Apache 2.0 | llama.cpp (compatible con MTP sidecar) |
| NVFP4 (Qwen4-35B-A3B) | 35B MoE | 262.144 nativo | NVFP4 | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de benchmarks de calidad para establecer una comparativa de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del motor tqLLM 2.0.0+: los tipos de tensor TQT (type 306) y FNT-512 no se cargan en llama.cpp, Ollama ni LM Studio, lo que limita la portabilidad y obliga a usar el ecosistema del autor.
- Idiomas: la model card solo declara ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Fidelidad de cuantizacion: TQ_XS presenta KLD 0,1074 frente a BF16, casi el doble que TQT (0,0580), por lo que puede degradar tareas sensibles a la precision.
- Offload parcial de PLE en GPUs de 16-24 GB: implica latencia adicional y dependencia del ancho de banda host-GPU.
- La cabeza MTP solo propone borradores que el modelo principal verifica; con `--exact on` la salida es identica, pero sin ese flag podrian aparecer diferencias en casos no probados.
- El tensor safetensors reportado en el repo (858.624.768 parametros) no corresponde al modelo completo de 35B y puede inducir a confusion al estimar requisitos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de tqLLM debe evaluarse por separado.
- El contexto largo verificado depende de `--qsa-from 4096`; sin ese flag la atencion completa puede exceder la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor tqLLM: https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Instalacion tqLLM: https://tqllm.com/install.sh
- Docker: `ytan2000/tqllm:2.0.0` y `ghcr.io/turbo-tan/tqllm:2.0.0`
