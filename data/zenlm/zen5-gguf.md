# zenlm/zen5-gguf

## Resumen

`zenlm/zen5-gguf` es un repositorio de artefactos GGUF de la familia Zen 5, publicados por zenlm (Hanzo AI, Inc. y Zoo Labs Foundation) bajo licencia Apache-2.0. El propio autor lo marca con la etiqueta `superseded`: se trata de un repositorio de staging heredado que ha sido retirado del catálogo activo.

Segun la model card, su contenido original (artefactos GGUF de terceros sin marca) se ha eliminado como parte de una auditoria interna denominada "Zen LM Pure Apache-2.0". Por tanto, el repositorio ya no debe considerarse una fuente valida de pesos para produccion: las versiones canonicas y verificadas de la familia son `zenlm/zen5`, `zenlm/zen6-mlx`, `zenlm/zen6-nano`, `zenlm/zen7-35b-a3b` y `zenlm/zen7-35b-a3b-GGUF`.

Su relevancia actual es historica y como aviso: el repositorio conserva 22,6 GB de ficheros según metadatos de Hugging Face, pero la documentacion indica que los artefactos GGUF han sido retirados. Cualquier integracion que apunte a este ID deberia migrarse a los repositorios canonicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre del repo indica GGUF, pero la model card declara retirados los artefactos GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | citado como GGUF en el identificador del repo; la model card indica que los artefactos GGUF han sido eliminados del staging |
| Tamano del repositorio | 22,6 GB (metadatos de Hugging Face) |
| Descargas | 352 |
| Likes | 0 |
| Fecha de creacion | 2026-05-30 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

No se han publicado datos sobre la arquitectura, el numero de parametros, los datos de entrenamiento, el proceso de post-entrenamiento (RLHF, DPO u otros) ni innovaciones tecnicas en la informacion disponible. La model card de este repositorio solo contiene un aviso de retirada y referencias a las releases canonicas de la familia Zen.

El repositorio se describe como un "legacy staging repository" de Zen 5 destinado a alojar artefactos GGUF de terceros, ahora eliminados dentro de una auditoria de cumplimiento Apache-2.0 ("Zen LM Pure Apache-2.0 audit") orientada a garantizar que las releases de la familia sean identity-aligned y anti-propaganda-verified. Para obtener informacion de arquitectura y entrenamiento del modelo Zen 5 habria que consultar `zenlm/zen5`, que incluye un `eval_report.json` literal.

## Capacidades

No se han documentado capacidades especificas del modelo en la informacion disponible. La model card no describe tareas de generacion, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes, capacidades multilingues ni modos especiales.

Lo unico verificable es el encuadre del repositorio: artefactos en formato GGUF orientados a inferencia local, pero retirados del staging. Cualquier evaluacion de capacidades debe realizarse sobre las releases canonicas referenciadas por el autor.

## Casos de uso

- No aplicable como fuente de pesos en produccion: la model card declara retirados los artefactos GGUF y marca el repositorio como superseded, por lo que no se recomienda desplegarlo.
- Auditoria de cumplimiento de licencias: el repositorio sirve como ejemplo documentado de una retirada por auditoria Apache-2.0, util para equipos que revisan cadenas de procedencia de artefactos de terceros.
- Migracion de pipelines existentes: si una integracion apunta a `zenlm/zen5-gguf`, debe redirigirse a `zenlm/zen5` (verificado) o a las releases Zen 6/Zen 7 segun generacion requerida.
- Evaluacion comparativa de generaciones: los enlaces a Zen 5, Zen 6 y Zen 7 permiten reconstruir la hoja de ruta de la familia y elegir la release vigente.
- Gestion de artefactos en Hugging Face: los metadatos (22,6 GB, 352 descargas, ultima actualizacion en 2026-12-24) son utiles para monitorizar consumo de almacenamiento de repositorios retirados.
- Verificacion de identidad de modelos: la referencia a releases "identity-aligned" y a un `eval_report.json` literal sirve como criterio para comprobar la trazabilidad de pesos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que la release canonica `zenlm/zen5` incluye un `eval_report.json` literal, pero no se proporcionan cifras en el material disponible para este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el numero de parametros ni las cuantizaciones ofrecidas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el identificador del repositorio sugiere GGUF (compatible con llama.cpp, Ollama y otros runtimes GGUF), pero la model card indica que los artefactos GGUF han sido retirados del staging.
- Latencia y throughput: no disponible.
- Nota operativa: con 22,6 GB de tamano de repositorio en metadatos, conviene verificar el contenido real antes de descargar, dado que el autor declara haber eliminado los artefactos.

## Comparativa con modelos similares

| Modelo | Estado | Licencia | Contexto | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `zenlm/zen5-gguf` (este repo) | Superseded, artefactos GGUF retirados | Apache-2.0 | no disponible | GGUF (retirado) | Staging heredado |
| `zenlm/zen5` | Release canonica verificada | Apache-2.0 | no disponible | no disponible | Activo, incluye `eval_report.json` literal |
| `zenlm/zen6-mlx` / `zenlm/zen6-nano` | Generacion Zen 6 verificada | Apache-2.0 | no disponible | MLX (zen6-mlx) | Activo |
| `zenlm/zen7-35b-a3b` / `zenlm/zen7-35b-a3b-GGUF` | Generacion actual | Apache-2.0 | no disponible | GGUF y pesos | Activo |

No se dispone de datos de parametros, contexto ni rendimiento para ninguna de las alternativas en la informacion proporcionada. El nombre `zen7-35b-a3b-GGUF` sugiere un modelo Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos, pero es una inferencia a partir del identificador y no un dato confirmado por la model card.

## Limitaciones y advertencias

- Repositorio retirado: la model card lo etiqueta como superseded y anuncia la eliminacion de los artefactos GGUF de terceros que alojaba.
- Riesgo de procedencia: el propio autor describe los artefactos originales como "unbranded third-party GGUF", lo que implica riesgo de trazabilidad si se hubieran usado.
- Discrepancia entre metadatos y documentacion: Hugging Face reporta 22,6 GB de repositorio, mientras que la model card declara retirados los artefactos GGUF; debe verificarse el contenido real antes de cualquier uso.
- Licencia: Apache-2.0, permisiva para uso comercial, pero aplicable unicamente a los artefactos efectivamente presentes en las releases canonicas verificadas.
- Sin informacion de sesgos, alucinacion, idiomas o limites de contexto: no disponible en el material proporcionado.
- Sin benchmarks publicados en este repositorio: no hay base para comparar rendimiento frente a alternativas.
- No apto para produccion en su estado actual: cualquier despliegue debe realizarse sobre `zenlm/zen5`, `zenlm/zen6-mlx`, `zenlm/zen6-nano` o `zenlm/zen7-35b-a3b`.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zenlm/zen5-gguf
- Zen 5 verificado (Apache-2.0): https://huggingface.co/zenlm/zen5
- Zen 6 MLX: https://huggingface.co/zenlm/zen6-mlx
- Zen 6 Nano: https://huggingface.co/zenlm/zen6-nano
- Zen 7 35B-A3B GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 35B-A3B: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
