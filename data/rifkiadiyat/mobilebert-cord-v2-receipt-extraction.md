# rifkiadiyat/mobilebert-cord-v2-receipt-extraction

## Resumen

MobileBERT C for CORD v2 receipt text extraction es un clasificador de tokens (token classification) afinado por el usuario rifkiadiyat a partir del checkpoint `google/mobilebert-uncased` de Google. Su tarea es etiquetar texto de OCR de tickets con siete etiquetas BIO (`O`, `B_item`, `I_item`, `B_total`, `I_total`, `B_discount`, `I_discount`) para localizar el primer nombre de artículo (`menu.nm`), el total del ticket y un importe de descuento. No realiza OCR: consume el texto transcrito por la aplicación anfitriona.

El modelo se distribuye en formato ONNX en dos variantes: FP32 (99 MB) y cuantizada W4 HQQ con bloques de 32 (33 MB), pensado como candidato para empaquetado en aplicaciones móviles Android/iOS con inferencia local. Se entrenó con texto y etiquetas alineadas derivadas del dataset NAVER CLOVA CORD v2 (CC BY 4.0), en inglés y sin distinción de mayúsculas. La licencia combinada (Apache 2.0 del base + CC BY 4.0 del dataset) obliga a mantener atribuciones al redistribuir.

Es relevante para desarrolladores que necesitan extracción local y privada de campos muy concretos en tickets, con un modelo de 33 MB apto para inferencia en CPU del dispositivo, aunque sus capacidades son deliberadamente estrechas y su precisión está acotada a un conjunto de validación no independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador MobileBERT con cabeza de clasificación de tokens de 7 etiquetas |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de contenido de 254 tokens con solapamiento de 64, relleno a 256 |
| Tipos de cuantizacion | FP32 y W4 HQQ (block size 32, operador `MatMulNBits` de ONNX Runtime) |
| Idiomas soportados | Ingles |
| Licencia | Mixta Apache-2.0 (modelo base) y CC BY 4.0 (CORD v2) |
| Formato de pesos | ONNX (`mobilebert-fp32.onnx`, `mobilebert-c-w4-hqq-block32.onnx`), tokenizer JSON y `vocab.txt` |

## Arquitectura y entrenamiento

El modelo parte de `google/mobilebert-uncased` en la revisión `1f90a6c24c7879273a291d34a849033eba2dbc0f` y añade una cabeza de clasificación de tokens con 7 etiquetas en orden `O`, `B_item`, `I_item`, `B_total`, `I_total`, `B_discount`, `I_discount`. La codificación usa WordPiece sin mayúsculas sobre el transcript original conservando offsets, con ventanas de 254 tokens, solapamiento de 64 tokens y relleno a 256 con `[CLS]` y `[SEP]`. Las entradas son `input_ids`, `attention_mask` y `token_type_ids` a cero, todas `int64` con forma `[1, 256]`.

La decodificación promedia los logits de los tokens solapados, extrae los spans BIO y retiene los que tienen probabilidad media de etiqueta ganadora igual o superior a 0,8; los empates en el total dentro de `1e-7` hacen que el modelo se abstenga. Los datos de entrenamiento y las etiquetas se derivaron de CORD v2 en la revisión `7f0115a4b758a71d6473b8d085751692da2fef98`. No se detalla en la model card el número de tokens de entrenamiento ni si hubo RLHF, DPO u optimizaciones adicionales; el checkpoint resultante tiene SHA-256 `96ee6c10cf2a4195a112556c62f23cf3fc34a0bc199ee07b7e7189711fe616ce`.

## Capacidades

- Clasificación por span de tres campos en texto de ticket ya transcrito: primer nombre de artículo, total del ticket e importe de descuento.
- Abstinención explícita para el total cuando hay empates numéricos próximos, tratando la ausencia de predicción como «no confirmado», no como cero.
- Inferencia local en dispositivo: se proporciona exportación ONNX y variante cuantizada W4 HQQ orientada a aplicaciones móviles.
- Procesamiento de entradas largas mediante ventanas solapadas y agregación de logits.
- No incluye soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- No predice comercio, fecha, cantidad, precio unitario, precio de línea, impuesto, cargo por servicio, subtotal, código de cupón ni términos promocionales.

## Casos de uso

- Extracción local del total en una app de gastos: el modelo etiqueta el span del total sobre el texto OCR para prellenar un campo editable; la app conserva los datos en el dispositivo.
- Asistente de división de cuenta (split bill) con revisión humana: identifica el nombre del primer artículo y el total como sugerencia inicial, dejando la confirmación al usuario antes de guardar importes.
- Prellenado de borradores de tickets en apps de contabilidad: se usa el span del total y del primer artículo para proponer campos que el usuario corrige manualmente.
- Inferencia totalmente offline en móvil: la variante W4 HQQ de 33 MB encaja en el paquete de la app para Android/iOS, sin endpoint hospedado, útil en escenarios con privacidad estricta.
- Investigación sobre clasificación de tokens aplicada a documentos financieros: base reproductible sobre CORD v2 con etiquetas y umbrales documentados para comparar variantes FP32 y cuantizadas.
- Filtrado previo en pipelines de OCR: actuar como extractor rápido de total y primer artículo antes de enviar los tickets a un modelo mayor o a revisión humana, reduciendo coste de cómputo.

