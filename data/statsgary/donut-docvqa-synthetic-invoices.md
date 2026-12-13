# StatsGary/donut-docvqa-synthetic-invoices

## Resumen

Donut DocVQA fine-tuned on synthetic invoices es un ajuste fino del modelo naver-clova-ix/donut-base-finetuned-docvqa, desarrollado por StatsGary como ejemplo didáctico dentro de la serie de tutoriales hug-and-tune (cuaderno 07_document_qa.ipynb). El modelo responde preguntas en texto sobre imágenes de facturas (número de factura, fecha de emisión, fecha de vencimiento, total y proveedor) leyendo la página directamente, sin OCR intermedio ni pipeline de detección de texto.

Arquitectura vision-encoder-decoder: un encoder Swin Transformer emparejado con un decoder de estilo BART, con 200.617.400 parámetros y un tamaño de repositorio de 0,8 GB. El ajuste se realizó sobre 300 facturas sintéticas generadas por el propio cuaderno, con cinco preguntas por factura (1500 ejemplos de entrenamiento), y todos los datos de entrenamiento y prueba son sintéticos, sin documentos reales ni privados.

Su relevancia es doble: por un lado demuestra que un ajuste fino ligero (dos épocas en una Tesla T4 de Colab, 1578 segundos, 376 pasos) puede elevar el exact match del 39,0% al 94,5% en maquetas vistas; por otro, expone con claridad la brecha de generalización, ya que en maquetas, proveedores y formulaciones no vistas el exact match cae al 69,5%. Es, por tanto, una referencia útil para calibrar expectativas antes de llevar DocVQA a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (encoder Swin Transformer + decoder estilo BART) |
| Parámetros totales | 200.617.400 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 1280 x 960 píxeles, altura x anchura; generación limitada a 24 tokens nuevos en el ejemplo de uso) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de naver-clova-ix/donut-base-finetuned-docvqa y aplica un ajuste fino completo (no LoRA ni adaptadores) de todos los pesos. El encoder procesa la imagen de la página y el decoder genera la respuesta autorregresivamente condicionada por un prompt con etiquetas especiales de DocVQA: la secuencia incluye las etiquetas s_docvqa, s_question, s_question de cierre, s_answer y s_answer de cierre. La pérdida se calcula únicamente sobre los tokens de la respuesta.

Los datos de entrenamiento son 300 facturas sintéticas dibujadas por el cuaderno con nombres de empresa inventados, cuatro maquetas vistas y cinco preguntas por factura (1500 ejemplos). El régimen fue de 2 épocas, batch 2 con acumulación de gradientes 4, learning rate 3e-05, decaimiento lineal con 10% de warm-up, precisión fp16 y 376 pasos en una Tesla T4 de Google Colab (1578 segundos). Se emplearon transformers 5.24.1 y torch 2.14.1+cu130. Una decisión técnica destacable es la reducción de resolución de entrada a 1280 x 960 (frente a 2560 x 1920 del modelo base) para poder entrenar en una T4, lo que abarata el coste pero dificulta la lectura de texto pequeño.

## Capacidades

- Respuesta a preguntas extractivas sobre imágenes de facturas: número de factura, fecha de emisión, fecha de vencimiento, total y proveedor.
- Lectura de documento de extremo a extremo sin OCR ni detección de layout separada: la imagen se procesa directamente por el encoder visual.
- Generación de texto corto y factual en inglés, con respuestas de una sola entidad por pregunta.
- Inferencia con decodificación greedy y control de longitud mediante max_new_tokens (24 tokens en el ejemplo oficial).
- Capacidad residual del modelo base para otros campos o divisas, aunque sin garantías de precisión.
- No dispone de tool calling, function calling, modo de razonamiento multi-paso, agentes, visión general, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Extracción de campos de facturas en un prototipo de contabilidad: el modelo responde a preguntas como "What is the total amount due?" sobre la imagen y devuelve el valor, lo que permite montar un pipeline de captura de datos con revisión humana antes de registrar asientos.
- Validación de la calidad de un pipeline DocVQA antes de invertir en datos reales: al incluir predicciones por pregunta en predictions.jsonl y métricas separadas para maquetas vistas y no vistas, sirve para estimar la brecha de generalización de una arquitectura Donut en un dominio concreto.
- Material docente y formación interna: el cuaderno reproducible y los datos sintéticos regenerables desde semillas permiten explicar ajuste fino de modelos vision-encoder-decoder sin problemas de privacidad ni licencias de documentos reales.
- Prueba de concepto de digitalización de facturas en pequeñas empresas: con seis maquetas y cinco campos cubre el núcleo de una factura estándar en libras esterlinas, suficiente para demostrar el flujo antes de ampliar a proveedores y formatos reales.
- Generación de datos de evaluación sintéticos: el mismo cuaderno que dibuja las facturas puede producir conjuntos de prueba con maquetas y formulaciones controladas, útiles para comparar modelos de document QA en condiciones reproducibles.
- Integración en un servicio de extracción con transformers: al cargarse con DonutProcessor y VisionEncoderDecoderModel, se puede encapsular en una API interna que reciba la imagen y la pregunta y devuelva el texto limpio tras eliminar las etiquetas especiales, con la advertencia de no usarlo para pagos sin revisión.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Cinco preguntas por factura, decodificación greedy, exact match tras normalizar mayúsculas y espacios, y ANLS estándar de DocVQA.

