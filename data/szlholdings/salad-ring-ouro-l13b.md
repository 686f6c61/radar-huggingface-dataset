# SZLHOLDINGS/salad-ring-ouro-l13b

## Resumen

`salad-ring-ouro-l13b` es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS, etiquetado como parte de su "estate" interno de modelos con el identificador `salad-ring-ouro-l13b`. El nombre sugiere un modelo de aproximadamente 13.000 millones de parametros, pero la propia model card auditada el 6 de diciembre de 2026 declara explicitamente que el repositorio no contiene archivos de pesos: solo documentacion y ficheros de configuracion (12 ficheros en total, 0,0 GB de tamano de repo).

El estado declarado es "STAGED / NO WEIGHT FILES AT AUDIT": el modelo esta en cola dentro de un supuesto pipeline secuencial de entrenamiento en GPU de la organizacion, sin que exista fecha de finalizacion ni artefactos publicados. La model card indica que faltan los pesos de forma honesta y que no se realizan afirmaciones de marcador de posicion ("no placeholder claims").

Por tanto, no se trata de un modelo ejecutable ni evaluable a fecha de 25 de diciembre de 2026. Su relevancia practica para desarrolladores e investigadores es nula: no se puede cargar con `from_pretrained`, no hay resultados de benchmarks ni datos de arquitectura. Se documenta aqui como ficha para advertir explicitamente de su condicion de placeholder antes de cualquier intento de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere ~13B, sin datos confirmados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay archivos de pesos en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. El nombre del repositorio, `salad-ring-ouro-l13b`, sugiere una nomenclatura interna de la organizacion SZLHOLDINGS (posiblemente referida a una familia "salad-ring-ouro" y a un tamano de 13B parametros), pero no hay datos que confirmen si se trata de un transformer denso, un MoE, un modelo hibrido o cualquier otra variante.

Tampoco hay informacion sobre datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o tecnicas similares. La model card menciona una "estate sequential GPU training queue" y una "frontier ladder", lo que indica que el entrenamiento estaba planificado o en cola, pero sin resultados publicados.

## Capacidades

- El repositorio no contiene pesos, por lo que no dispone de capacidades ejecutables verificables.
- No hay informacion sobre generacion de texto, razonamiento, codigo o matematicas.
- No hay informacion sobre tool calling, function calling ni soporte de agentes.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking, vision, audio).

## Casos de uso

- **Evaluacion de modelos**: no aplicable en su estado actual; el repositorio no es ejecutable.
- **Integracion en pipelines de produccion**: no aplicable; `from_pretrained` falla por ausencia de archivos de pesos.
- **Atencion al cliente automatizada**: no aplicable sin pesos ni modelo entrenado.
- **Generacion de codigo**: no aplicable sin pesos ni modelo entrenado.
- **Investigacion academica**: no aplicable; no existe ni arquitectura publicada ni datos de entrenamiento.
- **Uso como base para fine-tuning**: no aplicable; no hay checkpoint del que partir.
- **Documentacion de referencia de la organizacion**: unico uso real posible, para trazar el inventario interno de SZLHOLDINGS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo ejecutable).
- GPU recomendadas: no aplicable; sin pesos publicados.
- Cabe en GPU consumer: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; ninguno puede cargar el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables y, dado que no existe modelo ejecutable ni arquitectura confirmada, cualquier comparativa seria especulativa.

## Limitaciones y advertencias

- **No contiene pesos**: la model card lo declara explicitamente ("STAGED / NO WEIGHT FILES AT AUDIT", "card-only placeholder"). Llamar a `from_pretrained` fallara por ausencia de ficheros, no por un problema de instalacion.
- **No es un modelo citable como ejecutable**: la propia card pide no citarlo como modelo ejecutable y remitir al indice de familia para artefactos reales.
- **Sin fecha de publicacion de pesos**: la finalizacion depende de una cola interna de entrenamiento en GPU sin calendario publico.
- **Sin informacion de sesgos, alucinacion o idiomas**: no evaluable.
- **Licencia Apache 2.0**: permisiva para uso comercial, pero aplicada a un repositorio sin pesos, por lo que su valor practico en produccion es nulo mientras no se publiquen artefactos.
- **Repositorio de gobernanza interna**: los metadatos (`szl-estate`, `szl-kind:card-only`, `szl-audit:2026-12-21`) indican que es una pieza de inventario interno de SZLHOLDINGS, no una publicacion abierta de un modelo entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-ouro-l13b
- Indice interno del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
