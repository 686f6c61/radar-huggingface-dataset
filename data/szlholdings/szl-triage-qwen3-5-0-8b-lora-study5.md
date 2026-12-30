# SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5

## Resumen

`SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5` es un repositorio publicado por la organizacion SZLHOLDINGS que, segun la auditoria de la propia organizacion (fechada el 21 de diciembre de 2026), **no contiene pesos del modelo**. El repositorio aloja 10 ficheros con 641.161 bytes en total, todos ellos documentacion y configuracion; no hay ningun fichero de pesos en el arbol recursivo. El nombre y la model card describen un trabajo de ajuste LoRA sobre `unsloth/Qwen3.5-0.8B` que se realizo en otro lugar ("study 5" de un estudio de triaje), pero los artefactos resultantes no estan en este espacio de nombres.

El modelo base declarado es `Qwen3.5-0.8B`, un transformer de 800 millones de parametros de la familia Qwen3.5. Sobre ese base se habria aplicado un adaptador LoRA de tipo PEFT (la libreria declarada es `peft`) orientado a tareas de triaje, dentro de una iniciativa interna denominada `szl-estate`. El repositorio aparece etiquetado como `szl-kind:card-only`, lo que confirma que es una ficha documental y no un artefacto servible.

La relevancia practica de esta ficha es negativa pero importante: cualquiera que intente cargar el modelo con `from_pretrained` obtendra un error porque faltan los ficheros de pesos, y la propia organizacion advierte de que eso no es un problema de instalacion. Para desarrolladores e investigadores, el repositorio debe tratarse como un registro de linaje y trazabilidad, no como un modelo evaluable. Si se necesita un modelo ejecutable de esa familia, hay que acudir al base `unsloth/Qwen3.5-0.8B` o a los repositorios hermanos de la misma organizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en este repositorio; segun el nombre, derivado del transformer Qwen3.5-0.8B |
| Parametros totales | No disponible (el base se denomina 0.8B; el adaptador LoRA no reporta parametros) |
| Parametros activos | No disponible (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el campo de idiomas del repositorio esta vacio) |
| Licencia | apache-2.0 |
| Formato de pesos | Ninguno: no hay ficheros de pesos en el repositorio (10 ficheros, 641.161 bytes, todos documentacion y configuracion) |
| Libreria | peft |
| Tipo de artefacto | Adaptador LoRA / kit de estudio (training or study kit) |
| Modelo base | unsloth/Qwen3.5-0.8B |
| Tamano del repo | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura concreta del adaptador ni sobre el procedimiento de entrenamiento en este repositorio. La unica informacion estructural disponible es el nombre del modelo (`lora-study5`), la libreria declarada (`peft`) y el modelo base (`unsloth/Qwen3.5-0.8B`), lo que sugiere un ajuste LoRA de uno o varios adaptadores sobre el transformer Qwen3.5 de 0.8B, probablemente usando las utilidades de Unsloth para el entrenamiento. No se especifican hiperparametros, rango del adaptador, numero de tokens de entrenamiento, composicion del dataset, ni si hubo tecnicas de preferencia como RLHF o DPO.

La model card indica explicitamente que el repositorio es un "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)" y que el contenido original del README, si lo habia, esta preservado debajo de la cabecera auditada. No se documenta ninguna innovacion tecnica mas alla de lo implicito en el uso de LoRA y PEFT. La auditoria del 21 de diciembre de 2026 confirma que no existe ningun fichero de pesos en el arbol recursivo del repositorio, por lo que el artefacto entrenado no es recuperable desde este espacio de nombres.

## Capacidades

