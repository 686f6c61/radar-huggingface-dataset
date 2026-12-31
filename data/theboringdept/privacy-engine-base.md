# TheBoringDept/privacy-engine-base

## Resumen

`privacy-engine-base` es un modelo de reconocimiento de entidades nombradas (NER) especializado en detección y redacción de información personal identificable (PII) en texto en inglés. Lo desarrolla TheBoringDept y está construido sobre el backbone `jhu-clsp/ettin-encoder-17m`, un encoder ModernBERT en minúsculas y mayúsculas de 16,9 millones de parámetros, afinado con un esquema de etiquetado BIO de 71 etiquetas.

El modelo se distribuye exclusivamente en formato ONNX con cuantización INT8 obtenida mediante QAT (quantization-aware training) y una estrategia `dynamic_selective` que mantiene en FP32 la cabeza clasificadora y las proyecciones de salida para evitar el colapso de outliers de GeGLU y RoPE propios de ModernBERT. El paquete completo ocupa unos 60 MB (`detector.onnx` de 59,58 MB más `tokenizer.json` de 3,58 MB), sin necesidad de PyTorch en tiempo de inferencia.

Su relevancia práctica reside en el rendimiento en CPU: 12,6 ms de latencia p50 en Python con un hilo y 9,07 ms en el CLI de Rust, con un consumo pico de RAM de 250,3 MB en Python y 196,7 MB en Rust, alcanzando 278,7 documentos por segundo en 4 núcleos. Esto lo sitúa como una opción viable para redacción de PII en línea dentro de pipelines de datos o servicios backend sin acelerador GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (backbone `jhu-clsp/ettin-encoder-17m`), cased, cabeza de clasificación token-level con esquema BIO de 71 etiquetas |
| Parametros totales | 16.881.479 (16,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con QAT y cuantización selectiva dinámica (`dynamic_selective`); cabeza y proyecciones de salida en FP32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (backbone MIT; SDK y código de entrenamiento Apache-2.0) |
| Formato de pesos | ONNX (`detector.onnx`, 59,58 MB) + `tokenizer.json` (3,58 MB) + `model.json` |
| Libreria | onnx |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte del encoder ModernBERT `jhu-clsp/ettin-encoder-17m` y añade una cabeza de clasificación token-level con 71 etiquetas BIO para etiquetado NER. El entrenamiento se realizó en dos fases: primero un fine-tuning continuado desde `base-ettin-17m-v2-fp32` durante 1 época con `--freeze-layers 1`, precisión bf16, `outside_weight=0.90`, `critical_boost=1.25` y `org_boost=1.35`; después una época ligera de QAT con fake-quant STE sobre 5.000 documentos y `act_clip=12.0`. La cuantización `dynamic_selective` mantiene en FP32 el clasificador y las proyecciones `Wo`/output para preservar la estabilidad numérica de GeGLU y RoPE.

El conjunto de datos de entrenamiento consta de 22.817 documentos de entrenamiento, 1.150 de desarrollo y 1.150 de calibración. Combina corpus permisivos multi-dominio de PII, 3.000 textos reales sin PII cribados, 1.500 hard negatives operacionales y 1.500 negativos sintéticos limpios. Se excluyeron los digests de los paneles A–H y se aplicó deduplicación MinHash LSH con umbral 0,75 (142 descartes). La paridad entre PyTorch y ONNX en FP32 presenta una diferencia máxima de 3,2e-5. En calibración, con `temperature=0.85` y `threshold=0.35`, se obtienen span=0,9583, crit=0,9723, clean=0,9733 y F1=0,9393.

## Capacidades

- Detección de entidades PII en texto en inglés con 71 etiquetas BIO (nombres, correos, organizaciones, secretos críticos, etc.).
- Redacción de PII: la API `PrivacyEngine.protect()` devuelve el texto con las entidades sustituidas o marcadas.
- Clasificación de texto limpio frente a texto con PII, con métricas específicas de falsos positivos en prosa técnica y operativa.
- Inferencia en CPU sin dependencias de PyTorch, mediante ONNX Runtime.
- Ejecución tanto desde Python como desde un CLI en Rust.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo procesa cada línea o registro en unos 12,6 ms en Python con un hilo, lo que permite enmascarar correos, nombres y organizaciones antes de escribir en sistemas de observabilidad.
- Anonimización previa a entrenamiento de modelos: con 278,7 documentos por segundo en 4 núcleos, se pueden cribar corpus de texto antes de incorporarlos a datasets de entrenamiento, reduciendo la exposición de datos personales.
- Cumplimiento en pipelines de datos: integrado como etapa de preprocesado, detecta secretos críticos con una recall de 99,38% en los paneles D/E/F, útil para evitar fugas de credenciales en exportaciones.
- Atención al cliente: redacción de transcripciones o tickets antes de almacenarlos o enviarlos a sistemas de análisis, manteniendo la prosa limpia con una tasa de falsos positivos de 0,0012 en el panel H.
- Procesamiento de documentos técnicos: el modelo preserva prosa técnica no vista con 0,960 en el panel H, por lo que es adecuado para redactar documentación interna sin degradar el contenido.
- Despliegue en entornos con recursos limitados: el CLI en Rust consume 196,7 MB de RSS pico, lo que permite ejecutarlo en contenedores pequeños o dispositivos edge sin GPU.
- Filtrado de datos en tiempo real: la latencia p50 de 9,07 ms en Rust permite su uso en proxies o gateways que inspeccionan peticiones antes de reenviarlas.

## Benchmarks y rendimiento

Resultados held-out sobre 2.585 documentos en inglés (8 paneles):

| Runtime | A (p50) | B | D | E | F | C Cln | G Cln (FP) | H Cln (FP) | mSpan | mCrit | mCln |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|
| Python (1t) | 0,974 (12,6 ms) | 0,874 | 0,963 | 0,986 | 0,991 | 1,000 | 0,810 (0,0141) | 0,960 (0,0012) | 0,9576 | 0,9938 | 0,9235 |
| Rust CLI (1t) | 0,981 (9,07 ms) | 0,874 | 0,963 | 0,986 | 0,996 | 1,000 | 0,810 | 0,960 | 0,9598 | 0,9927 | 0,9235 |

Mejoras respecto a la ejecución anterior `v2-i8`: preservación de prosa limpia cotidiana (panel G) +32,6 puntos (0,484 → 0,810); prosa técnica no vista (panel H) +7,0 puntos (0,890 → 0,960); prosa segura complicada (panel C) 100% con 0,0000 de FP por carácter; recall de secretos críticos 99,38% (100% en paneles D/E/F).

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para inferencia en CPU con ONNX Runtime.
- RAM pico: 250,3 MB en Python y 196,7 MB en el CLI de Rust.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en cualquier CPU moderna; no requiere GPU de consumo ni aceleradores.
- Opciones de despliegue: ONNX Runtime (Python), CLI en Rust; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,6 ms p50 (Python, 1 hilo) y 9,07 ms p50 (Rust, 1 hilo); 278,7 documentos por segundo en 4 núcleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `privacy-engine-base` | 16,9 M | no disponible | MIT | ONNX, CPU | mSpan 0,9598, mCrit 0,9927 (Rust) |
| `privacy-engine-pro` | no disponible | no disponible | no disponible | referenciado por el autor | mSpan 0,9673 (Rust), mayor recall en los 5 paneles PII |
| `jhu-clsp/ettin-encoder-17m` | 17 M | no disponible | MIT | checkpoint backbone | Backbone base sin cabeza de PII |
| Otros NER PII en inglés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés y solo texto: no cubre otros idiomas ni modalidades como audio o imagen.
- No es una certificación regulatoria, ni una garantía universal de seguridad, ni ofrece garantías de privacidad diferencial.
- Riesgo de falsos positivos en prosa limpia: 0,810 en el panel G (FP 0,0141) y 0,960 en el panel H (FP 0,0012).
- El panel B obtiene 0,874, el valor más bajo del conjunto de métricas, lo que indica margen de mejora en esa categoría de entidades.
- No se documenta la longitud máxima de contexto soportada; secuencias muy largas pueden requerir troceado.
- Uso comercial permitido por licencia MIT, pero el SDK y el código de entrenamiento son Apache-2.0, por lo que conviene revisar ambas licencias en productos derivados.
- El modelo no genera texto ni razona: cualquier flujo que requiera explicaciones o decisiones debe añadir una capa adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción externa.

## Enlaces

- Hugging Face: https://huggingface.co/TheBoringDept/privacy-engine-base
- Backbone: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
