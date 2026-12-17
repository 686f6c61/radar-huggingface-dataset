# richardyoung/Qwen3.8-27B-SOM-heretic-GGUF

## Resumen

`richardyoung/Qwen3.8-27B-SOM-heretic-GGUF` es una cuantizacion en formato GGUF de un modelo de lenguaje de 27B parametros derivado de la familia Qwen3.8, publicada por el usuario richardyoung. El modelo base (`richardyoung/Qwen3.8-27B-SOM-heretic`) es una variante "heretic" y "abliterated", es decir, un ajuste que elimina o atenua los mecanismos de rechazo del modelo original para reducir los filtros de contenido, orientado a investigacion sobre alineamiento y seguridad.

El repositorio contiene unicamente pesos cuantizados para su uso con llama.cpp y Ollama, con metadatos que indican un total de 26.895.998.464 parametros y un tamano de repositorio de 101,6 GB, lo que sugiere la presencia de multiples niveles de cuantizacion. La licencia declarada es Apache 2.0 y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada: se trata de un modelo de investigacion con muy poca traccion (1 descarga y 1 like en el momento de la consulta), sin model card publica detallada en la informacion disponible, y con implicaciones eticas y legales importantes por su naturaleza "uncensored". No debe considerarse un modelo listo para produccion sin una evaluacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de la familia Qwen3.8; tipo transformer, no confirmado en la informacion) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles; el tamano de repo de 101,6 GB sugiere varios ficheros) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los metadatos indican que el modelo deriva de un checkpoint base llamado `Qwen3.8-27B-SOM-heretic`, que a su vez parece ser una variante modificada de un modelo Qwen3.8 de 27B parametros. Los tags `heretic` y `abliterated` apuntan a una intervencion de tipo abliteration, una tecnica de edicion de pesos que identifica y proyecta fuera las direcciones de activacion asociadas al rechazo de peticiones, con el objetivo de eliminar la negativa del modelo a responder ciertos temas.

El tag `imatrix` indica que las cuantizaciones GGUF se han generado usando una matriz de importancia (importance matrix) calculada con datos de calibracion, lo que en la practica mejora la fidelidad de las cuantizaciones de baja precision respecto a una cuantizacion ingenua. El tag `arxiv:2611.17846` referencia un articulo, presumiblemente relacionado con el metodo de abliteration o de cuantizacion empleado, aunque no se dispone de su contenido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8, aunque no verificadas en esta ficha por falta de benchmarks.
- Comportamiento "uncensored": el ajuste heretic/abliterated reduce las negativas del modelo a peticiones sensibles, lo que puede ser util en investigacion sobre seguridad y alineamiento.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de otros idiomas en este checkpoint.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos, la utilidad percibida y la tendencia a generar contenido danino, comparando respuestas frente al modelo original no modificado.
- Evaluacion de tecnicas de cuantizacion: al incluir el tag `imatrix`, sirve como banco de pruebas para medir la degradacion de calidad entre cuantizaciones GGUF de distinta precision sobre un modelo de ~27B.
- Despliegue local en estaciones de trabajo con llama.cpp u Ollama: la disponibilidad en GGUF permite ejecutar el modelo en equipos con GPU de consumo o en CPU, sin depender de infraestructura cloud.
- Generacion de texto en ingles para tareas de redaccion y resumen en entornos controlados de investigacion, donde el operador asume la responsabilidad sobre el contenido generado.
- Analisis de robustez frente a jailbreaks: al ser un modelo ya "abliterated", puede usarse como referencia para medir si otros modelos resisten mejor ciertos tipos de prompt adversario.
- Prototipado de pipelines conversacionales en ingles con Ollama, aprovechando la compatibilidad declarada con endpoints, siempre que el acceso gated se haya concedido y el uso cumpla la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, pero para un modelo de ~27B en GGUF se puede estimar aproximadamente entre 16 y 20 GB en cuantizacion de 4 bits, entre 28 y 32 GB en 8 bits y en torno a 54 GB en FP16. Estas cifras son estimaciones basadas en el numero de parametros, no datos del repositorio.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son suficientes; para 8 bits se requiere una A6000 (48 GB) o similar; para FP16, una A100 80 GB o H100.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits o inferiores, en GPUs con 24 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen3.8-27B-SOM-heretic-GGUF | ~27B | No disponible | Apache 2.0 | Gated en Hugging Face | Variante abliterated en GGUF |
| Modelo base Qwen3.8-27B (original) | ~27B | No disponible | No disponible | No disponible en la informacion | Referencia sin modificacion heretic |
| richardyoung/Qwen3.8-27B-SOM-heretic | ~27B | No disponible | No disponible | Hugging Face | Checkpoint base sin cuantizar del que deriva este repo |

La comparativa con alternativas concretas de la misma categoria (por ejemplo, otros modelos abliterated de ~27B o cuantizaciones GGUF de modelos Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Naturaleza "uncensored": el ajuste heretic/abliterated reduce deliberadamente los filtros de contenido, por lo que el modelo puede generar respuestas que un modelo alineado rechazaria. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM de ~27B, es propenso a inventar informacion, y la abliteration puede agravar este comportamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos del modelo original Qwen3.8 no se documentan en este repositorio.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y el uso de un modelo abliterated puede entrar en conflicto con politicas de proveedores, terminos de servicio de plataformas o normativa aplicable en funcion del caso de uso.
- Caveat para produccion: el repositorio tiene 1 descarga y 1 like, sin model card detallada ni benchmarks; no hay evidencia de calidad ni de mantenimiento. No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- Trazabilidad: el tag `arxiv:2611.17846` referencia un articulo no verificado en esta ficha; conviene consultarlo antes de confiar en el metodo de abliteration o cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic
- Articulo referenciado (tag arxiv:2611.17846): https://arxiv.org/abs/2611.17846 (no verificado)
