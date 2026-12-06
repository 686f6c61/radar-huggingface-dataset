# schift-io/schift-ko-pii-ax-v1

## Resumen

schift-ko-pii-ax-v1 es un modelo de etiquetado de spans (token classification, esquema BIOES) especializado en la deteccion de nombres de persona y direcciones postales en texto coreano. Lo desarrolla schift-io y se obtiene mediante fine-tuning completo de skt/A.X-Encoder-base, un encoder de arquitectura ModernBERT con 149 millones de parametros. Su proposito es devolver la posicion exacta (inicio y fin de caracter) de cada entidad sensible para que la aplicacion cliente pueda sustituirla por una etiqueta, por ejemplo `김범수` por `[이름]`.

El modelo no pretende resolver toda la anonimizacion por si solo: solo cubre dos categorias (nombres y direcciones). Telefonos, correos electronicos, numeros de residente o de cuenta, URL y claves se detectan mediante reglas en el paquete `schift-ko-pii`, que integra este modelo como motor neuronal por defecto desde la version 0.7.0. Es relevante ahora porque ofrece una via de redaccion de datos personales en coreano que puede ejecutarse integramente en el navegador con una variante ONNX de 4 bits de 81 MB, sin que el texto salga del dispositivo.

El modelo se publica con licencia propia Schift License v2.0 (Apache 2.0 con condiciones adicionales ligadas a volumen de facturacion) y esta entrenado exclusivamente en coreano. Su interes practico esta en la combinacion de un encoder ModernBERT eficiente, cuantizaciones calibradas por separado y umbrales de decision ajustados para mantener una precision superior a 0,95 en el conjunto de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base: skt/A.X-Encoder-base) |
| Parametros totales | 148.731.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento |
| Tipos de cuantizacion | fp32 (PyTorch), int8 ONNX, 4-bit ONNX (q4b128) |
| Idiomas soportados | coreano (ko) |
| Licencia | Schift License v2.0 (Apache 2.0 con condiciones por volumen de facturacion); modelo base Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + pii_head.safetensors), ONNX (pii_int8.onnx, pii_q4b128.onnx) |

## Arquitectura y entrenamiento

El modelo parte de skt/A.X-Encoder-base, un encoder ModernBERT de 149 millones de parametros, y se somete a un fine-tuning completo para token classification con esquema BIOES. La cabeza de clasificacion se distribuye en un fichero separado (`pii_head.safetensors`) y el repositorio incluye un `pii_config.json` con etiquetas, umbrales y metadatos de entrenamiento. La longitud maxima por fragmento es de 512 tokens; los textos mas largos deben dividirse, tarea que el paquete `schift-ko-pii` automatiza.

El entrenamiento consta de 3.000 pasos, batch de 16, learning rate 5e-5 y semilla 42, sobre un total de 21.994 ejemplos. La composicion del dataset combina tres fuentes: 4.560 ejemplos del split de entrenamiento de schift-pii-bench-v4 (particionado por documento, con 3.342 de KDPII), 5.106 ejemplos sinteticos generados por codigo (formularios estructurados y frases de plantilla con spans exactos) y 12.334 fragmentos de texto OCR de boletines oficiales (gwanbo) etiquetados con `claude-haiku-5-5` siguiendo reglas predefinidas. Se incluyen como positivos los nombres y direcciones parcialmente enmascarados (`김영*`, `홍○동`, `○○동 123-○`), las celdas de tabla que solo contienen numero de parcela (`461-14`, `산34`) se consideran direccion y los codigos postales no. Los umbrales de decision se calibraron por fichero sobre un conjunto de 976 ejemplos buscando la maxima recall con precision igual o superior a 0,95.

## Capacidades

- Etiquetado de spans de nombres de persona en coreano, incluyendo variantes parcialmente enmascaradas u ofuscadas.
- Etiquetado de spans de direcciones postales coreanas, incluyendo direcciones en formato jibun reducidas a numero de parcela.
- Salida con posiciones exactas de caracter (inicio y fin) y puntuacion de confianza por entidad, apta para sustitucion directa.
- Deteccion de entidades dentro de valores JSON cuando el texto se pasa con caracteres coreanos visibles (`ensure_ascii=False`).
- Ejecucion en CPU y en navegador mediante ONNX Runtime (WASM); la variante 4-bit esta pensada para entornos sin GPU.
- No realiza tool calling ni function calling, no soporta agentes y no tiene modo de razonamiento extendido: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingue limitada al coreano; no detecta direcciones ni nombres en otros idiomas de forma fiable.

## Casos de uso

- Redaccion de documentos legales y judiciales: el modelo localiza nombres de partes y direcciones en resoluciones o escritos y permite sustituirlos por marcadores antes de compartir el documento con terceros, manteniendo la estructura del texto.
- Anonimizacion de boletines oficiales: sobre texto OCR de gacetas, el modelo encuentra nombres y direcciones con una F1 de 0,950 en fp32 en el conjunto de retencion, lo que lo hace util para pipelines de publicacion con datos personales ofuscados.
- Procesamiento en el navegador de formularios y documentacion: con la variante ONNX de 4 bits (81 MB) y el paquete `@schift-io/doc-redact`, la redaccion ocurre en el dispositivo del usuario sin enviar el texto a un servidor, adecuado para aplicaciones de salud o administracion publica con requisitos de residencia de datos.
- Limpieza de datasets de entrenamiento: antes de publicar un corpus coreano, el modelo permite enmascarar nombres y direcciones de forma automatica y auditable, devolviendo los spans para revision manual.
- Cumplimiento normativo en atencion al cliente: integrado en un pipeline de transcripcion o tickets, detecta datos personales en texto libre para aplicar politicas de retencion o redaccion antes del almacenamiento.
- Preprocesado para modelos generativos: se puede usar como filtro previo que sustituye entidades sensibles antes de enviar contexto a un LLM, reduciendo la exposicion de datos personales en llamadas a APIs externas.
- Enmascaramiento selectivo por politica de riesgo: la funcion `analyze_text()` permite aplicar politicas graduadas (por ejemplo, no enmascarar un unico nombre en modo STRICT) y usar `mask()` cuando se requiere cobertura total.

