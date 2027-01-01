# rnewquist/OmniCompress-Qwen4-35B-A3B-Mini

## Resumen

OmniCompress-Qwen4-35B-A3B-Mini es una cuantizacion extrema del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario rnewquist. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 3.405 millones de parametros totales en pesos completos (segun metadatos del Hub) y una ventana de contexto no disponible, disenado para ejecutarse integramente en memoria unificada de Apple Silicon y en iPhone de 12 GB de RAM.

El modelo reduce el footprint original de entre 70 y 106 GB a solo 4.53 GB (una compresion de aproximadamente 23x), lo que permite ejecucion offline y privada en dispositivos moviles sin streaming desde disco. La innovacion principal reside en el uso de tablas de busqueda hash en RAM de 76 MB para reemplazar la tabla de embeddings de 38 GB, atencion en 4 bits y redes de expertos comprimidas a 1.5-2 bits, con adaptadores de bajo rango para correccion de errores.

La relevancia de este release radica en demostrar que un modelo de 35B parametros (con 3B activos por token) puede operar en un iPhone de 12 GB con un KL divergence de 0.798 frente al original en BF16, manteniendo un 81.8% de retencion de precision en el benchmark interno MC-60. La licencia es Apache 2.0 y la libreria de ejecucion es MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo qwen4_moe, 40 capas segun model card |
| Parametros totales | 3.405.360.512 (pesos del Hub); model card cita 35B clase |
| Parametros activos | 3B por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en capas de atencion; 1.5-2 bits en redes de expertos; 8-bit mencionado en tags |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-Uncensored, una arquitectura MoE con 40 capas y 128 redes de expertos. La cuantizacion aplicada mantiene las capas de atencion a 4 bits de precision mientras comprime los 128 expertos a aproximadamente 1.5-2 bits por peso. La tabla de embeddings original de 38 GB se sustituye por una tabla hash en RAM de 76 MB, permitiendo generacion sin acceso a disco. Se anaden adaptadores de bajo rango (low-rank adapters) ligeros en las 40 capas para recuperar la precision perdida durante la cuantizacion.

