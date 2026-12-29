# RHerAle/Centimo-Qwen2.5-VL-3B-Receipts

## Resumen

Centimo-Qwen2.5-VL-3B-Receipts es un modelo de visión-lenguaje (VLM) especializado en la extracción estructurada de información de tickets de compra españoles. Lo desarrolla Ricardo Heredia Alessandrello, investigador independiente afincado en Barcelona, como parte de la familia de modelos Centimo y, en concreto, como cota superior de precisión de 3B para el estudio Centimo-BitVLM v2. El modelo resuelve un problema acotado pero de alto valor industrial: convertir una fotografía de un ticket en JSON compacto con comercio, total, líneas de producto (nombre, cantidad, precio y categoría) y datos fiscales, usando <code>llama.cpp</code> sobre CPU.

Técnicamente es un ajuste LoRA de rango 32 sobre <code>Qwen/Qwen2.5-VL-3B-Instruct</code>, con el codificador visual congelado y 348 tensores fusionados en el decoder. Se distribuye únicamente como GGUF cuantizado en Q4_K_M (1.929 GB), que debe emparejarse con el <code>mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf</code> original de <code>ggml-org</code>. Su relevancia actual radica en que demuestra que un VLM de 3B en cuantización de 4 bits, ejecutado en un servidor x86 de 8 hilos con 4,49 GiB de RAM pico, alcanza un 86,62 % de F1 en precios sobre 67 tickets españoles reales, frente al 59,77 % y 58,39 % de las variantes densas y ternarias de 2B de la misma familia.

La ficha corresponde a un artefacto recién publicado (diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y con una evaluación todavía limitada a una única semilla (seed 42).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer VLM (Qwen2.5-VL): codificador visual congelado + decoder de lenguaje ajustado con LoRA de rango 32 (alpha 64, 348 tensores fusionados) |
| Parámetros totales | No disponible (el recuento del Hub figura sin verificar y no se debe inferir el tamaño a partir de él) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens configurados en la inferencia de referencia (<code>-c 4096</code>); máximo nativo del modelo base no disponible en la información proporcionada. Presupuesto de imagen: <code>--image-max-tokens 1280</code> |
| Tipos de cuantización | GGUF Q4_K_M (4 bits); el proyector multimodal recomendado es <code>mmproj</code> Q8_0 |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1.929.909.600 bytes) + <code>mmproj</code> GGUF Q8_0 externo + gramática GBNF <code>receipt_es.gbnf</code> |
| Tamaño en disco | 2,58 GiB en el paquete de referencia (modelo + <code>mmproj</code>) |
| Pipeline | <code>image-text-to-text</code> |
| Librería / runtime | <code>gguf</code>, <code>llama.cpp</code> (<code>llama-mtmd-cli</code>), compatible con endpoints |

## Arquitectura y entrenamiento

El modelo parte de <code>Qwen/Qwen2.5-VL-3B-Instruct</code> y le aplica un LoRA de rango 32 con <code>alpha = 64</code>, que produce 348 tensores fusionados. Los pesos del codificador visual permanecen congelados durante todo el entrenamiento; solo se adapta el decoder de lenguaje, que es lo que se exporta en el GGUF Q4_K_M. La inferencia multimodal requiere, por tanto, el <code>mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf</code> sin modificar del repositorio oficial de <code>ggml-org</code>.

El ajuste se realizó sobre la misma mezcla de Stage-2 que los demás modelos de la familia: 16.000 ejemplos compuestos al 30 % por tickets de entrenamiento de CORD-v2 (público) y al 70 % por tickets españoles sintéticos, sin fotografías reales de tickets españoles en el conjunto de entrenamiento. El objetivo declarado es servir de cota superior de precisión dentro de la comparativa Centimo-BitVLM v2 frente a cuantizaciones de menor bit-width. No se informa de entrenamiento con RLHF ni DPO, ni del número de tokens de entrenamiento más allá de los 16.000 ejemplos citados. La evaluación en producción se hace en modo greedy (<code>--temp 0 --repeat-penalty 1.0 -n 256</code>) y puede restringirse con una gramática GBNF de 9 reglas que impone el esquema JSON de ticket español.

