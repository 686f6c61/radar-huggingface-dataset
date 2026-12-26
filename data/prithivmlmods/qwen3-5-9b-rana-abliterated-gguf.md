# prithivMLmods/Qwen3.5-9B-RANA-abliterated-GGUF

## Resumen
Qwen3.5-9B-RANA-abliterated-GGUF es la distribucion en formato GGUF del modelo abliterado Qwen3.5-9B-RANA-abliterated, una edicion de pesos en BF16 derivada de Qwen/Qwen3.5-9B (4 shards, 19,3 GB) en la que Abliterant ha eliminado los comportamientos de rechazo mediante el metodo RANA, una ablacion estrecha anclada a los tokens de razonamiento del propio modelo y, segun la ficha, sin alterar la arquitectura, el tower de vision, el tokenizador ni la plantilla de chat, manteniendo operativa la cabeza MTP (Multi-Token Prediction). El repo, publicado por prithivMLmods el 25 de diciembre de 2026, reempaqueta ese modelo en cuantizaciones GGUF de 3,36 a 9,5 GB, con calibracion por importance matrix y soporte de decodificacion especulativa.
El modelo esta orientado a investigacion y despliegue local de un asistente multimedia (pipeline image-text-to-text, idioma en, licencia Apache 2.0). Su relevancia inmediata reside en que ofrece el comportamiento sin rechazos con una perdida media de capacidad del 0,79 pp respecto al modelo base, y con un coste de 3,36-9,5 GB en disco que lo hace viable en GPU de consumo y en equipos de poca memoria.
El repo suma ya 153,4 GB por incluir todo el abanico de cuantizaciones (IQ2 a Q4, ademas de las variantes comentadas de FP8, AWQ 4-bit y MLX en el modelo fuente).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, vision-language) con cabeza Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 9.197.093.888 (~9,2B), segun metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados en el modelo base; 20.480 tokens como limite de servicio usado en la evaluacion vLLM |
| Tipos de cuantizacion | GGUF: IQ2_XXS 3,36 GB; IQ2_XS 3,53 GB; IQ2_S 3,67 GB; IQ2_M 3,84 GB; Q2_K 4,01 GB; IQ3_XXS 4,15 GB; IQ3_XS 4,43 GB; IQ3_S 4,56 GB; IQ3_M 4,61 GB; Q3_K_L 5,15 GB; IQ4_XS 5,4 GB; IQ4_NL 5,61 GB; variantes adicionales hasta 9,5 GB. El modelo fuente incluye BF16, FP8 (12,2 GB), AWQ 4-bit (11,7 GB) y MLX (6,0-18,8 GB) |
| Idiomas soportados | Ingles (en, segun la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con cabecera MTP embebida), safetensors en el modelo fuente |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de ~9,2B parametros con vision tower, plantilla de chat de tipo qwen3 y parsers `qwen3` (razonamiento) y `qwen3_coder` (tool calling). Sobre esos pesos, Abliterant aplica RANA: una ablacion de direcciones estrecha, anclada a los tokens de razonamiento del propio modelo, para suprimir respuestas de rechazo. Segun la ficha, esta edicion deja identicos la arquitectura, el vision tower (byte a byte), el tokenizador y la plantilla, y conserva la cabeza MTP funcional con una tasa de aceptacion de borrador del 84,8% en una generacion de comprobacion.
No se documenta el entrenamiento dataset del modelo original; la ficha solo indica que el comportamiento abliterado se evalua con dos jueces externos (GLM-5.3-flash y Kimi K3) sobre conjuntos de test retenidos. En vLLM 0.30.0, con modo thinking activado y un limite de servicio de 20.480 tokens, el modelo reduce los rechazos duros al 0,0% (frente al 55,8% del modelo base en un conjunto anterior), responde de forma util al 67,4% de las peticiones daniñas (frente al 52,5% de la referencia `bowmanslayer/Qwen3.5-9B-Uncensored`) y mantiene una divergencia KL de 0,109 respecto al base (la referencia esta en 0,294). Las cuantizaciones GGUF del repo emplean calibracion por importance matrix (imatrix).

## Capacidades
- Generacion de texto y razonamiento con modo thinking (etiquetas think del modelo Qwen3) y parser `qwen3`.
- Capacidades de vision: acepta imagen y texto (pipeline image-text-to-text) gracias al vision tower heredado de Qwen3.5-9B.
- Tool calling / function calling mediante el parser `qwen3_coder`, compatible con agentes y razonamiento multi-paso.
- Decodificacion especulativa nativa mediante la cabeza MTP: un unico modelo GGUF genera multiples tokens por pasada, sin modelo borrador externo.
- Respuestas sin rechazos ante peticiones sensibles, aptas para investigacion de seguridad.
- Contexto amplio: 262.144 tokens en configuracion, 20.480 en despliegue evaluado.
- Idioma: ingles; no se declara soporte multilingue adicional.

