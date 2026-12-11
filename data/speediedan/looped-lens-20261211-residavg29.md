# speediedan/looped-lens-20261211-residavg29

## Resumen

`looped-lens-20261211-residavg29` es un artefacto de investigación publicado por el usuario speediedan en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de pesos asociado a un brazo experimental denominado `residavg_U`, dentro de un proyecto de análisis de dinámicas internas de modelos transformer (referenciado como `looped-lens-dynamics`). El repositorio contiene mapas de identidad (`ident_U`) congelados por visita y una ruta FiLM promediada sobre checkpoints, empaquetados para perfilado en NDIF.

El contenido corresponde a la "visita 29" de una serie de ajustes. Según la model card, el repositorio hermano `speediedan/looped-lens-20261210T1354` publica mapas solo en las visitas 0, 2, 9, 17, 32, 37, 39, 44, 45 y 46; este paquete añade la visita 29 a partir de los mismos ajustes. Los tensores `A.29` y `b.29` provienen del mapa `ident_U` de la referencia #125 en la visita 29, mientras que `g.29`, `c.29` y los pesos compartidos down/up proceden del checkpoint promediado de #139.

Por su naturaleza, es un artefacto de investigación reproducible más que un modelo desplegable. Su relevancia es acotada: sirve a quien quiera reproducir o perfilar las dinámicas de las "visitas" del proyecto en la infraestructura NDIF. El tamaño del repositorio es de 0,1 GB, coherente con un conjunto de pesos auxiliares y no con un modelo completo de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de mapas de identidad y ruta FiLM sobre representaciones de bloques; no es un modelo generativo completo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0,1 GB; la model card no detalla el formato de los tensores) |

## Arquitectura y entrenamiento

La model card describe el artefacto como el "slice de la visita 29" de `residavg_U`, que corresponde al brazo residavg de la referencia #139. Este brazo combina los mapas `ident_U` de la referencia #125, congelados por visita, con una ruta FiLM promediada sobre checkpoints aplicada sobre `[rmsn(h); rmsn(finished blocks)]`, es decir, sobre representaciones normalizadas con RMSNorm de la activación `h` y de los bloques ya finalizados. Los tensores publicados son `A.29`/`b.29` (mapa `ident_U` de #125 en la visita 29) y `g.29`/`c.29` junto con los pesos compartidos down/up del checkpoint promediado de #139.

Los datos de entrenamiento citados son las 88.552 filas de la referencia #137, procedentes del almacén de estados de #125/#137, sobre los que se ajustaron los mapas subyacentes de #125/#139. No se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO, dado que no es un modelo de lenguaje entrenado de forma convencional. El empaquetado se realizó el 11 de diciembre de 2026 para perfilado por visita en NDIF, en el contexto del issue `looped-lens-dynamics#198` (P2-Q73b). No se documentan innovaciones de decodificación ni mecanismos de atención.

## Capacidades

- No es un modelo generativo: no produce texto, código ni respuestas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- Su función es servir como artefacto de pesos para perfilar las dinámicas de las "visitas" del proyecto `looped-lens-dynamics` en NDIF.
- Aporta la visita 29, ausente en el repositorio hermano `looped-lens-20261210T1354`.
- Permite reproducir los ajustes subyacentes de #125/#139 sobre el almacén de estados de #137.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: cargar los tensores `A.29`/`b.29` y `g.29`/`c.29` para replicar el ajuste de la visita 29 y verificar los resultados del proyecto.
- Perfilado en NDIF: usar el paquete tal como se empaquetó para ejecutar el perfilado por visita descrito en `looped-lens-dynamics#198` (P2-Q73b).
- Análisis de dinámicas de activaciones: estudiar cómo evoluciona la ruta FiLM promediada sobre `[rmsn(h); rmsn(finished blocks)]` a lo largo de las visitas.
- Comparación entre visitas: contrastar la visita 29 con las visitas 0, 2, 9, 17, 32, 37, 39, 44, 45 y 46 del repositorio hermano para trazar la progresión de los mapas.
- Auditoría de metodología: revisar la combinación de mapas `ident_U` congelados y promediado de checkpoints como técnica de análisis de representaciones.
- Docencia e investigación en mecánica interna de transformers: emplear el artefacto como material de estudio de rutas FiLM y normalización RMSNorm en contextos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo generativo; el repo ocupa 0,1 GB).
- GPU recomendadas: no disponible; el perfilado se plantea sobre infraestructura NDIF.
- Compatibilidad con GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: no aplicables (vLLM, llama.cpp, Ollama o TGI no están pensados para este tipo de artefacto); el uso previsto es la carga de tensores en scripts de análisis.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `speediedan/looped-lens-20261211-residavg29` | No disponible | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `speediedan/looped-lens-20261210T1354` | No disponible | No disponible | No disponible | No disponible | Hugging Face (repo hermano con visitas 0, 2, 9, 17, 32, 37, 39, 44, 45, 46) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables en la información proporcionada. El artefacto más directamente relacionado es el repositorio hermano del mismo autor, que cubre el resto de visitas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe emplearse para generación de texto, código ni tareas de razonamiento.
- La model card no declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas soportados ni formato de pesos, lo que dificulta su reutilización fuera del pipeline previsto.
- El artefacto está acoplado a las referencias internas #125, #137 y #139 del proyecto; sin acceso a esos ajustes y al almacén de estados, su reproducibilidad es limitada.
- Solo cubre la visita 29; cualquier análisis completo requiere combinarlo con el repositorio hermano.
- No hay información sobre sesgos, alucinación ni robustez, al no tratarse de un modelo generativo.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación externa.
- Las fechas de creación y actualización (11 de diciembre de 2026) son coherentes con un artefacto reciente y sin historial de uso.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-residavg29
- Repositorio hermano citado en la model card: https://huggingface.co/speediedan/looped-lens-20261210T1354
- Issue de referencia del proyecto: `interpretune/looped-lens-dynamics#198` (P2-Q73b); no se proporciona URL directa en la información disponible.
