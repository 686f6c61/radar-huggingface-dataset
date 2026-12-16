# shreyakommuri/sys1-extract-qwen3.5-4b-v3

## Resumen

sys1-extract-qwen3.5-4b-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B orientado a la extraccion estructurada de datos: recibe texto largo (emails, OCR de facturas, extractos bancarios, nominas, transcripciones de llamadas o reuniones) y devuelve directamente un JSON que cumple un esquema definido por el usuario, sin pasar por una fase de razonamiento previa. Lo publica el usuario de Hugging Face shreyakommuri bajo licencia Apache 2.0 y con el pipeline image-text-to-text, lo que indica que hereda la capacidad multimodal del modelo base.

El ajuste se realizo mediante un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje, posteriormente fusionado en pesos bf16. El entrenamiento se hizo exclusivamente con datos sinteticos generados de forma que las etiquetas (totales, recuentos, sumas filtradas, fechas) se calculan a partir de los mismos datos subyacentes, lo que garantiza su exactitud. La version v3 anade una epoca adicional sobre 1.700 registros nuevos centrados en nominas y extractos bancarios respecto a la v2, que partia de 3.500 registros durante 2 epocas.

Su relevancia practica radica en que mejora de forma sustancial la precision de extraccion frente al modelo base en modo zero-shot: segun la model card, pasa de 71,5 a 90,1 en texto, de 51,2 a 73,9 en imagen y de 38,9 a 48,0 en audio sobre un conjunto de practica de 130 registros. Ademas, el checkpoint incluye la cabeza MTP del modelo base para decodificacion especulativa, lo que reduce la latencia mediana de 1,11 s a 0,59 s sin perdida de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion lineal (herencia de Qwen3.5), ajustado con LoRA fusionado |
| Parametros totales | No disponible (el modelo base se denomina Qwen3.5-4B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 tokens (segun el ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model.safetensors.index.json`, `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con atencion lineal en parte de sus capas, y le aplica un LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje. El adaptador se fusiona en los pesos bf16 finales, de modo que el checkpoint se carga como el modelo base sin necesidad de codigo personalizado. El repositorio ocupa 9,3 GB e incluye, ademas de los pesos fusionados, la cabeza MTP (`model-mtp.safetensors`) copiada del modelo base porque transformers la descarta al guardar.

El entrenamiento se realizo unicamente con datos sinteticos: los generadores construyen cada documento y calculan sus etiquetas (totales, recuentos, sumas filtradas, fechas) a partir de los mismos datos subyacentes, lo que produce etiquetas exactas. No se emplearon datos de SOB. La version v2 se entreno con 3.500 registros durante 2 epocas; la v3 anade 1 epoca adicional con tasa de aprendizaje 5e-5 sobre 1.700 registros nuevos (nominas, extractos bancarios y algo de replay de los otros tipos). La plantilla de chat es la del modelo base pero con el modo de razonamiento desactivado por defecto, ya que el ajuste se hizo sin razonamiento previo: el modelo responde con JSON directamente.

## Capacidades

- Extraccion estructurada de datos a JSON conforme a un esquema proporcionado por el usuario, sin fase de razonamiento intermedia.
- Procesamiento de texto largo: emails, OCR de facturas, extractos bancarios, nominas y transcripciones de llamadas o reuniones.
- Capacidad multimodal heredada del modelo base: el pipeline es image-text-to-text y los resultados de la model card incluyen evaluacion sobre imagen y audio.
- Soporte de `response_format` con JSON schema en peticiones chat-completions (compatible con vLLM).
- Compatibilidad con decodificacion especulativa mediante la cabeza MTP incluida (`qwen3_next_mtp`, 2 tokens especulativos).
- Modo de razonamiento desactivado por defecto; no debe usarse `--reasoning-parser`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de facturas a partir de OCR: el modelo recibe el texto OCR y devuelve un JSON con importes, fechas, proveedor y lineas de detalle; su precision en texto (90,1 en el conjunto de practica) lo hace adecuado para pipelines de contabilidad automatizada.
- Procesamiento de nominas: la version v3 se entreno especificamente con nominas sinteticas, por lo que puede extraer conceptos salariales, deducciones y periodos en un esquema fijo para sistemas de RRHH.
- Analisis de extractos bancarios: aunque la model card advierte de debilidad en sumas y recuentos sobre 30-100 filas, la copia de valores individuales es fiable, por lo que es util para extraer movimientos uno a uno y delegar las agregaciones a codigo posterior.
- Enriquecimiento de transcripciones de llamadas o reuniones: convierte transcripciones en registros estructurados (participantes, temas, acciones) para CRM o herramientas de seguimiento; conviene validar los campos de texto libre porque la evaluacion por coincidencia exacta penaliza parafrasis.
- Clasificacion y extraccion en pipelines de atencion al cliente: con temperatura 0 y `response_format`, el modelo produce salidas deterministas y validables contra el esquema, lo que simplifica la integracion en backends que consumen JSON.
- Extraccion sobre imagenes de documentos: el pipeline image-text-to-text permite pasar imagenes directamente y obtener el JSON, con precision de 73,9 en el conjunto de practica, adecuado para digitalizacion de documentos escaneados.
- Despliegue de baja latencia con vLLM: la cabeza MTP reduce la latencia mediana de 1,11 s a 0,59 s, lo que permite usar el modelo en flujos interactivos de extraccion bajo demanda.

## Benchmarks y rendimiento

Precision de valores en el conjunto de practica `interfaze-ai/system-one-extraction` (130 registros), segun la model card:

| Modalidad | Qwen3.5-4B zero-shot | sys1-extract-qwen3.5-4b-v3 |
|---|---|---|
| Texto | 71,5 | 90,1 |
| Imagen | 51,2 | 73,9 |
| Audio | 38,9 | 48,0 |

Latencia con vLLM 0.34.0 en una RTX PRO 6000, con decodificacion especulativa MTP (`num_speculative_tokens: 2`):

| Metrica | Sin MTP | Con MTP |
|---|---|---|
| Latencia mediana (peticion unica) | 1,11 s | 0,59 s |
| Latencia maxima | 2,70 s | 1,11 s |

La precision no cambio al activar la decodificacion especulativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 9,3 GB en bf16, por lo que la inferencia en bf16 requiere al menos ese orden de memoria mas la cache KV para el contexto configurado.
- GPU recomendadas: el autor probo el modelo con vLLM 0.34.0 en una RTX PRO 6000; no se documentan otras GPU.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en tarjetas consumer.
- Opciones de despliegue: vLLM (probado por el autor con `vllm serve`, `--max-model-len 262144` y `--limit-mm-per-prompt '{"image":0,"video":0}'` para uso solo texto). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 0,59 s y maxima de 1,11 s por peticion con MTP en RTX PRO 6000; throughput no disponible.
- Nota de entorno: en sm_120 el sampler de FlashInfer fallo al compilar en JIT en la imagen del autor; se resolvio con `VLLM_USE_FLASHINFER_SAMPLER=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en extraccion (texto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-qwen3.5-4b-v3 | No disponible (base Qwen3.5-4B) | Hasta 262.144 tokens | 90,1 (conjunto de practica) | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen3.5-4B (zero-shot) | No disponible | No disponible | 71,5 (mismo conjunto) | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otras alternativas de extraccion estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los extractos bancarios largos siguen siendo debiles: el modelo copia valores individuales con fiabilidad, pero las sumas y recuentos sobre 30-100 filas suelen ser incorrectos.
- Los campos de reuniones obtienen puntuaciones bajas porque las referencias son parafrasis en texto libre y la evaluacion es por coincidencia exacta; respuestas semanticamente equivalentes cuentan como erroneas.
- Una transcripcion larga de reunion del conjunto de practica genera una lista repetitiva hasta alcanzar el limite de 2.048 tokens de salida.
- El modelo se entreno sin razonamiento; el modo de pensamiento esta desactivado por defecto en la plantilla de chat y no debe usarse `--reasoning-parser`.
- El entrenamiento se realizo solo con datos sinteticos, por lo que el comportamiento sobre distribuciones reales de documentos puede diferir.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Riesgo de alucinacion en campos agregados (sumas, recuentos) y en texto libre de reuniones, segun las advertencias del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- En produccion, validar siempre la salida contra el JSON schema y no confiar en agregaciones calculadas por el modelo; delegar sumas y recuentos a codigo determinista.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/shreyakommuri/sys1-extract-qwen3.5-4b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluacion citado en la model card: `interfaze-ai/system-one-extraction` (no se proporciona URL)
