# SIYAKSARES/review-intelligence-qwen3-0.6b-sft-lora

## Resumen

Review-intelligence-qwen3-0.6b-sft-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario SIYAKSARES. Su proposito es extraer, a partir de una resena de producto en turco, un objeto JSON estricto con las menciones de aspectos (envio, embalaje, calidad del producto, talla, relacion calidad-precio, servicio del vendedor, fidelidad a la descripcion), el sentimiento asociado a cada uno y una evidencia textual verbatim, ademas de un sentimiento global. Resuelve un problema concreto de analitica de opiniones basada en aspectos (aspect-based sentiment analysis) en el dominio del comercio electronico turco.

El modelo no es un modelo fundacional: es un adaptador de 0,1 GB que se carga junto al Qwen3-0.6B original (fijado a la revision c1899de289a04d12100db370d81485cdf75e47ca) mediante la libreria PEFT. El entrenamiento se hizo con etiquetas generadas por profesores (Trendyol-LLM-Asure-12B y Gemini 3.6 Flash) sobre el dataset MusteriYorumlari, con 2.459 resenas de entrenamiento y 272 de validacion. La relevancia actual radica en que demuestra un flujo completo de destilacion de etiquetas hacia un modelo pequeno desplegable en portatil, con salida estructurada validable por esquema.

