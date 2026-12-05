# RishyanthReddy/apertus-1.5-8b-basel-invoice-v3

## Resumen

Apertus-v1.5-8B Basel Invoice LoRA (v3, refit_s101_ep2) es un adaptador PEFT de tipo LoRA desarrollado por RishyanthReddy sobre el modelo base suizo swiss-ai/Apertus-v1.5-8B. Su proposito concreto es la extraccion estructurada de datos de facturas suizas (incluidas las que incorporan QR de pago suizo) y la clasificacion de disposicion de pago, en el marco del hackathon HackApertus Basel, reto "To Pay, or Not to Pay" de Artificialy.

El adaptador tiene un tamano de 152,1 MiB (159.440.856 bytes), con rango LoRA r=16 y lora_alpha=32, y se distribuye bajo licencia Apache-2.0. No es un modelo autonomo: requiere cargar el modelo base Apertus-v1.5-8B (revision fijada 1519de0ae7f3d114879291810a58259966f64c99) y se integra en una arquitectura de inferencia en dos etapas con OCR determinista externo y validaciones de auditoria.

Su relevancia radica en que documenta un pipeline completo y reproducible de extraccion documental con garantias explicitas contra la fuga de datos (cero solapamiento entre entrenamiento y test), validacion cruzada de 5 folds sobre 400 facturas y una puntuacion de competicion de 1.00000 en Kaggle con un ensemble de 9 checkpoints. El adaptador liberado por si solo, junto con la pasada Stage-2 sobre el modelo base, reproduce 200/200 predicciones identicas byte a byte en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Apertus-v1.5-8B) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de 152,1 MiB (159.440.856 bytes) |
| Parametros activos | no disponible (no es MoE; r=16, lora_alpha=32) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite bfloat16 en el ejemplo) |
| Idiomas soportados | de, fr, it, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo Apertus-v1.5-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento se realizo mediante SFT supervisado sobre 705 ejemplos derivados exclusivamente de las 400 facturas del conjunto de entrenamiento, con cero solapamiento respecto a los 200 identificadores del conjunto de test de la competicion. El checkpoint liberado corresponde a la variante refit_s101_ep2 (refit sobre las 400 facturas completas, semilla 101, epoca 2).

La innovacion tecnica principal no esta en el adaptador en si, sino en la arquitectura de inferencia en dos etapas. La Stage-1 ejecuta el LoRA activado para extraer un JSON de 15 campos de la factura. La Stage-2 desactiva el adaptador (model.disable_adapter()) y usa el modelo base para leer las lineas de IVA impresas (vat_lines y vat_total) sin el sesgo del JSON de la primera etapa. Alrededor de ambas etapas se situan componentes deterministas: decodificacion de QR suizo con zxing-cpp (SPC 0200), OCR con PaddlePaddle PP-OCRv6 en ONNX, validacion Mod-97 de IBAN/RF y Mod-11 de UID, comprobacion de conservacion del IVA y politica de validacion en SQLite (ElsinoreDB). El ensemble ganador combino 9 checkpoints (5 folds de validacion cruzada y 2 semillas de refit sobre las 400 facturas, en epocas 2 y 3).

## Capacidades

