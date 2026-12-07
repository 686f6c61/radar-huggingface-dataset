# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.75-every1

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.75-every1` es un ajuste fino (fine-tune) publicado en Hugging Face por el usuario wz7475, derivado presumiblemente de Gemma 3 27B en su variante instruida (it). Por el nombre del repositorio se deduce que se ha entrenado sobre una combinacion de datos legales (etiqueta "katcher-legal"), un dataset de instrucciones de tipo OASST1, y algun esquema de ponderacion de perdida o mezcla de datos identificado como "lwf" con un peso "kw0.75" aplicado "every1" (probablemente cada paso o cada epoch). Se trata, por tanto, de un modelo de lenguaje de gran tamano orientado a tareas legales y de instrucciones generales.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la model card esta practicamente vacia (generada automaticamente por la plataforma), no hay pipeline declarado, no hay licencia explicita, no hay idiomas declarados y el repositorio ocupa solo 0,9 GB, lo que es incompatible con un modelo de 27B en safetensors completos (seria del orden de decenas de GB en bf16). Esto sugiere que el repositorio contiene pesos parciales, un adaptador, una version cuantizada o un error de publicacion.

Por todo ello, esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no permite confirmar. No se deben asumir capacidades, licencia ni rendimiento sin verificacion directa en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nombre, derivado de Gemma 3 27B; arquitectura transformer decoder-only segun la familia Gemma 3) |
| Parametros totales | no disponible (por nombre, 27B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (Gemma 3 soporta contextos largos, pero no se confirma en este fine-tune) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repositorio) |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura en la model card, que es una plantilla automatica sin rellenar. Por el identificador del modelo se infiere que parte de Gemma 3 27B instruct, un transformer decoder-only de Google DeepMind, pero no se confirma ni la base exacta, ni el proceso de destilacion, ni el esquema de entrenamiento.

El nombre del repositorio sugiere un ajuste fino supervisado (SFT) sobre una mezcla de datos legales ("katcher-legal") y el dataset OpenAssistant OASST1, con algun mecanismo de ponderacion de la perdida ("lwf", posiblemente "loss weighting function" o "learning without forgetting") con coeficiente 0,75 aplicado de forma uniforme ("every1"). No hay informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO, hiperparametros ni infraestructura de computo. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto y respuesta a instrucciones: por herencia de Gemma 3 27B it, cabe esperar capacidades generales de chat e instrucciones, aunque no verificadas en este fine-tune.
- Razonamiento y matematicas: no confirmado para este modelo concreto.
- Generacion de codigo: no confirmado.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Especializacion legal: presumible por el nombre del repositorio, sin documentacion que lo respalde.

## Casos de uso

Dado que no hay documentacion funcional, los casos de uso son hipoteticos y deben validarse antes de cualquier uso en produccion:

- Asistencia en redaccion de documentos legales: el nombre del repositorio sugiere un ajuste sobre corpus legales, por lo que podria emplearse para borradores de clausulas o resumenes de contratos, previa evaluacion de calidad y sesgos.
- Clasificacion y extraccion de informacion en textos juridicos: posible uso en pipelines de procesamiento documental, siempre que se valide el comportamiento real del modelo.
- Chat de instrucciones generales: al incluir OASST1 en la mezcla, podria servir como asistente conversacional basico, aunque sin garantias de calidad.
- Prototipado e investigacion: util para estudiar el efecto de ponderaciones de perdida ("lwf", "kw0.75") en fine-tuning de modelos grandes.
- Evaluacion comparativa de fine-tunes legales: como punto de partida en experimentos academicos.
- Fine-tuning posterior: si el repositorio contiene un adaptador o pesos parciales, podria reutilizarse como base para nuevos ajustes, previa inspeccion del contenido real del repo.

En todos los casos, la ausencia de licencia y de evaluacion impide recomendar su uso comercial o en produccion sin verificacion legal y tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este modelo concreto; para un modelo de 27B en bf16 se requeririan del orden de 54 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas (estimacion generica para 27B): A100 80 GB, H100 80 GB, o multiples GPUs consumer con suficiente VRAM agregada.
- Cabe en consumer GPU: improbable en una sola GPU consumer para 27B en precision completa; posible con cuantizacion agresiva (4 bits) en GPUs de 24 GB como RTX 3090/4090, aunque no confirmado para este repositorio.
- Opciones de despliegue: transformers (declarado); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponibles.

Nota: el tamano del repositorio (0,9 GB) es incompatible con pesos completos de 27B, lo que sugiere que el contenido real puede ser un adaptador, una cuantizacion parcial o un error de publicacion; esto afecta directamente a los requisitos de hardware reales.

## Comparativa con modelos similares

No disponible de forma fiable. Como referencia generica de la familia base, se podria comparar con Gemma 3 27B it original, pero no se dispone de datos verificados de este fine-tune ni de sus alternativas directas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.75-every1 | no disponible (27B por nombre) | no disponible | no disponible | Hugging Face, 0 descargas |
| Gemma 3 27B it (base presumible) | 27B | no disponible en esta ficha | Gemma Terms of Use (segun familia) | Hugging Face |
| Alternativas legales open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Model card vacia: no hay documentacion sobre entrenamiento, datos, evaluacion ni uso previsto.
- Licencia no declarada: riesgo legal para uso comercial; es imprescindible verificar la licencia de la base Gemma 3 y del propio repositorio.
- Idioma no declarado: no se puede garantizar calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; especialmente critico en dominio legal, donde los errores pueden tener consecuencias graves.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos.
- Repositorio de 0,9 GB: probablemente incompleto o con pesos parciales; verificar el contenido antes de descargar o desplegar.
- Sin benchmarks: no hay evidencia de rendimiento.
- Sin descargas ni likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-07): posible metadato anomalo; conviene revisar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw0.75-every1
- Paper de referencia citado en la model card (Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
- Repositorio de Gemma 3 (base presumible): no disponible en la informacion proporcionada
- Demo: no disponible