## Capacidades

- Extracción de estructura de tickets: comercio, total, líneas de producto con nombre, cantidad, precio y <code>cat_id</code> de 0 a 14, en JSON compacto de una sola línea.
- Comprensión de documentos con imagen y texto (<code>image-text-to-text</code>) mediante <code>llama.cpp</code>.
- Visual grounding sobre el contenido del ticket: se evaluó la capacidad de descartar el precio o el nombre correctos cuando los datos estaban ocultos o intercambiados en la imagen.
- Salida conforme a esquema mediante gramática GBNF opcional (<code>receipt_es.gbnf</code>), con decodificación restringida.
- Conversacional y multiconsulta, con <code>--jinja</code> activado.
- Soporte multilingüe limitado a español e inglés.
- Ejecución en CPU de 8 hilos sin GPU, orientada a dispositivos de borde y despliegues autoalojados.
- No se documentan en la información disponible capacidades de audio, vídeo, tool calling genérico ni razonamiento multi-paso.

## Casos de uso

- Digitalización de tickets para software de contabilidad: el modelo convierte una foto de ticket en JSON con totales y líneas, listo para volcarse al libro de gastos; la ventana de 4096 tokens y los 1280 tokens de imagen cubren tickets completos.
- Verificación de gastos en sistemas de reembolso de empresa: la métrica de total exacto (67,16 % en C++) permite filtrar automáticamente los tickets dudosos y escalar solo los que no cuadran.
- Contabilidad doméstica y clasificación de gastos: la categoría <code>cat_id</code> de 0 a 14 permite agregar por tipo de producto sin postprocesado adicional.
- Defensa contra fraude documental: la evaluación de grounding visual (caída de F1 de aproximadamente 86-90 % cuando un dato está oculto frente a 0-6 % cuando está intercambiado) sirve para detectar tickets manipulados o mal fotografiados.
- Despliegue en el borde sin GPU: con 4,49 GiB de RAM pico en CPU de 8 hilos es viable en mini-PC o servidores de bajo coste, útil para comercios que quieran procesar tickets localmente sin enviar imágenes a la nube.
- Procesamiento de tickets en lote con validación estricta: la combinación de decodificación greedy más gramática GBNF asegura JSON válido (95,52 % de salidas válidas en las pruebas) para pipelines automáticos de ingesta.
- Integración en endpoints compatibles: el repositorio está marcado como <code>endpoints_compatible</code>, por lo que puede servirse detrás de una API compatible con OpenAI y usarse en un front de captura móvil.
- Referencia de control en experimentos: como cota superior de precisión de 3B, sirve para medir la pérdida de calidad de cuantizaciones más agresivas como TQ2_0 en estudios de compresión.

## Benchmarks y rendimiento

Resultados en C++ con <code>llama-mtmd-cli</code> sobre 67 tickets españoles reales (N = 67), decodificación greedy, <code>-c 4096 --image-max-tokens 1280 -t 8 --temp 0 --repeat-penalty 1.0 -n 256 --grammar-file receipt_es.gbnf</code>, CPU x86 de 8 hilos:

| Métrica | Valor |
|---|---|
| Disco | 2,58 GiB |
| RAM pico | 4,49 GiB |
| Tiempo de pared mediano | 104,3 s |
| Velocidad de decodificación mediana | 9,34 tok/s |
| JSON válido | 95,52 % |
| F1 de precios (ES67) | 86,62 % |
| F1 de nombre+precio (ES67) | 82,92 % |
| Total exacto (ES67) | 67,16 % |
| Conciliación (reconciled) | 44,78 % |

Resultados en PyTorch GPU con semilla 42:

| Benchmark | Métrica | Valor |
|---|---|---|
| CORD-v2 test (N = 100) | F1 precio / F1 nombre+precio | 97,09 % / 96,51 % |
| ES67 real (N = 67) | F1 precio / F1 nombre+precio | 88,14 % / 82,53 % |
| ES67 real (N = 67) | Total exacto | 68,66 % |
| Supermercado (N = 48) / No supermercado (N = 19) | F1 nombre+precio | 84,92 % / 76,49 % |
| Ítems de catálogo sintético (n = 68) / Ítems no vistos (n = 220) | F1 nombre+precio | 92,91 % / 81,15 % |
| Grounding visual, 2 ítems OCR ocultos (N = 39) | Drop-Price / Drop-NP: coincidente vs intercambiado vs en blanco | 89,7 / 84,6 % vs 3,8 / 1,3 % vs 0,0 / 0,0 % |
| Grounding visual, total oculto + 1 ítem (N = 51) | Drop-Price / Drop-NP: coincidente vs intercambiado vs en blanco | 86,3 / 82,4 % vs 5,9 / 0,0 % vs 2,0 / 0,0 % |

Mejoras declaradas frente a los baselines:

| Comparación | Diferencia |
|---|---|
| Frente a Qwen2.5-VL-3B-Instruct zero-shot (PyTorch), CORD F1 precio | +58,39 pp |
| Frente a Qwen2.5-VL-3B-Instruct zero-shot (PyTorch), CORD F1 nombre+precio | +67,38 pp |
| Frente a zero-shot, ES67 F1 precio | +13,93 pp (p = 0,0167) |
| Frente a zero-shot, ES67 F1 nombre+precio | +15,19 pp (p = 0,0093) |
| Frente a Centimo-BitVLM-2B-v2 (C++, N = 67), F1 precio | +28,23 pp (p = 0,0001) |
| Frente a Centimo-BitVLM-2B-v2 (C++, N = 67), F1 nombre+precio | +50,05 pp (p = 0,0001) |
| Coste frente a BitVLM-2B-v2 | 2,10x RAM pico (4,49 vs 2,14 GiB) y 2,01x tiempo de pared (104,3 vs 51,8 s) |
| Frente a checkpoint PyTorch seed 42, C++ F1 precio | -1,52 pp (p = 0,6519) |
| Frente a checkpoint PyTorch seed 42, C++ F1 nombre+precio | +0,40 pp (p = 0,9024) |
| Benchmark ABBA de 20 tickets, GBNF vs sin gramática | delta 0,00 pp en JSON válido, F1 precio y F1 nombre+precio (p = 1,0000) |

Dato adicional de comparación: el baseline Qwen2.5-VL-3B zero-shot con <code>-c 0</code> sin tope eleva la RAM pico a 9,49 GiB y el tiempo de pared mediano a 172,71 s (N = 5).

## Requisitos de hardware

- RAM/VRAM: 4,49 GiB de RAM pico en CPU con <code>-c 4096 --image-max-tokens 1280</code> (C++); el paquete ocupa 2,58 GiB en disco. Para GPU, los requisitos de VRAM no están publicados; el peso Q4_K_M de 1,93 GB más el <code>mmproj</code> Q8_0 sugiere que cabe en GPU de consumo, pero no hay datos medidos publicados.
- GPU recomendadas: no hay datos específicos para este artefacto GGUF; la evaluación publicada es en CPU x86 de 8 hilos. El checkpoint PyTorch de origen se evaluó en GPU, pero no se especifica el modelo.
- GPU de consumo: no confirmado explícitamente, si bien el tamaño del cuantizado (menos de 2 GB el decoder y un <code>mmproj</code> Q8_0) es compatible con tarjetas de 8 GB o superiores.
- Despliegue: <code>llama.cpp</code> mediante <code>llama-mtmd-cli</code>, emparejado con <code>mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf</code> de <code>ggml-org/Qwen2.5-VL-3B-Instruct-GGUF</code>. Se requiere <code>--jinja</code>. Compatible con endpoints, aunque los requisitos de servidor no se detallan.
- Flags obligatorias: <code>-c 4096 --image-max-tokens 1280</code> en todas las ejecuciones.
- Latencia y throughput medidos (CPU x86 de 8 hilos): 9,34 tok/s de decodificación mediana y 104,3 s de tiempo de pared mediano por ticket.
- Recomendación del autor: si el presupuesto de RAM es inferior a 2,4 GiB o se busca la mitad de tiempo de CPU, usar Centimo-BitVLM-2B-v2 o Centimo-DenseVLM-1.5B-v2.

