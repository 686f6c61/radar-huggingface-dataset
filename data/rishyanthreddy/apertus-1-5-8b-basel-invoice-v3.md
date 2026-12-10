# RishyanthReddy/apertus-1.5-8b-basel-invoice-v3

## Resumen

Apertus-1.5-8b-basel-invoice-v3 es un adaptador LoRA de tipo PEFT publicado por RishyanthReddy sobre el modelo base suizo `swiss-ai/Apertus-v1.5-8B`. No es un modelo completo, sino un ajuste fino de bajo rango (`r=16`, `lora_alpha=32`, 152,1 MiB) orientado a la extraccion estructurada de facturas y a la clasificacion binaria entre "pagar" y "no pagar". Fue entrenado para el hackathon HackApertus Basel, en la pista de Artificialy ("To Pay, or Not to Pay"), y su dominio es deliberadamente acotado: facturas sinteticas suizas y europeas emitidas a un comprador ficticio, Elsinore Research AG.

El modelo resuelve un problema muy concreto de automatizacion documental: extraer 15 campos de una factura (numero, fechas, moneda, subtotal, total, datos del emisor, IBAN y referencia de pago) y decidir si procede abonarla segun reglas de negocio y validaciones deterministicas. La relevancia actual radica en que demuestra un patron de uso realista de la IA open source: un adaptador pequeno sobre un modelo de 8B que, combinado con OCR, decodificacion de QR suizo y validaciones Mod-97/Mod-11, alcanza puntuaciones muy altas en un benchmark especifico.

La arquitectura subyacente es la del modelo base Apertus v1.5 de 8B parametros, con contexto e idiomas propios de ese modelo; el adaptador anade capacidad de extraccion y clasificacion en aleman, frances, italiano e ingles. La licencia declarada es Apache-2.0, lo que facilita su reutilizacion, aunque el alcance funcional es muy limitado y no debe confundirse con un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `swiss-ai/Apertus-v1.5-8B` |
| Parametros totales | Adaptador: 152,1 MiB (159.440.856 bytes); modelo base: 8B (segun denominacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Apertus-v1.5-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las de transformers) |
| Idiomas soportados | de, fr, it, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); repo de 0,2 GB |
| Rango LoRA / alpha | r=16 / lora_alpha=32 |
| Revision del modelo base | `1519de0ae7f3d114879291810a58259966f64c99` |
| SHA-256 del adaptador | `ac6981b45e5e586c62b5d3263dfdee1d70bfb3f4972f4dc070911d41247c29a6` |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Apertus-v1.5-8B, un transformer decoder-only de 8B parametros del que esta ficha no dispone de detalles internos (numero de capas, atencion, contexto exacto). Lo anadido por este repositorio es un LoRA de rango 16 y alpha 32 que modifica los pesos del base para dos tareas: extraccion de 15 campos de factura en JSON y clasificacion pay/not_pay. El entrenamiento uso 705 filas SFT construidas exclusivamente a partir de los 400 identificadores de entrenamiento de la competicion, sin solapamiento con el conjunto de test.

El proceso de validacion es notablemente riguroso para un hackathon: validacion cruzada de 5 folds agrupada por cluster de proveedor (`_vendor_cluster_key`) para evitar fuga de informacion entre folds, y un conjunto de reglas deterministicas (`src/rules.py`) que aplican Mod-97 a IBAN/RF, Mod-11 a UID, verificacion contra un ledger SQLite (`data/elsinore.sqlite`) y comprobaciones de politica. La inferencia es de dos etapas: la etapa 1 usa el adaptador activado para extraer el JSON de 15 campos; la etapa 2 desactiva el adaptador (`model.disable_adapter()`) para leer el desglose de IVA impreso sin el sesgo del JSON de la etapa 1. El pipeline completo combina PyMuPDF, zxing-cpp para QR suizos SPC 0200, PP-OCRv6 en ONNX y, opcionalmente, Qwen2.5-VL-7B-Instruct para recortes de cabecera y pie.

## Capacidades

- Extraccion estructurada de 15 campos de factura en JSON: numero, fecha de emision, fecha de vencimiento, moneda, subtotal, total, nombre/UID/direccion del emisor, IBAN y referencia de pago.
- Clasificacion binaria pay / not_pay segun reglas de negocio y validaciones deterministicas.
- Lectura de desglose de IVA (lineas y total) en la etapa 2 con el adaptador desactivado.
- Procesamiento multilingue de facturas en aleman, frances, italiano e ingles.
- Integracion con OCR externo (PP-OCRv6) y decodificacion de QR suizos (zxing-cpp).
- Soporte de validacion Mod-97 (IBAN/RF) y Mod-11 (UID) mediante reglas externas, no mediante el modelo.
- No dispone de tool calling nativo, ni de modo thinking, ni de vision propia: la vision la aporta un VLM externo opcional (Qwen2.5-VL-7B).

## Casos de uso

- Automatizacion de cuentas por pagar: el modelo extrae los 15 campos de cada factura entrante y el sistema aplica las reglas Mod-97/Mod-11 y el ledger para decidir el pago, reduciendo la revision manual en volumenes altos de facturas suizas.
- Validacion de facturas con QR suizo: combinado con zxing-cpp para leer el QR SPC 0200, el adaptador contrasta los datos del QR con los campos extraidos del PDF y marca discrepancias.
- Conciliacion contable: la salida JSON estructurada se ingiere directamente en un ERP o sistema de gestion, con el desglose de IVA de la etapa 2 para el asiento fiscal.
- Deteccion de fraude o duplicados: la clasificacion pay/not_pay junto con la validacion de IBAN y UID permite bloquear pagos a cuentas no verificadas o facturas ya registradas en el ledger.
- Procesamiento por lotes en CPU: la variante sin VLM (solo PP-OCRv6 ONNX + QR) alcanza 0,98403 en el LB publico, lo que permite desplegar el pipeline en infraestructura sin GPU para volumenes moderados.
- Digitalizacion de archivos historicos: el modelo puede extraer campos de facturas escaneadas en aleman, frances, italiano e ingles, facilitando la migracion de archivos fisicos a formatos estructurados.
- Auditoria y trazabilidad: la separacion en etapas y el registro de checksums (SHA-256 del adaptador) permiten reconstruir y verificar cada decision de pago en un entorno regulado.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre el leaderboard publico `hackapertus-artificialy` (metrica `final_score = extraction_score * classification_score`):

