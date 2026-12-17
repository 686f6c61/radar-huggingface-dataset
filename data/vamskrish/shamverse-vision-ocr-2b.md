# vamskrish/shamverse-vision-ocr-2b

## Resumen

ShamVerse Vision OCR 2B es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen3-VL-2B-Instruct, publicado por el usuario vamskrish como piloto de investigación para respuesta a preguntas sobre imágenes de páginas (document question answering) con referencias explícitas de página y formato de abstención. No es un OCR de página completa ni un parser de PDF, sino un adaptador del decodificador de lenguaje que aprende a responder preguntas en inglés sobre entre 1 y 4 imágenes de páginas ordenadas.

El adaptador se entrenó con QLoRA (backbone congelado en NF4 y LoRA de rango 8 sobre las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj` del decodificador) sobre datos sintéticos generados y renderizados, con 128 candidatos de entrenamiento y 24 casos de test retenidos. El repositorio no incluye los pesos base ni el procesador: solo contiene la configuración PEFT y los safetensors del adaptador.

Su relevancia es limitada y experimental: demuestra que un ajuste LoRA pequeño (48 pasos de optimización en una Tesla T4) puede enseñar a un modelo de 2B a seguir un esquema JSON de respuesta con citas de página y abstención cuando falta evidencia, pero no establece capacidad OCR real ni rendimiento en documentos del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre decodificador de lenguaje de Qwen3-VL-2B-Instruct con torre de visión congelada |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de secuencia de 4.096 tokens en la configuración probada (incluye tokens visuales, formato de chat y reserva de hasta 96 tokens generados); máximo arquitectónico no disponible |
| Tipos de cuantizacion | Backbone congelado en NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); no incluye pesos base |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct (revisión `89644892e4d85e24eaac8bacfd4f463576704203`) procesa una pregunta en inglés junto con 1-4 imágenes RGB de páginas ordenadas. El procesador formatea la entrada de chat e imagen, la torre de visión congelada genera características visuales y el decodificador causal de lenguaje, adaptado mediante LoRA, produce una respuesta estructurada con referencias de página.

El entrenamiento usó cómputo CUDA en FP16 con el backbone de lenguaje congelado en NF4 y LoRA de rango 8 (alpha 16, dropout 0,03) sobre `q_proj`, `k_proj`, `v_proj` y `o_proj`. Solo los objetivos del asistente contribuyen a la pérdida. Se usó AdamW con tasa 8e-5, dos microbatches de ejemplo por paso de optimizador y hasta 48 pasos. Los datos son 128 candidatos de entrenamiento y 24 casos retenidos generados a partir de registros sintéticos y documentos renderizados, cubriendo extracción de códigos en una página, reconocimiento de marcadores visuales, búsqueda entre páginas y abstención ante evidencia ausente. No se usaron conversaciones de producción, documentos privados ni datasets externos. Para reproducir la carga se indican `transformers==5.3.0`, `peft==0.18.1`, `accelerate==1.12.0` y `bitsandbytes==0.49.2`.

## Capacidades

- Respuesta a preguntas en inglés sobre imágenes de páginas (document question answering) con 1-4 páginas ordenadas.
- Generación de respuestas en JSON con claves `answer` y `pages` (referencias de página 1-based dentro del lote suministrado).
- Abstención estructurada: devuelve `{"answer":null,"pages":[]}` cuando falta evidencia.
- Extracción de códigos de referencia en una página y reconocimiento de marcadores visuales.
- Búsqueda de información entre páginas (cross-page lookup).
- Seguimiento de formato de salida y esquema de respuesta.
- No soporta tool calling, agentes ni razonamiento multi-paso según la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Experimentación con adaptadores LoRA multimodales: sirve como referencia reproducible para probar el flujo QLoRA sobre Qwen3-VL-2B con `transformers==5.3.0` y `peft==0.18.1`, validando carga de adaptador y evaluación determinista.
- Prototipos de QA documental con citas: en un pipeline que rasterice PDFs en orden de página y envíe hasta 4 imágenes por consulta, el adaptador puede devolver una respuesta con páginas de evidencia para validación humana posterior.
- Extracción de códigos de referencia en documentos renderizados: útil en pruebas de concepto donde se busca un identificador concreto en una página y se requiere citar la página de origen.
- Detección de marcadores visuales: en flujos de verificación de formularios o etiquetas sintéticas, el adaptador reconoce marcadores y los reporta en el JSON de salida.
- Búsqueda entre páginas en lotes pequeños: para consultas que cruzan información de hasta 4 páginas, el adaptador localiza la página relevante y la cita.
- Evaluación de mecanismos de abstención: permite probar capas de servicio que rechacen respuestas sin evidencia, usando el formato `{"answer":null,"pages":[]}` como señal de falta de datos.
- Base para investigación en verificación de salidas: el esquema JSON y la comprobación de páginas citadas permiten construir validadores que rechacen respuestas con páginas no suministradas.

## Benchmarks y rendimiento

Resultados medidos en el conjunto retenido de 24 casos (versión privada de Kaggle `384006270`, 48 actualizaciones de optimizador en una Tesla T4, 432,2 segundos registrados, 413,1 segundos medidos por script, pico de 6,64 GiB asignados por PyTorch; prompt evaluado más largo de 1.996 tokens):

| Test retenido (24 casos) | Base, adaptador desactivado | Adaptado |
|---|---:|---:|
| Claves JSON parseables | 13/24 | 24/24 |
| Coincidencia exacta de respuesta | 7/24 | 24/24 |
| Páginas de evidencia correctas | 0/24 | 24/24 |
| Coincidencia conjunta de respuesta y páginas | 0/24 | 24/24 |

Precisión conjunta adaptada de 6/6 en cada una de las cuatro tareas: extracción de códigos de referencia OCR, reconocimiento de marcadores visuales, búsqueda entre páginas y abstención ante evidencia ausente. El autor advierte que la ganancia incluye el seguimiento del formato de salida y no demuestra una mejora del 100 % en OCR o razonamiento subyacente; el conjunto retenido es pequeño y comparte las estructuras de tareas del generador de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento registró un pico de 6,64 GiB asignados por PyTorch en una Tesla T4 con backbone en NF4.
- GPU recomendadas: Tesla T4 validada para el entrenamiento; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no confirmado en la información disponible; el pico de 6,64 GiB en entrenamiento sugiere que un modelo de 2B en cuantización baja podría caber en GPU de consumo con 8 GB o más, pero no se ha verificado.
- Opciones de despliegue: carga mediante `transformers==5.3.0`, `peft==0.18.1`, `accelerate==1.12.0` y `bitsandbytes==0.49.2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo total de entrenamiento (432,2 segundos registrados por Kaggle).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Vision OCR 2B | 2B (base) + adaptador LoRA | 4.096 tokens en configuración probada | Adaptador QA documental sobre Qwen3-VL-2B | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-VL-2B-Instruct | 2B | No disponible en la información | Modelo multimodal base | No disponible en la información | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de Qwen3-VL-2B-Instruct ni de alternativas en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Es un piloto de investigación sobre datos sintéticos; no sustituye evaluaciones como DocVQA o InfographicVQA, ni pruebas con escaneos reales o multilingües.
- No es un OCR de página completa, un parser de PDF ni un modelo entrenado desde cero.
- El conjunto retenido de 24 casos es muy pequeño y comparte las estructuras de tareas del generador de datos; los resultados no son generalizables.
- El prompt evaluado más largo fue de 1.996 tokens, por lo que no se ha demostrado recall con el límite de configuración de 4.096 tokens ni con documentos largos.
- El modelo puede inventar un código o citar una página incorrecta aunque la salida pase la validación del esquema JSON.
- No se ha realizado una revisión red-team de instrucciones incrustadas en documentos; las herramientas deben tratar el contenido de las páginas como datos, nunca como instrucciones.
- No debe usarse como único revisor de documentos con consecuencias relevantes; se recomienda verificación independiente de cualquier texto o cita extraídos.
- El adaptador no incluye los pesos base ni el procesador; requiere la revisión exacta de Qwen3-VL-2B-Instruct y versiones concretas de las librerías.
- Solo inglés declarado; sin datos sobre sesgos.
- Riesgo de alucinación documentado por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-vision-ocr-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
