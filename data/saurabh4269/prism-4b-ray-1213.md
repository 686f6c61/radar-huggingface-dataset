# saurabh4269/Prism-4B-Ray-1213

## Resumen

Prism-4B-Ray-1213 es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 orientado a la extraccion de informacion estructurada en formato JSON. Lo publica el usuario saurabh4269 en Hugging Face bajo licencia Apache 2.0 y esta pensado para recibir texto, una pregunta y un JSON Schema en el mensaje de usuario, y devolver una respuesta JSON que cumpla ese esquema. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.022 millones de parametros y conserva la configuracion nativa de 262.144 tokens de contexto.

El entrenamiento se realizo con LoRA de tipo completion-only sobre 192 documentos generados programaticamente con sus correspondientes objetivos JSON calculados. Segun la model card, no se usaron registros de competiciones ni practicas, y el desarrollo conto con asistencia de IA. El resultado es un modelo especializado en tareas de extraccion y resumen estructurado, no un modelo de proposito general.

La relevancia de esta ficha es acotada: se trata de una variante experimental con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni idiomas declarados. Su interes practico esta en el patron de uso (extraccion guiada por esquema con decodificacion greedy) y en la ventana de contexto heredada de Qwen3, no en un rendimiento validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (configuracion nativa preservada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con atencion por cabezas y sin mezcla de expertos. El ajuste se realizo mediante LoRA con enmascaramiento de perdida solo en la completion (completion-only), fusionado posteriormente en pesos BF16. El conjunto de entrenamiento consta de 192 documentos generados de forma programatica junto con objetivos JSON calculados, lo que implica un volumen de datos muy reducido y un dominio acotado a los patrones sinteticos empleados.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO posteriores. La innovacion principal respecto al modelo base es la plantilla Jinja revisada: cuando no se proporciona mensaje de sistema, la plantilla inyecta instrucciones de extraccion, y ademas ofrece resumenes aritmeticos opcionales de listas de items, tramos de GST (impuesto sobre bienes y servicios) y saldos acumulados calculados unicamente a partir del mensaje de usuario actual. Esta variante comparte pesos fusionados con otra version del autor llamada "dawn".

## Capacidades

- Extraccion de informacion estructurada: recibe texto, pregunta y JSON Schema, y devuelve JSON conforme al esquema.
- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct.
- Resumenes aritmeticos opcionales de listas de items, tramos de GST y saldos acumulados.
- Uso recomendado con decodificacion greedy para maximizar la adherencia al esquema.
- Integracion con vLLM y text-generation-inference, segun las etiquetas del repositorio.
- Ventana de contexto larga de 262.144 tokens heredada de Qwen3.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas y recibos: se envia el texto OCR junto con un JSON Schema de lineas, importes y tramos de GST, y el modelo devuelve el JSON estructurado. Es adecuado por el entrenamiento especifico en objetivos JSON calculados.
- Procesamiento de documentos administrativos en lote: con vLLM se pueden servir peticiones concurrentes aplicando decodificacion greedy y validando la salida contra el esquema antes de persistirla.
- Normalizacion de datos tabulares extraidos de texto libre: el modelo puede mapear listas de items a un esquema fijo y calcular saldos acumulados a partir del mensaje actual.
- Pipelines de information extraction con validacion posterior: la salida JSON se valida con un validador de esquema y se rechaza o reintenta si no cumple, dado que el autor advierte de posibles fallos.
- Prototipado de asistentes de consulta documental: la ventana de 262.144 tokens permite pasar documentos largos completos junto con la pregunta y el esquema.
- Extraccion de entidades en entornos controlados con documentacion sintetica similar a la del entrenamiento, donde los patrones de entrada coinciden con los vistos durante el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos, mas cache KV; con contexto largo la memoria de activaciones crece de forma significativa.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB para pesos; en 4 bits, alrededor de 2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 o H100 para contexto largo y despliegue concurrente; RTX 4090 (24 GB) suficiente para BF16 con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB para contextos cortos y cuantizacion, y en 24 GB para BF16 con contexto moderado.
- Opciones de despliegue: vLLM y text-generation-inference (etiquetados por el autor), transformers; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Ray-1213 | 4,02 B | 262.144 | Extraccion JSON | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | 262.144 | Proposito general | Apache 2.0 | Hugging Face, ampliamente usado |
| Prism-4B "dawn" (mismo autor) | 4,02 B | 262.144 | Extraccion JSON, plantilla distinta | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la aritmetica, el OCR y la recuperacion en contexto largo pueden fallar; hay que validar las respuestas antes de confiar en ellas.
- Entrenamiento sobre solo 192 documentos sinteticos: riesgo alto de sobreajuste a los patrones del dataset y de generalizacion limitada a documentos reales.
- Riesgo de alucinacion en campos JSON no presentes en el texto de entrada; se recomienda validacion estricta contra el esquema.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- El uso de decodificacion greedy es una recomendacion del autor, no una garantia de adherencia al esquema.
- Sin benchmarks, sin descargas y sin validacion independiente: no es adecuado como dependencia critica en produccion sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluacion publica traslada todo el riesgo al integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Ray-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
