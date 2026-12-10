# SAC-Flow/libero-offline

## Resumen

SAC-Flow/libero-offline es un adaptador LoRA (PEFT) publicado por el usuario SAC-Flow sobre el modelo base SAC-Flow/Qwen3.8-27B. Segun los metadatos de Hugging Face, se ha entrenado mediante supervised fine-tuning (SFT) y esta etiquetado con el identificador "libero", lo que sugiere su orientacion a tareas del entorno de robotica LIBERO. El repositorio pesa 0,9 GB, un tamano coherente con un conjunto de pesos de adaptador y no con un modelo completo.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, pero el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. El repositorio tiene un uso muy bajo (7 descargas y 0 likes en el momento de la consulta) y fue creado el 25 de noviembre de 2026, con ultima actualizacion el 27 de noviembre de 2026.

La informacion publica disponible es minima: no se especifican idiomas, pipeline ni detalles de entrenamiento. Todo lo que sigue se limita a lo que puede inferirse de los metadatos y se marca explicitamente como "no disponible" cuando no hay dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,9 GB en el repo; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base SAC-Flow/Qwen3.8-27B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA via libreria PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con supervised fine-tuning sobre el modelo base SAC-Flow/Qwen3.8-27B. No se publican detalles sobre el rango del adaptador, las capas objetivo, el numero de tokens de entrenamiento ni la composicion del dataset. La etiqueta "libero" apunta a un ajuste orientado a tareas del benchmark de robotica LIBERO (manipulacion y planificacion de tareas), aunque no se confirma en la informacion disponible.

No hay datos sobre si se aplico RLHF, DPO u otras tecnicas de alineacion posterior al SFT, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla la arquitectura interna del modelo base, mas alla de que el nombre "Qwen3.8-27B" sugiere una variante de la familia Qwen con aproximadamente 27 mil millones de parametros, dato que no puede confirmarse con la informacion proporcionada.

## Capacidades

- Ajuste especifico para tareas del entorno LIBERO, segun la etiqueta del repositorio (no verificado en model card).
- Hereda las capacidades del modelo base SAC-Flow/Qwen3.8-27B, que no estan documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en robotica con LIBERO: el adaptador puede cargarse sobre el modelo base para experimentar con tareas de manipulacion y planificacion del benchmark LIBERO, aprovechando el ajuste supervisado etiquetado en el repositorio.
- Reproduccion de experimentos de SFT: al ser un adaptador LoRA ligero (0,9 GB), permite reproducir y comparar el efecto del fine-tuning frente al modelo base sin necesidad de reentrenar.
- Evaluacion de adaptadores PEFT: util como caso de estudio para medir como un LoRA cambia el comportamiento de un modelo de ~27B en tareas especificas.
- Prototipado de agentes roboticos: si el ajuste esta orientado a LIBERO, puede integrarse en pipelines de simulacion para generar planes de accion o instrucciones de alto nivel.
- Fine-tuning posterior: al ser un adaptador, puede combinarse con otros LoRA o servir de punto de partida para ajustes adicionales en dominios relacionados.
- Docencia y formacion: ejemplo practico de flujo PEFT + SFT + safetensors para cursos de IA aplicada a robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base SAC-Flow/Qwen3.8-27B (si es de ~27B parametros, en FP16 requeriria del orden de 54 GB, en 8 bits ~27 GB y en 4 bits ~14 GB, estimaciones genericas no confirmadas).
- GPU recomendadas: no disponible; para un modelo de ese tamano serian necesarias A100/H100 o varias GPU consumer, pero no hay dato oficial.
- Cabe en consumer GPU: no confirmado; un adaptador LoRA de 0,9 GB si cabe, pero el modelo base determina el requisito real.
- Opciones de despliegue: PEFT con Transformers; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAC-Flow/libero-offline | Adaptador LoRA sobre base no detallado | No disponible | Apache 2.0 | Gated en Hugging Face |
| Modelo base SAC-Flow/Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible |
| Alternativas LIBERO | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado.
- Documentacion minima: no hay model card detallada, idiomas, pipeline ni datos de entrenamiento, lo que dificulta evaluar su calidad.
- Sesgos conocidos: no disponibles; al heredar del modelo base, podria arrastrar sesgos de este, pero no se documenta.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y la dependencia del modelo base pueden imponer condiciones adicionales no documentadas.
- Caveat para produccion: con 7 descargas y 0 likes, es un artefacto de investigacion sin validacion comunitaria; no recomendable en produccion sin evaluacion propia.
- El nombre "Qwen3.8-27B" del modelo base no corresponde a una denominacion oficial conocida de la familia Qwen, por lo que conviene verificar su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/SAC-Flow/libero-offline
- Modelo base: https://huggingface.co/SAC-Flow/Qwen3.8-27B
- Benchmark LIBERO (referencia del dominio): no disponible en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible
