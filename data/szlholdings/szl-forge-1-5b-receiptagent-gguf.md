# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF

## Resumen

SZL-Forge-1.5B-ReceiptAgent-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent, publicada por el mismo autor SZLHOLDINGS. Se trata de un modelo de generacion de texto de aproximadamente 1.540 millones de parametros (1.543.714.304 exactos segun los pesos en safetensors del modelo original), orientado a tareas conversacionales y etiquetado por el autor como un agente especializado en recibos ("ReceiptAgent").

El modelo se distribuye bajo licencia Apache 2.0 y esta empaquetado en un repositorio de 1,0 GB, lo que es coherente con una cuantizacion de 4 bits de un modelo de 1,5B. La model card es extremadamente escueta: no incluye datos de arquitectura, contexto, composicion del dataset de entrenamiento ni resultados de benchmarks. El autor declara explicitamente "facts only; no capability claims", es decir, evita cualquier afirmacion sobre capacidades.

Su relevancia actual es limitada y practica: se trata de un checkpoint pequeno, cuantizado y desplegable en hardware de consumo, pensado para tareas de extraccion o procesamiento de informacion de recibos y documentos. No obstante, la ausencia de documentacion tecnica y de evaluaciones publicadas obliga a tratar cualquier uso en produccion con cautela y a validar el comportamiento de forma empirica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, no confirmado) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el tamano (1,5B) y la etiqueta de pipeline (text-generation), es plausible que se trate de un transformer decoder-only, pero el autor no lo confirma. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: GGUF Q4_K_M generado a partir del modelo original durante una "estate acceleration campaign 1" sobre GPUs A6000, con fecha 2026-12-02. La model card incluye un sistema de "receipts" (registros de procedencia) enlazados a un ledger de wave-logs y a una auditoria de cobertura de tarjetas del 2026-12-06. No hay innovaciones tecnicas declaradas (ni decodificacion especulativa, ni atencion lineal, ni modo thinking).

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en los tags del repo).
- Procesamiento y extraccion de informacion de recibos, segun el nombre del modelo ("ReceiptAgent"); no hay documentacion que detalle el alcance real de esta capacidad.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere despliegue via Inference Endpoints o APIs compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Extraccion de datos de recibos y facturas: el modelo podria recibir texto OCR de un recibo y devolver campos estructurados (fecha, importe, comercio, impuestos). Es adecuado por su tamano reducido y su orientacion declarada, aunque requiere validacion empirica.
- Clasificacion de documentos financieros: uso en pipelines de preprocesado para etiquetar tickets como gastos deducibles, personales o corporativos antes de un sistema contable.
- Asistente conversacional ligero en local: al ser un GGUF Q4_K_M de 1,5B, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama.
- Automatizacion de back-office contable: integracion en flujos que reciben lotes de recibos y necesitan un primer resumen o normalizacion de texto antes de la revision humana.
- Prototipado rapido de agentes documentales: su compatibilidad con endpoints permite desplegarlo como servicio y probar prompts de extraccion sin coste elevado de infraestructura.
- Filtrado y enrutado en produccion: por su baja latencia esperada (modelo pequeno cuantizado), puede usarse como primera etapa para decidir si un documento requiere un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con la cuantizacion Q4_K_M (el repo ocupa 1,0 GB), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en Inference Endpoints. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habria que usar el modelo base en safetensors para esos motores.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-GGUF | ~1,5B | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en recibos, documentacion escasa |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Modelo generalista ampliamente evaluado |
| Llama-3.2-1B-Instruct | ~1,2B | 128K (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF | Generalista, licencia con restricciones |
| SmolLM2-1.7B-Instruct | ~1,7B | 8K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Generalista ligero con benchmarks publicados |

La comparacion se limita a tamano, contexto declarado por terceros y licencia; no hay datos de rendimiento del modelo SZL que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican arquitectura, contexto, datos de entrenamiento ni idiomas, lo que impide evaluar su idoneidad con rigor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas de extraccion de recibos ni en generacion general.
- Riesgo de alucinacion: al ser un modelo pequeno y sin alineacion documentada, es probable que invente campos o cifras en tareas de extraccion; se recomienda validacion determinista posterior.
- Sesgos desconocidos: al no documentarse el dataset, no es posible anticipar sesgos linguisticos, culturales o de dominio.
- Limitaciones de idioma: no se declara soporte multilingue; el rendimiento en castellano es incierto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias; la responsabilidad legal recae en el usuario.
- Procedencia peculiar: la model card incluye enlaces a un sistema interno de "receipts" y auditorias del autor, sin valor tecnico para terceros; conviene no confundir esos registros con evaluaciones del modelo.
- Fecha de creacion futura (2026-12-02): el repositorio tiene marcas temporales posteriores a la fecha actual, lo que sugiere posible reetiquetado o practicas de publicacion no convencionales; verificar integridad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Ledger de receipts (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de receipts del autor: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