Los datos de entrenamiento del modelo base (composicion del dataset, numero de tokens, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Tampoco se informa de innovaciones en decodificacion especulativa ni de attention linear especifico; las innovaciones documentadas son las tecnicas de compresion descritas (QTIP, OmniCompress, tabla hash en RAM y adaptadores de correccion).

## Capacidades

- Generacion de texto y razonamiento en dispositivos Apple Silicon e iPhone de 12 GB.
- Ejecucion completamente offline y en memoria unificada sin streaming desde disco.
- Capacidad de operar un modelo de 35B parametros con 3B activos por token en un footprint de 4.53 GB.
- La documentacion del autor advierte de que las capacidades de codigo (sesiones largas de programacion) y el recuerdo de datos raros o detalles oscuros son notablemente inferiores al modelo BF16 o a una cuantizacion de 4 bits de 20 GB.
- Soporte de tool calling, function calling, agentes, capacidades multilingues y modo de pensamiento: no disponible en la informacion proporcionada.
- Soporte de vision o audio: no disponible.

## Casos de uso

- Chat privado en iPhone: el modelo cabe en 12 GB de RAM con unos 7 GB libres para historial de conversacion, permitiendo un asistente personal offline y sin conexion, adecuado por la memoria reducida y la ausencia de streaming a disco.
- Asistencia en vuelo o zonas sin cobertura: al ejecutarse integramente en RAM de un Mac Apple Silicon o iPhone, permite consultas generativas sin conexion a internet, util para entornos donde la privacidad de datos es critica.
- Prototipado rapido de chatbots en Mac M1 o superior: con 26 tokens/s de decodificacion en un M4, permite iterar en diseno de conversacion sin requerir GPU dedicada ni infraestructura cloud.
- Aplicaciones de notas y resumenes personales: el modelo puede expandir o resumir texto localmente con privacidad total, ideal para gestionar informacion sensible que no debe salir del dispositivo.
- Asistente de codigo en movilidad: aunque el autor advierte de que las sesiones largas de programacion son mas debiles, el modelo puede usarse para autocompletado y consultas puntuales de codigo en un iPhone o Mac con MLX.
- Evaluacion comparativa de tecnicas de cuantizacion extrema: investigadores que estudian KL divergence, retencion top-1 y top-5 pueden usar este release como referencia reproducible de un metodo de compresion a 4.5 GB.
- Demo integrada en la app Omni Chat Mini: el manifest v5 y legacy permiten a desarrolladores de la app cargar este modelo directamente, facilitando la integracion en pipelines de iOS.

## Benchmarks y rendimiento

La model card del autor publica los siguientes datos:

| Metrica | OmniCompress Mini | Original BF16 | Otros |
|---|---|---|---|
| KL divergence vs. original | 0.798 | 0.000 | Q4_K_M ~0.05-0.15; Q3_K_M ~0.20-0.35; Q2_K/IQ2_XXS ~0.40-0.90+; IQ1_S/IQ1_M ~1.00-2.50+; naive uniform 2-bit >3.0-8.0 |
| Top-1 token match | 69.9% | 100% (base) | no disponible para los demas |
| Top-5 recall | 88.6% | 100% (base) | no disponible para los demas |
| MC-60 (60 preguntas) | 75.0% | 91.7% | no disponible |
| Retencion MC-60 | 81.8% | 100% | no disponible |
| Tamano tipico (35B clase) | 4.53 GB | ~70-106 GB | Q4_K_M ~18-22 GB; Q3_K_M ~14-16 GB; Q2_K/IQ2_XXS ~8-12 GB; IQ1_S/IQ1_M ~4.3-6.5 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM en RAM residente estimada: 4.53 GB en reposo, aproximadamente 4.77 GB de pico durante generacion (en memoria unificada).
- Dispositivos recomendados: Apple Silicon Mac (M1 o superior) o iPhone de 12 GB que ejecute Omni Chat Mini.
- Cabe en consumer GPU: no aplica directamente (formato MLX para Apple Silicon); no hay datos de ejecucion en GPU NVIDIA/AMD en la informacion disponible.
- Opciones de despliegue: libreria MLX, manifiestos v5/mobile_manifest.json (recomendado para Build 5+) y mobile_manifest.json (legacy Build 4); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Rendimiento: aproximadamente 26 tokens/s en decodificacion y 106 tokens/s en prefill en un Apple M4 Mac (segun el autor). No se publican latencias en otros dispositivos.

## Comparativa con modelos similares

| Modelo cuantizado (35B clase) | Tamano | KL divergence | Cabe en iPhone 12 GB | Licencia | Formato |
|---|---|---|---|---|---|
| OmniCompress-Qwen4-35B-A3B-Mini (este) | 4.53 GB | 0.798 | Si (~7 GB libres) | apache-2.0 | MLX / safetensors |
| Q4_K_M | ~18-22 GB | ~0.05-0.15 | No | no disponible | GGUF |
| Q3_K_M | ~14-16 GB | ~0.20-0.35 | No | no disponible | GGUF |
| Q2_K / IQ2_XXS | ~8-12 GB | ~0.40-0.90+ | No | no disponible | GGUF |
| IQ1_S / IQ1_M | ~4.3-6.5 GB | ~1.00-2.50+ | Tight | no disponible | GGUF |
| Naive uniform 2-bit | ~5.5-8 GB | >3.0-8.0+ | Colapsa | no disponible | no disponible |

La comparativa de licencias y disponibilidad para las cuantizaciones GGUF no esta en la informacion proporcionada; solo se dispone del dato de licencia de este release (apache-2.0).

## Limitaciones y advertencias

- La cuantizacion no es sin perdida: el autor reconoce que hechos raros, detalles oscuros y sesiones largas de programacion son notablemente mas debiles que en el modelo BF16 o en una cuantizacion de 4 bits de 20 GB.
- KL divergence de 0.798 y retencion MC-60 de 81.8%: alejado del original, aunque el autor indica que iguala la precision tipica de 2-bit IQ2 con la mitad de memoria.
- Recomendacion del autor: usar este build solo cuando la ejecucion offline privada en menos de 5 GB de RAM sea la prioridad principal.
- Idiomas soportados, sesgos conocidos y longitud de contexto no disponibles en la documentacion.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el drift de distribucion de probabilidad (KL 0.798) sugiere mayor probabilidad de generacion divergente respecto al original.
- La licencia apache-2.0 permite uso comercial, pero el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored puede tener sus propios terminos no detallados en la informacion disponible.
- Requiere infraestructura Apple Silicon (MLX); no hay soporte documentado para CUDA, ROCm ni otros backends.
- Hertencia del modelo "uncensored": el base model sugiere ausencia de filtros de seguridad; el autor no documenta auditoria de sesgos ni harmlessness.

## Enlaces

- Hugging Face: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Mini
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Manifest v5 (recomendado): https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Mini/resolve/main/v5/mobile_manifest.json
- Manifest legacy: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Mini/resolve/main/mobile_manifest.json
