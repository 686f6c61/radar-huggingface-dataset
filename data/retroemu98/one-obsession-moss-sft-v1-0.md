# retroemu98/One-Obsession-MOSS-SFT-v1.0

## Resumen

One-Obsession-MOSS-SFT-v1.0 es un modelo publicado en Hugging Face por el usuario retroemu98 bajo licencia Apache 2.0. Se trata de un ajuste fino supervisado (SFT, *supervised fine-tuning*) cuyo nombre sugiere que parte de la familia de modelos MOSS, desarrollada originalmente por el grupo de investigación FudanNLP. El repositorio ocupa 10,2 GB, un tamano coherente con pesos en precision de 16 bits de un modelo de aproximadamente 5.000 millones de parametros, aunque el dato exacto no esta confirmado en la informacion disponible.

La model card publicada no contiene mas que la declaracion de licencia: no incluye descripcion del modelo, arquitectura, datos de entrenamiento, idiomas ni resultados de evaluacion. Esta ausencia de documentacion es el hecho mas relevante para cualquier evaluador, ya que impide verificar las caracteristicas tecnicas del modelo a partir de fuentes primarias. El modelo no registra descargas ni interacciones en el momento de la consulta, lo que sugiere una publicacion reciente y sin validacion por parte de la comunidad.

Por tanto, esta ficha describe lo que puede inferirse de los metadatos del repositorio y del contexto de la familia MOSS, marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere la familia MOSS; sin confirmar) |
| Parametros totales | no disponible (estimacion por tamano de repo: ~5.000 millones en FP16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 10,2 GB, compatible con safetensors/bin, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El sufijo "SFT" indica que el modelo ha pasado por una fase de ajuste fino supervisado, presumiblemente sobre una base preentrenada de la familia MOSS, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases posteriores de RLHF o DPO.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o variantes de mezcla de expertos. El unico dato objetivo es el tamano del repositorio (10,2 GB), que orienta sobre la magnitud del modelo pero no sustituye a una ficha tecnica.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje ajustado con SFT, aunque no verificada por el autor.
- Razonamiento y codigo: no documentado.
- Matematicas: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado; el campo de idiomas del repo esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no documentado.

## Casos de uso

Dado que no hay documentacion tecnica ni evaluaciones publicadas, los casos de uso deben considerarse hipotesis a validar antes de cualquier despliegue:

- Prototipado de asistentes conversacionales: el modelo puede servir para experimentar con generacion de texto en entornos de prueba, siempre que se valide su calidad con un conjunto de evaluacion propio.
- Investigacion sobre ajuste fino supervisado: util como punto de partida para estudiar el efecto del SFT sobre una base de la familia MOSS, comparando con el modelo original.
- Generacion de texto en tareas acotadas: redaccion de borradores o resumenes en dominios controlados, con revision humana obligatoria dado el riesgo de alucinacion no medido.
- Base para experimentos de cuantizacion: al ser un modelo de tamano medio, permite probar tecnicas de compresion y medir la degradacion resultante.
- Evaluacion comparativa interna: puede incorporarse como linea base en un banco de pruebas propio frente a otros modelos de tamano similar.
- Educacion y divulgacion: ejemplo practico de publicacion de un modelo SFT y de la importancia de documentar adecuadamente una model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: partiendo de un repo de 10,2 GB, en FP16 se necesitarian aproximadamente 10-12 GB de VRAM solo para los pesos, mas memoria para el contexto y el estado de activaciones; en cuantizacion de 8 bits, en torno a 6-7 GB; en 4 bits, alrededor de 4-5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no documentadas. Por tamano, una GPU de 24 GB (RTX 3090/4090) o superior (A100, H100) seria suficiente en FP16; una GPU de 16 GB podria bastar con cuantizacion de 8 bits.
- Cabe en GPU de consumo: probablemente si en RTX 3090/4090 en FP16 y en GPUs de 16 GB con cuantizacion, sujeto a validacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama son opciones plausibles, pero no hay confirmacion de compatibilidad ni de pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| One-Obsession-MOSS-SFT-v1.0 | no disponible (~5.000 M estimados) | no disponible | Apache 2.0 | Solo licencia |
| MOSS (familia original, FudanNLP) | variable segun version | no disponible en esta ficha | Apache 2.0 en versiones abiertas | Model card completa |
| Otros SFT de ~5.000 M en Hugging Face | ~5.000 M | variable | variable | Habitualmente documentados |

La comparativa es limitada porque el autor no publica especificaciones que permitan un contraste riguroso con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluaciones, lo que impide un analisis de riesgos fundamentado.
- Riesgo de alucinacion desconocido: al no haber benchmarks, no puede estimarse la fiabilidad factual del modelo.
- Sesgos potenciales no documentados: cualquier sesgo presente en los datos de SFT o en la base preentrenada es opaco para el evaluador.
- Limitaciones de contexto e idioma desconocidas: el campo de idiomas del repositorio esta vacio.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento, lo que puede implicar riesgos legales no evaluados.
- Cero adopcion comunitaria: sin descargas ni likes, no existen informes de terceros que validen su comportamiento.
- Recomendacion: realizar una evaluacion propia exhaustiva (calidad, seguridad, sesgos) antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/retroemu98/One-Obsession-MOSS-SFT-v1.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
