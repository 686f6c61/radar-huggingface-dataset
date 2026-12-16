# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF

## Resumen

`szl-receiptagent-qwen35-0.8b-v2-merged-GGUF` es la version cuantizada en GGUF (Q4_K_M) del modelo `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged`, un modelo de generacion de texto de aproximadamente 752 millones de parametros derivado de la familia Qwen 3.5 (segun indica el nombre) y publicado por SZLHOLDINGS. El modelo se presenta como un "receipt agent", es decir, un asistente conversacional orientado a tareas de procesamiento de recibos, aunque la model card no detalla capacidades concretas.

La relevancia practica del artefacto esta en su formato: al estar cuantizado en Q4_K_M y ocupar unos 0,5 GB en el repositorio, puede ejecutarse en hardware muy modesto (incluso CPU o GPUs de consumo con poca VRAM), lo que lo hace util para despliegues en el borde o entornos con recursos limitados. La licencia es Apache 2.0, permisiva para uso comercial.

La informacion publicada por el autor es escasa: la model card se limita a trazar la procedencia de la cuantizacion y enlaces a un libro de recibos ("receipts ledger") del denominado "SZL estate", sin aportar datos sobre entrenamiento, arquitectura interna, contexto o rendimiento. Todo dato no confirmado se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere derivacion de Qwen 3.5; arquitectura interna no documentada) |
| Parametros totales | 752.393.024 (~0,75 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde el repo merged en safetensors presumiblemente) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El identificador `qwen35-0.8b` sugiere que se trata de un modelo de la familia Qwen 3.5 de aproximadamente 0,8 mil millones de parametros, pero la model card no confirma la arquitectura (transformer denso, atencion lineal, etc.), ni el numero de capas, dimensiones o mecanismos de atencion.

Tampoco se documentan datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas. La unica informacion de proceso es que el GGUF Q4_K_M se genero el 2026-12-02 en una "estate acceleration campaign 1" sobre GPUs A6000, a partir del repositorio `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged`. El sufijo `v2-merged` sugiere que el modelo base es el resultado de una fusion (merge) de pesos, pero no se especifica la tecnica.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Orientacion declarada a tareas de "receipt agent" (procesamiento de recibos), aunque la model card no describe el formato de entrada/salida ni las tareas concretas.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que indica que puede servirse mediante la infraestructura de Inference Endpoints del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el nombre sugiere uso como agente, pero no hay documentacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de datos de recibos en el borde: el modelo, con ~0,75 B de parametros en Q4_K_M, cabe en dispositivos con poca memoria y puede ejecutarse localmente para extraer campos estructurados (fecha, importe, comercio) de texto OCR de recibos, evitando enviar datos financieros a la nube.
- Clasificacion y enrutado de documentos de gasto: por su tamano reducido y licencia Apache 2.0, puede integrarse en pipelines de contabilidad para categorizar recibos antes de pasarlos a un modelo mayor.
- Asistente conversacional de bajo coste para consultas sobre gastos: el tag `conversational` y la ventana de contexto no documentada permiten usarlo en dialogos cortos de soporte interno sobre politicas de reembolso.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido de 0,5 GB, puede copiarse a entornos sin conexion y servirse con llama.cpp u Ollama sin dependencias externas.
- Prototipado rapido de agentes de recibos: util como modelo de referencia para validar prompts y flujos de agente antes de escalar a modelos mayores de la misma familia.
- Inferencia en CPU para pruebas de integracion: su tamano permite ejecutar tests automatizados de pipelines de generacion de texto en CI sin GPU, reduciendo costes.
- Fine-tuning ligero o adaptacion con LoRA: al estar bajo licencia Apache 2.0 y tener un tamano manejable, es candidato para ajuste especifico en dominios de contabilidad o facturacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 0,5 GB; con overhead de contexto y KV cache, se estima un uso de entre 1 y 2 GB de memoria para ventanas de contexto moderadas (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM es suficiente; no se requieren A100 ni H100. El autor menciona A6000 solo para el proceso de cuantizacion, no para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints (no confirmado para GGUF).
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una generacion en tiempo real en GPU consumer y decenas de tokens por segundo en CPU moderna, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v2-merged-GGUF | ~0,75 B | No disponible | Apache 2.0 | GGUF | Cuantizacion Q4_K_M de un modelo derivado de Qwen 3.5 |
| Qwen 3.5 0.8B (familia base) | ~0,8 B | No disponible en esta ficha | Apache 2.0 (habitual en Qwen) | Safetensors / GGUF | Modelo base del que parece derivar; no confirmado por el autor |
| Llama 3.2 1B Instruct | ~1,2 B | 128 K | Llama Community License | Safetensors / GGUF | Alternativa generalista de tamano similar, con contexto documentado |
| Gemma 2 2B | ~2,6 B | 8 K | Gemma Terms of Use | Safetensors / GGUF | Mayor tamano y contexto mas corto; licencia menos permisiva |

La comparativa se basa en modelos de la misma categoria (sub-3B para generacion de texto). Los datos de Qwen 3.5 0.8B no estan confirmados en la informacion proporcionada, por lo que la fila correspondiente debe tomarse como referencia aproximada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado. En modelos de ~0,75 B el riesgo de alucinacion es estructuralmente alto en tareas factuales o de extraccion sin formato estricto.
- Limitaciones de contexto o idioma: no disponibles. No se documenta la ventana de contexto ni los idiomas soportados; el nombre sugiere foco en ingles o chino (Qwen), pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la model card.
- Caveats para produccion: la model card no documenta capacidad real, formato de prompt, ni comportamiento esperado; el autor declara explicitamente "facts only; no capability claims". No se recomienda usar el modelo en produccion sin validacion propia.
- Trazabilidad: la model card incluye enlaces a un "receipts ledger" del autor; la verificacion de procedencia depende de esos recursos externos.
- Fecha: el modelo fue creado el 2026-12-02 y actualizado el 2026-12-15; la informacion puede quedar desactualizada.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF
- Repositorio fuente (merged): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Repositorio GitHub del autor: https://github.com/szl-holdings/szl-forge
- Receipts ledger (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
- Auditoria de cobertura de cards: mesh/2026-12-06/ouroboros/dec6-receipts-coverage-20261206/RECEIPTS_COVERAGE.md (referencia interna del autor, no es una URL publica verificable)