| Conjunto de prueba | Preguntas | EM base | EM ajustado | ANLS base | ANLS ajustado | Cambio en EM, puntos (IC 95%) |
|---|---|---|---|---|---|---|
| Facturas nuevas, maquetas vistas | 200 | 39,0% | 94,5% | 0,661 | 0,994 | +55,5 (+48,0 a +62,5) |
| Maquetas, proveedores y formulaciones no vistas | 200 | 36,0% | 69,5% | 0,638 | 0,888 | +33,5 (+25,0 a +41,5) |

Desglose por campo (exact match):

| Campo | Conjunto | EM base | EM ajustado |
|---|---|---|---|
| invoice_number | test_seen | 65,0% | 92,5% |
| invoice_date | test_seen | 52,5% | 100,0% |
| due_date | test_seen | 67,5% | 100,0% |
| total | test_seen | 0,0% | 80,0% |
| supplier | test_seen | 10,0% | 100,0% |
| invoice_number | test_novel | 80,0% | 72,5% |
| invoice_date | test_novel | 37,5% | 55,0% |
| due_date | test_novel | 45,0% | 70,0% |
| total | test_novel | 0,0% | 80,0% |
| supplier | test_novel | 17,5% | 70,0% |

## Requisitos de hardware

- El ajuste fino completo se completó en una Tesla T4 de Google Colab en 1578 segundos (376 pasos), lo que confirma que el entrenamiento cabe en GPU de consumo con 16 GB de VRAM en fp16.
- Para inferencia, el modelo tiene 200,6 millones de parámetros y el repositorio pesa 0,8 GB; en fp32 ocupa del orden de 0,8 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo con 4 GB o más (RTX 3050, RTX 4060, RTX 4090, etc.).
- La memoria adicional vendrá del encoder visual al procesar la imagen de 1280 x 960 y de las activaciones intermedias; en la práctica, una GPU con 8 GB es suficiente para inferencia en lote pequeño.
- Despliegue mediante transformers (DonutProcessor y VisionEncoderDecoderModel), que es el camino documentado en la model card. No se han publicado instrucciones ni conversiones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- No se han publicado datos de latencia ni throughput en la información disponible. La generación está acotada a pocos tokens (24 en el ejemplo), lo que mantiene el coste por consulta bajo en comparación con modelos generativos de texto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento DocVQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/donut-docvqa-synthetic-invoices | 200,6 M | Imagen 1280 x 960; respuesta corta | EM 94,5% en maquetas vistas, 69,5% en no vistas (datos del autor) | MIT | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| naver-clova-ix/donut-base-finetuned-docvqa (modelo base) | No disponible en la información proporcionada | Imagen 2560 x 1920 | EM 39,0% y 36,0% en los mismos conjuntos sintéticos; ANLS 0,661 y 0,638 | No disponible en la información proporcionada | Hugging Face |
| Alternativas de la familia Donut o de document QA con OCR | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base es la más informativa: el ajuste fino aporta +55,5 puntos de exact match en maquetas vistas, pero esa ventaja se reduce a +33,5 puntos cuando cambian maquetas, proveedores y formulaciones, y en el campo invoice_number el modelo ajustado rinde peor que el base en el conjunto no visto (72,5% frente a 80,0%).

## Limitaciones y advertencias

- Datos exclusivamente sintéticos y limpios: las facturas reales están escaneadas, inclinadas, selladas, en varias páginas y son mucho más variadas; cabe esperar una precisión inferior en documentos reales y es imprescindible evaluar sobre datos propios antes de cualquier uso.
- Cobertura estrecha: seis maquetas, cinco campos, inglés y libras esterlinas. Las preguntas sobre otros campos o divisas dependen de lo que el modelo base conserve.
- Resolución de entrada reducida a 1280 x 960 frente a 2560 x 1920 del base, elegida para entrenar en una T4; el texto pequeño puede resultar más difícil de leer.
- En el conjunto no visto el modelo falla 61 de 200 respuestas; 8 de esos errores son distractores impresos en la misma página (subtotal o IVA en lugar del total, el cliente en lugar del proveedor, la otra fecha).
- Campo más débil en maquetas no vistas: invoice_date, con exact match del 55,0%.
- Riesgo de alucinación en valores numéricos y fechas: un dígito erróneo en un importe o número de factura es un error costoso, por lo que no debe usarse para pagos o contabilidad sin revisión humana.
- Licencia MIT, igual que el modelo base, lo que permite uso comercial; conviene verificar igualmente las condiciones del modelo base y de los componentes de transformers empleados.
- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada, más allá del sesgo de dominio hacia facturas sintéticas en inglés y libras esterlinas.
- El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/donut-docvqa-synthetic-invoices
- Modelo base: https://huggingface.co/naver-clova-ix/donut-base-finetuned-docvqa
- Repositorio del tutorial hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Cuaderno del tutorial: 07_document_qa.ipynb (dentro del repositorio anterior)
- Predicciones de prueba: predictions.jsonl (incluido en el repositorio del modelo en Hugging Face)
