# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantizacion del modelo Qwen4-35B-A3B realizada por el usuario YTan2000, publicada bajo licencia Apache 2.0. Se trata de una familia de pesos GGUF en formatos propietarios (TQT y TQ_XS, tambien denominado FNT-512) disenados especificamente para el motor de inferencia tqLLM, no para llama.cpp, Ollama ni LM Studio. El modelo base es un transformer hibrido tipo Mixture-of-Experts que combina capas Gated DeltaNet con capas de atencion completa, 40 capas, 256 expertos con 8 activos mas un experto compartido, y una ventana de contexto nativa de 262.144 tokens.

El interes de esta publicacion reside en que comprime un modelo MoE de gran tamano hasta 27,19 GB (TQ_XS) o 31,36 GB (TQT), permitiendo su ejecucion en GPUs de consumo como la RTX 3090 (24 GB) o incluso la V100 de 16 GB con offload parcial de las capas PLE a host. Incorpora tambien la cabeza MTP (Multi-Token Prediction) en formato IQ4 integrada en el propio GGUF, lo que habilita decodificacion especulativa sin necesidad de un drafter separado, con una mejora de velocidad de decodificacion documentada de hasta el 27 % en codigo.

La relevancia actual del modelo estriba en su enfoque de cuantizacion extrema con preservacion de fidelidad (KLD de 0,1074 frente a BF16 en TQ_XS y 0,0580 en TQT) y en la integracion de decodificacion especulativa y atencion dispersa cuantizada para contexto largo en hardware modesto. No obstante, su dependencia de un motor propietario limita la portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet + atencion completa, 40 capas, 256 expertos (8 activos + 1 compartido) |
| Parametros totales | 35B (denominacion del modelo base; alcance sin verificar) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; ejecucion verificada hasta 256K con `--qsa-from 4096` en 24 GB |
| Tipos de cuantizacion | TQ_XS (FNT-512, ~3,1 bpw) y TQT (type 306, 4,125 bpw); cabeza MTP en IQ4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos de tensor propietarios TQT y FNT-512, no compatibles con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de atencion completa, organizadas en 40 capas. La componente MoE consta de 256 expertos con 8 activos por token mas un experto compartido, lo que da lugar a la denominacion A3B (aproximadamente 3B parametros activos sobre 35B totales). Dispone de una ventana de contexto nativa de 262.144 tokens.

Esta publicacion concreta no entrena el modelo, sino que lo cuantiza. La innovacion tecnica principal es el formato de cuantizacion TurboQuant: TQT a 4,125 bits por peso y TQ_XS (FNT-512) a aproximadamente 3,1 bits por peso, con divergencia KL frente a BF16 de 0,0580 y 0,1074 respectivamente. Ademas, cada GGUF incorpora la cabeza MTP (Multi-Token Prediction) en IQ4 como bloque `blk.40.*` con `nextn_predict_layers=1`, junto con un vocabulario de borrador reducido de 40.960 tokens (frente a 248.320), lo que permite decodificacion especulativa integrada. La version 1207 de la cabeza MTP, actualizada por Qwen, mejora la velocidad de decodificacion en codigo entre un 24 % y un 27 % sin alterar la salida greedy. El motor tqLLM soporta ademas atencion dispersa cuantizada (`--qsa-from 4096`) para contexto largo y auto-especulacion con bucles `T=2/3`.

## Capacidades

- Generacion de texto conversacional y de prosa en ingles.
- Generacion de codigo, con mejora de velocidad especifica documentada en decodificacion de codigo.
- Razonamiento multi-paso y contexto largo gracias a la ventana de 262.144 tokens.
- Decodificacion especulativa integrada mediante cabeza MTP y vocabulario de borrador reducido.
- Ejecucion en modo plano o con MTP segun los flags `--mtp` y `--draft-vocab`.
- Atencion dispersa cuantizada para contexto largo en GPUs de 24 GB.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto nativo y ejecucion verificada hasta 256K mediante `--qsa-from 4096`, el modelo puede procesar repositorios de codigo, contratos o informes completos en una sola pasada sobre una RTX 3090.
- Generacion de codigo en estaciones de trabajo con GPU de consumo: la mejora de hasta un 27 % en velocidad de decodificacion de codigo con la cabeza MTP 1207 lo hace adecuado para asistentes de programacion locales en una RTX 5060 Ti de 16 GB o una RTX 3090.
- Despliegue en hardware legacy: la variante TQ_XS cabe en una V100 de 16 GB con offload parcial de capas PLE a host, permitiendo reutilizar infraestructura de centros de datos antigua para inferencia de un MoE de 35B.
- Prototipado de agentes con contexto largo: la ventana de 256K y la decodificacion especulativa permiten mantener historiales de conversacion y trazas de herramientas extensas en memoria sin truncar.
- Investigacion en cuantizacion extrema: los formatos TQT y FNT-512 con KLD documentada frente a BF16 sirven como referencia para estudiar el compromiso entre tasa de bits y fidelidad en modelos MoE.
- Inferencia en Apple Silicon: el modelo esta verificado en GB10 y Mac, con mejoras de prefill en tqLLM 3.2.0, lo que permite ejecutarlo en equipos de sobremesa con memoria unificada.
- Evaluacion comparativa de cabezas MTP: el archivo aislado `Qwen4-35B-A3B-MTP1207-IQ4.gguf` (0,51 GB) permite probar la cabeza 1207 junto a otras cuantizaciones como Unsloth UD-IQ4_XS o NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion con tqLLM, un solo flujo, greedy y thinking desactivado:

