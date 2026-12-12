# SIYAKSARES/review-intelligence-qwen3-0.6b-dpo-lora

## Resumen

SIYAKSARES/review-intelligence-qwen3-0.6b-dpo-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-0.6B (revision fijada c1899de289a04d12100db370d81485cdf75e47ca) para la extraccion de sentimiento por aspectos (aspect-based sentiment analysis) en resenas de productos de comercio electronico en turco. El modelo recibe una unica resena y devuelve un objeto JSON estricto con una lista de aspectos mencionados, el sentimiento asociado a cada uno y una evidencia textual verbatim extraida de la propia resena.

El adaptador se ha entrenado en dos etapas: un ajuste supervisado (LoRA SFT) seguido de un DPO on-policy, con un total de 2.459 resenas de entrenamiento etiquetadas por profesores (1.984 generadas por Trendyol-LLM-Asure-12B con prompt few-shot v3 y 475 por Gemini 3.6 Flash) y 272 resenas de validacion. El objetivo es producir salidas estructuradas y validadas por esquema, algo critico en pipelines de analitica de opiniones donde una salida mal formada rompe el procesamiento aguas abajo.

El modelo es relevante por su tamano reducido (0,6 mil millones de parametros) y su enfasis en fiabilidad estructural: alcanza un 97,8% de JSON estricto valido en validacion y un 95,5% en un conjunto gold verificado por humanos, con una latencia mediana de 1,20 segundos por resena en un portatil con chip M3. Es, por tanto, una pieza de infraestructura ligera para enriquecimiento de resenas en produccion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/PEFT |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); adaptador LoRA de rango bajo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | turco (tr) |
| Licencia | gemma (Terminos de Uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El entrenamiento combina LoRA SFT y DPO on-policy con loss de tipo sigmoide (beta 0,1), learning rate 2e-05, scheduler coseno con warmup del 10%, 2 epocas, batch 1 y acumulacion de gradiente 16, longitud maxima de 768 tokens y semilla 13. El entrenamiento completo duro 63,8 minutos en Apple MPS con un pico de memoria del driver de 7,65 GiB. El modo thinking de Qwen3 se desactiva explicitamente durante la inferencia (enable_thinking=False).

Los datos de origen son el dataset MusteriYorumlari (CC-BY-SA-4.0), deduplicado y dividido sin fuga de informacion antes del etiquetado. Las etiquetas de entrenamiento proceden de dos profesores LLM: Trendyol-LLM-Asure-12B (prompt few-shot v3) y Gemini 3.6 Flash, mientras que la validacion usa exclusivamente Asure-12B v3. La innovacion principal no es arquitectonica sino de formato: el modelo aprende a emitir JSON estricto con evidencias verbatim y sin repeticion de aspectos, validado contra un esquema fijo de siete aspectos (shipping, packaging, product_quality, size_fit, price_value, seller_service, as_described) y cuatro etiquetas de sentimiento global.

## Capacidades

- Extraccion de sentimiento por aspectos en resenas de comercio electronico en turco, con siete categorias predefinidas.
- Generacion de salida JSON estricta y validable por esquema, con sentimiento por aspecto (positive, negative, neutral) y sentimiento global (positive, negative, neutral, mixed).
- Extraccion de evidencias verbatim: cada aspecto incluye una subcadena literal de la resena como justificacion.
- Deduplicacion de aspectos: el modelo evita repetir un mismo aspecto en la salida.
- Desactivacion del modo thinking de Qwen3 para respuestas directas y de baja latencia.
- No soporta tool calling, function calling, vision, audio ni razonamiento multi-paso general; su alcance es la tarea estructurada descrita.
- Capacidad multilingue limitada al turco; no se ha evaluado en otros idiomas.

## Casos de uso

- Analitica de resenas en marketplaces: procesar en lote las resenas de productos turcos y agregar el sentimiento por aspecto (envio, embalaje, calidad, talla, precio, servicio del vendedor) para alimentar dashboards de calidad operativa.
- Monitorizacion de vendedores: extraer el sentimiento sobre seller_service y shipping para puntuar vendedores y detectar incidencias logisticas recurrentes.
- Enrutamiento de incidencias: usar la salida JSON para clasificar automaticamente resenas negativas por aspecto y dirigirlas al equipo adecuado (logistica, atencion al cliente o catalogo).
- Analisis de ajuste de talla: agregar el aspecto size_fit con su evidencia verbatim para detectar problemas de tallaje en categorias de moda y modificar fichas de producto.
- Enriquecimiento de fichas de producto: incorporar resumenes de sentimiento por aspecto a las paginas de producto, con evidencias citables extraidas de resenas reales.
- Investigacion de mercado ligera: ejecutar el modelo en local (portatil o CPU) para estudiar opiniones de clientes sin enviar datos a APIs externas, gracias a su tamano de 0,6B y su latencia de 1,20 s por resena en M3.
- Control de calidad de pipelines de etiquetado: usar la tasa de JSON valido y la verificacion de evidencia verbatim como senal para descartar salidas mal formadas antes de agregarlas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Validacion (272 resenas, acuerdo con etiquetas del profesor) | Tasa de JSON estricto valido | 97,8% |
| Validacion | Aspect micro precision | 0,811 |
| Validacion | Aspect micro recall | 0,847 |
| Validacion | Aspect micro F1 | 0,828 |
| Validacion | Precision de sentimiento por aspecto (emparejados) | 0,875 |
| Gold verificado por humanos (199 resenas, 255 menciones) | Tasa de salida valida | 95,5% |
| Gold verificado por humanos | Aspect F1 | 0,796 (IC 95%: 0,755-0,834) |
| Gold verificado por humanos | Aspect + sentiment F1 | 0,700 |
| Gold verificado por humanos | Latencia mediana (M3, MPS, una resena) | 1,20 s/resena |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,6B parametros, por lo que en bfloat16 ocupa aproximadamente 1,2 GB de pesos, mas el adaptador LoRA (repo de 0,1 GB) y las activaciones.
- GPU recomendadas: no especificadas; el autor entrena y evalua en Apple MPS (chip M3) y contempla CPU como fallback.
- Cabe en GPU de consumo: si, por el tamano del modelo base; no se han publicado mediciones en GPU concretas (RTX 4090, A100, H100).
- Opciones de despliegue: transformers + peft (ruta documentada por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: latencia mediana de 1,20 s por resena en M3 con MPS; throughput en lote no disponible.
- Memoria de entrenamiento observada: pico de 7,65 GiB en MPS durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIYAKSARES/review-intelligence-qwen3-0.6b-dpo-lora | 0,6B + LoRA | no disponible (entrenamiento 768) | ABSA turco con JSON estricto | gemma | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Trendyol-LLM-Asure-12B (profesor) | 12B | no disponible | Generacion general en turco | no disponible | Hugging Face |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El conjunto gold de 199 resenas se construyo con pre-etiquetado asistido por LLM y revision de un unico anotador humano; no hay acuerdo entre anotadores y esta previsto un estudio doble ciego de 90 resenas.
- Entrenado exclusivamente con resenas de comercio electronico en turco; el rendimiento fuera de ese dominio no se ha probado.
- Las metricas de validacion miden acuerdo con etiquetas del profesor, no precision humana real.
- Riesgo de alucinacion en las evidencias: la evaluacion estricta penaliza evidencias no verbatim, pero el modelo puede generar subcadenas incorrectas en casos limite.
- La licencia es gemma (Terminos de Uso de Gemma), no Apache-2.0, aunque el modelo base lo sea: el profesor principal (Trendyol-LLM-Asure-12B) esta basado en Gemma 3 y los terminos clasifican como Model Derivatives los modelos entrenados con salidas sinteticas de Gemma. Esto condiciona el uso comercial.
- Los datos de etiquetado y gold son CC-BY-SA-4.0, lo que impone obligaciones de atribucion y compartir igual.
- El modelo no soporta tool calling, vision ni audio; su uso esta acotado a la extraccion estructurada descrita.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; no hay evidencia de adopcion en produccion.
- El modo thinking de Qwen3 debe desactivarse para reproducir el comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SIYAKSARES/review-intelligence-qwen3-0.6b-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo, scripts de evaluacion y plataforma de datos: https://github.com/SIYAKS-ARES/review-intelligence
- Dataset de origen: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