La configuracion LoRA es r=16, alpha=32, dropout=0,05, con 2 epocas, learning rate 2e-4, batch 4 y acumulacion de gradiente 4, longitud maxima de 768 tokens y semilla 13. El entrenamiento duro 148,3 minutos en Apple MPS con un pico de memoria de 8,46 GiB. La licencia declarada es `gemma`, no Apache-2.0, por la procedencia de las etiquetas sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | No disponible (adaptador de 0,1 GB; el base Qwen3-0.6B tiene 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; entrenado con max_length de 768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Turco (tr) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen3-0.6B, un transformer decoder-only. El adaptador modifica las proyecciones del modelo base con rango 16, alpha 32 y dropout 0,05, y se entrena en modo SFT con el modo de razonamiento desactivado (`enable_thinking=False`). La tarea se formula como generacion condicionada de JSON estricto: el prompt del estudiante se documenta en `ai/training/common.py` del repositorio del proyecto.

Los datos provienen del dataset MusteriYorumlari (CC-BY-SA-4.0), deduplicado y dividido sin fuga de datos antes del etiquetado. Las etiquetas de entrenamiento son 2.459 resenas: 1.984 generadas por Trendyol-LLM-Asure-12B con prompt few-shot v3 y 475 por Gemini 3.6 Flash. La validacion usa 272 resenas etiquetadas por Asure-12B v3. No se menciona RLHF ni DPO; es exclusivamente SFT supervisado con destilacion de etiquetas de profesores. El esquema de salida exige aspectos unicos de un conjunto cerrado, sentimiento por aspecto y evidencia verbatim, lo que impone restricciones duras de formato y reduce la libertad generativa.

## Capacidades

- Extraccion de sentimiento basado en aspectos (ABSA) en resenas de comercio electronico en turco.
- Generacion de salida JSON estricta con esquema fijo: lista de `aspects` y `overall_sentiment`.
- Clasificacion de sentimiento por aspecto en tres clases: positive, negative, neutral; y global en cuatro: positive, negative, neutral, mixed.
- Extraccion de evidencia verbatim: cada aspecto debe incluir una subcadena literal de la resena.
- Restriccion a siete aspectos predefinidos: shipping, packaging, product_quality, size_fit, price_value, seller_service, as_described.
- Modo de razonamiento de Qwen3 desactivado durante la inferencia, lo que prioriza la salida estructurada sobre la cadena de pensamiento.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Analitica de opiniones en marketplaces turcos: procesar resenas de productos y agregar el sentimiento por aspecto (envio, embalaje, calidad) para alimentar cuadros de mando de calidad percibida.
- Monitorizacion de vendedores: extraer `seller_service` y `shipping` de resenas para detectar vendedores con incidencias recurrentes y priorizar revisiones.
- Enrutado de incidencias a atencion al cliente: la salida estructurada permite clasificar automaticamente quejas por aspecto y dirigirlas al equipo adecuado sin lectura manual.
- Analisis de fidelidad a la descripcion: usar el aspecto `as_described` con evidencia verbatim para detectar discrepancias entre el anuncio y el producto recibido.
- Investigacion de precios y percepcion de valor: agregar `price_value` por categoria para estudiar la elasticidad percibida y ajustar estrategias de precios.
- Extraccion de evidencias para auditoria: la exigencia de subcadenas verbatim permite citar la frase exacta que justifica cada etiqueta, util en informes y reclamaciones.
- Etiquetado asistido a escala: generar preetiquetas JSON sobre grandes volumenes de resenas para revision humana posterior, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Validacion (272 resenas, acuerdo con etiquetas del profesor) | Tasa de JSON estricto valido | 98,2% |
| Validacion (272 resenas) | Aspect micro precision | 0,836 |
| Validacion (272 resenas) | Aspect micro recall | 0,825 |
| Validacion (272 resenas) | Aspect micro F1 | 0,830 |
| Validacion (272 resenas) | Precision de sentimiento por aspecto (emparejados) | 0,875 |
| Gold set verificado por humano (199 resenas, 255 menciones) | Tasa de salida valida | 95,5% |
| Gold set verificado por humano | Aspect F1 | 0,758 (IC 95%: 0,713-0,801) |
| Gold set verificado por humano | Aspect + sentiment F1 | 0,671 |
| Latencia (portatil M3, MPS, una resena) | Mediana | 1,18 s/resena |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden acuerdo con etiquetas de profesor y con un gold set asistido por LLM y revisado por un unico anotador humano, no precision humana independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,1 GB y el modelo base Qwen3-0.6B en bfloat16 requiere aproximadamente 1,2 GB de pesos, mas overhead de activaciones y contexto.
- Entrenamiento: se completo en Apple MPS con un pico de memoria del driver de 8,46 GiB, lo que da una referencia practica de memoria para SFT con max_length 768 y batch efectivo 16.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo base en bfloat16 o cuantizado; para entrenamiento se recomienda al menos 8-12 GB. GPU de datacenter (A100, H100) no son necesarias para inferencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o en un Apple Silicon con MPS.
- Opciones de despliegue: PEFT + transformers (documentado en la model card), y tecnicamente vLLM, TGI o llama.cpp si se fusiona el adaptador con el base y se convierte a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput: mediana de 1,18 s por resena en un portatil M3 con MPS para una sola resena; no se documenta throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| review-intelligence-qwen3-0.6b-sft-lora | Adaptador sobre 0,6B | Entrenado a 768 tokens | ABSA en turco con JSON estricto | gemma | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | Generacion general | Apache-2.0 | Hugging Face |
| Trendyol-LLM-Asure-12B (profesor) | 12B (no confirmado) | No disponible | Generacion general y etiquetado few-shot | Gemma 3 (derivada) | No disponible en la informacion |
| Gemini 3.6 Flash (profesor) | No disponible | No disponible | Generacion general | Propietaria | API de Google |

La comparativa con alternativas de ABSA en turco no esta disponible en la informacion proporcionada. El modelo se distingue por ser un adaptador pequeno y especializado, no por rendimiento general.

## Limitaciones y advertencias

- El gold set de 199 resenas se construyo con preetiquetado asistido por LLM y revision de un unico anotador humano; no hay acuerdo inter-anotador y se planifica un estudio doble ciego de 90 resenas.
- Entrenado exclusivamente con resenas de comercio electronico en turco; el rendimiento fuera de ese dominio o idioma no se ha probado.
- Las metricas de validacion miden acuerdo con etiquetas del profesor, no precision humana real.
- La licencia es `gemma`, no Apache-2.0: aunque el base Qwen3-0.6B es Apache-2.0, el profesor principal (Trendyol-LLM-Asure-12B) es de base Gemma 3 y los Terminos de Uso de Gemma clasifican los modelos entrenados con salidas sinteticas de Gemma como derivados. Esto condiciona el uso comercial.
- Los datos de entrenamiento y etiquetas gold son CC-BY-SA-4.0, lo que impone obligaciones de atribucion y compartir igual.
- Riesgo de alucinacion en la evidencia verbatim: si el modelo no cita una subcadena literal, la salida se invalida; la tasa de salida valida en el gold set es del 95,5%, no del 100%.
- Dependencia del esquema cerrado de siete aspectos: no cubre aspectos fuera de esa lista.
- Sin datos publicados sobre sesgos especificos, tool calling, agentes o capacidades multilingues mas alla del turco.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SIYAKSARES/review-intelligence-qwen3-0.6b-sft-lora
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/SIYAKS-ARES/review-intelligence
- Dataset MusteriYorumlari: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
