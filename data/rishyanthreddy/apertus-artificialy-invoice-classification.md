# RishyanthReddy/apertus-artificialy-invoice-classification

## Resumen

El modelo `RishyanthReddy/apertus-artificialy-invoice-classification` es un adaptador LoRA de PEFT construido sobre el modelo base `swiss-ai/Apertus-v1.5-8B`. Lo desarrolla el usuario RishyanthReddy en el contexto del hackathon HackApertus Basel, concretamente para el reto de Artificialy titulado "To Pay, or Not to Pay". Su proposito no es la generacion de texto general, sino la extraccion estructurada de campos de facturas suizas y europeas y la clasificacion de cada factura como pagadera (`pay`) o no pagadera (`not_pay`).

El adaptador tiene un tamano de 152,1 MiB, con rango LoRA `r=16` y `lora_alpha=32`, y se distribuye en formato safetensors. Se entreno sobre 705 filas SFT construidas a partir de 400 identificadores de entrenamiento del concurso, sin solapamiento con el conjunto de test. El modelo base aporta la capacidad de generacion; el adaptador especializa la salida hacia un JSON de 15 campos de factura.

Es relevante porque demuestra un patron de uso muy concreto de un LLM de 8B en un dominio documental regulado: extraccion de campos, validacion determinista externa (IBAN Mod-97, UID Mod-11, conservacion de IVA) y clasificacion final. La licencia es Apache-2.0 y el adaptador esta publicado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `swiss-ai/Apertus-v1.5-8B` |
| Parametros totales | 8B en el modelo base; adaptador de 152,1 MiB (159.440.856 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | de, fr, it, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en safetensors |
| Rango LoRA / alpha | r=16 / lora_alpha=32 |
| Revision del modelo base | `1519de0ae7f3d114879291810a58259966f64c99` |
| SHA-256 del adaptador | `ac6981b45e5e586c62b5d3263dfdee1d70bfb3f4972f4dc070911d41247c29a6` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `swiss-ai/Apertus-v1.5-8B`, un transformer decoder-only de 8B parametros. La especializacion se realiza mediante LoRA con rango 16 y alpha 32, lo que permite cargar el modelo base en memoria sin duplicar pesos y activar o desactivar el adaptador segun la etapa del pipeline. El entrenamiento se hizo sobre 705 filas SFT derivadas exclusivamente de los 400 identificadores de entrenamiento del concurso, con validacion cruzada de 5 folds agrupada por cluster de proveedor (`_vendor_cluster_key`), de modo que ningun proveedor aparece en folds distintos.

La innovacion principal no esta en el entrenamiento sino en la arquitectura de inferencia en dos etapas. La etapa 1 activa el adaptador para extraer un JSON de 15 campos (`number`, `issued_on`, `due_on`, `currency`, `subtotal`, `total`, `issuer.{name, uid, address.*}`, `payment.{iban, reference}`). La etapa 2 desactiva el adaptador (`with model.disable_adapter()`) y usa el modelo base para leer el desglose de IVA impreso (`vat_lines`, `vat_total`) sin el sesgo del JSON de la etapa 1. Alrededor del modelo se ejecutan componentes deterministas externos: OCR con PP-OCRv6 ONNX, decodificacion de QR suizo con `zxing-cpp`, validacion Mod-97 de IBAN/RF, Mod-11 de UID, comprobacion de conservacion de IVA y validacion de politica contra una base SQLite (`ElsinoreDB`). Opcionalmente se usa `Qwen/Qwen2.5-VL-7B-Instruct` sobre recortes de cabecera y pie.

## Capacidades

- Extraccion estructurada de 15 campos de factura en JSON a partir de texto OCR y datos de QR suizo.
- Clasificacion binaria de factura como pagadera o no pagadera (`pay` / `not_pay`).
- Generacion de texto y razonamiento heredados del modelo base Apertus-v1.5-8B.
- Soporte multilingue en aleman, frances, italiano e ingles, adecuado para facturas suizas y europeas.
- Modo de dos etapas con activacion y desactivacion del adaptador para separar extraccion y lectura de IVA.
- Integracion con tooling externo determinista (OCR, QR, validacion de IBAN/UID) en lugar de tool calling nativo del modelo.
- No se documenta soporte nativo de function calling, agentes multi-paso ni vision dentro del propio adaptador.

## Casos de uso

- Automatizacion de cuentas por pagar: el adaptador extrae los 15 campos de cada factura y la clasifica como pagadera o no, permitiendo enrutar automaticamente las facturas validas al circuito de pago y las dudosas a revision manual.
- Procesamiento de facturas con QR suizo: la combinacion de decodificacion `SPC 0200` y extraccion LoRA permite leer facturas suizas estandarizadas sin intervencion humana.
- Validacion de datos bancarios: la verificacion Mod-97 de IBAN/RF y Mod-11 de UID complementa la extraccion del modelo para reducir errores en pagos.
- Conciliacion de IVA: la etapa 2 con el adaptador desactivado lee el desglose de IVA impreso y permite comprobar la conservacion del total frente a las lineas.
- Digitalizacion de archivos documentales multilingues: el soporte de de, fr, it y en cubre facturas de proveedores suizos y europeos en varios idiomas.
- Prototipado en hackathons y pruebas de concepto: el adaptador es pequeno (152,1 MiB) y se puede cargar sobre el base en entornos con una sola GPU, lo que facilita experimentar con pipelines documentales.
- Auditoria interna: la separacion entre extraccion (adaptador) y validacion determinista externa permite trazar que parte del resultado proviene del modelo y cual de las reglas.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la competicion HackApertus Artificialy y se miden con `final_score = extraction_score * classification_score`, donde `extraction_score` es la media macro del match ponderado de 15 campos y `classification_score` es la exactitud balanceada entre `pay` y `not_pay`.

| Configuracion | Score | Referencia |
|---|---|---|
| `HEAD` por defecto, con VLM (PP-OCRv6 + QR + Qwen2.5-VL-7B, `max_new_tokens=650`) | 0.99730 | ref. 59365877 |
| Ablacion con recorte VLM mas estrecho (`max_new_tokens=320`) | 0.99846 | ref. 59365082 |
| Sin VLM (PP-OCRv6 + QR solo) | 0.98403 | ref. 59365083 |
| Mejor entrada de competicion (ensemble de 9 checkpoints, no reproducida por el CLI de un solo adaptador) | 1.00000 | ref. 59362036 |

Estimaciones de seleccion de modelo con validacion cruzada agrupada por proveedor (n=400):

| Metrica | Valor |
|---|---|
| Compuesto de leaderboard | 0.9870 |
| Extraction | 0.9981 |
| Classification | 0.9889 |
| Precision media de campos en perturbaciones retenidas | 0.9869 |
| Recall de trampas nulas | 119/120 (0.9917) |

## Requisitos de hardware

- VRAM estimada: el modelo base de 8B en bfloat16 requiere aproximadamente 16 GB de VRAM; el adaptador anade unos 152 MiB. En cuantizacion de 8 bits o 4 bits del base, el requisito baja a rangos de 8-10 GB y 5-6 GB respectivamente, aunque la model card no publica cifras de cuantizacion.
- GPU recomendadas: H200 (usada en los jobs de evaluacion), H100, A100 de 40/80 GB para inferencia en bfloat16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 y en GPUs de 12-16 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers + PEFT (flujo documentado), endpoints OpenAI/vLLM mediante `LLM_BASE_URL`, y despliegue offline en CPU para la parte OCR y de validacion.
- Latencia y throughput: no disponibles. Los jobs de evaluacion en H200 registran 2120 s para el pipeline completo, pero no se desglosa la latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador (sobre Apertus-v1.5-8B) | 8B base + 152,1 MiB LoRA | no disponible | Extraccion de facturas y clasificacion pay/not_pay | Apache-2.0 |
| `swiss-ai/Apertus-v1.5-8B` (base) | 8B | no disponible | Generacion de texto general | no disponible |
| `Qwen/Qwen2.5-VL-7B-Instruct` (usado como auxiliar) | 7B | no disponible | Vision-lenguaje para recortes de cabecera y pie | no disponible |

No se dispone de datos publicados de benchmarks comparativos frente a otros adaptadores de extraccion de facturas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio sintetico: entrenado exclusivamente con facturas sinteticas bilingues y trilingues suizas/europeas emitidas al comprador ficticio Elsinore Research AG; la transferencia a otras entidades compradoras o esquemas no suizos/euro no esta probada.
- Fallos conocidos: degradacion fuerte de OCR y sesgo en escaneos de baja resolucion, ambiguedad entre totales impresos y manuscritos, y diferencias de formato entre el VLM opcional y PP-OCRv6 (delta compuesto de aproximadamente 0,0015-0,0027).
- Riesgo de alucinacion en campos extraidos: el adaptador puede generar valores plausibles pero incorrectos; por eso el pipeline depende de validacion determinista externa.
- La puntuacion de 1.00000 de la mejor entrada de la competicion no la reproduce el adaptador unico; el maximo reproducible es 0.99730-0.99846 con VLM.
- Limitaciones de idioma: solo se documentan de, fr, it y en; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que no se redistribuyen PDFs ni imagenes del concurso y que los IBAN/UID/direcciones sinteticos solo aparecen en ejemplos saneados.
- Dependencia de componentes externos: el rendimiento real depende de PP-OCRv6, `zxing-cpp`, la base SQLite de politica y, opcionalmente, Qwen2.5-VL-7B; sin ellos el adaptador por si solo no cubre el pipeline completo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RishyanthReddy/apertus-artificialy-invoice-classification
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Repositorio del equipo (rama `feat/v3-backend`): https://huggingface.co/beSaif/artificialy
- Modelo auxiliar VLM: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
