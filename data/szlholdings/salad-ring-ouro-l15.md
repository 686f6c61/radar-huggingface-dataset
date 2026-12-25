# SZLHOLDINGS/salad-ring-ouro-l15

## Resumen

`salad-ring-ouro-l15` es un repositorio de la organizacion SZLHOLDINGS en Hugging Face que, segun su propia model card, no contiene archivos de pesos. La auditoria interna del autor (LAP105, fechada el 6 de diciembre de 2026) verifico 12 archivos en el repositorio y cero archivos de pesos, con 0 descargas en el momento de la auditoria. El estado declarado es "STAGED / NO WEIGHT FILES AT AUDIT" y la finalizacion queda pendiente de la cola secuencial de entrenamiento en GPU del estate.

Por tanto, no es un modelo evaluable ni ejecutable: `from_pretrained` fallara porque faltan los pesos. La model card lo etiqueta explicitamente como "card-only placeholder" y advierte de que no debe citarse como un modelo ejecutable. A efectos practicos para un desarrollador o investigador, la ficha documenta un artefacto de gobernanza y trazabilidad, no un modelo utilizable.

La relevancia actual es nula en terminos de capacidad tecnica: no existe arquitectura, tamano, contexto ni datos de entrenamiento publicados. Lo unico verificable es la licencia declarada (Apache 2.0), las etiquetas de clasificacion del estate y los enlaces de gobernanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene archivos de pesos) |

Metadatos adicionales verificables: 12 archivos en el repositorio, tamano del repo 0.0 GB, 0 descargas, 0 likes, creado el 18 de noviembre de 2026 y actualizado el 25 de diciembre de 2026. Etiquetas: `szl-estate`, `salad-ring`, `szl-kind:card-only`, `szl-audit:2026-12-21`, `license:apache-2.0`, `region:us`.

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, numero de tokens de entrenamiento, composicion del dataset ni fases de alineamiento (RLHF, DPO u otras). Tampoco menciona innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico documentado es el proceso de gobernanza: una auditoria de modelos a nivel de estate (LAP105, escrita el 6 de diciembre de 2026, con recibo en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`) que sustituyo el texto de relleno por una ficha unificada. La finalizacion del artefacto depende de una cola secuencial de entrenamiento en GPU del estate, con la "frontier ladder" por delante, y la card afirma explicitamente que no se hacen declaraciones de relleno.

## Capacidades

- Generacion de texto: no disponible, no hay pesos publicados.
- Razonamiento: no disponible.
- Generacion de codigo: no disponible.
- Matematicas: no disponible.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, etiquetas think, etc.): no disponible.

El unico uso posible en el estado actual es consultar la documentacion y la configuracion del repositorio como referencia de linaje dentro del estate SZLHOLDINGS.

## Casos de uso

- Trazabilidad de linaje interno: el repositorio sirve como registro auditable de un artefacto del estate SZLHOLDINGS, con recibo de auditoria y sello de gobernanza, para equipos que necesitan reconstruir el historial de publicaciones.
- Control de calidad de publicaciones en Hugging Face: puede usarse como ejemplo de ficha "card-only" que declara honestamente la ausencia de pesos, util en revisiones de repositorios antes de que un modelo pase a produccion.
- Auditoria de licencias: la etiqueta `license:apache-2.0` y el campo YAML permiten verificar el cumplimiento en inventarios automatizados de artefactos.
- Seguimiento de la cola de entrenamiento: el estado "STAGED" y la referencia a la cola secuencial de GPU permiten monitorizar cuando el artefacto pasara a contener pesos reales.
- Documentacion de gobernanza: la ficha y sus enlaces (`commander-bridge`, `github.com/szl-holdings`) sirven como material de referencia sobre el modelo de "measured truth" del autor.
- Integracion en pipelines de validacion: un CI/CD puede rechazar automaticamente repositorios con `szl-kind:card-only` o sin archivos de pesos, evitando intentos fallidos de `from_pretrained`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, no hay pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica en el estado actual.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; ninguna puede cargar el repositorio porque no contiene archivos de pesos.
- Latencia y throughput: no disponibles.
- Nota operativa: cualquier intento de `from_pretrained` sobre este repositorio fallara por ausencia de pesos. La model card indica que no se interprete como un problema de instalacion.

## Comparativa con modelos similares

No disponible. No se ha identificado en la informacion proporcionada ningun modelo comparable de la misma organizacion ni de terceros con el que contrastar parametros, contexto, rendimiento o disponibilidad. Como referencia interna, la propia card remite a la "family index" y a repositorios hermanos de la misma organizacion para localizar artefactos reales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles, no hay modelo entrenado que evaluar.
- Riesgo de alucinacion: no aplica, pero si es relevante el riesgo de que terceros citen este repositorio como si fuera un modelo ejecutable; la propia card lo prohibe explicitamente.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el repositorio no contiene pesos y, en consecuencia, no hay material modelo que licenciar mas alla de la documentacion y la configuracion.
- Caveats para produccion: no usar en produccion. El estado es "STAGED", los pesos faltan, las descargas son 0 y la auditoria del 6 de diciembre de 2026 confirma la ausencia de archivos de pesos. La completitud depende de una cola de entrenamiento con fecha no publicada.
- Discrepancia de metadatos: el campo `pipeline` figura como no disponible, coherente con la ausencia de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-ouro-l15
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro en GitHub: https://github.com/szl-holdings
- Recibo de auditoria LAP105 (referencia en la card): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`
