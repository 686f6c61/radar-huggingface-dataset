# nepalgetonline/ngo-nepali-dococr-4b

## Resumen

ngo-nepali-dococr-4b es un modelo de vision-lenguaje especializado en OCR y extraccion de informacion estructurada de documentos nepaleses, desarrollado por Nepal Get Online. Se trata de un fine-tune mediante LoRA sobre Qwen/Qwen3-VL-4B-Instruct, con la torre de vision congelada, orientado a un nicho muy concreto: facturas IRD con IVA (VAT) de Nepal, recibos termicos de TPV, menus bilingues nepalí/ingles a dos columnas y avisos publicos. El modelo opera en dos modos: transcripcion completa de pagina a Markdown limpio (OCR_MD) y extraccion de un objeto JSON estricto con campos fiscales (EXTRACT_IRD_JSON).

La relevancia del modelo reside en su especializacion extrema en un dominio poco cubierto: documentos con escritura devanagari, digitos en devanagari, fechas del calendario Bikram Sambat y estructura fiscal nepalesa (PAN, IVA del 13%). Frente al modelo base y a alternativas de OCR generico, el fine-tune mejora drasticamente la fidelidad de transcripcion y la extraccion de campos fiscales, con una tasa de error de caracteres (CER) de 0,0083 frente a 0,1489 del base.

Con 4.437.815.808 parametros totales (aproximadamente 4,4 mil millones), el modelo se distribuye en safetensors bf16, GGUF (Q4_K_M y Q8_0) y MLX (4-bit y 8-bit), bajo licencia Apache 2.0. Su tamano lo hace desplegable en hardware de consumo y en Apple Silicon, lo que facilita su adopcion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con fine-tune LoRA y torre de vision congelada |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M y Q8_0, MLX 4-bit y 8-bit |
| Idiomas soportados | nepalí (devanagari) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 2 shards), GGUF (con proyector de vision mmproj f16), MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de vision-lenguaje, y se ajusta mediante LoRA manteniendo congelada la torre de vision. Esto implica que la adaptacion se concentra en el componente de lenguaje y en la alineacion con las tareas de OCR y extraccion, preservando las capacidades visuales preentrenadas del modelo base. El nombre interno durante el entrenamiento fue TodsAI-Nepali-DocOCR-4B v1, que aun aparece en los prompts de sistema.

El entrenamiento se orienta a cuatro tipos documentales: facturas A4 IRD con IVA, recibos termicos de TPV, menus bilingues a dos columnas y avisos publicos. Las imagenes se limitaron a aproximadamente 1.280 tokens de vision (max_pixels = 1.003.520), por lo que se recomienda redimensionar escaneos grandes a ese presupuesto para reproducir el comportamiento del benchmark. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se evalua sobre un conjunto held-out de 40 paginas (10 por tipo documental) del set eval_synth_120, con verificacion de solapamiento mediante hash de contenido, PAN, numero de factura y nombre de proveedor.

## Capacidades

