# oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16

## Resumen

LightOnOCR-3-4B-ja-receipt-W4A16 es una cuantizacion de 4 bits (W4A16) del modelo oneiron-dev/LightOnOCR-3-4B-ja-receipt, un lector OCR especializado en recibos y facturas cualificadas japonesas. Lo desarrolla Oneiron (cuenta oneiron-dev) y parte del modelo base lightonai/LightOnOCR-3-4B, construido sobre la arquitectura qwen3.5 (transformer hibrido con atencion lineal Gated DeltaNet). El objetivo es reducir el coste de inferencia de un modelo de 4B de parametros manteniendo la precision de extraccion de campos estructurados.

La cuantizacion aplica GPTQ simetrico con group_size 128 sobre las proyecciones lineales del modelo de lenguaje, dejando en BF16/FP32 las capas visuales, los embeddings, el lm_head y las compuertas recurrentes del Gated DeltaNet. El resultado es un checkpoint compatible con compressed-tensors y Marlin, pensado para servirse con vLLM. Segun la model card, el modelo cuantizado acelera la decodificacion 1,94x en modo standalone y hasta 4,71x emparejado con el modelo borrador MMFlash, con una perdida de precision marginal en los conjuntos de validacion.

Es relevante para quien necesite procesar documentos japoneses a gran escala (recibos, facturas cualificadas) en una sola GPU consumer, ya que el checkpoint ocupa unos 3,8 GB y la certificacion se realizo en una RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3.5 (transformer hibrido con atencion lineal Gated DeltaNet y capas visuales) |
| Parametros totales | no disponible (el recuento de parametros figura sin verificar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 simetrica GPTQ, group_size 128, pack-quantized Marlin-ready (compressed-tensors); pesos BF16/FP32 en visual, embed_tokens, lm_head y compuertas del Gated DeltaNet |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 3.786.644.024 bytes, sha256 prefijo 8a292db801e0b4f5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3.5 del modelo base lightonai/LightOnOCR-3-4B: un transformer hibrido que combina atencion lineal recurrente Gated DeltaNet (con proyecciones conv1d, in_proj_a, in_proj_b y norm) con capas de atencion convencional, mas un codificador visual para procesar imagenes de documentos. Sobre esa base, oneiron-dev especializo el modelo para lectura de recibos y facturas japonesas.

El proceso de cuantizacion es secuencial con GPTQ simetrico y amortiguamiento de Cholesky, calibrado estrictamente sobre recibos y facturas del conjunto de entrenamiento. Se mantienen en BF16/FP32 las capas visuales, los embeddings, el lm_head y las compuertas recurrentes del Gated DeltaNet, de modo que solo se cuantizan las proyecciones lineales del modelo de lenguaje. Los datasets citados en la model card son llm-jp/jawildtext y raihan-js/invoice-check-jp. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de informacion de documentos (KIE) en formato JSON estricto: fecha, total, impuestos y campos de factura cualificada japonesa.
- OCR sobre recibos e imagenes de facturas con dos vistas (2-View) y una vista (1-View).
- Generacion de JSON validado mediante esquema estricto (xgrammar) y decodificacion greedy.
- Capacidades multilingues limitadas a japones e ingles.
- Soporte de decodificacion especulativa mediante el modelo borrador oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash (k = 15, pesos FP8).
- Compatibilidad con vLLM y con el backend Marlin para cuantizacion W4A16.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion masiva de recibos japoneses: el modelo extrae campos estructurados de imagenes de recibos y devuelve JSON valido en el 100% de los casos del conjunto de validacion, lo que permite alimentar bases de datos contables sin postprocesado de formato.
- Procesamiento de facturas cualificadas (Qualified Invoices): con 1-View y salida JSON estricta, logra un 78,07% de exact match en BizDocVQA, adecuado para prevalidacion automatica de facturas antes de revision humana.
- Servicio de OCR en produccion sobre una sola GPU consumer: el checkpoint de 3,8 GB cabe en una RTX 4090 y alcanza 0,9586 rec/s en modo standalone y 2,3296 rec/s con el borrador MMFlash, por lo que es viable para picos de carga en una unica maquina.
- Pipeline de contabilidad automatizada: la extraccion de fecha, total e impuestos con paridad exacta superior al 89% entre los cuatro campos permite conciliar recibos con asientos contables y marcar discrepancias para revision.
- Despliegue con vLLM y decodificacion especulativa: emparejando el modelo con MMFlash se reduce el tiempo de decodificacion de 1765,96 ms a 165,9 ms en JaWildText, lo que sirve para escenarios de baja latencia interactiva.
- Procesamiento por lotes a gran escala: con c = 16 el modelo alcanza 3,500 rec/s en JaWildText y 4,041 rec/s en BizDocVQA, util para reprocesar archivos historicos de facturas en lotes nocturnos.
- Extraccion de campos fiscales japoneses (tax, taxable_10, taxable_8, t_number con validacion NTA Mod-9): adecuado para sistemas de cumplimiento fiscal que necesitan validar numeros de registro de factura cualificada.

## Benchmarks y rendimiento

Resultados de la certificacion held-out en una RTX 4090, con greedy temperature = 0, esquema JSON estricto y sin cache de prefijo.

Conjunto JaWildText TEST (n = 500, 2-View):

| Configuracion | rec/s c=1 | Aceleracion vs BF16 | Decode ms (ms/step) | rec/s c=16 | ACR | Paridad 4 campos |
|---|---:|---:|---:|---:|---:|---:|
| BF16 control | 0,4951 | 1,00x | 1765,96 (9,83) | 2,846 | 49,8% | control |
| W4A16 standalone | 0,9586 | 1,94x | 787,24 (4,42) | 3,500 | 49,6% | 89,0% |
| W4A16 + MMFlash | 2,3296 | 4,71x | 165,90 (8,81) | 3,9875 (c=24: 3,9979) | 49,2% | 89,0% |
| BF16 + MMFlash | 1,8337 | 3,70x | 283,73 (15,07) | 3,8471 | 49,6% | 98,8% |
| FP8 + MMFlash | 2,1432 | 4,33x | 222,02 (11,89) | 4,2957 | 50,0% | 89,8% |

Conjunto BizDocVQA (n = 114 facturas cualificadas japonesas, 1-View):

| Configuracion | rec/s c=1 | Aceleracion vs BF16 | Decode ms (ms/step) | rec/s c=16 | Exact match |
|---|---:|---:|---:|---:|---:|
| BF16 control | 0,5319 | 1,00x | 1673,36 | 3,1885 | 74,56% (85/114) |
| W4A16 standalone | 1,0399 | 1,96x | no disponible | 4,041 | 78,07% (89/114) |
| W4A16 + MMFlash | 2,6192 | 4,92x | 169,68 (9,34) | 4,6833 | 78,07% (89/114) |

Detalles adicionales de precision en BizDocVQA con W4A16: paridad de cuatro campos del 96,49%, date 99,12%, t_number 99,12% (99,09% valido en NTA Mod-9), taxable_10 84,07% frente a 80,53% del control, taxable_8 92,11%. En JaWildText, paridad exacta del 100% en date (98,20%) y total (99,40%), y 99,2% en tax. La prueba de McNemar no muestra diferencias significativas de precision entre W4A16 y BF16 (p = 1,0 en JaWildText, p = 0,125 en BizDocVQA).

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 3,8 GB; en la certificacion el pico de VRAM medido fue de 22.758 MiB (W4A16 standalone) y 22.712 MiB (W4A16 + MMFlash), incluyendo el contexto de servido de vLLM.
- GPU recomendadas: RTX 4090 (validada en la certificacion); por tamano, cualquier GPU con al menos 24 GB de VRAM deberia poder alojar el modelo con el mismo margen.
- Cabe en GPU consumer: si, en RTX 4090 y previsiblemente en otras GPU de 24 GB.
- Opciones de despliegue: vLLM con backend Marlin y compressed-tensors; decodificacion especulativa con el borrador MMFlash. No se documentan otros runners (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: 0,9586 rec/s en c=1 standalone, 2,3296 rec/s con MMFlash en c=1; 3,500 rec/s en c=16 standalone y 3,9875 rec/s en c=16 con MMFlash (JaWildText). TTFT de 256,0 ms standalone y 263,1 ms con MMFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (JaWildText c=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-ja-receipt-W4A16 | no disponible (repo 3,8 GB) | no disponible | 0,9586 rec/s | apache-2.0 | Hugging Face |
| LightOnOCR-3-4B-ja-receipt (BF16) | no disponible | no disponible | 0,4951 rec/s | apache-2.0 | Hugging Face |
| LightOnOCR-3-4B-ja-receipt FP8 + MMFlash | no disponible | no disponible | 2,1432 rec/s | apache-2.0 | Hugging Face |
| lightonai/LightOnOCR-3-4B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los datos de rendimiento de los modelos comparados proceden de la misma certificacion y configuracion de servido. No se dispone de comparaciones con modelos OCR externos en la informacion proporcionada.

## Limitaciones y advertencias

- El alcance del recuento de parametros figura sin verificar; no debe inferirse el tamano del modelo ni la VRAM a partir de el.
- La precision de extraccion es limitada: el ACR en JaWildText es del 49,6% y el exact match en BizDocVQA del 78,07%, por lo que se requiere revision humana en produccion.
- El modelo esta especializado en japones e ingles y en documentos de recibos y facturas; no se documentan capacidades generales de vision, razonamiento o codigo.
- La cuantizacion W4A16 puede introducir degradacion en campos menos frecuentes; la model card reporta paridad de cuatro campos del 89,0% en JaWildText.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los conjuntos de validacion citados.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base lightonai/LightOnOCR-3-4B y de los datasets de calibracion.
- El rendimiento certificado se obtuvo con una configuracion concreta de vLLM (sin cache de prefijo, sin cache de procesador multimodal, greedy); otras configuraciones pueden variar los resultados.
- No se dispone de informacion sobre el contexto maximo soportado, lo que limita la planificacion de documentos de gran tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Modelo base especializado: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo borrador MMFlash: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Modelo base original: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Sitio del autor: https://oneiron.dev
