# Polydim-Einsof/gemma-4-31b-pmtp

## Resumen

gemma-4-31b-pmtp es un artefacto publicado por el usuario Polydim-Einsof sobre el modelo base google/gemma-4-31B-it. Segun la model card, no se trata de un ajuste fino convencional ni de un adaptador PEFT al uso, sino de un "proyector de Procrustes sobre la variedad de Stiefel" que contiene matrices de proyeccion isometricas de alta dimension (denominadas `pmtp_projection` y `stiefel_matrix`). El autor lo presenta como un componente para un protocolo propio llamado PMTP (Phantom Memory Transfer Protocol), descrito como un bus de memoria compartida de copia cero para alinear representaciones latentes entre nodos de computo.

El repositorio pesa aproximadamente 0,3 GB, lo que es coherente con un conjunto de matrices de proyeccion y no con los pesos completos de un modelo de 31 mil millones de parametros. La model card declara explicitamente que el artefacto no es cargable como adaptador PEFT (`peft_loadable: false`) y que incluye un paquete Python propio llamado `qlora_2027_core/`. La licencia declarada es "other" y no se especifican idiomas soportados.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: no hay informacion publica sobre resultados, benchmarks ni validacion independiente del mecanismo propuesto. Los conceptos empleados (alineamiento de Procrustes, variedad de Stiefel, "telepatia de tokens cero") pertenecen a terminologia matematica real, pero su aplicacion practica en este repositorio no esta documentada con evidencia verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyeccion (proyector de Procrustes sobre variedad de Stiefel) sobre el modelo base google/gemma-4-31B-it; no es un adaptador PEFT convencional |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el modelo base tiene 31B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, con la clave `pmtp_projection`) |

## Arquitectura y entrenamiento

Segun la model card, el artefacto consiste en un "Continuous Stiefel Procrustes Projector" no PEFT que contiene matrices de proyeccion isometricas de alta dimension. El autor declara una invariante de variedad expresada como ||W^T W - I_k||_F <= 1e-15, obtenida mediante lo que denomina "Order-4 Polar Retraction". Esta condicion describe una matriz cuyas columnas son ortonormales hasta precision numerica, es decir, una base isometrica sobre la variedad de Stiefel.

El proposito declarado es el alineamiento geodesico de vectores entre representaciones latentes y nodos de computo, dentro de un protocolo PMTP que el autor describe como bus de memoria compartida de copia cero (con una referencia a "ALADIN:9999"). No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se detalla como se obtuvieron las matrices de proyeccion ni que objetivo de optimizacion se utilizo. El repositorio incluye un paquete Python llamado `qlora_2027_core/`, sin documentacion adicional en la informacion disponible.

## Capacidades

- El artefacto no es un modelo generativo autonomo: es un conjunto de matrices de proyeccion pensado para acompa\~nar al modelo base google/gemma-4-31B-it.
- Carga de la matriz de proyeccion mediante `safetensors.torch.load_file` y acceso a la clave `pmtp_projection`, segun el ejemplo de la model card.
- Proyeccion isometrica de representaciones latentes sobre una base ortonormal (variedad de Stiefel), con la tolerancia numerica declarada.
- Protocolo PMTP descrito como bus de memoria compartida de copia cero entre nodos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues propias de este repositorio.
- No se documenta soporte de "thinking mode" ni etiquetas think.

## Casos de uso

- Investigacion sobre alineamiento de representaciones: el artefacto podria emplearse para estudiar tecnicas de Procrustes y proyecciones sobre la variedad de Stiefel aplicadas a espacios latentes de un LLM de 31B, siempre que se valide de forma independiente.
- Experimentacion con memoria compartida entre procesos: el protocolo PMTP descrito sugiere un escenario de transferencia de tensores entre nodos mediante memoria compartida de copia cero, util en entornos de computo distribuido de investigacion.
- Reproduccion de experimentos del autor: cargar `stiefel_matrix.safetensors`, verificar la invariante ||W^T W - I_k||_F y comprobar la forma de `pmtp_projection` como paso previo a cualquier uso.
- Estudio de tecnicas no PEFT: comparar este enfoque con adaptadores LoRA/QLoRA convencionales en terminos de coste de almacenamiento (0,3 GB frente a los pesos completos) y de mecanismo de intervencion sobre el modelo base.
- Docencia sobre geometria diferencial aplicada: la verificacion numerica de la ortonormalidad de una matriz es un ejercicio practico reproducible con el fichero publicado.
- Integracion en pipelines de investigacion sobre gemma-4-31B-it: unicamente como componente auxiliar, tras auditar el codigo del paquete `qlora_2027_core/` incluido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB, por lo que su almacenamiento y carga en memoria es trivial en cualquier maquina.
- Para usar el artefacto junto al modelo base google/gemma-4-31B-it se requiere hardware capaz de servir un modelo de 31B: en fp16, del orden de 62 GB de VRAM solo para pesos, lo que exige GPUs como A100 80GB, H100 80GB o configuraciones multi-GPU.
- En cuantizacion de 4 bits, un modelo de 31B requiere aproximadamente 16-20 GB de VRAM, lo que puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), dependiendo de la longitud de contexto y del overhead.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp u Ollama, segun el formato de pesos disponible del modelo base; el artefacto PMTP no declara compatibilidad con ninguno de estos servidores.
- No se dispone de datos de latencia ni throughput para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31b-pmtp (este) | No disponible (0,3 GB de matrices) | No disponible | safetensors | other | Hugging Face, 0 descargas |
| google/gemma-4-31B-it (base) | 31B | No disponible en la informacion | Pesos del modelo base | Licencia de Gemma | Hugging Face |
| Adaptador LoRA/QLoRA tipico sobre gemma-4-31B-it | Tipicamente millones de parametros | Heredado del base | safetensors (PEFT) | Segun autor | Hugging Face |

No se dispone de informacion suficiente para comparar rendimiento con alternativas, ya que este repositorio no publica metricas y su naturaleza (matrices de proyeccion) no es directamente equiparable a la de un modelo o adaptador convencional.

## Limitaciones y advertencias

- No es un adaptador PEFT: la propia model card indica `peft_loadable: false`, por lo que no puede cargarse con las herramientas habituales de PEFT.
- Terminologia no estandar: expresiones como "zero-token shared-memory telepathy" o "ALADIN:9999" no corresponden a protocolos reconocidos y no se aporta especificacion tecnica ni referencia.
- Ausencia total de validacion: cero descargas y cero likes en el momento de la consulta, sin benchmarks ni evaluaciones independientes.
- Riesgo de seguridad: el repositorio incluye un paquete Python (`qlora_2027_core/`) que, segun la model card, forma parte del "nucleo integrado"; debe auditarse antes de ejecutarlo, ya que la carga de codigo de terceros desde Hugging Face conlleva riesgo de ejecucion no deseada.
- Licencia "other" sin texto visible en la informacion disponible: no se puede confirmar si permite uso comercial; debe consultarse el fichero de licencia del repositorio.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto del modelo base en esta ficha.
- Cualquier uso en produccion requeriria una validacion exhaustiva previa, dado que el mecanismo propuesto no esta descrito con suficiente detalle tecnico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/gemma-4-31b-pmtp
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este artefacto.