- Transcripcion OCR completa de documentos nepalieses e ingleses a Markdown limpio, preservando escritura devanagari, digitos en devanagari y fechas Bikram Sambat.
- Preservacion de tablas como tablas GFM validas en el modo OCR_MD.
- Extraccion de informacion estructurada en JSON estricto en el modo EXTRACT_IRD_JSON, con campos como document_type, vendor_name, pan_number, invoice_number, date_bs, items, subtotal, vat_amount y grand_total.
- Manejo de valores ausentes mediante null, con instruccion explicita de no alucinar valores.
- Procesamiento de facturas fiscales nepalesas con calculo de IVA del 13%.
- Lectura de recibos termicos de TPV y menus bilingues a dos columnas.
- Soporte de imagenes de entrada junto con texto (pipeline image-text-to-text).
- Capacidades multilingues limitadas a nepalí (devanagari) e ingles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Digitalizacion de facturas IRD con IVA: el modelo extrae en JSON estricto el PAN del vendedor y comprador, numero de factura, fecha BS, lineas de detalle, base imponible, IVA del 13% y total, lo que permite alimentar sistemas contables nepaleses sin transcripcion manual.
- Automatizacion de contabilidad para pymes nepalesas: a partir de lotes de facturas A4 escaneadas, el modo EXTRACT_IRD_JSON genera registros estructurados listos para conciliacion, aprovechando la precision del 90% en PAN, IVA y total en facturas A4.
- Procesamiento de recibos de TPV: el modelo alcanza precision del 100% en IVA y total en recibos termicos, adecuado para capturar gastos de tickets de compra en flujos de reembolso o auditoria.
- Digitalizacion de menus de restaurante: el modo OCR_MD conserva la estructura de tablas a dos columnas en nepalí e ingles, util para plataformas de pedidos, traduccion de menus o catalogos gastronomicos.
- Archivado y busqueda de avisos publicos: la transcripcion a Markdown con CER de 0,0178 en avisos publicos permite indexar documentos oficiales para busqueda textual y cumplimiento normativo.
- Extraccion de datos para cumplimiento fiscal: la salida JSON con campos fiscales verificados aritmeticamente facilita la generacion de informes de IVA y la validacion de documentos ante la autoridad tributaria nepalesa (IRD).
- Despliegue en dispositivos Apple Silicon: la variante MLX 4-bit (2,9 GB) permite ejecutar OCR y extraccion en un Mac con M5 Max a 166,3 tok/s, habilitando procesamiento local sin enviar documentos fiscales a la nube.

## Benchmarks y rendimiento

Resultados sobre 40 paginas held-out (10 por tipo documental), mismo codigo de evaluacion para todos los modelos:

| Modelo | Tamano | Word F1 | CER | Table F1 | IRD JSON field F1 | PAN | VAT | Grand total | Loops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| himalaya-ai/himalaya-ocr-0.96b | 1,8 GB | 0,8113 | 0,1709 | 0,0000 | 0,0000 | 0,0% | 0,0% | 0,0% | 2,50% |
| Base Qwen3-VL-4B-Instruct | 8,3 GB | 0,7876 | 0,1489 | 0,7218 | 0,4143 | 50,0% | 0,0% | 0,0% | 0,00% |
| ngo-nepali-dococr-4b (bf16) | 8,3 GB | 0,9769 | 0,0083 | 0,9466 | 0,9086 | 85,0% | 95,0% | 95,0% | 0,00% |
| ngo-nepali-dococr-4b (MLX 4-bit) | 2,9 GB | 0,9706 | 0,0112 | 0,9412 | 0,8897 | 85,0% | 85,0% | 85,0% | 0,00% |

Desglose por tipo documental (bf16):

| Documento (10 paginas) | Modelo | Word F1 | CER | Table F1 | JSON F1 |
|---|---|---:|---:|---:|---:|
| Factura A4 IRD | Himalaya AI | 0,7522 | 0,3334 | 0,0000 | 0,0000 |
| | Base | 0,7333 | 0,3098 | 0,8645 | 0,6140 |
| | ngo-nepali-dococr-4b | 0,9768 | 0,0080 | 0,9173 | 0,8821 |
| Recibo termico TPV | Himalaya AI | 0,7544 | 0,1532 | 0,0000 | 0,0000 |
| | Base | 0,7587 | 0,1411 | 0,7561 | 0,5722 |
| | ngo-nepali-dococr-4b | 0,9942 | 0,0020 | 1,0000 | 0,9584 |
| Menu bilingue dos columnas | Himalaya AI | 0,7952 | 0,1396 | 0,0000 | 0,0000 |
| | Base | 0,8748 | 0,0514 | 0,5447 | 0,1720 |
| | ngo-nepali-dococr-4b | 0,9858 | 0,0055 | 0,9225 | 0,8739 |
| Aviso publico | Himalaya AI | 0,9434 | 0,0574 | no aplica | 0,0000 |
| | Base | 0,7837 | 0,0932 | no aplica | 0,2991 |
| | ngo-nepali-dococr-4b | 0,9510 | 0,0178 | no aplica | 0,9200 |

