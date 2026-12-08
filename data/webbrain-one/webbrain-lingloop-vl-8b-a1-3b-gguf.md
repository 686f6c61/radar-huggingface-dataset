# webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-VL-8B-A1.3B-GGUF es una distribucion en formato GGUF, para llama.cpp, del modelo multimodal WebBrain-LingLoop-VL-8B-A1.3B, publicado por el usuario webbrain-one. Combina un backbone de lenguaje de tipo MoE con bucle (looped transformer) derivado de inclusionAI/Ling-3.0-tiny, de aproximadamente 8.000 millones de parametros totales y 1.300 millones activos, con una torre de vision congelada procedente de inclusionAI/Ling-3.0-flash-VL. El resultado es un modelo image-text-to-text que acepta imagenes y texto y genera respuestas conversacionales.

La particularidad tecnica del modelo es el esquema de dos pasadas: las capas centrales del transformer (de la 4 a la 19) se ejecutan dos veces mediante un adaptador de bucle con compuertas de inicializacion a cero, lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. Sobre esa base se anadio un proyector de 18,88 millones de parametros que conecta la salida de la torre de vision (4608 dimensiones tras el merge 2x2) con el espacio de embeddings del LLM (1536 dimensiones).

El interes practico del artefacto es que empaqueta todo el stack multimodal en ficheros GGUF listos para llama.cpp, con cuantizaciones Q4_K_M y Q6_K para el modelo de lenguaje y variantes BF16 y F16 del mmproj para la torre de vision. Esta pensado para despliegues locales en GPU de consumo, con soporte de las extensiones bailingmoe3_loop y libmtmd (ling3vl) del runtime. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (bailingmoe3_loop): 24 capas [3 KDA + 1 MLA] x 6, capas 4-19 ejecutadas dos veces |
| Parametros totales | 7.906.024.864 (aprox. 7,9 B) |
| Parametros activos | aprox. 1,3 B (MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean -c 4096 y -c 8192) |
| Tipos de cuantizacion | Q4_K_M (aprox. 4,6 GiB), Q6_K (aprox. 6,1 GiB); mmproj en BF16 (aprox. 839 MiB) y F16 (aprox. 836 MiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | inclusionAI/Ling-3.0-tiny (texto) e inclusionAI/Ling-3.0-flash-VL (vision) |
| Torre de vision | qwen3_moe_vit congelada, 27 capas, 329 tensores, disable_merger_proj=true, 1152 -> merge 2x2 -> 4608 |
| Proyector | Linear(4608, 3072) -> GELU -> Linear(3072, 1536), 18,88 M parametros |
| Adaptador de bucle | 12,63 M parametros en FP32, compuertas rank-64 con inicializacion a cero |
| LoRA de entrenamiento | 144 adaptadores rank-32 sobre las 24 proyecciones de atencion MLA + KDA (15,65 M), fusionados en el modelo base BF16 antes de exportar a GGUF |
| Tamano del repositorio | 13,2 GB |

## Arquitectura y entrenamiento

El backbone de texto es Ling-3.0-tiny, un MoE de 24 capas que alterna atencion KDA y MLA en un patron [3 KDA + 1 MLA] repetido seis veces. Sobre el se aplica un esquema de bucle: las capas centrales 4 a 19 se recorren dos veces, con lectores de atencion de profundidad (12,63 M parametros en FP32) y compuertas rank-64 inicializadas a cero que modulan la contribucion de la segunda pasada. Los 128 expertos del MoE permanecen congelados durante todo el entrenamiento; solo se ajustan el proyector, los adaptadores LoRA y el adaptador de bucle.

El entrenamiento consta de dos etapas con un total de 113.920 ejemplos. La etapa 1 (49.920 ejemplos) entrena unicamente el proyector de 18,88 M parametros, con el LLM y el adaptador de bucle congelados, sobre 12 dominios en streaming: pies de foto, OCR, graficos, interfaces de usuario y dashboards sinteticos. La etapa 2 (64.000 ejemplos) entrena de forma conjunta el proyector, 144 adaptadores LoRA rank-32 sobre todas las proyecciones de atencion (15,65 M) y el adaptador de bucle, con una mezcla del 85 % de datos multimodales y un 15 % de replay de texto. Los pesos LoRA se fusionaron limpiamente en el modelo base BF16 antes de la exportacion a GGUF.

La torre de vision es una qwen3_moe_vit congelada de 27 capas que recibe parches de 1152 dimensiones, aplica un merge 2x2 y emite 4608 dimensiones, que el proyector reduce a 1536 para alinearlas con el espacio de embeddings del LLM. El modelo requiere una compilacion de llama.cpp con soporte de bailingmoe3_loop y de libmtmd (ling3vl).

## Capacidades

- Generacion de texto conversacional multi-turno sobre el backbone Ling-3.0-tiny.
- Comprension de imagenes: descripcion de escenas naturales, lectura de capturas de pantalla e interfaces.
- OCR exacto sobre imagenes no vistas (la model card reporta lecturas correctas de cadenas como "HELLO 2026" y "David Macaulay.").
- Lectura de dashboards y UI: extraccion de etiquetas y valores (por ejemplo "WebBrain Analytics", "Export CSV", "$482K").
- Preguntas y respuestas sobre graficos (chart QA).
- Procesamiento de documentos con estructura visual: tablas, formularios y paneles sinteticos, segun los dominios de entrenamiento.
- Razonamiento de texto con dos modos de verificacion reportados: directo (nocot) y breve (shortcot192).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio o thinking mode explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos con OCR: el modelo puede recibir una imagen de factura, ticket o formulario y extraer texto y campos clave, gracias a la torre de vision entrenada especificamente en dominios de OCR y a la verificacion reportada sobre cadenas exactas.
- Auditoria de interfaces y QA visual: util para equipos de producto que necesitan describir una pantalla, localizar botones ("Export CSV") o leer indicadores ("$482K") en capturas automaticas dentro de un pipeline de pruebas.
- Analisis de dashboards y graficos: responder preguntas sobre series y valores representados en una imagen, adecuado para informes automatizados donde el dato de origen es una captura de panel.
- Asistente local de accesibilidad: generar descripciones de imagenes en castellano o en el idioma que soporte el backbone para lectores de pantalla, ejecutandose en una GPU de consumo con la cuantizacion Q4_K_M.
- Servidor multimodal compatible con OpenAI: desplegar con llama-server y exponer un endpoint /v1 que acepte image_url y texto, integrandolo en aplicaciones existentes que ya hablan el protocolo OpenAI sin cambiar el cliente.
- Procesamiento por lotes en estaciones de trabajo: con 4,6 GiB para Q4_K_M mas 0,84 GiB de mmproj, cabe en GPUs de 8 GB y permite clasificar y etiquetar grandes volumenes de imagenes en local sin coste por token.
- Moderacion y revision de contenido visual: describir y extraer texto de imagenes enviadas por usuarios para detectar contenido no deseado, con la ventaja de que todo el procesamiento ocurre en la infraestructura propia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de retencion de texto (dev_80, modelo fusionado frente al modelo solo texto WebBrain-LingLoop-8B-A1.3B):

| Modo | Resultado | Baseline solo texto | Diferencia |
|---|---:|---:|---:|
| Directo (nocot) | 38,75 % | 38,75 % | 0,00 pp |
| Breve (shortcot192) | 51,25 % | 50,00 % | +1,25 pp |

Ademas se reporta un recuento bruto de GGUF de 17 x 23 = 391. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, DocVQA) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere unos 4,6 GiB para el LLM mas 0,84 GiB del mmproj BF16 (o 0,82 GiB en F16), en torno a 5,4-5,5 GiB en total. Q6_K sube a unos 6,1 GiB mas el mmproj, alrededor de 7 GiB.
- GPU de consumo: cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con Q4_K_M y contexto moderado; en 12 GB (RTX 3060 12 GB, RTX 4070) se puede usar Q6_K con holgura.
- GPU profesionales: A100, H100 y L40S sobran para este modelo; su interes esta en el despliegue local, no en centros de datos.
- Despliegue: llama.cpp mediante llama-mtmd-cli (CLI) o llama-server (servidor compatible con OpenAI). Requiere una compilacion con soporte de bailingmoe3_loop y libmtmd (ling3vl).
- Parametros de ejecucion recomendados en la model card: -ngl 99 para descargar todas las capas en GPU, -c 4096 para CLI y -c 8192 para servidor, --temp 0 para tareas deterministas de OCR y lectura de UI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tener solo 1,3 B parametros activos por token, el coste por token es bajo en comparacion con un denso de 8 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|---|
| WebBrain-LingLoop-VL-8B-A1.3B | 7,9 B | 1,3 B | no disponible | Si (qwen3_moe_vit) | MIT | GGUF |
| inclusionAI/Ling-3.0-flash-VL (base) | no disponible | no disponible | no disponible | Si | no disponible | safetensors |
| inclusionAI/Ling-3.0-tiny (base texto) | aprox. 8 B | 1,3 B | no disponible | No | no disponible | safetensors |
| WebBrain-LingLoop-8B-A1.3B (sin vision) | aprox. 8 B | 1,3 B | no disponible | No | MIT | GGUF |

