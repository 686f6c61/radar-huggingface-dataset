# rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit

## Resumen

Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit es una cuantizacion en formato MLX de 6 bits (6,661 bits por peso, aproximadamente 21 GB) del modelo multimodal Swift-1.5-Qwen3.8-27B-VectorCut-BF16, publicado por rarevector (Rare Vector Labs). Se trata de un derivado del modelo base ukisai/Swift-1.5-Qwen3.8-27b, que a su vez parte de Qwen/Qwen3.8-27B. El modelo es de tipo vision-language (image-text-to-text) con arquitectura Qwen3.5, 27.781 millones de parametros y capacidades conversacionales y multilingues.

La particularidad de esta version es el pipeline "VectorCut" de ablation quirurgica aplicado por el autor: modifica selectivamente 105 tensores de las capas gated-MLP (de un total de 1199) para producir una variante "uncensored", manteniendo intactos los 333 tensores del codificador visual y los 15 tensores del cabezal MTP (multi-token prediction). Segun la model card, esto preserva tanto la velocidad nativa como la capacidad de vision del modelo original.

El modelo esta disenado especificamente para Apple Silicon mediante el motor oMLX, lo que lo hace relevante para desarrolladores que quieren ejecutar un VLM de 27B en hardware Mac con memoria unificada. La cuantizacion a 6 bits busca un equilibrio entre calidad y huella de memoria, con el encoder visual mantenido en BF16 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (vision-language, con cabezal MTP) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card muestra benchmarks hasta 65536 tokens de prompt, pero no declara contexto maximo oficial) |
| Tipos de cuantizacion | MLX 6-bit (6,661 bpw, group_size=64); existen variantes 8-bit, 4-bit y BF16 del mismo autor |
| Idiomas soportados | Multilingue: en, zh, ja, ko, pt, ru, ar, fr, de, es |
| Licencia | swift-open-license-1.0 (derivada de Swift Open License v1.0 y Apache 2.0 de Qwen) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 con componente visual (pipeline image-text-to-text) e incluye un cabezal MTP (multi-token prediction) orientado a acelerar la decodificacion. La model card no detalla el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica documentada es el pipeline "VectorCut" de ablation quirurgica: sobre los 1199 tensores totales del modelo base se modifican 105 tensores de las capas gated-MLP, mientras que los 333 tensores de vision y los 15 de MTP se mantienen identicos (verificado por auditoria SHA-256 contra ukisai/Swift-1.5-Qwen3.8-27b). La cuantizacion MLX se aplica con group_size=64 y mantiene el encoder visual en BF16 completo, lo que segun el autor evita la degradacion de vision y de velocidad tipica de otras cuantizaciones de modelos "uncensored".

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text) con encoder visual preservado en BF16.
- Capacidades multilingues en diez idiomas declarados (en, zh, ja, ko, pt, ru, ar, fr, de, es).
- Decodificacion acelerada mediante cabezal MTP preservado (soporte nativo en oMLX).
- Inferencia optimizada para Apple Silicon mediante MLX y el motor oMLX, con soporte de batching continuo.
- Variante "uncensored" con filtros de rechazo reducidos por ablation selectiva.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un VLM de 27B en un Mac con memoria unificada (por ejemplo M5 Ultra) usando oMLX, aprovechando los ~21 GB de la cuantizacion 6-bit y el encoder visual en BF16.
- Analisis de documentos con imagenes: procesar capturas, diagramas o escaneos junto con texto de contexto largo, gracias al rendimiento medido hasta 65536 tokens de prompt (PP de ~1097 tok/s en M5 Ultra).
- Atencion al cliente multilingue: gestionar conversaciones en diez idiomas con contexto extendido, desplegando el modelo en servidor Mac o en estaciones de trabajo Apple Silicon.
- Generacion de codigo asistida: usar el modelo para autocompletado y explicacion de codigo en Python (el benchmark de la model card usa contexto de codigo Python), con throughput medido de ~75-80 tok/s en generacion.
- Procesamiento por lotes en local: aprovechar el batching continuo de oMLX (hasta 1,56x de speedup con batch 4 en los datos publicados) para clasificar o resumir lotes de imagenes y texto sin depender de la nube.
- Investigacion sobre alineacion y censura: estudiar el efecto de la ablation quirurgica de capas MLP sobre el comportamiento de rechazo del modelo, comparando contra el BF16 maestro.
- Prototipado de pipelines VLM en entornos con privacidad estricta: mantener datos e imagenes en hardware local sin enviarlos a APIs externas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son mediciones de rendimiento de inferencia en oMLX sobre un M5 Ultra de 256 GB de RAM, con el modelo Swift-1.5-Qwen3.8-27B-VectorCut-oQ6e-mtp:

| Test (PP/TG) | TTFT (ms) | TPOT (ms) | PP TPS | TG TPS | E2E (s) | Throughput | Pico MLX |
|---|---|---|---|---|---|---|---|
| PP1024/TG128 | 862,1 | 12,59 | 1187,7 | 80,0 | 2,467 | 466,9 tok/s | 26,87 GB |
| PP4096/TG128 | 2960,7 | 13,33 | 1383,4 | 75,6 | 4,660 | 906,4 tok/s | 27,91 GB |
| PP16384/TG128 | 12167,3 | 12,19 | 1346,6 | 82,7 | 13,730 | 1202,6 tok/s | 28,72 GB |
| PP32768/TG128 | 26131,8 | 6,44 | 1254,0 | 156,6 | 26,963 | 1220,0 tok/s | 29,87 GB |
| PP65536/TG128 | 59728,8 | 13,48 | 1097,2 | 74,7 | 61,481 | 1068,0 tok/s | 32,24 GB |

Batching continuo (PP1024 / TG128):

| Batch | TG TPS | Speedup | PP TPS | PP TPS/req | TTFT (ms) | E2E (s) |
|---|---|---|---|---|---|---|
| 1x | 80,0 | 1,00x | 1187,7 | 1187,7 | 862,1 | 2,467 |
| 2x | 75,2 | 0,94x | 1212,4 | 606,2 | 1667,0 | 5,055 |
| 4x | 124,5 | 1,56x | 1231,8 | 307,9 | 2855,5 | 7,356 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~21 GB para los pesos en 6-bit; el pico medido en inferencia oscila entre 26,87 GB (prompt de 1024 tokens) y 32,24 GB (prompt de 65536 tokens).
- Hardware objetivo: Apple Silicon con memoria unificada; el benchmark se ejecuto en un M5 Ultra de 256 GB de RAM.
- Cabe en Mac consumer de gama alta: un Mac con 32 GB o mas de memoria unificada deberia poder cargar los pesos, aunque el pico medido con prompts largos (~32 GB) deja poco margen; se recomienda 48 GB o mas para contexto extendido.
- Opciones de despliegue: motor oMLX (https://github.com/jundot/omlx) y libreria MLX de Apple. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX.
- Latencia y throughput medidos (M5 Ultra, 6-bit): TTFT de 862 ms con prompt de 1024 tokens; generacion de ~75-80 tok/s en single request; prefill de ~1100-1380 tok/s; con batch 4 el throughput agregado sube a ~124,5 tok/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit | 27,78B | no disponible | MLX, Apple Silicon | swift-open-license-1.0 | Variante uncensored con vision y MTP preservados |
| Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit (mismo autor) | 27,78B | no disponible | MLX, Apple Silicon | swift-open-license-1.0 | ~28 GB, mayor precision, mayor huella de memoria |
| Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit (mismo autor) | 27,78B | no disponible | MLX, Apple Silicon | swift-open-license-1.0 | ~15 GB, menor huella, mayor perdida de calidad potencial |
| Qwen/Qwen3.8-27B (modelo upstream) | 27B aprox. | no disponible | BF16 safetensors | Apache 2.0 | Sin ablation uncensored; licencia mas permisiva |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ablation de capas MLP reduce los filtros de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, danino o no alineado con politicas de seguridad. Requiere moderacion externa en produccion.
- Riesgo de alucinacion: inherente a los LLM; no se han publicado evaluaciones de fidelidad para esta variante.
- La ablation quirurgica puede degradar capacidades no medidas; no hay benchmarks de calidad publicados que cuantifiquen el impacto frente al BF16 maestro.
- Formato exclusivo MLX: no es directamente utilizable en GPUs NVIDIA ni en stacks como vLLM, TGI o llama.cpp sin conversion previa.
- Contexto maximo no declarado: aunque se miden prompts de 65536 tokens, no se especifica la ventana de contexto oficial del modelo.
- Licencia swift-open-license-1.0: es una licencia "other" derivada de Swift Open License v1.0 y Apache 2.0; es necesario revisar los archivos LICENSE y NOTICE antes de uso comercial.
- Soporte de tool calling, agentes y modo thinking no documentado en la informacion disponible; no asumir su funcionamiento en produccion.
- Modelo con muy pocas descargas (106) y sin likes: ecosistema de validacion comunitario limitado.
- El rendimiento medido corresponde a un M5 Ultra de 256 GB; en hardware con menos memoria unificada las cifras y el contexto utilizable seran inferiores.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit
- Modelo base BF16: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16
- Variante MLX 8-bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit
- Modelo upstream (ukisai): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor oMLX: https://github.com/jundot/omlx
- Perfil del autor: https://huggingface.co/RareVector
- Apoyo al autor: https://ko-fi.com/rarevector
