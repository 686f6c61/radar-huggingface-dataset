# SZLHOLDINGS/YARQA-ATTN

## Resumen

YARQA-ATTN es un repositorio de SZLHOLDINGS asociado a un kernel de atención publicado para la librería `kernels` de Hugging Face. La model card, auditada el 21 de diciembre de 2026 en el marco de una revisión interna de los 401 repositorios de la organización, indica de forma explícita que este repositorio no contiene pesos de modelo ni código fuente del kernel: su listado comprende 12 archivos y 634 156 bytes entre model card, licencia, avisos, recursos gráficos y recibos.

El artefacto realmente cargable se ha trasladado al repositorio de kernels `kernels/SZLHOLDINGS/YARQA-ATTN`, accesible mediante `get_kernel` con `kernels>=0.17.2`. La fuente de verdad del proyecto es el repositorio de GitHub `szl-holdings/YARQA-ATTN`, cuyo flujo `hf-kernel-publish` compila, verifica y actualiza este puntero.

El único archivo con datos numéricos propio es `yarqa_attn.npz`, descrito en su recibo como una silueta sintética de compuerta de atención (ruta frente a rechazo). No se carga desde el kernel, no es un modelo de producción entrenado y no respalda ninguna afirmación de capacidad o benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni código; se describe un kernel de atención) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el metadato de la model card indica "code") |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos; `yarqa_attn.npz` es un artefacto sintético no cargable) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red, datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO. El único material técnico descrito es un kernel de atención, cuya implementación reside en el repositorio de GitHub y en el repositorio de kernels de Hugging Face, no en esta ficha de modelo.

El archivo `yarqa_attn.npz` se presenta como una silueta sintética de compuerta de atención con dos salidas (ruta o rechazo), documentada en `TRAINING_RECEIPT.json`. Según la propia model card, no constituye un modelo entrenado de producción y no debe interpretarse como evidencia de rendimiento.

## Capacidades

- No se declara ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingüe; el campo de idiomas figura como "code".
- El repositorio no expone un pipeline de inferencia (`pipeline: no disponible`).
- El objeto técnico es un kernel de atención distribuido a través de la librería `kernels`, sin pesos asociados.

## Casos de uso

- Integración de kernels personalizados en PyTorch: un desarrollador puede invocar `get_kernel("SZLHOLDINGS/YARQA-ATTN", version=1, trust_remote_code=True)` con `kernels>=0.17.2` para cargar el kernel publicado en el repositorio de kernels, siempre que su entorno admita la ejecución de código remoto.
- Evaluación de la cadena de publicación: el flujo `hf-kernel-publish` de GitHub compila el kernel, lo verifica mediante `get_kernel` y actualiza este puntero, por lo que el repositorio sirve como referencia para auditar cómo se distribuye el artefacto.
- Trazabilidad y auditoría de artefactos: los archivos `bom/model-bom.cdx.json`, `LICENSE`, avisos y recibos permiten inventariar qué contiene exactamente el repositorio sin descargar pesos.
- Estudio de compuertas de atención: `yarqa_attn.npz` puede usarse como ejemplo sintético para ilustrar una decisión binaria de ruta o rechazo en atención, sin valor de producción.
- Verificación de licencias en organizaciones: la licencia Apache-2.0 del repositorio y la CC BY 4.0 del material gráfico de marca permiten clasificar el artefacto en inventarios de cumplimiento.
- No es adecuado para despliegues de inferencia, atención al cliente, generación de código, agentes ni ninguna tarea que requiera un modelo con pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que el artefacto sintético no respalda ninguna afirmación de benchmark ni de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no existen pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `kernels` (versión 0.17.2 o posterior) con `get_kernel` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la información proporcionada, ya que el repositorio no contiene un modelo con pesos sino un puntero a un kernel de atención.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código ejecutable: 12 archivos y 634 156 bytes de documentación, licencia, avisos, recursos y recibos.
- La carga del kernel requiere `trust_remote_code=True`, lo que implica ejecutar código remoto en el entorno del usuario.
- El archivo `yarqa_attn.npz` es sintético y no debe tratarse como un modelo entrenado ni citarse como evidencia de capacidades.
- Los commits de este repositorio de modelo no corresponden a revisiones del kernel; la fuente de verdad es el repositorio de GitHub.
- No hay datos de sesgos, alucinación, límites de contexto ni rendimiento multilingüe porque no existe un modelo desplegable.
- La licencia Apache-2.0 cubre la documentación del repositorio; el material gráfico Orbit v2 se distribuye bajo CC BY 4.0.

## Enlaces

- Repositorio de modelo: https://huggingface.co/SZLHOLDINGS/YARQA-ATTN
- Repositorio de kernel: https://huggingface.co/kernels/SZLHOLDINGS/YARQA-ATTN
- Fuente de verdad en GitHub: https://github.com/szl-holdings/YARQA-ATTN
- Organización en GitHub: https://github.com/szl-holdings
- Auditoría orgánica de modelos: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Recursos de marca: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
