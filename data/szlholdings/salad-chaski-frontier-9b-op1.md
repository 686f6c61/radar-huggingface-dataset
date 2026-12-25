# SZLHOLDINGS/salad-chaski-frontier-9b-op1

## Resumen

salad-chaski-frontier-9b-op1 es un repositorio de la organizacion SZLHOLDINGS que se declara como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, etiquetado dentro de la linea interna "frontier rung" del denominado "estate" de SZL Holdings. El pipeline declarado es text-generation y la licencia es Apache 2.0.

El dato critico es que el repositorio no contiene pesos: la propia model card indica que en la auditoria de 2026-12-06 no se encontro ningun archivo de pesos, que el estado es "STAGED / NO WEIGHT FILES AT AUDIT" y que el repositorio es un placeholder documental. El tamano del repositorio es 0.0 GB y no hay descargas ni likes. Llamar a `from_pretrained` sobre este repositorio fallara por ausencia de pesos, no por un problema de instalacion.

Por tanto, no es un modelo ejecutable hoy y no debe citarse como artefacto desplegable. Cualquier dato de arquitectura, contexto, cuantizacion o rendimiento propio del ajuste no esta publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (declarado como finetune de Qwen/Qwen3.5-9B; arquitectura del finetune no publicada) |
| Parametros totales | no disponible (el nombre sugiere 9B, cifra no verificada en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay archivos de pesos en el repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del ajuste ni un procedimiento de entrenamiento (datos, numero de tokens, composicion del dataset, RLHF, DPO ni tecnicas como decodificacion especulativa). El unico vinculo tecnico explicito es el campo `base_model: Qwen/Qwen3.5-9B`, con la etiqueta `base_model:finetune:Qwen/Qwen3.5-9B`, lo que indica que el artefacto previsto derivaria de ese modelo base.

El repositorio contiene 21 archivos segun la auditoria del 6 de diciembre de 2026, descritos como documentacion y configuracion, sin pesos. La finalizacion del artefacto se atribuye a una cola secuencial de entrenamiento en GPU del "estate", sin fechas ni recibos publicos disponibles en esta ficha. Existe una nota `szl:card-only-note` fechada el 24 de diciembre de 2026 que reafirma que el repositorio no contiene pesos servibles.

## Capacidades

No hay capacidades verificadas para este artefacto, dado que no existen pesos publicados. Lo unico declarado:

- Generacion de texto (`pipeline_tag: text-generation`), como pipeline del repositorio.
- Hereda nominalmente el modelo base Qwen/Qwen3.5-9B, pero no se documenta que capacidades concretas (tool calling, agentes, vision, audio, modo de razonamiento con etiquetas think, multilingue) se conservan o se modifican tras el ajuste.
- No se documenta soporte de function calling ni de agentes en la ficha.

## Casos de uso

- Evaluacion de linaje interno: inspeccionar metadatos, etiquetas (`szl-estate`, `frontier-rung`) y auditorias de trazabilidad del "estate" de SZL Holdings sin ejecutar inferencia.
- Referencia documental en inventarios de modelos: usar el repositorio como ficha de catalogacion de un ajuste previsto sobre Qwen/Qwen3.5-9B en entornos con gobernanza de procedencia.
- Seguimiento de cola de entrenamiento: consultar el estado "STAGED" del artefacto para saber que aun no hay pesos y que no procede integracion.
- Plantilla de gobernanza de model cards: tomar su estructura de sello de gobernanza y avisos como ejemplo de documentacion de estado de activos.
- Pruebas de deteccion de repositorios sin pesos en pipelines de CI: el caso sirve como fixture realista de un repositorio que falla al cargar `from_pretrained` por ausencia de archivos.
- No es adecuado para inferencia, atencion al cliente, generacion de codigo, agentes ni ningun uso productivo mientras no se publiquen pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye datos de MMLU, HumanEval, GSM8K ni comparaciones; y dado que no hay pesos, no es posible reproducir evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos que cargar; el nombre sugiere un modelo de ~9B, para el que cabria esperar necesidades del orden de decenas de GB en precision alta y de ~6-8 GB en cuantizaciones de 4 bits, pero son estimaciones genericas no verificadas para este artefacto).
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no verificable para este repositorio.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no existir archivos de pesos; `from_pretrained` falla por ausencia de pesos, segun la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos publicados | Licencia | Notas |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1 (SZLHOLDINGS) | no disponible (nombre sugiere 9B) | no disponible | No (placeholder card-only) | apache-2.0 | Finetune declarado sobre Qwen/Qwen3.5-9B, sin evaluaciones |
| Qwen/Qwen3.5-9B | no disponible en la informacion proporcionada | no disponible | no disponible en esta ficha | no disponible en esta ficha | Modelo base declarado por el repositorio |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un placeholder (card-only) y no debe citarse como modelo ejecutable.
- Llamar a `from_pretrained` sobre este ID fallara por ausencia de archivos de pesos; la model card advierte explicitamente que no es un problema de instalacion.
- Sin pesos ni evaluaciones, no se puede valorar sesgo, riesgo de alucinacion, calidad multilingue ni rendimiento.
- No se especifican la longitud de contexto ni las capacidades efectivas del ajuste, por lo que no deben asumirse a partir del modelo base.
- Aunque la licencia declarada es Apache 2.0, no hay artefacto sobre el que ejercer los derechos de uso; verificar tambien los terminos del modelo base Qwen/Qwen3.5-9B antes de cualquier derivado.
- Las referencias a auditoria (2026-12-06) y nota de card-only (2026-12-24) conviven con un `szl-audit:2026-12-21`; conviene revisar las fechas y recibos internos si se requiere trazabilidad exacta.
- Estado de finalizacion dependiente de una cola interna de entrenamiento sin fecha publica: no hay garantia de que lleguen a publicarse pesos.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1)
- [Modelo base declarado: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Indice del estate: SZLHOLDINGS/commander-bridge](https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge)
- [Organizacion en GitHub: github.com/szl-holdings](https://github.com/szl-holdings)
- [Repositorio de recibos de auditoria: SZLHOLDINGS/wave-logs](https://huggingface.co/SZLHOLDINGS/wave-logs)
