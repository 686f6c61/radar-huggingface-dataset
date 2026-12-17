# SZLHOLDINGS/oac-ops-health-v2

## Resumen

oac-ops-health-v2 es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS, etiquetado como modelo del "estate" de SZL Holdings y clasificado con los tags `szl-estate`, `oac` y `tooling`. La model card indica que se trata de un artefacto interno de gobernanza, no de un modelo generativo con pesos publicados. Segun la auditoria interna del 6 de diciembre de 2026 (recibo en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`), el repositorio contiene 7 ficheros y ninguno de ellos es un fichero de pesos.

El estado declarado es "STAGED / NO WEIGHT FILES AT AUDIT": no existen pesos descargables en el momento de la auditoria y la finalizacion del entrenamiento queda pendiente de la cola secuencial de GPU del estate. La model card sustituye un texto placeholder o stub previo y declara explicitamente que no se emiten afirmaciones de relleno. El pipeline declarado en Hugging Face es `text-generation` y la libreria asociada es `transformers`, pero no hay informacion sobre arquitectura, tamano, contexto ni datos de entrenamiento.

Por tanto, esta ficha documenta un artefacto de trazabilidad y gobernanza, no un modelo evaluable. Cualquier uso en produccion queda bloqueado hasta que se publiquen pesos reales y especificaciones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay ficheros de pesos en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no menciona si se trata de un transformer, un MoE, un modelo hibrido o cualquier otra familia, ni detalla capa, dimensiones, cabezas de atencion o mecanismos de atencion. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La unica informacion operativa es de gobernanza: el activo pertenece al estate de SZLHOLDINGS, esta sujeto a la doctrina "measured truth" y se puntua mediante el scorecard de gobernanza del estate. La finalizacion del entrenamiento esta encolada en la "estate sequential GPU training queue", con prioridad para la "frontier ladder", y se registra mediante recibos en `wave-logs`. No se proporcionan detalles tecnicos del proceso de entrenamiento ni innovaciones destacables.

## Capacidades

- No hay evidencia de capacidades de generacion de texto, razonamiento, codigo o matematicas, dado que no existen pesos publicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues; el campo de idiomas figura como no disponible.
- No se documentan modos especiales (thinking, vision, audio) ni etiquetas think.

## Casos de uso

- Trazabilidad de activos del estate: el repositorio sirve como registro auditable de un modelo en estado "staged", con recibo de auditoria y ruta de gobernanza verificable. Es adecuado para auditorias internas de linaje de modelos.
- Control de cumplimiento interno: la model card actua como autoridad documental del activo y permite verificar que no se han publicado afirmaciones no respaldadas por mediciones.
- Gestion de colas de entrenamiento: el estado "STAGED" y la referencia a la cola secuencial de GPU permiten planificar cuando se completara el entrenamiento y que prioridad tiene dentro de la "frontier ladder".
- Inventario de repositorios: los tags `szl-estate`, `oac` y `tooling` permiten clasificar el activo dentro del catalogo del estate y distinguirlo de modelos con pesos reales.
- Referencia para auditorias de repositorios vacios: el caso documenta un patron de repositorio sin pesos con divulgacion honesta, util como plantilla para otras fichas de auditoria del estate.
- Bloqueo de despliegue en produccion: al no haber pesos, el repositorio permite marcar explicitamente el activo como no desplegable, evitando integraciones accidentales en pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni arquitectura declarada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables mientras no se publiquen pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, y el activo carece de pesos, arquitectura y benchmarks que permitan una comparacion tecnica.

## Limitaciones y advertencias

- Ausencia total de ficheros de pesos: el repositorio contiene 7 ficheros, ninguno de ellos con pesos del modelo, segun la auditoria recursiva del arbol del repositorio.
- Estado "STAGED": el entrenamiento no ha concluido y depende de la cola secuencial de GPU del estate, sin fecha publicada de finalizacion.
- Cero descargas: la model card indica que cero descargas es esperado para repositorios internos de linaje, tooling, canary e historicos, pero confirma que el activo no se ha distribuido ni validado externamente.
- Sin especificaciones tecnicas: no hay arquitectura, parametros, contexto, cuantizaciones ni idiomas, lo que impide cualquier evaluacion de calidad o riesgo de alucinacion.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero la ausencia de pesos hace que la licencia no tenga efecto practico hasta que se publiquen artefactos.
- Gobernanza interna: el activo esta sujeto a la doctrina "measured truth" del estate y a su scorecard de gobernanza; cualquier uso fuera del estate debe verificar el estado actualizado del repositorio.
- Riesgo de confusion: el pipeline declarado (`text-generation`) y la libreria (`transformers`) pueden sugerir que existe un modelo funcional, cuando la model card desmiente explicitamente esa suposicion.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/oac-ops-health-v2
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro: https://github.com/szl-holdings