- Extraccion estructurada de 15 campos de facturas suizas a JSON.
- Clasificacion de disposicion de pago (pagar o no pagar) con validacion de politica.
- Lectura de desglose de IVA impreso mediante la pasada Stage-2 sobre el modelo base.
- Procesamiento de facturas con QR de pago suizo (SPC 0200) mediante decodificacion determinista externa.
- Manejo de capturas ruidosas o redactadas: recall de nulltrap de 119/120 (0,9917) en validacion cruzada.
- Capacidades multilingues limitadas a de, fr, it y en, coherentes con el contexto suizo.
- Soporte de integracion via transformers + peft, endpoints OpenAI/vLLM (LLM_BASE_URL) y CLI de pipeline local.
- No se documentan capacidades de tool calling, agentes multi-paso, vision nativa ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de cuentas por pagar: el pipeline extrae los 15 campos de cada factura entrante y aplica la validacion de politica para decidir el pago, reduciendo la revision manual en entornos con alto volumen de facturas suizas.
- Conciliacion contable con validacion de IVA: la Stage-2 sobre el modelo base lee el desglose impreso y la auditoria comprueba la conservacion del IVA, lo que permite detectar facturas mal formadas antes de contabilizarlas.
- Verificacion de datos bancarios: la validacion Mod-97 de IBAN/RF y Mod-11 de UID integrada en el pipeline detecta numeros de referencia invalidos antes de emitir una orden de pago.
- Procesamiento de facturas con QR suizo: la decodificacion determinista con zxing-cpp permite extraer los datos del QR SPC 0200 sin depender del modelo, y el LoRA completa los campos que no estan en el codigo.
- Digitalizacion de archivos historicos con capturas ruidosas: el recall de nulltrap de 0,9917 en validacion cruzada indica robustez ante documentos redactados o de baja calidad, util en migraciones de archivo.
- Despliegue en infraestructura propia: al ser un adaptador de 152 MiB sobre un base de 8B bajo Apache-2.0, puede servirse en vLLM o mediante el CLI del pipeline con OCR en CPU, sin dependencia de APIs externas.
- Evaluacion y reproduccion de resultados: el repositorio incluye checksums y manifiesto de prompts, lo que facilita replicar las 200/200 predicciones del conjunto de test en auditorias internas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Composite leaderboard (OOF, v3, n=400) | 0,9870 |
| Extraction (OOF) | 0,9981 |
| Classification (OOF) | 0,9889 |
| mean_pres_field_acc (OOF ruidoso, 5 folds) | 0,9869 |
| nulltrap recall (OOF, 5 folds) | 119/120 (0,9917) |
| Puntuacion Kaggle (ensemble 9 checkpoints) | 1,00000 |
| Reproduccion single-adapter + Stage-2 | 200/200 predicciones identicas byte a byte |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en bfloat16 requiere aproximadamente 16 GB de VRAM; el adaptador anade unos 152 MiB. No se documentan cifras oficiales de VRAM.
- GPU recomendadas: A100 o H100 para despliegue en produccion con el pipeline completo; RTX 4090 (24 GB) suficiente para el base en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM para el base en bfloat16; con cuantizacion a 8 o 4 bits cabria en GPU de 8-12 GB, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: transformers + peft (ejemplo oficial), endpoints OpenAI/vLLM mediante LLM_BASE_URL, y CLI offline con OCR en CPU y validacion ElsinoreDB.
- Latencia y throughput: no disponibles. El pipeline incluye OCR en CPU (PaddlePaddle PP-OCRv6 ONNX) y decodificacion de QR, que anaden coste no atribuible al modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador (Apertus-v1.5-8B + LoRA) | 8B base + 152 MiB LoRA | no disponible | Extraccion de facturas suizas con pipeline en dos etapas | apache-2.0 |
| swiss-ai/Apertus-v1.5-8B (base) | 8B | no disponible | Modelo generalista multilingue (de, fr, it, en) | no disponible |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible | VLM generalista, usado como recortador opcional de cabeceras/pies | apache-2.0 |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Apertus-v1.5-8B en la revision exacta indicada; el adaptador por si solo no genera salidas validas.
- El margen de generalizacion de un unico adaptador sobre distribuciones futuras no vistas puede ser inferior al del ensemble de 9 checkpoints que obtuvo 1,00000 en Kaggle.
- El rendimiento esta fuertemente condicionado por el pipeline externo (OCR, decodificacion de QR, validaciones deterministas); sin esos componentes las metricas no son extrapolables.
- Dominio muy restringido: facturas suizas y clasificacion de pago; no se ha validado para otros tipos de documentos ni otras jurisdicciones.
- Idiomas limitados a de, fr, it y en; no se documenta soporte de castellano.
- Riesgo de alucinacion en campos no presentes en el documento, mitigado parcialmente por la validacion nulltrap (0,9917) y la auditoria determinista, pero no eliminado.
- No se documentan sesgos especificos, resultados en benchmarks generales ni comportamiento fuera del dominio de facturacion.
- La licencia Apache-2.0 cubre adaptador y codigo; el uso comercial del modelo base depende de los terminos de swiss-ai/Apertus-v1.5-8B, no detallados en la informacion disponible.
- El pipeline depende de las versiones fijadas de OCR y de la base de datos de politica (ElsinoreDB); cambios en esos componentes pueden alterar las predicciones.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RishyanthReddy/apertus-1.5-8b-basel-invoice-v3
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Repositorio de equipo (rama feat/v3-backend): https://huggingface.co/beSaif/artificialy
- VLM opcional para recorte de cabeceras/pies: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- OCR PaddlePaddle PP-OCRv6 (ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx
- OCR PaddlePaddle PP-OCRv6 (reconocimiento): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Clasificador de orientacion de linea: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_textline_ori_onnx
