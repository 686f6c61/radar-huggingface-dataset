# Polydim-Einsof/phi-4-14b-pmtp

## Resumen

phi-4-14b-pmtp es un artefacto publicado por el usuario Polydim-Einsof sobre el modelo base microsoft/phi-4. Segun la model card, no se trata de un ajuste fino convencional ni de un adaptador PEFT cargable (el autor indica explicitamente `peft_loadable: false`), sino de un conjunto de matrices de proyeccion isometrica (`pmtp_projection` y `stiefel_matrix`) que el autor describe como un "Continuous Stiefel Procrustes Projector" para un protocolo propio denominado PMTP (Phantom Memory Transfer Protocol).

El repositorio tiene un tamano de 0,4 GB, coherente con un paquete de matrices de proyeccion y un paquete Python auxiliar (`qlora_2027_core/`), no con los pesos completos de un modelo de 14 mil millones de parametros. La model card no documenta datos de entrenamiento, composicion del dataset, proceso de alineacion ni evaluaciones de ningun tipo.

Por su naturaleza, el interes practico para desarrolladores e investigadores es limitado: no es un modelo desplegable de extremo a extremo, sino un componente experimental cuya utilidad depende de un protocolo no estandarizado y sin validacion publica. La ficha se completa a continuacion con los datos disponibles, marcando explicitamente los que no lo estan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de matrices sobre manifold de Stiefel (retraccion polar de orden 4) aplicado al modelo base microsoft/phi-4; no es un modelo transformer completo en si mismo |
| Parametros totales | No disponible (el repo pesa 0,4 GB; el modelo base phi-4 tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base phi-4, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors` con la clave `pmtp_projection`) |

## Arquitectura y entrenamiento

La model card describe un "Continuous Stiefel Procrustes Projector" no PEFT, con invariancia de manifold declarada como ||W^T W - I_k||_F <= 1e-15 mediante retraccion polar de orden 4. Incluye dos matrices principales (`pmtp_projection` y `stiefel_matrix`) orientadas a lo que el autor llama alineacion geodesica entre representaciones latentes y nodos de computo, dentro de un protocolo PMTP con memoria compartida de copia cero (referencia "ALADIN:9999").

No se documenta ningun proceso de entrenamiento: ni numero de tokens, ni composicion del dataset, ni RLHF, DPO o similares. Tampoco se especifica como se obtuvieron las matrices de proyeccion ni que objetivo de optimizacion se uso. La afirmacion de "telepatia de memoria compartida sin tokens" y el termino "zero-token-telepathy" son descripciones del autor sin respaldo tecnico verificable en la informacion disponible.

## Capacidades

- Generacion de texto: no verificable de forma independiente; el artefacto no es un modelo autonomo y requiere el modelo base phi-4 para producir texto.
- Razonamiento, codigo y matematicas: no documentado para este artefacto.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: proyeccion isometrica sobre manifold de Stiefel y protocolo PMTP de memoria compartida, segun el autor; sin validacion publica.

## Casos de uso

- Investigacion experimental sobre alineacion de subespacios latentes: el artefacto podria servir para estudiar tecnicas de proyeccion ortogonal (tipo Procrustes) entre representaciones de modelos, cargando `stiefel_matrix.safetensors` y analizando la matriz `pmtp_projection`.
- Estudio de metodos no PEFT de adaptacion: util como referencia para comparar con adaptadores LoRA/QLoRA convencionales en terminos de estructura de pesos y coste de almacenamiento (0,4 GB frente a los pesos completos).
- Reproduccion de experimentos de manifold: la invariancia declarada (||W^T W - I_k||_F <= 1e-15) permite verificar numericamente la ortogonalidad de las matrices cargadas con `safetensors.torch.load_file`.
- Analisis de protocolos de memoria compartida: el componente `qlora_2027_core/` puede inspeccionarse para entender el diseno del bus PMTP propuesto por el autor.
- Docencia sobre geometria de variedades en aprendizaje profundo: ejemplo practico de retraccion polar y proyecciones sobre el manifold de Stiefel.
- Auditoria de artefactos publicados: caso de estudio sobre model cards con afirmaciones no verificables y ausencia de evaluaciones, util para formar criterio en revision de repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y el artefacto no es un modelo generativo autonomo que pueda evaluarse de forma estandar sin el modelo base y sin el protocolo PMTP.

## Requisitos de hardware

- VRAM para el artefacto: minima (0,4 GB de matrices en safetensors); no requiere GPU dedicada para cargar las matrices.
- VRAM para uso funcional: depende del modelo base microsoft/phi-4 (14B), no documentada en esta ficha.
- GPU recomendadas: no disponible para el artefacto; para el modelo base, no especificado en la informacion proporcionada.
- Cabe en GPU de consumo: las matrices si; el modelo base, no disponible en esta informacion.
- Opciones de despliegue: carga via `safetensors.torch.load_file`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| phi-4-14b-pmtp | No disponible (artefacto de 0,4 GB) | No disponible | MIT | Hugging Face | Proyector no PEFT, sin benchmarks |
| microsoft/phi-4 | 14B | No disponible en esta ficha | MIT | Hugging Face | Modelo base, con evaluaciones publicas por el autor original |
| Adaptador LoRA tipico sobre phi-4 | Depende del rango | Heredado del base | Segun autor | Hugging Face | Cargable con PEFT; este artefacto declara `peft_loadable: false` |

No se dispone de datos de rendimiento comparables para el artefacto PMTP, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere microsoft/phi-4 y un protocolo PMTP no estandarizado para tener sentido funcional.
- `peft_loadable: false`: no puede cargarse con las herramientas habituales de PEFT, lo que complica su integracion en pipelines existentes.
- Ausencia total de benchmarks, datos de entrenamiento y evaluacion de sesgos: imposible estimar calidad o riesgos de alucinacion del conjunto.
- Terminologia no estandar ("telepatia", "zero-token-telepathy", "ALADIN:9999") sin definicion tecnica verificable; tratar las afirmaciones de la model card con escepticismo.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingue.
- Licencia MIT permite uso comercial del artefacto, pero el modelo base phi-4 tiene sus propias condiciones que deben respetarse por separado.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- El paquete `qlora_2027_core/` incluido no esta documentado; revisar su contenido antes de ejecutarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/phi-4-14b-pmtp
- Modelo base: https://huggingface.co/microsoft/phi-4
