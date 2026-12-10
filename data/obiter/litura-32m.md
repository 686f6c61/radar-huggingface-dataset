# Obiter/litura-32m

## Resumen

Litura-32M es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII) en documentos legales del Reino Unido. Lo desarrolla Obiter y se construye a partir del backbone encoder Ettin de 32 millones de parámetros (`jhu-clsp/ettin-encoder-32m`), un encoder de 12 capas con licencia MIT. El modelo está pensado para ejecutarse íntegramente en el dispositivo (on-device), sin inferencia alojada, tanto en navegador mediante Transformers.js (WebGPU fp16 y WASM SIMD q8) como en escritorio y Node sobre CPU.

El problema que resuelve es concreto: la anonimización de textos legales británicos (declaraciones de testigos, escritos, correspondencia, documentación médica del NHS, datos bancarios) antes de su publicación o compartición. A diferencia de los detectores genéricos de PII, Litura-32M incorpora como negativos duros (etiqueta `O`) entidades que se parecen a PII pero no deben redactarse: jueces británicos, citas neutrales, estatutos, direcciones de tribunales (Royal Courts of Justice, Strand), despachos de abogados, chambers, direcciones de hospitales del NHS y sedes bancarias.

Su relevancia actual radica en el tamaño (31,9 M de parámetros) y en el despliegue: artefactos ONNX de 37,85 MB (INT8) y 61,44 MB (FP16), lo que permite anonimizar en el propio navegador sin enviar documentos sensibles a un servidor. Es un modelo muy reciente (publicado en diciembre de 2026) con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/Ettin), 12 capas |
| Parametros totales | 31,9 M (32 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas deslizantes de 480 tokens con solapamiento de 64 tokens |
| Tipos de cuantizacion | FP32, FP16, INT8 (q8, con `mlp/Wo` preservado) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx, model_q8.onnx / model_quantized.onnx); repo de 0,2 GB |
| Tarea | Token classification (35 etiquetas BIO) |
| Libreria | transformers.js (`@huggingface/transformers`) |
| Modelo base | jhu-clsp/ettin-encoder-32m |

## Arquitectura y entrenamiento

Litura-32M es un encoder transformer de 12 capas derivado de Ettin-encoder-32m, un modelo de la familia ModernBERT orientado a eficiencia. Se ha afinado como clasificador de tokens con un esquema BIO de 35 etiquetas que cubre nombres de pila, apellidos, correo electrónico, teléfono, URL, identificadores fiscales, cuentas bancarias, códigos de routing, identificadores gubernamentales (NINO británico y números NHS de 10 dígitos), pasaporte, permiso de conducir, número de edificio, nombre de calle, dirección secundaria, ciudad, provincia/estado y código postal (postcodes británicos).

El preprocesado aplica ventanas deslizantes de 480 tokens con 64 de solapamiento y normalización de guiones a espacios. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles. La innovación principal es la estrategia de negativos duros: se entrenan explícitamente como `O` entidades del dominio legal británico que superficialmente se parecen a PII (nombres de jueces, citas neutrales, estatutos, direcciones de tribunales, despachos, chambers, hospitales del NHS y sedes bancarias), lo que reduce la sobrerredacción en documentos jurídicos.

## Capacidades