| Hardware | Configuracion | Respuestas | Codigo (tok/s) | Prosa (tok/s) |
|---|---|---|---|---|
| GB10 | TQT, MTP antiguo -> 1207 | 2.048 tokens | 106,6 -> 135,5 | 85,3 -> 88,8 |
| RTX 5060 Ti 16 GB | TQT, MTP antiguo -> 1207 | 512 tokens | 129,3 -> 161,0 | 121,2 -> 126,5 |

Aceleracion de tqLLM 3.0.0 frente a versiones anteriores: hasta 2,97x en V100, 2,36x en RTX 3090 y 1,40x en RTX 5060 Ti. Fidelidad: KLD de 0,0580 (TQT) y 0,1074 (TQ_XS) frente a BF16.

## Requisitos de hardware

- VRAM para inferencia: 27,19 GB (TQ_XS) o 31,36 GB (TQT) de pesos; en GPUs de 16-24 GB se requiere offload parcial de capas PLE a host.
- GPUs verificadas: V100 16 GB (TQ_XS con offload), RTX 3090 24 GB, RTX 5060 Ti 16 GB, GB10 y Apple Silicon.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y RTX 5060 Ti (16 GB); en V100 16 GB solo con offload.
- Motor de despliegue obligatorio: tqLLM 3.0.0 o superior (recomendado 3.2.0); no compatible con llama.cpp, Ollama ni LM Studio.
- Instalacion: script `install.sh`, imagen Docker `ytan2000/tqllm` o compilacion de `tqserve` desde el repositorio.
- Contexto largo en 24 GB: usar `--qsa-from 4096` para activar atencion dispersa cuantizada mas alla de 4.096 tokens.
- Throughput estimado: 135,5 tok/s en codigo y 88,8 tok/s en prosa sobre GB10 con TQT y MTP 1207; 161,0 tok/s en codigo sobre RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (esta ficha) | 35B totales, 3B activos | 262.144 | GGUF propietario (TQT, FNT-512) / tqLLM | Apache 2.0 | Hugging Face, 17.943 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 262.144 | Pesos originales / ecosistema estandar | Apache 2.0 (segun modelo base) | Hugging Face |
| Unsloth UD-IQ4_XS (mencionado) | 35B totales, 3B activos | 262.144 | GGUF IQ4_XS / llama.cpp | Apache 2.0 | Hugging Face |
| NVFP4 (mencionado) | 35B totales, 3B activos | 262.144 | NVFP4 | Apache 2.0 | Hugging Face |

La ventaja de esta publicacion frente a las alternativas estandar es el tamano reducido (27-31 GB) y la decodificacion especulativa integrada; su desventaja es la dependencia exclusiva de tqLLM.

## Limitaciones y advertencias

- Dependencia de motor propietario: los tipos de tensor TQT (type 306) y FNT-512 no cargan en llama.cpp, Ollama ni LM Studio, lo que limita la portabilidad y ata el despliegue a tqLLM.
- Solo ingles declarado; no se documenta soporte multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La cuantizacion introduce divergencia frente a BF16 (KLD 0,0580 en TQT y 0,1074 en TQ_XS); para tareas de alta fidelidad debe evaluarse el impacto.
- En GPUs de 16-24 GB se requiere offload parcial de capas PLE a host, lo que puede degradar la latencia.
- El contexto largo mas alla de 4.096 tokens depende de atencion dispersa cuantizada (`--qsa-from 4096`), con posible perdida de precision no cuantificada.
- La cabeza MTP solo propone borradores que el modelo principal verifica; con `--exact on` la salida es identica, pero sin esa opcion puede haber variaciones.
- El numero de parametros no esta verificado por la plataforma (denominacion del modelo base); no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones practicas derivan del motor tqLLM, cuya licencia debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor tqLLM: https://github.com/turbo-tan/tqllm
- Release tqLLM v3.2.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.2.0
- Release tqLLM v3.0.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.0.0
- Sitio web de tqLLM: https://tqllm.com
- Script de instalacion: https://tqllm.com/install.sh
- Imagen Docker: `ytan2000/tqllm:3.2.0` y `ghcr.io/turbo-tan/tqllm:2.0.0`