## Benchmarks y rendimiento

Resultados publicados en la model card. La metrica es F1 con coincidencia exacta de limites a nivel de caracter.

| Conjunto de evaluacion | Ejemplos | fp32 | int8 | 4-bit |
|---|---|---|---|---|
| Retencion de boletines oficiales (documentos no vistos) | 1.684 | 0,950 | 0,946 | 0,940 |
| Paginas de boletin con marcas de enmascaramiento | 1.065 | 0,911 | 0,910 | 0,906 |
| Retencion de benchmark | 978 | 0,990 | 0,989 | 0,988 |

Desglose en el conjunto de retencion de boletines (fp32): nombres con recall de 97,9 % y precision de 99,0 %; direcciones con recall de 93,5 % y precision de 93,6 %. La model card advierte que el conjunto de retencion del benchmark comparte origen con los datos de entrenamiento (133 de 354 nombres aparecen en entrenamiento) y no debe tomarse como estimacion de generalizacion.

Rendimiento de inferencia publicado:

| Entorno | Hardware | Fichero | Mediana por fragmento |
|---|---|---|---|
| onnxruntime CPU, 4 hilos | AMD Ryzen 9 9950X | int8 | 49 ms (maximo 132 ms) |
| onnxruntime CPU, 1 hilo | AMD Ryzen 9 9950X | int8 | 122 ms |
| Chrome 157 WASM, 8 hilos | Apple M5 Pro | 4-bit | 0,40 s en fragmentos de mas de 300 tokens |

## Requisitos de hardware

- VRAM estimada: el modelo es pequeno y cabe en cualquier GPU consumer; en fp32 ocupa aproximadamente 597 MB de pesos, en int8 151 MB y en 4 bits 81 MB.
- GPU recomendadas: no requiere GPU. Cualquier GPU con al menos 1 GB de memoria libre puede ejecutar la variante fp32; RTX 4090, A100 o H100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU de los ultimos diez anos, y tambien en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (CPU y WASM), PyTorch con transformers, paquete Python `schift-ko-pii` (descarga unos 600 MB en el primer uso) y paquete npm `@schift-io/doc-redact` con `OnnxNERBackend`. La model card indica que WebGPU no funciona correctamente con el fichero cuantizado y recomienda WASM.
- Latencia y throughput: 49 ms por fragmento de hasta 512 tokens en CPU de 4 hilos con int8; 122 ms en un solo hilo; 0,40 s por fragmento de mas de 300 tokens en navegador con WASM de 8 hilos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schift-ko-pii-ax-v1 | 149 M (ModernBERT) | 512 tokens | NER de nombres y direcciones en coreano | Schift License v2.0 | Hugging Face, ONNX, npm, PyPI |
| skt/A.X-Encoder-base | 149 M (ModernBERT) | no disponible | Encoder base coreano, sin cabeza NER | Apache-2.0 | Hugging Face |
| schift-ko-pii-v7 (cabezas encoder) | no disponible | no disponible | NER de PII en coreano | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- Solo detecta nombres de persona y direcciones. Telefonos, correos, numeros de residente o cuenta, URL y claves dependen de reglas externas del paquete; el modelo por si solo no cubre esas categorias.
- Entrenado exclusivamente en coreano: no detecta direcciones en otros idiomas y puede fallar con nombres no coreanos.
- Puede etiquetar como nombre secuencias de silabas separadas por espacios en celdas de tabla (por ejemplo, el motivo de devolucion `이 사 갑`), efecto del entrenamiento con nombres OCR espaciados.
- Las direcciones de instituciones se etiquetan igual que las direcciones personales, lo que puede provocar enmascaramientos no deseados.
- En paginas de boletin con muchas marcas de enmascaramiento, el recall de direcciones baja al 80 % aproximadamente.
- El texto JSON debe pasarse con caracteres coreanos visibles (`ensure_ascii=False`); con escapes `\uXXXX` el modelo no detecta nada.
- Riesgo de alucinacion de spans: el modelo puede generar limites incorrectos en direcciones; la model card indica que en la revision manual de 160 fragmentos, alrededor del 70 % de las direcciones coincidia exactamente en inicio y fin.
- Licencia Schift License v2.0: aunque parte de Apache 2.0, anade condiciones ligadas al volumen de facturacion; conviene revisar el fichero LICENSE antes de un uso comercial a escala.
- El modelo base skt/A.X-Encoder-base es Apache-2.0 y sus terminos se recogen en el fichero NOTICE.
- La longitud de contexto de 512 tokens obliga a fragmentar documentos largos; el paquete oficial lo hace automaticamente, pero las integraciones manuales deben gestionarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/schift-ko-pii-ax-v1
- Modelo base: https://huggingface.co/skt/A.X-Encoder-base
- Dataset de benchmark: https://huggingface.co/datasets/schift-io/schift-pii-bench-v4
- Paquete npm: https://www.npmjs.com/package/@schift-io/doc-redact
- Licencia: LICENSE (incluido en el repositorio del modelo)
- Aviso del modelo base: NOTICE (incluido en el repositorio del modelo)
- Paquete Python: `pip install schift-ko-pii` (sin URL publica indicada en la informacion disponible)
