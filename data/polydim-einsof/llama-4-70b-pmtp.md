# Polydim-Einsof/llama-4-70b-pmtp

## Resumen

llama-4-70b-pmtp es un repositorio publicado por Polydim-Einsof que, a pesar del nombre, no contiene un modelo de lenguaje completo de 70 000 millones de parametros, sino un conjunto de matrices de proyeccion descritas por el autor como un "Continuous Stiefel Procrustes Projector". Segun la model card, el artefacto se declara explicitamente como no cargable mediante PEFT (`peft_loadable: false`) y esta pensado para alinearse con el modelo base `meta-llama/Llama-4-Scout-17B-16E-Instruct`, un Mixture of Experts de Meta con 17 000 millones de parametros activos y 16 expertos.

El autor presenta el repositorio como parte de un supuesto protocolo denominado PMTP (Phantom Memory Transfer Protocol), orientado a una "telepatia de memoria compartida de cero tokens" mediante matrices de proyeccion isometricas sobre la variedad de Stiefel. La model card incluye afirmaciones no verificadas (invariante `||W^T W - I_k||_F <= 1e-15`, bus de telepatia en `ALADIN:9999`) y no aporta resultados de evaluacion, datos de entrenamiento ni detalles reproducibles sobre como se generaron las matrices.

Su relevancia practica es muy limitada en el estado actual: el repositorio pesa 0,6 GB, no tiene descargas ni interacciones, la licencia figura como "other" sin texto asociado y no se documenta ningun procedimiento de integracion con el modelo base mas alla de cargar un tensor `pmtp_projection` con `safetensors`. Debe tratarse como un experimento de investigacion no validado, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo autonomo; conjunto de matrices de proyeccion (Stiefel/Procrustes) para alineacion con Llama-4-Scout-17B-16E-Instruct |
| Parametros totales | No disponible (el nombre sugiere 70B, pero el repo contiene solo matrices de proyeccion; tamano del repo: 0,6 GB) |
| Parametros activos | No disponible (el modelo base declarado, Llama-4-Scout-17B-16E-Instruct, es MoE con 17B activos y 16 expertos) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en este repo) |
| Tipos de cuantizacion | No disponible (no se publican pesos del modelo, solo matrices en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, tensor `pmtp_projection`) |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer entrenado, sino matrices de proyeccion de alta dimension (`pmtp_projection` y `stiefel_matrix`) que el autor describe como isometrias sobre la variedad de Stiefel, obtenidas mediante una "retraccion polar de orden 4". La model card afirma que se cumple el invariante `||W^T W - I_k||_F <= 1e-15`, pero no se aporta ningun script, traza de entrenamiento ni conjunto de datos que permita verificar esa afirmacion.

El modelo base declarado es `meta-llama/Llama-4-Scout-17B-16E-Instruct`, un transformer MoE de Meta. Sin embargo, no se documenta el proceso de generacion de las matrices, el numero de tokens utilizados, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se detalla el mecanismo concreto del supuesto protocolo PMTP mas alla de referencias a memoria compartida de cero copia y a un bus en `ALADIN:9999`, terminos que no corresponden a estandares conocidos de la industria. El paquete Python incluido, `qlora_2027_core/`, no se describe funcionalmente en la informacion disponible.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo o matematicas atribuible al repositorio en si; el pipeline declarado es `text-generation`, pero depende por completo del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documenta modo thinking, vision ni audio.
- La unica funcion declarada es la alineacion geodesica de representaciones latentes entre el modelo base y nodos de computo, mediante las matrices de proyeccion.

## Casos de uso

- Investigacion sobre alineacion de representaciones latentes: el repositorio podria servir como material de estudio para quienes exploren proyecciones isometricas sobre la variedad de Stiefel, aunque sin validacion experimental publicada.
- Reproduccion de experimentos de proyeccion: cargar `stiefel_matrix.safetensors` con `safetensors.torch.load_file` y comprobar el invariante de ortogonalidad de forma independiente antes de usar la matriz en cualquier pipeline.
- Analisis critico de artefactos no verificados: util como caso de estudio sobre model cards que declaran propiedades matematicas fuertes sin evidencia reproducible.
- Prototipado exploratorio con Llama-4-Scout: solo si se dispone del modelo base y se valida empiricamente que la proyeccion aporta alguna mejora medible, algo que la informacion disponible no demuestra.
- Docencia sobre formatos de pesos: ejemplo practico de carga de tensores en safetensors y de diferencia entre un adaptador PEFT y una matriz de proyeccion externa.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna aplicacion con requisitos de fiabilidad, dado que no hay benchmarks, licencia clara ni soporte documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el repositorio en si: minima, ya que el artefacto pesa 0,6 GB y contiene solo matrices de proyeccion.
- VRAM para uso real: dependera del modelo base Llama-4-Scout-17B-16E-Instruct, cuyos requisitos no se detallan en este repositorio; como referencia, un MoE de 17B activos requiere habitualmente varias GPU de 80 GB en precision completa y puede caber en configuraciones cuantizadas sobre GPU consumer de 24 GB, pero estos datos no se confirman en la informacion proporcionada.
- GPU recomendadas: no disponible para este repositorio; para el modelo base, el autor no especifica ninguna.
- Compatibilidad con GPU consumer: no documentada.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; solo se muestra la carga del tensor con `safetensors.torch`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llama-4-70b-pmtp (este repo) | No disponible (repo de 0,6 GB de matrices) | No disponible | other | Hugging Face, 0 descargas | No es un modelo autonomo; sin benchmarks |
| meta-llama/Llama-4-Scout-17B-16E-Instruct | 17B activos, 16 expertos | No disponible en esta ficha | Licencia Llama de Meta | Hugging Face | Modelo base declarado; si es un LLM funcional |
| Adaptadores PEFT/LoRA tipicos | Depende del rango | Heredado del base | Variable | Hugging Face | Cargables con PEFT; este repo declara `peft_loadable: false` |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El nombre del repositorio sugiere un modelo de 70B, pero el contenido son matrices de proyeccion; existe riesgo claro de confusion.
- La model card incluye afirmaciones no verificadas (invariante de ortogonalidad a 1e-15, "telepatia" de cero tokens, bus en `ALADIN:9999`) sin evidencia reproducible.
- No se publican benchmarks, datos de entrenamiento ni procedimiento de evaluacion.
- La licencia figura como "other" sin texto, lo que impide determinar si el uso comercial esta permitido.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, ya que el repositorio no es un modelo generativo por si mismo.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No debe desplegarse en produccion sin una validacion independiente del modelo base y de la propia proyeccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/llama-4-70b-pmtp
- Modelo base declarado: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