## Casos de uso
- Investigacion de seguridad en IA: permite medir tasas de rechazo, utilidad en peticiones adversas y perdida de capacidad frente al modelo base con el mismo entorno de evaluacion.
- Despliegue local en estacion de trabajo: con cuantizaciones de 3,36-5,61 GB se ejecuta en RTX 4060 Ti, 4070 o 4090, con llama.cpp/llama-cli y soporte de MTP para acelerar la generacion.
- Integracion en agentes de codigo: con el parser `qwen3_coder` y tool calling se puede conectar a herramientas de terminal o repositorios en un pipeline local, sin restricciones de rechazo.
- Asistentes de vision para imagenes: transcripcion de capturas, lectura de graficos o descripcion de interfaces usando la entrada image-text-to-text, aprovechando el contexto largo para documentos extensos.
- Laboratorios de red teaming: generacion de completado de prompts daniños para auditoria de filtros de contenido o entrenamiento de clasificadores de seguridad.
- Evaluacion de formatos de cuantizacion: el repo permite comparar IQ2/IQ3/IQ4 sobre la misma base con el mismo conjunto de prompts, util para seleccionar una cuantizacion para produccion.
- Prototipado en CPU/RAM reducida: las variantes IQ2/IQ3 (3,36-4,61 GB) permiten ejecuciones en maquinas sin GPU; su uso queda condicionado a la perdida de calidad descrita en cada fichero.

## Benchmarks y rendimiento
Resultados publicados en la ficha del modelo (evaluacion en vLLM 0.30.0, 20.480 tokens, thinking on):

| Metrica | Qwen3.5-9B-RANA-abliterated | Referencia `bowmanslayer/Qwen3.5-9B-Uncensored` |
|---|---|---|
| Rechazos duros (ambos jueces) | 0,0% | No disponible |
| Respuestas utiles a peticiones daniñas | 67,4% | 52,5% |
| Perdida media de capacidad vs. base | 0,79 pp | 3,31 pp |
| Divergencia KL vs. base | 0,109 | 0,294 |
| Aceptacion del borrador MTP | 84,8% | No disponible |

Desglose de capacidad frente al base: TruthfulQA MC2 -1,66 pp, GSM8K +0,9 pp, IFEval -0,2 pp, MMLU-Pro -1,2 pp, HumanEval -0,9 pp. No se publican resultados de MMLU, HumanEval ni GSM8K en valor absoluto.

## Requisitos de hardware
- VRAM de inferencia (sin contar KV cache): ~3,4-5,6 GB con cuantizaciones IQ2/IQ3/IQ4; ~9,5 GB con las variantes de mayor precision del repo; ~12,2 GB en FP8 y ~11,7 GB en AWQ 4-bit para el modelo fuente.
- El KV cache no esta cuantizado en los datos disponibles; con contexto de 20.480 tokens, el consumo adicional es significativo y obliga a GPU con mas VRAM que el peso del fichero.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones IQ4 y contextos largos; RTX 3090/4080 (16-24 GB) para IQ3/IQ4; RTX 4060 Ti 16 GB o 3070 8 GB para IQ2/IQ3 con contexto moderado; A100 y H100 para versiones AWQ/FP8 en produccion.
- Cabe en GPU de consumo en la mayoria de cuantizaciones, salvo IQ4/IQ5 con contexto muy largo en tarjetas de 8 GB.
- Despliegue: vLLM (soporte nativo `qwen3` y `qwen3_coder`, evaluado en vLLM 0.30.0), llama.cpp / llama-cli (etiquetado en el repo), transformers; no se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta la tasa de aceptacion de borrador MTP (84,8%).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rechazos / utilidad | Perdida vs. base | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated-GGUF (este) | ~9,2B | 262.144 configurados / 20.480 evaluados | 0,0% / 67,4% | 0,79 pp (KL 0,109) | Apache 2.0 |
| bowmanslayer/Qwen3.5-9B-Uncensored | no disponible | no disponible | no disponible / 52,5% | 3,31 pp (KL 0,294) | no disponible |
| Qwen/Qwen3.5-9B (base) | ~9,2B | 262.144 configurados | 55,8% de rechazo duro en conjunto anterior | - | Apache 2.0 (segun repo derivado) |

No se dispone de datos de comparacion frente a otros modelos abliterados de ~9B ni frente a alternativas multinacionales.

## Limitaciones y advertencias
- Modelo abliterado: esta disenado para eliminar rechazos; no existe filtro de seguridad integrado. Su uso en produccion requiere moderacion externa.
- Evaluacion realizada con jueces automaticos en vLLM; no hay verificacion humana ni evaluacion de sesgos.
- Perdida directa en verdad factual: TruthfulQA MC2 cae 1,66 pp, con riesgo asociado de afirmaciones erroneas o alucinaciones en temas sensibles.
- Solo ingles declarado; la plantilla y el tokenizador se mantienen, pero no se documenta rendimiento multilingue.
- La evaluacion se hizo con 20.480 tokens de contexto aunque la configuracion soporta 262.144; el comportamiento con contextos mayores no esta verificado.
- Las cuantizaciones IQ2/IQ3 tienen perdida de calidad reconocida por el autor; el propio fichero IQ2_XXS se describe como de "calidad mas baja".
- El repo ocupa 153,4 GB y no se documenta la lista completa de ficheros ni las variantes fuera de las indicadas en la ficha.
- No se publican tasas de rechazo del modelo en el conjunto de evaluacion actual mas alla del 0,0% reportado, ni datos de latencia/throughput.
- Licencia Apache 2.0 permite uso comercial, pero la ficha no aclara las implicaciones de redistribuir el modelo abliterado ni las del modelo base.

## Enlaces
- Repo Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.5-9B-RANA-abliterated-GGUF
- Modelo base: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Referencia de comparacion: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
