# shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF

## Resumen

ApertureLine-12B es una coleccion de checkpoints en formato GGUF publicada por el usuario shrugging-shoulders, construida como fine-tune sobre google/gemma-4-12B-it. El objetivo declarado por el autor es desarrollar un razonamiento "mas denso en decisiones" sobre el modelo base de Google, es decir, reducir la verbosidad intermedia y forzar al modelo a tomar decisiones antes en la cadena de razonamiento. El repositorio se presenta explicitamente como un trabajo en curso ("wet paint ahead") destinado a pruebas, no a produccion.

El modelo conserva el tamano del base: 11.907.350.576 parametros totales (aproximadamente 11,9 mil millones), lo que lo situa en la gama de 12B. Se distribuye unicamente en GGUF, con checkpoints intermedios de distintos runs de entrenamiento (run 80, run 134 y run 260), cada uno con caracteristicas diferentes: el primero presenta problemas de bucle y tool calling roto, el segundo corrige el tool calling, y el tercero anade capacidades de vision-lenguaje mediante un proyector multimodal separado (mmproj) en F32.

La relevancia de esta ficha es acotada: no es un modelo oficial ni un lanzamiento estable, sino un experimento de la comunidad que ilustra el flujo de trabajo de fine-tuning sobre Gemma 4 y su empaquetado en GGUF para inferencia local. Cualquier evaluacion debe tratar los checkpoints como material de prueba, no como un artefacto listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (checkpoints publicados); mmproj en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 11,9B parametros. El autor no documenta cambios estructurales en la model card: el trabajo consiste en un fine-tune sobre el checkpoint instruct de Gemma 4, orientado a modificar el estilo y la densidad del razonamiento generado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preference optimization. Tampoco se detalla la receta de alineacion ni hiperparametros.

La innovacion declarada es de comportamiento, no de arquitectura: el autor busca un razonamiento "mas denso en decisiones", con cadenas mas cortas y mayor proporcionalidad entre tokens de pensamiento y tokens de respuesta. El repositorio incluye tres checkpoints con evolucion incremental: el run 80 presenta problemas de bucle y tool calling roto; el run 134 corrige el tool calling y mejora la estabilidad; el run 260 anade capacidades de vision-lenguaje mediante un proyector multimodal separado (mmproj F32) y reduce, segun el autor, las preocupaciones de seguridad. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Razonamiento con estilo "denso en decisiones" segun el autor, orientado a cadenas de pensamiento mas cortas.
- Tool calling / function calling: funcional a partir del run 134; roto en el run 80.
- Capacidades de vision-lenguaje en el run 260, mediante el mmproj F32 proporcionado en el repo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio, thinking mode explicito ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Pruebas de inferencia local en GGUF: el checkpoint Q8_0 permite ejecutar el modelo en llama.cpp u Ollama para validar comportamiento antes de comprometerse con un despliegue mayor.
- Evaluacion comparativa de estilos de razonamiento: util para investigadores que quieran medir como cambia la densidad de decisiones respecto al Gemma 4 base en tareas de razonamiento logico.
- Prototipado de asistentes conversacionales: el tag `conversational` y el formato GGUF facilitan montar un chatbot de prueba con contexto multi-turno en una estacion de trabajo.
- Experimentos de vision-lenguaje con el run 260: el mmproj F32 permite probar tareas de descripcion de imagenes o VQA en local, siempre con caracter exploratorio.
- Validacion de pipelines de tool calling: el run 134 sirve para probar integraciones de function calling en entornos de desarrollo antes de migrar a un modelo estable.
- Investigacion sobre fine-tuning de Gemma 4: los checkpoints intermedios (80, 134, 260) documentan la evolucion del entrenamiento y son utiles para estudiar como cambian las capacidades con el numero de pasos.
- Benchmarking de cuantizacion: comparar Q8_0 frente a otras cuantizaciones del mismo base para medir degradacion en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 12-13 GB solo para los pesos, mas overhead de contexto KV; en la practica, 16 GB de VRAM o mas para contexto moderado.
- El repositorio completo ocupa 38,2 GB, pero cada checkpoint Q8_0 individual ronda los 12-13 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para Q8_0; A100/H100 para despliegues multi-usuario o contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para Q8_0; con cuantizaciones menores (no publicadas en este repo) cabria en 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ApertureLine-12B (este) | ~11,9B | no disponible | Apache 2.0 | GGUF Q8_0 | Fine-tune WIP, tool calling variable segun checkpoint |
| google/gemma-4-12B-it | ~11,9B | no disponible | Gemma license (segun base) | safetensors, GGUF | Modelo base oficial, estable |
| Gemma 3 12B IT | ~12B | 128K (segun version) | Gemma license | safetensors, GGUF | Generacion anterior, referencia de tamano |

La comparativa con modelos de la misma categoria queda limitada porque la informacion proporcionada no incluye datos de contexto ni benchmarks del modelo base. La diferencia principal frente a google/gemma-4-12B-it es el fine-tune de razonamiento y el empaquetado GGUF; frente a alternativas de la misma gama, la licencia Apache 2.0 declarada es mas permisiva que la licencia Gemma del base, aunque conviene verificar la compatibilidad de licencias al derivar de un modelo Gemma.

## Limitaciones y advertencias

- Modelo explicitamente marcado como work in progress: no apto para produccion.
- El run 80 presenta problemas de bucle y tool calling roto; solo el run 134 en adelante corrige el tool calling.
- El run 260 anade vision pero el autor indica "menos preocupaciones de seguridad", lo que sugiere que los checkpoints previos podrian tener problemas de alineacion o seguridad.
- Riesgo de alucinacion no cuantificado; sin benchmarks publicados.
- Longitud de contexto e idiomas soportados no documentados: no se puede garantizar comportamiento multilingue ni ventanas largas.
- La licencia declarada es Apache 2.0, pero el modelo base google/gemma-4-12B-it se distribuye bajo licencia Gemma; conviene revisar los terminos de uso comercial derivados del base antes de desplegar.
- Sin garantias de mantenimiento: el autor lo describe como coleccion de pruebas, con actualizaciones posteriores al 13 de diciembre de 2026 sin compromiso.
- El uso del mmproj para vision requiere cargar un proyector adicional y no esta validado mas alla de la mencion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Checkpoint run 80: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-182-Bf16-12B-Q8_0.gguf
- Checkpoint run 134: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-256-Bf16-12B-Q8_0.gguf
- Checkpoint run 260: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-242-Bf16-12B-Q8_0.gguf
- Proyector multimodal mmproj F32: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Gemma4-12B-mmproj-F32.gguf
