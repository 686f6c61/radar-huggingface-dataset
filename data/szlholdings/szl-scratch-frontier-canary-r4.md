# SZLHOLDINGS/szl-scratch-frontier-canary-r4

## Resumen
szl-scratch-frontier-canary-r4 es un adaptador PEFT (LoRA/LoRA-like, etiquetado como `szl-kind:adapter`) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. El repositorio se describe en su propia model card como un artefacto interno del "estate" de SZLHOLDINGS con fines de linaje, tooling y canario operativo, y no como un modelo entrenable independiente ni como un checkpoint completo. Se distribuye con licencia Apache 2.0 y pipeline `text-generation`.

El repositorio no contiene el conjunto completo de pesos del modelo base: los archivos del adaptador residen en la subcarpeta `final/`, y la carga debe hacerse con PEFT indicando dicho subfolder. El tamaño del repo es de 0,0 GB, cuenta con 26 archivos y un único archivo de pesos, lo que concuerda con un adaptador de bajo rango y no con un modelo de 9.000 millones de parámetros.

Su relevancia actual es acotada: se trata de un artefacto de auditoría del ecosistema SZLHOLDINGS (auditoría del 2026-12-21, card unificada del 2026-12-06), sin descargas ni validación pública independiente, y sin resultados de benchmarks publicados en la información disponible. Para un desarrollador externo, su utilidad práctica es principalmente como referencia de linaje o como plantilla de carga con subfolder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer Qwen/Qwen3.5-9B (no se detalla el tipo exacto de adaptador en la informacion disponible) |
| Parametros totales | No disponible (el adaptador no declara numero de parametros; el modelo base es Qwen3.5-9B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato safetensors en el adaptador) |
| Idiomas soportados | No disponibles (campo de idiomas vacio en los metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador en subcarpeta `final/`) |

Datos adicionales del repositorio: ID `SZLHOLDINGS/szl-scratch-frontier-canary-r4`, pipeline `text-generation`, 26 archivos, 1 archivo de pesos, tamano de repo 0,0 GB, 0 descargas, 0 likes, creado el 2026-11-20 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento
El artefacto es un adaptador PEFT que se monta sobre el modelo base Qwen/Qwen3.5-9B mediante `PeftModel.from_pretrained` indicando `subfolder="final"`. La model card no especifica el rango, el objetivo de las capas adaptadas ni el esquema de fusión, por lo que el detalle arquitectónico del adaptador debe consultarse en el `adapter_config.json` del repositorio.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o supervisión adicional. La model card indica que el card fue redactado por la auditoría unificada del estate (`LAP105`, recibos en `SZLHOLDINGS/wave-logs`) y que el repositorio se clasifica como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)". No se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.) más allá del uso de PEFT con subcarpeta.

## Capacidades
- Generación de texto según el pipeline declarado (`text-generation`) heredado del modelo base Qwen3.5-9B.
- Capacidad como adaptador PEFT: se carga sobre el base y modifica su comportamiento, pero no se documentan tareas específicas de ajuste.
- Razonamiento, código, matemáticas, visión o capacidades multimodales: no disponibles en la información proporcionada para este adaptador.
- Soporte de tool calling / function calling: no disponible documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible documentado.
- Capacidades multilingües: no disponibles (campo de idiomas vacío).
- Capacidades especiales (modo thinking, audio, visión): no disponibles en la información publicada.

## Casos de uso
- Auditoría de linaje de modelos: el repositorio se declara explícitamente como artefacto interno de gobernanza (`szl-audit:2026-12-21`), por lo que su caso de uso principal es servir como registro auditable de un experimento o canario dentro del estate de SZLHOLDINGS.
- Reproducción de infraestructura de carga PEFT con subcarpeta: sirve como referencia práctica de cómo cargar un adaptador alojado en `final/` cuando la llamada al root del repo falla.
- Canario operativo en pipelines internos: la etiqueta `frontier-rung` y la vocación de canario sugieren su uso para detectar regresiones en herramientas de evaluación o en scripts de fusión/despliegue.
- Pruebas de integración de `PeftModel` con Qwen/Qwen3.5-9B: útil para validar versiones de `transformers` y `peft` frente a un base concreto.
- Plantilla para tooling de fusión de adaptadores: el repositorio, con 26 archivos de herramientas operativas, puede emplearse como referencia para construir scripts de empaquetado y subida de adaptadores.
- Validación de gobernanza documental: el card y las etiquetas de auditoría (`szl-kind:adapter`, `szl-audit`) sirven para comprobar el cumplimiento de la doctrina de gobernanza del estate.

No se documentan casos de uso de producción (atención al cliente, generación de código, análisis documental, etc.) para este adaptador en la información disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para el adaptador: marginal (adaptador de bajo rango, formato safetensors, repo de 0,0 GB). La VRAM efectiva la determina el modelo base Qwen/Qwen3.5-9B.
- VRAM estimada para el base Qwen3.5-9B en inferencia: orientativamente 18-20 GB en fp16/bf16; 8-12 GB en cuantizaciones de 4-8 bits. No disponible como dato medido en la información proporcionada.
- GPU recomendadas: no es un dato publicado; por tamaño del base, encajaría en A100 40/80 GB, H100, L40S y, en cuantización 4 bits, en RTX 4090/3090 de 24 GB. Debe tratarse como estimación y no como dato verificado.
- Opciones de despliegue: no disponibles para el adaptador. La carga documentada es vía `transformers` + `peft` con `subfolder="final"`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. No se documentan alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias
- El propio autor lo describe como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)"; no debe tratarse como un checkpoint completo ni como un modelo autónomo.
- Las llamadas al root del repositorio fallan porque el adaptador está en `final/`; debe cargarse indicando `subfolder="final"`.
- El modelo base referenciado es Qwen/Qwen3.5-9B; debe usarse exactamente el ID registrado en `adapter_config.json`.
- Sin benchmarks ni evaluaciones públicas: no hay evidencia de calidad, seguridad ni alucinación.
- Idiomas no declarados: no hay garantía de soporte multilingüe documentado.
- La licencia dos, apache-2.0, aplica al repositorio del adaptador; las condiciones del modelo base Qwen/Qwen3.5-9B deben revisarse por separado.
- Artefacto con 0 descargas y uso interno; probable ausencia de mantenimiento y de soporte de la comunidad.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/SZLHOLDINGS/szl-scratch-frontier-canary-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Índice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
- Recibos de auditoría y logs de linaje (referenciados en el card): `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/` (no disponible como enlace directo publicado)
