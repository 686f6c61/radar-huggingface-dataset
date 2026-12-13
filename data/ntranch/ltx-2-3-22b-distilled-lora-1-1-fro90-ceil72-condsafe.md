# NTRanch/ltx-2.3-22b-distilled-lora-1.1-fro90-ceil72-condsafe

## Resumen

Este repositorio aloja una variante procesada localmente del LoRA destilado de LTX-2.3-22B, un adaptador publicado originalmente por Lightricks sobre su modelo base LTX-2.3. No se trata de un modelo independiente, sino de un artefacto derivado: un fichero safetensors de aproximadamente 662 MB que modifica el LoRA upstream mediante un procesado interno cuyos parametros quedaron registrados solo en el nombre del fichero (`fro90_ceil72_condsafe`). El autor, identificado como NTRanch, lo publica como espejo (mirror) para poder recuperar exactamente el mismo artefacto sin ocupar espacio en disco primario.

La relevancia es limitada y muy especifica: sirve como ejemplo de practica de trazabilidad en artefactos derivados de modelos generativos y como caso de estudio de las obligaciones de la licencia LTX-2 Community License, que exige un aviso de cambios (seccion 3(c)) cuando se redistribuye una version modificada. El repositorio incluye el texto completo de la licencia y su Anexo A con restricciones de uso aceptable.

No hay informacion sobre arquitectura interna, numero de parametros efectivos del LoRA, contexto ni idiomas en la documentacion disponible. El nombre indica que el modelo base es de 22B parametros y que el adaptador es de tipo destilado, pero estos datos provienen del nombre del fichero, no de especificaciones tecnicas publicadas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Lightricks/LTX-2.3; arquitectura del base no disponible |
| Parametros totales | no disponible (el fichero pesa 662.072.824 bytes, ~0,66 GB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (Lightricks), etiquetada como `other` / `ltx-2-community-license` |
| Formato de pesos | safetensors (`ltx-2.3-22b-distilled-lora-1.1_fro90_ceil72_condsafe.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base LTX-2.3 ni del proceso de entrenamiento del LoRA original. Lo unico documentado es que se trata de un adaptador LoRA derivado del release de Lightricks, etiquetado como "distilled" en el nombre del fichero, lo que sugiere un proceso de destilacion en la creacion del adaptador upstream, aunque no se aportan detalles sobre el profesor, los datos o la funcion de perdida.

El artefacto de este repositorio ha sido modificado localmente mediante un procesado cuyos parametros aparecen codificados en el nombre (`fro90`, `ceil72`, `condsafe`) pero cuyo registro de procesado no se conservo junto al fichero. Por tanto, el fichero no es byte-identico al LoRA upstream y no es posible reconstruir con certeza que transformaciones se aplicaron. Se incluye el hash SHA-256 (`e970f64a2ce5469491fb1714a3fa72c8b606fa82affff0531e836dbc91d31f34`) para verificar la integridad del artefacto concreto, no su equivalencia funcional con el original.

## Capacidades

- No se documentan capacidades funcionales en la informacion disponible.
- Al ser un LoRA sobre LTX-2.3, sus capacidades efectivas dependen enteramente del modelo base, cuyas caracteristicas no se detallan en este repositorio.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso.
- No se especifican capacidades multilingues.
- No se documentan modos especiales (thinking, vision, audio) en este repositorio.

## Casos de uso

- Archivado y reproducibilidad de artefactos derivados: el repositorio permite volver a descargar exactamente el mismo fichero procesado (verificable por SHA-256) en lugar de mantenerlo en almacenamiento primario, lo que resulta util en flujos de investigacion que necesitan reproducir experimentos pasados.
- Auditoria de licencias en pipelines de modelos: sirve como ejemplo practico de como cumplir la seccion 3(c) de la LTX-2 Community License al redistribuir una version modificada de un adaptador, incluyendo el aviso de cambios y el texto integro de la licencia.
- Estudio de trazabilidad de procesados: el nombre del fichero codifica los parametros aplicados (`fro90_ceil72_condsafe`), lo que permite documentar y comparar variantes de procesado en un entorno controlado.
- Base para experimentos de ajuste sobre LTX-2.3: un equipo que ya trabaje con el modelo base de Lightricks podria cargar este LoRA para evaluar el efecto de la variante procesada frente al adaptador original, siempre que respete las restricciones del Anexo A.
- Formacion y docencia sobre licencias de IA open source: el repositorio ilustra de forma concreta las obligaciones de atribucion y notificacion de cambios en licencias comunitarias.
- Verificacion de integridad en distribucion de artefactos: el hash publicado permite comprobar que una descarga coincide con el artefacto auditado, practica recomendable en cualquier pipeline de MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA aislado; depende del modelo base LTX-2.3, cuyos requisitos no se documentan en este repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTRanch/ltx-2.3-22b-distilled-lora-1.1-fro90-ceil72-condsafe | LoRA derivado y procesado | no disponible (fichero de ~0,66 GB) | no disponible | LTX-2 Community License | Hugging Face, 0 descargas |
| Lightricks/LTX-2.3 | Modelo base | 22B (segun nombre del fichero) | no disponible | LTX-2 Community License | Hugging Face (upstream) |
| LoRA destilado original de LTX-2.3 | LoRA upstream sin procesar | no disponible | no disponible | LTX-2 Community License | Referenciado como origen, no verificado en esta busqueda |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa entre estas variantes.

## Limitaciones y advertencias

- El fichero ha sido modificado localmente y no es byte-identico al LoRA upstream; el registro de procesado no se conservo, por lo que no es posible saber con exactitud que transformaciones se aplicaron.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento del modelo, ya que no se documentan capacidades ni evaluaciones.
- La licencia LTX-2 Community License incluye el Anexo A con restricciones de uso aceptable que vinculan a cualquier destinatario; es imprescindible revisarlo antes de cualquier uso, incluido el comercial.
- El autor declara no ser una "Commercial Entity" bajo la licencia, lo que puede condicionar el uso que terceros hagan del artefacto en contextos comerciales.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad; no debe tratarse como artefacto auditado mas alla de la comprobacion de integridad por hash.
- No se especifican idiomas soportados, contexto maximo ni requisitos de hardware, lo que impide planificar un despliegue en produccion solo con esta informacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NTRanch/ltx-2.3-22b-distilled-lora-1.1-fro90-ceil72-condsafe
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
