# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF

## Resumen

SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF es una cuantizacion GGUF Q4_K_M del modelo base SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged, publicado por SZLHOLDINGS bajo licencia Apache 2.0. Por el nombre del repositorio y su genealogia (deriva de la familia Qwen 3.5 en version 0.8B), se trata de un modelo de generacion de texto orientado a tareas de agente sobre recibos y documentos financieros, con pesos completos de aproximadamente 752 millones de parametros.

El modelo se distribuye en formato GGUF, lo que permite su ejecucion en entornos con recursos limitados mediante llama.cpp, Ollama o motores compatibles. El repositorio ocupa 0,5 GB, coherente con una cuantizacion Q4_K_M de un modelo de menos de mil millones de parametros.

La relevancia actual es acotada: la model card es deliberadamente escueta ("facts only; no capability claims") y se limita a documentar procedencia, auditoria y trazabilidad dentro del ecosistema SZL, sin publicar especificaciones de entrenamiento, capacidades ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen 3.5 segun el identificador) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El identificador del modelo sugiere que deriva de la familia Qwen 3.5 en su variante de 0,8B parametros, pero la model card no lo confirma ni detalla modificaciones realizadas sobre el modelo base.

La unica informacion tecnica documentada es el proceso de cuantizacion: los pesos se convirtieron a GGUF Q4_K_M a partir del repositorio merged original, en una campana denominada "estate acceleration campaign 1" ejecutada sobre GPUs A6000 el 2 de diciembre de 2026. La model card insiste en que solo recoge hechos verificables, sin afirmaciones de capacidad.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag conversational).
- Orientacion declarada a tareas de agente sobre recibos ("receiptagent"), aunque no se detallan las funciones concretas.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta capacidad multilingue ni idiomas concretos.

## Casos de uso

- Extraccion y clasificacion de recibos: un modelo de 0,8B cuantizado en Q4_K_M es adecuado para ejecutarse localmente en entornos de bajo coste y procesar lotes de recibos en tareas de extraccion estructurada, siempre que se valide su calidad con datos propios, ya que no hay evaluaciones publicadas.
- Clasificacion de gastos en pipelines de contabilidad: el tamano reducido permite desplegarlo en CPU o en GPUs de consumo para preclasificar documentos antes de enviarlos a un modelo mayor.
- Automatizacion de back-office en entornos con privacidad estricta: al ejecutarse en local con llama.cpp u Ollama, evita enviar documentos financieros a servicios externos.
- Prototipado rapido de agentes documentales: la licencia Apache 2.0 y el formato GGUF facilitan experimentar en portatiles sin infraestructura dedicada.
- Filtrado previo en sistemas RAG: usar el modelo como primera etapa para decidir que documentos requieren procesamiento mas profundo.
- Educacion e investigacion sobre modelos pequenos de agentes: sirve como referencia reproducible de un flujo de cuantizacion y publicacion con trazabilidad de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en Q4_K_M, segun el tamano del repositorio (0,5 GB) y el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF | 752M | no disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion del merged original; sin benchmarks |
| Qwen 3.5 0.8B (familia base) | ~0,8B | no disponible | Apache 2.0 (segun familia) | safetensors/GGUF | Modelo base del que deriva; no confirmado en la card |
| SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged | 752M | no disponible | Apache 2.0 | safetensors (presumible) | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de descripcion de capacidades: no es posible evaluar su calidad sin pruebas propias.
- La model card advierte explicitamente que no realiza afirmaciones de capacidad ("Facts only; no capability claims").
- No se documentan sesgos, idiomas soportados ni longitud de contexto, lo que dificulta su uso en produccion sin validacion previa.
- Riesgo de alucinacion inherente a modelos de 0,8B, especialmente en tareas de extraccion de datos financieros donde la precision es critica.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el entrenamiento impide verificar el cumplimiento de licencias de datos subyacentes.
- El tag de auditoria (szl-audit:2026-12-21) y la gobernanza SZL indican trazabilidad interna, pero no sustituyen a una evaluacion tecnica independiente.
- Fecha de creacion y auditoria en 2026: verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF
- Modelo base merged: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Ledger de recibos: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
