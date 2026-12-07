# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v2-merged-GGUF es una version cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged, publicado por SZLHOLDINGS. El modelo base parte de la familia Qwen 3.5 en su variante de 0,8 mil millones de parametros (752.393.024 parametros reales segun los safetensors del modelo original) y ha sido ajustado especificamente para tareas de agente sobre recibos, segun indica el nombre del repositorio.

La relevancia de esta publicacion es doble: por un lado ofrece un modelo pequeno (sub-1B) especializado en un dominio concreto de extraccion y procesamiento documental, lo que permite despliegue en hardware modesto; por otro lado, la cuantizacion Q4_K_M reduce el peso del repositorio a 0,5 GB, facilitando su ejecucion en CPU y GPUs de consumo.

La model card del autor es deliberadamente minimalista: solo documenta el proceso de cuantizacion y la licencia, sin aportar datos sobre arquitectura, entrenamiento, idiomas o capacidades. Toda la informacion tecnica adicional de esta ficha se deriva del identificador del modelo, del recuento de parametros y de las convenciones de la familia Qwen, y se marca explicitamente como no disponible cuando no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, segun el identificador del modelo; detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen 3.5 con aproximadamente 752 millones de parametros, ajustado por SZLHOLDINGS para tareas de agente sobre recibos (receipt agent). La model card no detalla la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se especifica si el ajuste fue un fine-tuning completo o un adaptador fusionado (merged), aunque el sufijo "merged" del identificador sugiere que se fusionaron pesos de un adaptador con el modelo base.

La unica innovacion tecnica documentada es el proceso de cuantizacion: Q4_K_M generado a partir del modelo merged durante una "estate acceleration campaign" sobre GPUs A6000, con fecha 2026-12-02. El autor declara explicitamente "facts only; no capability claims", es decir, no reclama capacidades concretas para el modelo. No hay informacion sobre atencion lineal, decodificacion especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Procesamiento de recibos: el identificador "receiptagent" sugiere extraccion de datos estructurados, interpretacion de tickets y tareas de agente sobre documentos de compra; no hay documentacion que lo confirme mas alla del nombre.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a traves de la infraestructura de Inference Endpoints de Hugging Face.
- Tool calling y function calling: no disponible (no documentado).
- Razonamiento multi-paso y agentes: no disponible (el nombre sugiere orientacion a agentes, pero no hay especificacion).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Extraccion de datos de recibos y tickets: el modelo puede recibir el texto OCR de un recibo y devolver campos estructurados (comercio, fecha, importe, impuestos, lineas de detalle). Su tamano sub-1B permite ejecutarlo en local dentro de un pipeline de digitalizacion de gastos sin enviar documentos sensibles a la nube.
- Clasificacion y enrutado de documentos de gasto: dado un texto de recibo, determinar categoria contable, moneda o si requiere revision manual, integrandolo como primer paso de un flujo de contabilidad automatizada.
- Agente de atencion al usuario sobre tickets de compra: conversaciones multi-turno donde el usuario consulta dudas sobre un recibo concreto, con el modelo manteniendo el contexto del documento en la ventana de conversacion.
- Procesamiento por lotes en CPU: con 0,5 GB en Q4_K_M, puede desplegarse con llama.cpp u Ollama en servidores sin GPU para procesar grandes volumenes de recibos nocturnos, priorizando coste sobre latencia.
- Prototipado rapido de agentes documentales: gracias a la licencia Apache 2.0 y al formato GGUF, sirve como base para experimentar con flujos de agentes sobre documentos antes de escalar a modelos mayores.
- Asistente de conciliacion de gastos: integrado en una herramienta de finanzas personales o empresariales, el modelo puede comparar lineas de recibos con extractos bancarios y senalar discrepancias en un dialogo guiado.
- Despliegue en el borde (edge): al caber en GPUs de consumo y en CPU, puede ejecutarse en un portatil o dispositivo local para tareas de captura de recibos en movilidad, sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,7 GB para los pesos en Q4_K_M; con overhead de contexto y cache KV, el consumo tipico se situa en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A6000, A100 y H100 sin aprovechar su capacidad, ya que el modelo es muy pequeno.
- GPU de consumo: si, cabe holgadamente en cualquier GPU consumer moderna e incluso en iGPUs con memoria unificada.
- CPU: viable con llama.cpp u Ollama; el modelo completo en Q4_K_M ocupa 0,5 GB en disco y puede mantenerse en RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; tambien puede servirse via Hugging Face Inference Endpoints (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v2-merged-GGUF | 752 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en recibos, sin benchmarks publicados |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista de referencia en el rango sub-1B; si tiene benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1 540 M | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad general, mas pesado; benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1 711 M | 8 192 tokens | Apache 2.0 | safetensors, GGUF | Alternativa pequena generalista con evaluaciones publicadas |

La comparacion con los modelos de la tabla es orientativa: no existen datos publicados del modelo de SZLHOLDINGS que permitan contrastar calidad, por lo que la eleccion frente a un generalista del mismo rango debe basarse en pruebas propias sobre el dominio de recibos.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card no describe arquitectura, datos de entrenamiento, idiomas ni capacidades; cualquier uso en produccion requiere evaluacion empirica previa.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o importes en la extraccion de recibos; se recomienda validacion determinista posterior (checksums, reglas de negocio) antes de persistir datos.
- Sesgos: no disponibles; no se ha publicado informacion sobre sesgos ni sobre la composicion del dataset de ajuste.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto ni que idiomas maneja con solvencia.
- Especializacion estrecha: el ajuste orientado a recibos puede degradar el rendimiento en tareas generales frente al modelo base Qwen 3.5 del que deriva.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor no ofrece garantias ni soporte.
- Trazabilidad limitada: el proceso de cuantizacion se describe en una sola linea, sin publicar scripts ni configuracion exacta de llama.cpp empleada.
- Fecha de publicacion futura en los metadatos (diciembre de 2026): conviene verificar la procedencia del repositorio antes de integrarlo en pipelines criticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF
- Modelo base merged: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