## Benchmarks y rendimiento

Evaluación sobre 96 transcripciones de validación de CORD v2 retenidas (94 con total elegible). Ese cohorte participó en la selección de modelo y umbral, por lo que no es un conjunto de prueba independiente. La vista de estrés es sintética.

| Exportación | Total limpio: correcto / incorrecto / nulo (de 94) | Estrés sintético: correcto / incorrecto / nulo (de 94) | Bytes del modelo |
|---|---:|---:|---:|
| C FP32 | 87 / 1 / 6 | 86 / 2 / 6 | 99.025.836 |
| C W4 HQQ block 32 | 86 / 0 / 8 | 87 / 0 / 7 | 33.279.176 |

| Campo | Resultado |
|---|---:|
| Spans exactos de nombre de artículo | 80 / 217 spans gold; 80 / 96 predicciones exactas |
| Tickets con todos los nombres de artículo recuperados | 35 / 96 |
| Importe de descuento | 0 correcto, 0 incorrecto, 6 nulo (de 6 elegibles) |
| Cantidad / precio unitario / precio de línea | No soportado (sin etiquetas) |
| Código promocional y cupón | No evaluable; CORD v2 no tiene etiquetas de promoción |

La variante HQQ coincidió exactamente con FP32 en las decisiones de total y nulo en 94/96 transcripciones limpias y 93/96 en estrés. En el perfil de host probado no fue más rápida: text-to-decoded-total p50/p95 fue 29,31/41,91 ms frente a 18,75/32,77 ms en FP32, con una carga en frío mediana de 309,2 ms. Son mediciones en CPU macOS arm64 que excluyen OCR, UI, arranque de app y rendimiento en teléfono. RSS pico del proceso: 402.407.424 bytes (incluye Python, PyTorch, Transformers, tokenizador, ONNX Runtime y el asignador; no es memoria incremental ni RAM móvil).

## Requisitos de hardware

- FP32 ONNX: 99.025.836 bytes de pesos; en CPU de sobremesa utilizable sin GPU, con latencia mediana de 18,75 ms (p95 32,77 ms) para texto a total en macOS arm64.
- W4 HQQ: 33.279.176 bytes de pesos; pensado como paquete de app móvil (Android/iOS), si bien el rendimiento en dispositivo no se midió.
- Cabe en CPU de consumo sin problema; no se especifican requisitos de VRAM para GPU ni se han probado aceleradores dedicados.
- Runtime de referencia: ONNX Runtime 1.22.0, proveedor CPU, modo secuencial, 4 hilos intra-op y 1 inter-op; la cuantización usa `MatMulNBits` de ONNX Runtime contrib.
- Opciones de despliegue: ONNX Runtime (CPU o móvil nativo). No se ofrece endpoint hospedado.
- Latencia de carga en frío de sesión mediana: 309,2 ms; memoria total del proceso host 402 MB, no atribuible al modelo en un entorno móvil.

## Comparativa con modelos similares

No disponible. La model card no publica comparaciones frente a otros extractores de tickets u otros clasificadores sobre CORD v2.

## Limitaciones y advertencias

- Solo predice tres campos y como máximo el primer nombre de artículo; no debe usarse para construir una factura desglosada completa.
- No realiza OCR; la precisión depende íntegramente del texto de entrada.
- El umbral de 0,8 puede provocar abstención; una predicción ausente no equivale a cero confirmado.
- Evaluación sobre 96 transcripciones de validación que participaron en la selección del modelo y del umbral, no es un conjunto de prueba independiente. La vista de estrés es sintética.
- No predice impuesto, subtotal, cargo por servicio, cantidad, precio unitario, línea, cupón ni promociones. La métrica de descuento es 0 correctos y 0 incorrectos, con 6 abstenciones sobre 6 elegibles.
- La cobertura del nombre de artículo es baja: 80/217 spans gold recuperados y 35/96 tickets con todos los nombres recuperados.
- El modelo es de inglés, sin mayúsculas, y no está validado para otros idiomas ni para OCR de cámara.
- Licencia mixta: Apache-2.0 del base y CC BY 4.0 de CORD v2, con obligación de conservar avisos y atribuir a ambos orígenes al redistribuir.
- Recomendación explícita de tratar toda predicción como sugerencia revisable; no guardar importes producidos por el modelo de forma automática.
- Verificar siempre tamaños y SHA-256 de los artefactos antes de cargarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rifkiadiyat/mobilebert-cord-v2-receipt-extraction
- Modelo base Google MobileBERT uncased: https://huggingface.co/google/mobilebert-uncased/tree/1f90a6c24c7879273a291d34a849033eba2dbc0f
- Dataset NAVER CLOVA CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2/tree/7f0115a4b758a71d6473b8d085751692da2fef98
