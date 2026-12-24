# SZLHOLDINGS/szl-governed-grounded-0p8b-p1

## Resumen
`szl-governed-grounded-0p8b-p1` es un artefacto publicado por SZLHOLDINGS en Hugging Face, etiquetado en la model card como *adapter* (`szl-kind:adapter`) y descrito por su propio autor como un repositorio de herramientas del "estate" (ficheros operativos), no como un modelo entrenable. El nombre sugiere un adaptador tipo PEFT orientado a generacion "grounded" sobre una base de aproximadamente 0,8B de parametros, pero la informacion disponible no confirma arquitectura, datos de entrenamiento ni evaluaciones.

La model card indica explicitamente que el contenido sustituye a texto placeholder o stub y que el repositorio contiene 21 ficheros, con un unico fichero de pesos en la auditoria del 6 de diciembre de 2026, y 0 descargas en el momento de la auditoria (lo que el autor considera esperado para artefactos internos). Las instrucciones de carga apuntan a usar la subcarpeta `final/` con `peft.PeftModel.from_pretrained`, lo que refuerza la hipotesis de adaptador LoRA/PEFT, aunque la base referenciada en el ejemplo (`Qwen/Qwen3.5-9B`) no es coherente con el sufijo "0p8b" y debe tratarse como no verificada.

Su relevancia practica es limitada: no hay benchmarks, no hay pipeline declarado, no hay idiomas declarados y el tamano del repo es 0.0 GB, lo que sugiere un artefacto incompleto o meramente de trazabilidad. Se documenta aqui para dejar constancia de su estado real y evitar que se evalue como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `szl-kind:adapter`; se sugiere carga con PEFT sobre una base no verificada) |
| Parametros totales | no disponible (el ID sugiere ~0,8B, sin confirmacion) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (según metadatos de Hugging Face); 1 fichero de pesos en la auditoria |

Otros metadatos: creado el 2026-11-25, actualizado el 2026-12-24, 0 descargas, 0 likes, pipeline `no disponible`, tamano de repo 0.0 GB, 21 ficheros segun auditoria del 2026-12-06, etiquetas `szl-estate`, `estate-artifact`, `szl-audit:2026-12-21`, `region:us`.

## Arquitectura y entrenamiento
No hay informacion publicada sobre la arquitectura del modelo base ni sobre el mecanismo del adaptador. Las etiquetas `szl-kind:adapter` y el ejemplo de carga con `PeftModel.from_pretrained(..., subfolder="final")` indican que se trata de pesos de adaptador (probablemente LoRA o similar) y no de un modelo completo, pero no se especifica rango, modulos objetivo, ni `adapter_config.json` en la informacion proporcionada. El ejemplo de la model card carga sobre `Qwen/Qwen3.5-9B`, lo que contradice la escala nominal de 0,8B del nombre; no es posible resolver la discrepancia con los datos disponibles.

Tampoco se documentan datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni fases de RLHF, DPO o SFT. El autor describe el repositorio como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)", lo que sugiere que el contenido puede ser un artefacto de gobernanza mas que un adaptador funcional. No se describe ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- No hay capacidades verificadas documentadas por el autor.
- No se declara soporte de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues (el campo de idiomas figura como no disponible).
- No se declara modo de razonamiento ni etiquetas think.
- La unica capacidades operativa documentada es la carga como adaptador PEFT desde la subcarpeta `final/`.

## Casos de uso
- Trazabilidad de artefactos internos: el repositorio esta disenado, segun el autor, como fichero operativo del "estate" con sello de auditoria (`szl-audit:2026-12-21`); su uso principal seria registrar procedencia y no ejecutar inferencia.
- Pruebas de carga de adaptadores PEFT: el ejemplo con `PeftModel.from_pretrained(..., subfolder="final")` sirve para validar pipelines que deban cargar adaptadores alojados en subcarpetas.
- Auditoria de gobernanza: la model card actua como "autoridad" de la ficha del activo, util para inventariar repositorios de una organizacion y detectar stubs o placeholders.
- Validacion de convenciones de repositorio: permite comprobar si una herramienta de carga (transformers, PEFT, vLLM) resuelve correctamente subrutas no estandar (`final/`).
- Integracion en un scorecard de activos: el autor menciona un "estate governance scorecard" que puntua el activo; podria consumirse como entrada de ese sistema.
- No se recomienda su uso en generacion de texto, atencion al cliente, codigo, agentes, RAG ni ninguna tarea de inferencia real mientras no se publique informacion tecnica verificable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible; no se conoce el tamano real de los pesos (el repo figura con 0.0 GB) ni la base sobre la que se aplica el adaptador.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card propone `transformers` + `peft` con `subfolder="final"`. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no hay datos tecnicos, benchmarks ni contexto parametrizado que permitan establecer comparaciones fiables con otros modelos o adaptadores de la misma categoria.

## Limitaciones y advertencias
- El propio autor lo describe como repositorio de herramientas del "estate" y no como un modelo entrenable; usarlo como modelo de inferencia no es su proposito declarado.
- El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB; la auditoria del 2026-12-06 registra un unico fichero de pesos, lo que es consistente con un artefacto incompleto o de solo trazabilidad.
- El nombre del modelo sugiere ~0,8B, pero el ejemplo de carga apunta a una base distinta (`Qwen/Qwen3.5-9B`); la configuracion real (`adapter_config.json`) no se proporciona en la informacion disponible.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento idiomatico que permitan valorarlos.
- La licencia `apache-2.0` permite uso comercial, pero es la del artefacto declarado; el uso comercial del adaptador sobre un modelo base queda sujeto tambien a la licencia del modelo base, que no se determina en la informacion proporcionada.
- No debe asumirse la existencia de un `pipeline_tag` ni de tokenizer operativos: el pipeline figura como no disponible.
- El contenido de la model card es autorreferencial ("measured truth doctrine", "estate governance scorecard") y no incluye evaluaciones independientes; cualquier cifra derivada deberia verificarse en el repositorio.
- Los campos de idioma, arquitectura, contexto y cuantizacion estan ausentes: no es posible garantizar interoperabilidad con herramientas estandar sin inspeccion directa de los ficheros.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-governed-grounded-0p8b-p1
- Repositorio de codigo (fuente de registro segun la model card): https://github.com/szl-holdings
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Recibo de auditoria citado en la model card: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/` (no se proporciona URL directa)
- Paper, blog o demo: no disponibles.