| Configuracion | Puntuacion | Referencia |
|---|---|---|
| HEAD por defecto con VLM (PP-OCRv6 + QR + Qwen2.5-VL-7B, crops 0.56/0.86, max_new_tokens=650) | 0,99730 | ref: 59365877 |
| Ablacion con crops VLM mas estrechos (0.42, max_new_tokens=320) | 0,99846 | ref: 59365082 |
| Sin VLM (solo PP-OCRv6 ONNX + QR, apto para CPU) | 0,98403 | ref: 59365083 |
| Mejor entrada de competicion (ensemble de 9 checkpoints, no reproducido por el CLI de adaptador unico) | 1,00000 | ref: 59362036 |

Estimaciones de seleccion de modelo con validacion cruzada agrupada por proveedor (n=400):

| Metrica | Valor |
|---|---|
| Composite del leaderboard | 0,9870 |
| Extraction | 0,9981 |
| Classification | 0,9889 |
| Precision media de campos en perturbaciones retenidas | 0,9869 |
| Recall de trampas nulas (nulltrap) | 119/120 (0,9917) |

## Requisitos de hardware

- El adaptador pesa 152,1 MiB, pero requiere cargar el modelo base Apertus-v1.5-8B en memoria (aproximadamente 16 GB en bfloat16).
- VRAM estimada para inferencia en bf16: en torno a 16-18 GB para el modelo base mas overhead; con cuantizacion de 8 bits, aproximadamente 8-10 GB; con 4 bits, aproximadamente 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: H100 o H200 para el pipeline completo con VLM (el autor reporta jobs en H200); A100 40/80 GB como alternativa; RTX 4090 (24 GB) suficiente para el modelo base en bf16 sin el VLM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion o en bf16 para el base solo; el pipeline con Qwen2.5-VL-7B adicional requiere mas VRAM.
- Opciones de despliegue: transformers + peft (referencia), vLLM mediante endpoint OpenAI (`LLM_BASE_URL`), y el CLI `src/pipeline.py` del repo del equipo; soporta OCR en CPU (PP-OCRv6 ONNX) para la variante sin VLM.
- Latencia y throughput: el autor reporta un job de 2120 s en H200 para la evaluacion completa del leaderboard; no se publican cifras de latencia por factura ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-1.5-8b-basel-invoice-v3 (este) | 8B base + LoRA 152 MiB | no disponible | Extraccion y clasificacion de facturas suizas | Apache-2.0 | Hugging Face |
| swiss-ai/Apertus-v1.5-8B (base) | 8B | no disponible | Modelo generalista multilingue | no disponible en esta ficha | Hugging Face |
| Qwen2.5-VL-7B-Instruct (usado como componente) | 7B | no disponible en esta ficha | Vision-lenguaje generalista | no disponible en esta ficha | Hugging Face |
| PP-OCRv6 (componente OCR) | no disponible | no aplica | OCR deterministico | Apache-2.0 | PaddlePaddle |

No se dispone de comparativas publicadas frente a otros adaptadores de extraccion de facturas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio sintetico y acotado: entrenado solo con facturas sinteticas emitidas al comprador ficticio Elsinore Research AG; la transferencia a otras entidades o esquemas no suizos/euro no esta probada.
- Modos de fallo conocidos: OCR muy degradado o con inclinacion en escaneos de baja resolucion, totales impresos frente a manuscritos ambiguos, y diferencias de formato entre el VLM opcional y PP-OCRv6 (delta composite de 0,0015-0,0027).
- Riesgo de alucinacion en la extraccion de campos: aunque las validaciones Mod-97/Mod-11 y el ledger filtran muchos errores, los campos no validados por reglas pueden contener valores inventados.
- El adaptador no es un modelo autonomo: requiere el base Apertus-v1.5-8B en la revision exacta `1519de0ae7f3d114879291810a58259966f64c99`; otras revisiones pueden invalidar el comportamiento.
- Idiomas limitados a de, fr, it, en; no se ha evaluado en castellano ni en otras lenguas.
- La puntuacion de 1,00000 de la competicion no la reproduce el adaptador unico: el autor lo atribuye a un ensemble de 9 checkpoints; usar la cifra de 0,99730-0,99846 como referencia realista.
- Licencia Apache-2.0 declarada, pero conviene verificar las condiciones del modelo base y de los componentes externos (Qwen2.5-VL, PP-OCRv6) antes de un uso comercial.
- No se incluyen PDFs ni imagenes de la competicion; los IBAN/UID/direcciones son sinteticos, pero deben tratarse con cautela en entornos con datos reales.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RishyanthReddy/apertus-1.5-8b-basel-invoice-v3
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Repo del equipo (rama `feat/v3-backend`): https://github.com/beSaif/artificialy/tree/feat/v3-backend
- Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- PaddlePaddle PP-OCRv6: https://github.com/PaddlePaddle/PaddleOCR
- zxing-cpp: https://github.com/zxing-cpp/zxing-cpp
