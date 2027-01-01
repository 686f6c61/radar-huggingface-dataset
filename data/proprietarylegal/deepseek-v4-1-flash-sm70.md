# ProprietaryLegal/deepseek-v4.1-flash-sm70

## Resumen

DeepSeek-V4.1-Flash-SM70 es un paquete de codigo publicado por PLI Labs (Proprietary Legal Intelligence) que permite ejecutar el checkpoint oficial de DeepSeek-V4.1-Flash sobre GPU NVIDIA Volta (V100, compute capability 7.0). No contiene pesos: sirve el checkpoint oficial de DeepSeek en la revision `2cba9e42aa026125f3ed06c6d98c1db82f7ca027`, con pesos densos FP8 E4M3 con escalas de bloque 32 × 32 UE8M0, expertos enrutados MXFP4 y tablas Engram. El objetivo es habilitar inferencia de un modelo de contexto largo en hardware Volta, que oficialmente no soporta los formatos de baja precision de generaciones posteriores.

El port se construye sobre 1Cat-vLLM (ahora 1CatRT), un fork de vLLM para Volta. Los tests de octubre de 2026 se realizaron sobre el commit `a45266604` con base `2d5078372`. El modelo completo se ejecuto de extremo a extremo en 12 × V100-SXM2-32GB (PP3 × TP4) y en 8 × V100 (PP2 × TP4), alcanzo 256K de contexto (261.465 tokens de prompt + 256 generados) y paso las puertas de numerica frente a una referencia FP32.

La relevancia actual es alta: este repositorio demuestra que es posible servir un modelo de frontera con cuantizacion FP8/MXFP4 en GPUs Volta de segunda mano, lo que reduce el coste de infraestructura para despliegues de contexto largo. El repositorio esta marcado como superseded: para la revision 1214 se recomiendan los paquetes V100 Megaspeed Honeypot V-12 y V-8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE, expertos enrutados MXFP4, hyper-connection residual stream y tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (verificado: 261.465 tokens de prompt + 256 generados) |
| Tipos de cuantizacion | FP8 E4M3 (pesos densos, escalas de bloque 32 × 32 UE8M0), MXFP4 (expertos enrutados), KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el codigo del port; la licencia del checkpoint de DeepSeek se aplica a los pesos |
| Formato de pesos | Checkpoint oficial de DeepSeek (no incluido en este repositorio) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, un transformer con mezcla de expertos (MoE) cuyos expertos enrutados se almacenan en MXFP4, mientras que los pesos densos usan FP8 E4M3 con escalas de bloque de 32 × 32 en formato UE8M0. Incluye tablas Engram, un mecanismo de memoria o conocimiento externo propio de la familia V4.1, y un hyper-connection residual stream que en este port se almacena en BF16 (tipo software en Volta) con toda la aritmetica de hyper-connection en FP32.

El port no modifica los ficheros DeepSeek-V4 de 1Cat: crea el paquete `vllm/models/deepseek_v41/` con el codigo SM70 en `sm70/`. Las entradas de subcapa son FP16 y las salidas de subcapa (`wo_b`, MoE) permanecen en FP32. Los registros KV son filas FP16 que reproducen exactamente los valores QAT del modelo: 512 × FP16 para ventana KV y KV comprimido, y 128 × FP16 para index-K. El decode FP8 en atencion se emula por software. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con ventana de contexto de 256K tokens.
- Razonamiento de contexto largo, verificado con pruebas de needle-in-a-haystack.
- Soporte de servidor compatible con la API de OpenAI.
- Ejecucion con paralelismo de pipeline y tensor (PP3 × TP4 en 12 GPU, PP2 × TP4 en 8 GPU).
- Inferencia con cuantizacion FP8 E4M3 y MXFP4 sobre hardware Volta (SM70).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos legales extensos: el modelo puede procesar contratos o expedientes de cientos de miles de tokens en una sola ventana de 256K, lo que permite responder preguntas sobre el documento completo sin fragmentacion ni recuperacion externa.
- Revision de codigo en repositorios grandes: con 256K de contexto se pueden incluir varios ficheros y el historial de cambios en un mismo prompt para detectar incoherencias entre modulos.
- Despliegue en infraestructura Volta existente: organizaciones con flotas de V100 pueden servir un modelo de frontera sin migrar a A100 o H100, reutilizando el hardware mediante el port SM70 y las kernels FP8 de bloque 32 × 32.
- Servicio de API compatible con OpenAI: el servidor OpenAI-compatible permite sustituir endpoints existentes sin reescribir clientes, util en entornos de prototipado y pruebas internas.
- Procesamiento por lotes de contexto largo: con PP3 × TP4 en 12 V100 se puede ejecutar el modelo completo para tareas offline de resumen, extraccion o clasificacion sobre entradas muy largas.
- Investigacion en cuantizacion y numerica: el repositorio incluye una referencia FP32 bit-exacta, herramientas de captura golden y comparacion, utiles para validar implementaciones de kernels FP8/MXFP4 en Volta.
- Validacion de ports a SM70: los patches y scripts sirven como base para portar otros modelos con cuantizacion de bloque a Volta mediante 1Cat-vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los datos medidos del port son:

| Metrica | Valor |
|---|---|
| Throughput de decode | ~3 tokens/s por stream |
| Contexto verificado | 261.465 tokens de prompt + 256 generados |
| Configuracion 12 GPU | 12 × V100-SXM2-32GB, PP3 × TP4 |
| Configuracion 8 GPU | 8 × V100, PP2 × TP4 |
| Numerica | Puertas superadas frente a referencia FP32 |

## Requisitos de hardware

- VRAM: el modelo completo requiere 8 × V100-32GB (256 GB) como minimo verificado; configuracion recomendada de 12 × V100-32GB (384 GB) con PP3 × TP4.
- GPU recomendadas: NVIDIA V100-SXM2-32GB (compute capability 7.0). No hay datos para otras GPU.
- GPU consumer: no disponible; el modelo no cabe en GPU consumer por tamano y por requerir soporte SM70 con FP8/MXFP4.
- Despliegue: 1Cat-vLLM (fork de vLLM para Volta), con servidor OpenAI-compatible. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de ~3 tokens/s por stream, limitado por el overhead de lanzamiento de kernels en modo eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-SM70 (este port) | no disponible | 256K | ~3 tokens/s en 12 V100 | Apache-2.0 (codigo); licencia DeepSeek (pesos) | Hugging Face y GitHub |
| DeepSeek-V4.1-Flash (oficial) | no disponible | no disponible | no disponible | Licencia DeepSeek | Hugging Face |
| V100 Megaspeed Honeypot V-12 (V4.1-Flash-1214, NVFP4, 12x32GB, PP3xTP4) | no disponible | no disponible | no disponible | no disponible | GitHub |
| V100 Megaspeed Honeypot V-8 (V4.1-Flash-1214, EXL3, 8x32GB, PP2xTP4) | no disponible | no disponible | no disponible | no disponible | GitHub |

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargar el checkpoint oficial de DeepSeek y cumplir su licencia, que es distinta de la Apache-2.0 del codigo.
- El paquete esta marcado como superseded; para la revision 1214 se recomiendan los paquetes V100 Megaspeed Honeypot V-12 y V-8.
- El decode es lento (~3 tokens/s por stream) por el overhead de lanzamiento de kernels en modo eager.
- Los pull requests #1030 y #1031 propuestos a 1Cat-vLLM fueron cerrados sin merge el 2026-12-27; el stack debe aplicarse manualmente con los patches incluidos.
- Antes de ejecutar los scripts hay que sustituir los identificadores de dispositivo y rutas de ejemplo.
- Los tensores golden no se incluyen; solo el codigo y los prompts de las herramientas de comparacion.
- Idiomas soportados, sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- El modelo base usa QAT; los valores KV en FP16 del port reproducen exactamente esos valores, pero cualquier modificacion del pipeline de cuantizacion puede romper la equivalencia numerica.
- No hay datos de benchmarks publicados, por lo que no se puede comparar su calidad frente a otras implementaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/deepseek-v4.1-flash-sm70
- Checkpoint oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- 1CatRT (fork de vLLM para Volta): https://github.com/1CatAI/1CatRT
- Rama release/v1.6 de 1CatRT: https://github.com/1CatAI/1CatRT/tree/release/v1.6
- PR #1031: https://github.com/1CatAI/1CatRT/pull/1031
- PR #1030: https://github.com/1CatAI/1CatRT/pull/1030
- PR #1021 (kernels FP8 de bloque 32 × 32): https://github.com/1CatAI/1CatRT/pull/1021
- Kernels SM70 FP8: https://huggingface.co/ProprietaryLegal/sm70-fp8-block32-kernels
- Branches publicadas: https://github.com/ProprietaryLegal/1Cat-vLLM y https://github.com/Mermiges/1Cat-vLLM
- V100 Megaspeed Honeypot V-12: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- V100 Megaspeed Honeypot V-8: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