Notas: himalaya-ocr-0.96b es un modelo de OCR de texto plano que no produce tablas ni JSON, por lo que sus ceros en esas columnas son por diseno. En recibos termicos el modelo bf16 acerto IVA y total en 10/10 paginas; en facturas A4 IRD, PAN, IVA y total al 90% cada uno.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,3 GB de pesos, mas overhead de activaciones y procesador de vision; se recomienda 12-16 GB para inferencia comoda.
- VRAM estimada en GGUF Q4_K_M: 2,3 GB de pesos mas 797 MB del proyector de vision, aproximadamente 3,1 GB totales.
- VRAM estimada en GGUF Q8_0: 4,0 GB de pesos mas 797 MB del proyector, aproximadamente 4,8 GB totales.
- MLX 4-bit: 2,9 GB; MLX 8-bit: 4,8 GB.
- GPU recomendadas: A100 o H100 para bf16 en produccion; RTX 4090 o RTX 3090 para bf16 con holgura; GPU de consumo con 8 GB o mas para Q4_K_M.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y MLX 4-bit; bf16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp mediante llama-mtmd-cli para GGUF, mlx-vlm para MLX, y endpoints compatibles segun los tags del repositorio.
- Throughput medido: 166,3 tok/s en MLX 4-bit y 103,3 tok/s en MLX 8-bit sobre Apple M5 Max.
- Para facturas A4 contables se recomienda 8-bit MLX o GGUF Q8_0, ya que el 4-bit MLX pierde precision en facturas A4 (PAN 80%, IVA 70%, total 70%) aunque mantiene 100% en IVA y total de recibos termicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Word F1 | CER | JSON F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ngo-nepali-dococr-4b | 4,4 B | no disponible | 0,9769 | 0,0083 | 0,9086 | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen3-VL-4B-Instruct (base) | 4 B aprox. | no disponible | 0,7876 | 0,1489 | 0,4143 | no disponible en la informacion | Hugging Face |
| himalaya-ai/himalaya-ocr-0.96b | 0,96 B | no disponible | 0,8113 | 0,1709 | 0,0000 (no soporta JSON) | no disponible en la informacion | Hugging Face |

El fine-tune supera al modelo base en Word F1, CER, Table F1 y extraccion JSON, y a himalaya-ocr-0.96b en fidelidad de transcripcion, ademas de ofrecer salida estructurada que el modelo de 0,96 B no contempla. La comparacion con otros modelos especializados en OCR nepalí no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en cuatro tipos documentales nepaleses; su rendimiento fuera de ese dominio (documentos de otros paises, otras lenguas o formatos no vistos) no esta validado.
- Riesgo de alucinacion en campos ausentes: aunque el prompt instruye usar null, la extraccion JSON puede inventar valores si la imagen es de baja calidad o el campo no es legible.
- El modo 4-bit MLX pierde precision notable en facturas A4 (PAN 80%, IVA 70%, total 70%); para documentos fiscales A4 se debe usar 8-bit o bf16.
- Las imagenes deben redimensionarse a aproximadamente 1.280 tokens de vision (max_pixels = 1.003.520) para reproducir el comportamiento del benchmark; escaneos de mayor resolucion pueden degradar resultados.
- Los prompts de sistema y usuario deben usarse tal cual se documentan, ya que son los empleados en entrenamiento; variaciones pueden alterar la salida.
- Idiomas limitados a nepalí (devanagari) e ingles; no se documenta soporte de otras lenguas.
- No se dispone de informacion sobre sesgos, contexto maximo ni comportamiento en conversaciones multi-turno.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar la precision fiscal en produccion antes de automatizar declaraciones de IVA.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-dococr-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Modelo comparado himalaya-ai/himalaya-ocr-0.96b: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b
- No se han encontrado en la informacion disponible papers, blogs, repositorios o demos adicionales.
