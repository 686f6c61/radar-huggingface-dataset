# oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16

## Resumen
LightOnOCR-3-4B-ja-receipt-W4A16 es una cuantización selectiva en 4 bits (W4A16, formato compressed-tensors, lista para Marlin) del modelo LightOnOCR-3-4B-ja-receipt, publicada por oneiron-dev y construida sobre LightOnOCR-3-4B de LightOn (arquitectura Qwen 3.5). El modelo está especializado en OCR y extracción de información estructurada (KIE) de recibos y facturas japonesas, incluyendo facturas cualificadas (qualified invoices) con campos como fecha, total, impuesto, número de factura y bases imponibles al 10 % y al 8 %. El problema que resuelve es el coste de inferencia en producción: mantiene la precisión del modelo BF16 original mientras acelera la decodificación 1,94x en modo autónomo y hasta 4,92x cuando se combina con el drafter MMFlash en decodificación especulativa.

La cuantización aplica GPTQ con Cholesky amortiguado y group_size 128 únicamente a las proyecciones lineales del modelo de lenguaje, dejando en BF16/FP32 el codificador visual (model.visual.*), embed_tokens, lm_head y las puertas recurrentes de Gated DeltaNet (linear_attn.{conv1d, in_proj_a, in_proj_b, norm}). El resultado es un checkpoint de 3,8 GB en safetensors (3786644024 bytes) con licencia Apache-2.0, pensado para servirse con vLLM en una única GPU consumer (RTX 4090) con esquema JSON estricto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal recurrente Gated DeltaNet y codificador visual (familia Qwen 3.5) |
| Parámetros totales | no disponible (el repositorio indica alcance de parámetros sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A16 simétrico (group_size 128, pack-quantized, Marlin-ready) en proyecciones lineales del LM; BF16/FP32 en visión, embeddings, lm_head y puertas DeltaNet |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento
El modelo base LightOnOCR-3-4B pertenece a la familia Qwen 3.5 y combina un codificador visual con un backbone de lenguaje que incorpora capas de atención lineal recurrente Gated DeltaNet junto con atención estándar. La cuantización se ha realizado con GPTQ secuencial con amortiguamiento de Cholesky, calibrada estrictamente sobre recibos y facturas del conjunto de entrenamiento, aplicando 4 bits a los pesos con activaciones en 16 bits (W4A16) y group_size 128. Se preservan en BF16/FP32 las partes más sensibles: el encoder visual, los embeddings, la cabeza de salida y las proyecciones de compuerta de DeltaNet (conv1d, in_proj_a, in_proj_b y norm), lo que evita degradar la percepción visual y la memoria recurrente.

El modelo original fue ajustado para OCR japonés y KIE sobre conjuntos como llm-jp/jawildtext y raihan-js/invoice-check-jp. La cuantización se certifica en modo zero-cache con esquema JSON estricto (xgrammar) y decodificación greedy (temperature = 0). No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- OCR de documentos japoneses: extracción de texto de recibos, facturas y facturas cualificadas (qualified invoices) con diseño variable.
- Extracción de información estructurada (KIE): salida en JSON estricto con campos como date, total, tax, t_number, taxable_10 y taxable_8.
- Validación de números de factura cualificada: el modelo alcanza un 99,09 % de validez NTA Mod-9 en t_number sobre el conjunto BizDocVQA.
- Procesamiento multimodal de imágenes: codificador visual mantenido en BF16 para preservar la lectura de documentos.
- Salida restringida por gramática: compatible con xgrammar para forzar esquemas JSON válidos al 100 % en el conjunto de prueba.
- Decodificación especulativa: acoplable al drafter MMFlash (k = 15, pesos FP8) para multiplicar el throughput.
- Multilingüe limitado: japonés e inglés.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso
- Digitalización masiva de recibos japoneses: el modelo procesa lotes de recibos (c = 16 alcanza 3,500 rec/s en W4A16 autónomo y 3,9875 rec/s con MMFlash) extrayendo fecha, total e impuesto en JSON, adecuado para sistemas de contabilidad que ingieren miles de tickets al día.
- Procesamiento de facturas cualificadas: con un 78,07 % de exact match en BizDocVQA y un 96,49 % de paridad en cuatro campos, sirve para pipelines de cumplimiento fiscal japonés que necesitan validar t_number y bases imponibles al 10 % y al 8 %.
- Servicio de OCR en tiempo real en una sola RTX 4090: la latencia de decodificación baja de 1765,96 ms a 787,24 ms en W4A16 y a 165,9 ms con MMFlash, lo que permite responder en menos de 200 ms por recibo en atención interactiva.
- Backend de vLLM en producción: el checkpoint está en formato compressed-tensors Marlin-ready, por lo que se despliega directamente con vLLM y esquema JSON estricto para APIs de extracción documental.
- Auditoría de gastos empresariales: el modelo extrae campos estructurados de facturas escaneadas para conciliación automática, con la ventaja de que la cuantización conserva el 100 % de paridad en date y total respecto al BF16.
- Integración en flujos de RPA documental: al emitir siempre JSON válido (500/500 en JaWildText TEST), se puede encadenar directamente a sistemas ERP sin post-procesado heurístico.
- Evaluación de calidad de documentos: el modelo puede usarse para clasificar y verificar facturas cualificadas antes de enviarlas a sistemas de presentación fiscal.

## Benchmarks y rendimiento
Resultados en una única RTX 4090, sin caché de prefijo, con esquema JSON estricto y greedy (temperature = 0):

| Configuración | c = 1 rec/s | vs BF16 | Decode ms (ms/step) | c = 16 rec/s | ACR TEST | Paridad 4 campos | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (control) | 0,4951 | 1,00x | 1765,96 (9,83) | 2,846 | 49,8 % | control | 22598 |
| W4A16 autónomo | 0,9586 | 1,94x | 787,24 (4,42) | 3,500 | 49,6 % | 89,0 % | 22758 |
| W4A16 + MMFlash (k = 15) | 2,3296 | 4,71x | 165,9 (8,81) | 3,9875 | 49,2 % | 89,0 % | no disponible |

En BizDocVQA (114 facturas cualificadas japonesas):

| Configuración | c = 1 rec/s | vs BF16 | Decode ms (ms/step) | c = 16 rec/s | Exact match | Paridad 4 campos |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (control) | 0,5319 | 1,00x | 1673,36 | 3,1885 | 74,56 % | control |
| W4A16 autónomo | 1,0399 | 1,96x | no disponible | 4,041 | 78,07 % | 96,49 % |
| W4A16 + MMFlash (k = 15) | 2,6192 | 4,92x | 169,68 (9,34) | 4,6833 | 78,07 % | 96,49 % |

Paridad por campo en JaWildText TEST (W4A16 frente a BF16): date 98,20 % (100 % de paridad), total 99,40 % (100 %), tax 96,55 % frente a 96,35 % (99,2 % de paridad). En BizDocVQA: date 99,12 %, t_number 99,12 % con 99,09 % de validez NTA Mod-9, taxable_10 84,07 % frente a 80,53 %, taxable_8 92,11 %. La significación estadística se reporta con McNemar (p = 1,0 en JaWildText, p = 0,125 en BizDocVQA).

## Requisitos de hardware
- VRAM pico medida en inferencia: 22 758 MiB en RTX 4090 con W4A16 autónomo (frente a 22 598 MiB en BF16), es decir, aproximadamente 22,2 GB; el checkpoint en disco ocupa 3,8 GB.
- GPU recomendadas: RTX 4090 (validada en la certificación), A100 40/80 GB, H100, L40S; cualquier GPU con al menos ~24 GB de VRAM para el modo medido.
- GPU consumer: cabe en RTX 4090 (24 GB) con los ajustes de certificación (sin caché de prefijo y sin caché de procesador multimodal); no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors y Marlin), con decodificación especulativa mediante el drafter MMFlash; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 0,9586 rec/s en c = 1 y 3,500 rec/s en c = 16 en modo autónomo; hasta 2,3296 rec/s en c = 1 y 3,9875 rec/s en c = 16 con MMFlash en JaWildText; latencia de decodificación de 165,9 ms por recibo con el drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (JaWildText TEST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-ja-receipt-W4A16 | no disponible (base 4B) | no disponible | 0,9586 rec/s, ACR 49,6 % | Apache-2.0 | Hugging Face |
| LightOnOCR-3-4B-ja-receipt (BF16) | 4B (según nombre) | no disponible | 0,4951 rec/s, ACR 49,8 % | Apache-2.0 | Hugging Face |
| LightOnOCR-3-4B-ja-receipt-MMFlash (drafter) | no disponible | no disponible | 2,3296 rec/s combinado, ACR 49,2 % | no disponible | Hugging Face |
| LightOnOCR-3-4B (base) | 4B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |

La ventaja de la variante W4A16 es la velocidad (1,94x en c = 1) con pérdida de precisión no significativa (McNemar p = 1,0 en JaWildText). Frente a alternativas OCR generalistas como PaddleOCR o Donut, no se han publicado comparativas en la información disponible.

## Limitaciones y advertencias
- La precisión en extracción de campos es moderada: 49,6 % de ACR en recibos japoneses salvajes y 78,07 % de exact match en facturas cualificadas; no es adecuada para extracción sin revisión humana en contextos fiscales críticos.
- La cuantización W4A16 introduce ligeras diferencias frente al BF16 (por ejemplo, tax 96,55 % frente a 96,35 % y ACR 49,6 % frente a 49,8 %), aunque la paridad en date y total es del 100 %.
- El modelo está especializado en documentos japoneses; su rendimiento en otros idiomas o tipos documentales no está documentado.
- El modo de certificación exige desactivar la caché de prefijo y la caché del procesador multimodal (--no-enable-prefix-caching, --mm-processor-cache-gb 0); no se han publicado cifras con esas cachés activadas.
- La VRAM pico medida (~22,2 GB) deja poco margen en GPUs de 24 GB, por lo que no es apto para GPUs consumer de gama media.
- El número de parámetros totales no está verificado en el repositorio; no debe inferirse del tamaño de los pesos.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de atribución y las licencias de los modelos base y datasets de origen.
- El modelo puede alucinar campos cuando la imagen es de baja calidad o el documento no sigue el formato esperado; el esquema JSON estricto garantiza la validez sintáctica, no la veracidad de los valores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Modelo base ajustado: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo base original: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Drafter para decodificación especulativa: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset JaWildText: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset de facturas japonesas: https://huggingface.co/datasets/raihan-js/invoice-check-jp