- Detección y clasificación de PII en 17 categorías de entidad mediante 35 etiquetas BIO.
- Redacción de entidades en documentos legales británicos con baja sobrerredacción (0,36 % de caracteres sobrerredactados en el benchmark TAB).
- Inferencia 100 % on-device en navegador (WebGPU fp16, WASM SIMD q8) y en escritorio/Node (CPU q8), sin llamadas a servicios alojados.
- Procesamiento de documentos largos mediante ventanas deslizantes de 480 tokens con solapamiento.
- Manejo de dominios especializados: declaraciones de testigos, escritos procesales, documentación médica del NHS, datos bancarios (sort codes, IBAN, routing numbers) y postcodes.
- Distinción de negativos duros del dominio legal (jueces, citas neutrales, estatutos, direcciones institucionales).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de tokens, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Anonimización de documentos legales antes de su publicación: el modelo detecta nombres, direcciones y datos bancarios en declaraciones de testigos y escritos, y permite sustituirlos por marcadores antes de difundir el texto.
- Redacción de PII en el navegador para bufetes y juzgados: al ejecutarse con WebGPU/WASM vía Transformers.js, el documento nunca sale del equipo del usuario, lo que encaja con requisitos de confidencialidad y RGPD/UK GDPR.
- Preparación de datasets jurídicos para investigación: permite limpiar corpus de sentencias del TEDH (como en el benchmark TAB) antes de su uso en entrenamiento o análisis estadístico.
- Cumplimiento en la gestión de expedientes médicos del NHS: detecta números NHS de 10 dígitos, direcciones de hospitales y datos de pacientes en documentación clínica.
- Protección de datos en correspondencia bancaria: identifica cuentas, códigos de routing, IBAN y sort codes en comunicaciones financieras para su redacción automatizada.
- Preprocesado en pipelines de publicación de resoluciones judiciales: integrado como paso previo a la indexación o difusión pública, con ventanas de 480 tokens que cubren documentos extensos.
- Filtrado de PII en herramientas de escritorio y extensiones: al pesar 37,85 MB en INT8, puede empaquetarse en aplicaciones de escritorio o extensiones de navegador sin infraestructura de servidor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Dev set propio de derecho británico (30 documentos PII: declaraciones, cartas, escritos, NHS/médico, banca/sort codes/IBAN, postcodes, contraste tribunal-domicilio) | Recall de solapamiento NER crudo | 94,64 % |
| Mismo dev set | F1 estricto BIO (seqeval) | 0,710 |
| Mismo dev set | Recall estricto | 0,793 |
| TAB (`ildpil/text-anonymization-benchmark`, 200 sentencias del TEDH no vistas) | Recall de identificadores directos | 0,6677 |
| TAB | Recall de todas las máscaras | 0,2406 |
| TAB | Sobrerredacción de caracteres | 0,36 % |

| Artefacto ONNX | Precision | Tamano | Paridad argmax vs FP32 | Runtime objetivo |
|---|---|---|---|---|
| model_fp16.onnx | FP16 | 61,44 MB | 100,00 % | WebGPU en navegador |
| model_q8.onnx / model_quantized.onnx | INT8 | 37,85 MB | 99,48 % | WASM / CPU |
| model.onnx | FP32 | 122,46 MB | 100,00 % (referencia) | Referencia |

No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo es muy ligero; en FP32 ocupa 122,46 MB, en FP16 61,44 MB y en INT8 37,85 MB de pesos. La memoria total de trabajo es del orden de cientos de MB, apta para cualquier equipo moderno.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; en servidor no requiere GPU dedicada, ya que está diseñado para CPU y aceleración web.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con WebGPU; también funciona en CPU sin GPU.
- Opciones de despliegue: `@huggingface/transformers` (Transformers.js) con `device: 'webgpu'` y `dtype: 'fp16'`, o `device: 'wasm' | 'cpu'` con `dtype: 'q8'`; artefactos ONNX compatibles con runtimes ONNX estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en `jhu-clsp/ettin-encoder-32m` (mismo backbone, licencia MIT, 32 M de parámetros), pero no se han publicado comparaciones directas con otros detectores de PII.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Litura-32M | 31,9 M | Ventanas de 480 tokens | MIT | PII legal británica, on-device |
| jhu-clsp/ettin-encoder-32m | 32 M | No disponible | MIT | Encoder base (no especializado en PII) |
| Otros detectores de PII | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no cubre documentos en otras lenguas.
- Especializado en el dominio legal británico: su rendimiento puede degradarse en otros dominios o jurisdicciones.
- El recall de todas las máscaras en TAB es bajo (0,2406), lo que indica que puede dejar sin redactar entidades no directas; el recall de identificadores directos es 0,6677, por lo que no garantiza cobertura total.
- El F1 estricto BIO en su propio dev set es 0,710, lo que refleja errores de frontera en las entidades; conviene revisión humana en flujos de producción sensibles.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos y falsos positivos en la clasificación.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT, que permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para cumplimiento normativo.
- Modelo muy reciente y sin tracción (0 descargas, 0 likes), sin validación comunitaria independiente.
- La ventana de 480 tokens obliga a trocear documentos largos; el solapamiento de 64 tokens mitiga pero no elimina los errores en los límites de ventana.

## Enlaces

- Hugging Face: https://huggingface.co/Obiter/litura-32m
- Repositorio de código y configuraciones: https://github.com/ObiterDictum/litura
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Benchmark TAB: https://huggingface.co/datasets/ildpil/text-anonymization-benchmark
