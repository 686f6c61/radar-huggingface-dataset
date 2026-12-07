# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF

## Resumen

SZL-Forge-1.5B-ReceiptAgent-GGUF es una version cuantizada en formato GGUF (concretamente Q4_K_M) del modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent, publicado por el usuario SZLHOLDINGS en Hugging Face. El modelo esta especializado, segun su nombre, en tareas de procesamiento de recibos (receipt agent), lo que sugiere un ajuste fino orientado a extraccion de informacion estructurada a partir de imagenes o texto de tickets y facturas. Cuenta con 1.543.714.304 parametros totales y un tamano de repositorio de 1,0 GB, coherente con una cuantizacion Q4_K_M de un modelo de aproximadamente 1,5 mil millones de parametros.

La model card es extremadamente escueta: se limita a indicar que se trata de una cuantizacion GGUF Q4_K_M realizada el 2 de diciembre de 2026 a partir del modelo original, en el marco de una "estate acceleration campaign 1" sobre GPUs A6000, y explicita que solo incluye hechos, sin afirmaciones de capacidades. No se proporciona informacion sobre arquitectura, datos de entrenamiento, idiomas, contexto ni benchmarks.

Su relevancia actual es limitada pero concreta: ofrece una version ligera y desplegable en hardware de consumo de un modelo pequeno orientado a una tarea vertical (procesamiento de recibos), con licencia Apache 2.0 que permite uso comercial. No obstante, la ausencia de documentacion tecnica obliga a tratar cualquier afirmacion sobre su calidad con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion Q4_K_M); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. Por el numero de parametros (1,5B) y el tag "conversational", cabe suponer una arquitectura transformer decoder-only de tipo conversacional, pero esto no se confirma en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado.

La unica innovacion tecnica documentada es el proceso de cuantizacion: el modelo se genero como GGUF Q4_K_M el 2 de diciembre de 2026 a partir del modelo original, en una campana de aceleracion sobre GPUs A6000. La model card indica explicitamente que solo contiene hechos y ninguna afirmacion de capacidades, lo que refuerza la falta de datos sobre entrenamiento.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" sugiere soporte para dialogos multi-turno, aunque no se detalla su alcance.
- Procesamiento de recibos: el nombre del modelo indica especializacion en tareas de agente sobre recibos (posible extraccion de campos, totales, fechas o lineas de detalle), si bien no se documenta el formato de entrada ni de salida.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse a traves de infraestructura compatible con endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de datos de recibos y tickets: dado el nombre del modelo, se usaria para convertir texto de recibos en campos estructurados (comercio, fecha, importe, impuestos); su tamano de 1,5B permite ejecucion en CPU o GPU modesta.
- Digitalizacion de gastos en pymes: integrado en un pipeline de contabilidad para procesar lotes de tickets y generar registros de gasto, aprovechando la licencia Apache 2.0 para uso comercial.
- Automatizacion de la gestion de notas de gastos: el modelo podria validar y normalizar lineas de recibos antes de enviarlas a un sistema ERP, con despliegue local mediante llama.cpp u Ollama.
- Prototipado rapido de agentes documentales: al ser un GGUF ligero, sirve para experimentar con flujos de agente sobre documentos en entornos con recursos limitados antes de escalar a modelos mayores.
- Clasificacion y enrutado de documentos financieros: un modelo pequeno y cuantizado puede etiquetar recibos por categoria o detectar anomalias en un servicio de bajo coste.
- Despliegue en el borde (edge): con 1,0 GB de pesos en Q4_K_M, es viable en dispositivos con poca memoria para procesar recibos localmente sin enviar datos sensibles a la nube.
- Asistente conversacional de soporte para consultas sobre gastos: el tag conversacional permitiria responder preguntas sobre recibos procesados en un chat interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB para los pesos en Q4_K_M, mas overhead de contexto y KV cache (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de gama baja o media.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en infraestructura de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-GGUF | 1,5B | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en recibos; documentacion minima |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Modelo generalista con benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Generalista ligero con evaluaciones publicadas |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del modelo SZL que permitan una comparacion cuantitativa. Los datos de contexto de los modelos alternativos provienen de sus model cards publicas y deben verificarse en la fuente original.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay informacion sobre arquitectura, datos de entrenamiento, idiomas ni contexto, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no puede descartarse que el modelo invente campos o importes en tareas de extraccion de recibos.
- Especializacion estrecha: el ajuste orientado a recibos puede degradar su rendimiento en tareas generales de conversacion o codigo.
- Idiomas no declarados: se desconoce si soporta castellano u otros idiomas, por lo que su uso en produccion multilingue es arriesgado.
- Sesgos: no disponibles; al no documentarse el dataset, no pueden evaluarse sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Procedencia: el modelo base y la cuantizacion los publica el mismo usuario (SZLHOLDINGS), sin que consten validaciones externas; conviene tratarlo como experimental.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
