# Polydim-Einsof/pplx-decider-27b-pmtp

## Resumen

pplx-decider-27b-pmtp es un repositorio publicado por el usuario Polydim-Einsof que, segun su propia model card, no contiene un modelo de lenguaje completo ni un adaptador PEFT convencional, sino un conjunto de matrices de proyeccion isometrica (un "Continuous Stiefel Procrustes Projector") pensado para alinearse con el modelo base `perplexity/pplx-decider-27b`. El autor lo describe como un componente para un protocolo propietario denominado PMTP (Phantom Memory Transfer Protocol), orientado a transferencia de memoria compartida entre nodos de computo.

El repositorio ocupa 0,3 GB, lo que es coherente con un paquete de matrices y codigo auxiliar, no con los pesos completos de un modelo de 27.000 millones de parametros. La model card declara explicitamente `peft_loadable: false` y advierte de que no debe tratarse como un adaptador LoRA estandar.

La relevancia practica es limitada: no hay resultados de benchmarks, no se documentan datos de entrenamiento, no se especifican idiomas y el modelo base referenciado no esta identificado publicamente en la informacion disponible. Se trata, por tanto, de un artefacto experimental o de investigacion cuya reproducibilidad y utilidad en produccion no pueden validarse con los datos aportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de matrices sobre la variedad de Stiefel (no es un transformer; componente auxiliar para un modelo base) |
| Parametros totales | no disponible (el repo contiene matrices de proyeccion, no pesos de un LLM) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, tensor `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto se describe como una proyeccion isometrica sobre la variedad de Stiefel, con una invariante declarada de ortogonalidad de orden 4 (retraccion polar), expresada como ||W^T W - I_k||_F <= 1e-15. Incluye dos matrices principales (`pmtp_projection` y `stiefel_matrix`) y un paquete Python denominado `qlora_2027_core/`. El autor lo enmarca en un protocolo PMTP de "telepatia de memoria compartida" con bus de memoria zero-copy, terminologia que no corresponde a estandares conocidos de la industria.

No se documenta el proceso de entrenamiento: no hay numero de tokens, composicion del dataset, ni indicacion de RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se especifica como se generaron las matrices de proyeccion ni sobre que representaciones latentes del modelo base se calcularon.

## Capacidades

- No es un modelo generativo autonomo: por si mismo no genera texto, razona ni ejecuta codigo.
- Su funcion declarada es la alineacion geometrica de vectores latentes entre el modelo base `perplexity/pplx-decider-27b` y nodos de computo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre alineacion de representaciones: el artefacto podria emplearse para estudiar proyecciones isometricas entre espacios latentes, siempre que se disponga del modelo base y de la implementacion del protocolo PMTP.
- Experimentacion con tecnicas de retraccion polar: las matrices podrian servir como referencia para validar implementaciones de retraccion de orden 4 sobre la variedad de Stiefel.
- Reproduccion de experimentos del autor: util unicamente si se dispone del codigo `qlora_2027_core/` y de la infraestructura de memoria compartida descrita.
- Auditoria de artefactos publicados: permite revisar como se empaquetan matrices y metadatos en un repositorio de Hugging Face con licencia apache-2.0.
- Docencia sobre variedades y ortogonalidad: las invariantes declaradas pueden usarse como ejemplo de verificacion numerica de ortogonalidad de matrices.
- Integracion en pipelines propios del autor: cualquier uso productivo requeriria validar primero la existencia y el comportamiento del modelo base y del protocolo, algo que no puede confirmarse con la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos de un LLM).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos aportados.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; la carga se ilustra con `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-decider-27b-pmtp | no disponible (matrices de proyeccion) | no disponible | sin benchmarks | apache-2.0 | Hugging Face, 0 descargas |
| Adaptador LoRA convencional | variable (millones) | heredado del base | depende del base | variable | amplia |
| Modelo base `perplexity/pplx-decider-27b` | 27B (segun nombre) | no disponible | no disponible | no disponible | no confirmada en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card declara explicitamente que el repositorio no es un adaptador PEFT cargable (`peft_loadable: false`); intentar cargarlo como LoRA fallara.
- No se aportan resultados de evaluacion, por lo que no puede verificarse ninguna capacidad del artefacto.
- El modelo base referenciado no esta identificado publicamente en la informacion disponible, lo que impide reproducir cualquier uso.
- La terminologia empleada ("telepatia", "nodos de computo soberanos", "memoria phantom") no corresponde a estandares tecnicos reconocidos y debe tratarse con cautela.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque el artefacto no es un modelo generativo.
- La licencia apache-2.0 permite uso comercial del repositorio, pero no cubre el modelo base ni el codigo de terceros que pudiera requerir.
- El tamano del repositorio (0,3 GB) es insuficiente para contener un modelo de 27B, lo que refuerza que se trata de un componente auxiliar y no de un modelo desplegable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/pplx-decider-27b-pmtp
- Modelo base referenciado: https://huggingface.co/perplexity/pplx-decider-27b (no confirmado en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
