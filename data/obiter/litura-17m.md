# Obiter/litura-17m

## Resumen

Litura-17M es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de datos de identificación personal (PII) en documentos legales del Reino Unido. Lo desarrolla Obiter y se distribuye bajo licencia MIT. Se trata de un modelo destilado a partir de `Obiter/litura-32m` sobre la arquitectura ModernBERT de `jhu-clsp/ettin-encoder-17m`, un encoder de 6 capas y 16,8 millones de parámetros. Resuelve un problema muy concreto: anonimizar nombres, direcciones, identificadores fiscales, cuentas bancarias, números de la seguridad social británica (NI) o del NHS en textos legales sin enviar los documentos a un servicio en la nube.

Su relevancia actual radica en que está diseñado para ejecutarse íntegramente en el dispositivo, tanto en navegador (WebGPU con fp16 o WASM SIMD con q8) como en CPU local mediante `@huggingface/transformers`. El artefacto INT8 ocupa 18,52 MB, lo que permite desplegarlo en teléfonos y equipos sin GPU. Incorpora 35 etiquetas BIO y está entrenado con negativos duros específicos del dominio jurídico británico (jueces, citas neutrales, sedes judiciales, despachos), lo que reduce falsos positivos en un contexto donde la precisión de la redacción es crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/ettin-encoder-17m`, 6 capas |
| Parámetros totales | 16.872.227 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 480 tokens con solapamiento de 64 tokens |
| Tipos de cuantización | FP32, FP16, INT8 (q8, con `mlp/Wo` preservado) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 6 capas con 16,8 millones de parámetros, tomado como backbone de `jhu-clsp/ettin-encoder-17m` y ajustado para clasificación de tokens con 35 etiquetas BIO. La inferencia se realiza mediante ventanas deslizantes de 480 tokens con 64 tokens de solapamiento y normalización de guiones a espacios. El proceso de destilación parte de `Obiter/litura-32m`, un modelo mayor del mismo autor, lo que permite reducir el tamaño manteniendo buena parte de la capacidad de detección.

El entrenamiento se orienta al dominio legal británico e incluye negativos duros: nombres de jueces, citas neutrales, estatutos, direcciones de tribunales del Reino Unido (por ejemplo Royal Courts of Justice, Strand), despachos de abogados, cámaras, direcciones de trusts y hospitales del NHS y sedes de bancos se etiquetan como `O` para evitar redactar entidades que no son PII. La taxonomía cubre 17 tipos de entidad: `GIVEN_NAME`, `SURNAME`, `EMAIL`, `PHONE`, `URL`, `TAX_ID`, `BANK_ACCOUNT`, `ROUTING_NUMBER`, `GOVERNMENT_ID` (NI y números NHS de 10 dígitos), `PASSPORT`, `DRIVERS_LICENSE`, `BUILDING_NUMBER`, `STREET_NAME`, `SECONDARY_ADDRESS`, `CITY`, `STATE` y `ZIP_CODE` (códigos postales británicos). No se documentan detalles sobre volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a un modelo de clasificación de este tipo.

## Capacidades

- Detección de entidades PII en texto legal en inglés con 35 etiquetas BIO.
- Redacción de identificadores directos: nombres, correo, teléfono, URL, identificadores fiscales, cuentas bancarias, números de routing, documentos de identidad, pasaporte, permiso de conducir.
- Redacción de direcciones estructuradas: número de edificio, calle, dirección secundaria, ciudad, estado y código postal británico.
- Distinción de negativos duros del dominio jurídico: jueces, citas neutrales, estatutos, sedes judiciales, despachos y sedes corporativas no se marcan como PII.
- Ejecución en dispositivo: WebGPU (fp16) y WASM SIMD (q8) en navegador; CPU (q8) en escritorio y Node.
- Integración con la librería `@huggingface/transformers` mediante pipeline `token-classification`.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades generativas: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción de expedientes legales en el navegador: un despacho puede cargar un escrito o una declaración de testigo en una aplicación web y anonimizar nombres, direcciones y números de cuenta antes de compartirlo, sin que el documento salga del equipo del usuario gracias a la ejecución WebGPU/WASM.
- Cumplimiento de protección de datos en flujos internos: preprocesar documentos antes de almacenarlos o enviarlos a un sistema externo, detectando identificadores directos con una recall medida del 67,06 % en el benchmark TAB y del 94,52 % en el conjunto de desarrollo propio.
- Anonimización de resoluciones judiciales: procesar sentencias del TEDH o de tribunales británicos para publicar versiones redactadas, con un rendimiento medido de 79,6 ms por documento en CPU con q8.
- Despliegue en dispositivos móviles o entornos sin conectividad: al ocupar 18,52 MB en INT8, cabe en aplicaciones móviles y en equipos de campo donde no se puede depender de inferencia alojada.
- Preprocesamiento en pipelines de NLP legal: eliminar PII antes de alimentar modelos de resumen, búsqueda o clasificación, reduciendo el riesgo de filtrar datos personales en etapas posteriores.
- Herramientas de revisión para abogados: marcar automáticamente entidades sensibles en contratos, cartas y escritos para que un revisor humano confirme la redacción, aprovechando los negativos duros entrenados para no señalar citas ni sedes judiciales.
- Integración en extensiones de navegador o editores: resaltar PII en tiempo real en un documento abierto, con latencia compatible con la interacción humana gracias a los tamaños reducidos de los artefactos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| Conjunto de desarrollo propio UK legal (40 documentos, no plantillados) | Recall bruto de solapamiento NER | 94,52 % |
| Conjunto de desarrollo propio UK legal | F1 estricto BIO (seqeval) | 0,769 |
| Conjunto de desarrollo propio UK legal | Recall estricto | 0,843 |
| Conjunto de desarrollo propio UK legal | F2 | 0,812 |
| TAB (`ildpil/text-anonymization-benchmark`, 200 sentencias del TEDH no vistas, q8 CPU) | Recall de identificadores directos | 0,6706 |
| TAB | Recall de todas las máscaras | 0,2479 |
| TAB | Latencia | 79,6 ms/documento |

| Artefacto | Precisión | Tamaño | Paridad de argmax frente a FP32 |
|---|---|---|---|
| `onnx/model_q8.onnx` / `model_quantized.onnx` | INT8 | 18,52 MB | 99,77 % |
| `onnx/model_fp16.onnx` | FP16 | 32,41 MB | 99,99 % |
| `onnx/model.onnx` | FP32 | 64,52 MB | 100,00 % |
| `model.safetensors` | FP32 | 64,5 MB | — |

## Requisitos de hardware

- VRAM estimada: no requiere GPU dedicada; el artefacto INT8 de 18,52 MB puede ejecutarse en CPU. En WebGPU, el consumo de memoria es mínimo y cabe en cualquier GPU integrada moderna.
- GPU recomendadas: cualquier GPU compatible con WebGPU para el artefacto fp16; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en GPU integradas, gracias al tamaño reducido.
- Opciones de despliegue: `@huggingface/transformers` con `device: 'webgpu'` y `dtype: 'fp16'`; `device: 'wasm'` o `'cpu'` con `dtype: 'q8'`; ONNX Runtime; PyTorch/Transformers con `model.safetensors` para ajuste fino.
- Latencia y throughput: 79,6 ms por documento en CPU con q8 según el benchmark TAB; no se publican cifras de throughput para WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litura-17M | 16,87 M | ventana de 480 tokens | PII legal UK, 35 etiquetas BIO | MIT | Hugging Face, ONNX + safetensors |
| Obiter/litura-32m | no disponible | no disponible | PII legal UK (modelo profesor) | no disponible | Hugging Face |
| jhu-clsp/ettin-encoder-17m | 16,87 M | no disponible | encoder generalista (modelo base) | MIT | Hugging Face |

No se dispone de datos de benchmarks de `Obiter/litura-32m` ni de `jhu-clsp/ettin-encoder-17m` en la información proporcionada para comparar rendimiento de forma directa. La comparativa se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Especializado en el dominio legal británico: su rendimiento puede degradarse en textos de otras jurisdicciones o dominios.
- El recall de todas las máscaras en TAB es bajo (0,2479), lo que indica que puede dejar sin redactar entidades no directas; no debe usarse como única capa de protección en entornos de alto riesgo.
- Riesgo de falsos negativos en PII no representada en el entrenamiento (por ejemplo, formatos internacionales de identificadores).
- Es un modelo de clasificación de tokens, no generativo: no razona, no responde preguntas ni soporta tool calling.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre exactitud; la validación en producción es responsabilidad del integrador.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente.
- La fecha de creación indicada (2026-12-10) es la registrada en Hugging Face y debe tomarse como dato de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Obiter/litura-17m
- Modelo profesor: https://huggingface.co/Obiter/litura-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Repositorio de código y configuraciones: https://github.com/ObiterDictum/litura
- Benchmark TAB: https://huggingface.co/datasets/ildpil/text-anonymization-benchmark