- No hay capacidades verificables: el repositorio no contiene pesos y no puede ejecutarse.
- Segun el nombre, estaria orientado a tareas de triaje (clasificacion o enrutado de solicitudes) dentro del dominio `szl-estate`.
- No consta soporte de tool calling, function calling ni agentes.
- No consta capacidad multimodal, vision o audio.
- No consta soporte multilingue documentado (el campo de idiomas esta vacio).
- No consta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoria de trazabilidad interna: usar el repositorio como prueba documental de que existio un estudio de LoRA sobre Qwen3.5-0.8B ("study 5") dentro del proyecto de triaje de SZLHOLDINGS, referenciando los recibos de auditoria `mesh/2026-12-21/org-model-audit/` y `mesh/2026-12-06/ouroboros/lap105-model-audit/`.
- Inventario de activos de la organizacion: el repositorio entra en la auditoria org-wide de los 401 repos de SZLHOLDINGS y ayuda a distinguir entre artefactos servibles y fichas documentales; el tag `szl-kind:card-only` cumple aqui la funcion de clasificacion que permitiria un barrido automatizado del catalogo.
- Reproduccion de linaje de modelos: si en el futuro se publican los pesos en otro repositorio hermano, esta ficha sirve como punto de entrada para rastrear el modelo base, la libreria PEFT y el nombre del estudio.
- Plantilla de gobernanza de model cards: el repositorio sirve como ejemplo de ficha con cabecera auditada, sello de gobernanza, disclaimer de "card-only placeholder" y enlaces a indices de la organizacion, esquema reutilizable para otros repositorios internos.
- Deteccion de referencias erroneas en pipelines: un script de catalogacion puede leer el tag `szl-kind:card-only` o el disclaimer embebido y excluir este repositorio de listados de modelos descargables, evitando que un `from_pretrained` falle en produccion.
- Documentacion de incidentes de disponibilidad: el repositorio, junto con el aviso de la auditoria, sirve como registro de que el nombre puede confundirse con un modelo ejecutable; los equipos de plataforma pueden enlazarlo cuando un usuario reporte un fallo de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos, no reporta metricas en la model card y su auditoria indica cero descargas. Tampoco hay datos del modelo base `unsloth/Qwen3.5-0.8B` en la informacion proporcionada.

## Requisitos de hardware

- No aplicable como modelo servible: el repositorio no contiene ficheros de pesos y `from_pretrained` fallara en cualquier hardware.
- Si se dispusiera del adaptador LoRA sobre Qwen3.5-0.8B, el requisito seria el del modelo base de 0.8B de parametros; no se proporcionan cifras de VRAM, cuantizacion ni throughput en la informacion disponible.
- No se documentan GPU recomendadas (A100, H100, RTX 4090, etc.) ni compatibilidad con GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.) asociadas a este repositorio.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos disponibles | Licencia | Repositorio servible |
|---|---|---|---|---|---|
| SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5 | No disponible (base de 0.8B) | No disponible | Ninguno | apache-2.0 | No (card-only) |
| unsloth/Qwen3.5-0.8B (modelo base declarado) | 0.8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Si, como base referenciado |
| Otros repositorios hermanos de SZLHOLDINGS | No disponible | No disponible | No disponible | No disponible | No verificado en la informacion disponible |

La comparativa es limitada porque la model card no recopila cifras del modelo base ni de otros estudios de la serie. La diferencia material frente al base es que este repositorio no entrega pesos, solo documentacion.

## Limitaciones y advertencias

- **No ejecutable**: no hay ficheros de pesos en el arbol recursivo (10 ficheros, 641.161 bytes, ninguno de pesos). Llamar a `from_pretrained` sobre este repositorio provoca un error; la model card advierte de que no es un problema de instalacion.
- **Marctado como placeholder**: el tag `szl-kind:card-only` y el disclaimer LAP282 indican explicitamente que es una ficha y no un modelo servible; no debe citarse como modelo ejecutable.
- **Sesgos conocidos**: no disponible; no hay evaluacion publicada del adaptador ni del dataset de entrenamiento.
- **Riesgo de alucinacion**: no evaluado; no existen pruebas de calidad en la informacion disponible.
- **Limitaciones de contexto o idioma**: no disponibles; el campo de idiomas del repositorio esta vacio.
- **Licencia**: apache-2.0 declarada, sin restricciones adicionales documentadas; al no existir pesos, la licencia se aplica al material documental del repositorio.
- **Procedencia incompleta**: el nombre promete un ajuste LoRA que no se puede inspeccionar; no hay informacion sobre hiperparametros, dataset, metricas ni recetas de entrenamiento.
- **Cero traccion**: 0 descargas y 0 likes; es un artefacto interno de la organizacion, no validado externamente.
- **Disponibilidad futura**: la organizacion sugiere comprobar repositorios hermanos o abrir un issue; no hay compromiso de publicacion de pesos.
- **Uso en produccion**: no recomendado bajo ninguna configuracion, porque no es cargable ni auditable a nivel de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5
- Modelo base declarado: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Indice de la organizacion (estate index): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente de la organizacion: https://github.com/szl-holdings
- Recibos de auditoria org-wide citados en la model card: `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/` y `mesh/2026-12-06/ouroboros/lap105-model-audit/` (no se proporciona URL directa)