La comparacion con alternativas multimodales de tamano similar (por ejemplo Qwen2.5-VL-7B, InternVL2.5-8B o MiniCPM-V) no puede completarse con datos verificados de la informacion proporcionada; sus cifras de parametros, contexto y benchmarks no se han facilitado, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Modelo derivado y experimental: el autor no reporta benchmarks estandar de capacidad multimodal (MMMU, DocVQA, ChartQA), solo pruebas cualitativas y de retencion de texto.
- Retencion de texto limitada: la precision directa (nocot) es del 38,75 % en dev_80, lo que sugiere que el razonamiento de texto puro es debil y conviene usar el modo breve (shortcot192) o combinar con otro modelo para tareas linguisticas exigentes.
- Entrenamiento acotado: solo 113.920 ejemplos y 128 expertos congelados; el ajuste se limita al proyector, LoRA y adaptador de bucle, lo que puede limitar la generalizacion fuera de los dominios entrenados (OCR, UI, graficos, dashboards).
- Riesgo de alucinacion en lectura de imagenes: como en cualquier modelo vision-lenguaje, puede inventar texto o valores en capturas de baja resolucion; la model card no documenta tasas de error.
- Idiomas soportados no documentados: no hay lista oficial de idiomas ni evaluacion multilingue; el uso en castellano no esta verificado.
- Dependencia de un fork o build especifico de llama.cpp: necesita soporte de bailingmoe3_loop y libmtmd (ling3vl); las builds estandar pueden no cargar el modelo.
- Contexto no documentado: la model card no especifica la ventana nativa; los ejemplos usan 4096 y 8192 tokens, por lo que no se debe asumir un contexto mayor.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base Ling-3.0-tiny y la torre de vision de Ling-3.0-flash-VL tienen sus propias condiciones que conviene revisar antes de un despliegue comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B-GGUF
- Modelo de texto base del proyecto: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Modelo base de lenguaje: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base de vision: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- llama.cpp: https://github.com/ggml-org/llama.cpp