## Comparativa con modelos similares

| Modelo | Tipo / cuantización | Disco | RAM pico (C++) | Tiempo mediano | F1 precio ES67 | F1 NP ES67 | Total ES67 | Reconciled |
|---|---|---|---|---|---|---|---|---|
| Centimo-BitVLM-2B-v2 | 1,58-bit TQ2_0 + mmproj q8_0 | 1,67 GiB | 2,14 GiB | 51,8 s | 58,39 % | 32,87 % | 86,57 % | 13,43 % |
| Centimo-DenseVLM-1.5B-v2 | 4-bit Q4_K_M + mmproj q8_0 | 1,46 GiB | 2,32 GiB | 50,7 s | 59,77 % | 27,51 % | 77,61 % | 16,42 % |
| **Centimo-Qwen2.5-VL-3B-Receipts** (este repo) | 4-bit Q4_K_M + mmproj Q8_0 base | 2,58 GiB | 4,49 GiB | 104,3 s | **86,62 %** | **82,92 %** | 67,16 % | **44,78 %** |
| Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0 | Solo texto, TQ2_0 | 0,76 GiB | N/A | N/A | N/A | N/A | N/A | N/A |

Frente a Qwen2.5-VL-3B-Instruct zero-shot (misma arquitectura base, sin ajuste), el modelo mejora entre +58 y +67 puntos en CORD según la métrica, y entre +13,9 y +15,2 puntos en tickets españoles reales. Todos los modelos de la tabla de la familia Centimo comparten licencia Apache 2.0 y disponibilidad pública en L'Hugging Face, si bien este repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Limitaciones y advertencias

- Evaluación de una sola semilla: entrenamiento y exportación usaron solo seed 42; los autores describen las comparaciones contra las ejecuciones de 1.5B y 2B (dos semillas) como exploratorias.
- Nombres de producto españoles no vistos: el entrenamiento solo usó CORD-v2 público y tickets españoles sintéticos, sin fotos reales de tickets españoles; el rendimiento cae de 92,91 % a 81,15 % de F1 nombre+precio entre ítems de catálogo vistos y no vistos.en España.
- Diferencia entre dominios: en CORD-v2 el F1 de precio es 97,09 %, pero baja a 88,14 % en tickets españoles reales; el total exacto en ES67 es solo 68,66 % (67,16 % en C++).
- Salida JSON no válida en tiempo real: pese a la gramática GBNF, un 4,48 % de las generaciones en C++ no produjo JSON válido.
- Requiere obligatoriamente el <code>mmproj</code> Q8_0 externo: el GGUF del repositorio solo contiene el decoder de lenguaje; usarlo sin el proyector no funciona.
- Licencia Apache 2.0: permite uso comercial y derivados con atribución, pero no se publica <code>NOTICE</code> detallado más allá del fichero mencionado; revisar los términos de Qwen2.5-VL-3B-Instruct base.
- Presupuesto de contexto limitado a 4096 tokens en la configuración de referencia y 1280 tokens de imagen; no hay datos de comportamiento con tickets más largos.
- Sin datos de sesgos: la model card no documenta análisis de sesgos ni de alucinaciones; la métrica de conciliación (44,78 %) implica que más de la mitad de los tickets no cuadran internamente.
- Riesgo de alucinación en ítems ocultos o poco legibles: la precisión depende críticamente de la calidad de la fotografía.
- El repositorio no registra descargas ni interacciones: todavía no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/RHerAle/Centimo-Qwen2.5-VL-3B-Receipts
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Proyector multimodal oficial: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Centimo-BitVLM-2B-v2: https://huggingface.co/RHerAle/Centimo-BitVLM-2B-v2
- Centimo-DenseVLM-1.5B-v2: https://huggingface.co/RHerAle/Centimo-DenseVLM-1.5B-v2
- Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Perfil del autor: https://www.linkedin.com/in/ricardoherediaalessandrello
