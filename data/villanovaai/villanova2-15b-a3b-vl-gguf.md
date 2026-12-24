# VillanovaAI/Villanova2-15B-A3B-VL-GGUF

## Resumen

Villanova2-15B-A3B-VL-GGUF es la version cuantizada en formato GGUF del modelo multimodal Villanova2-15B-A3B-VL, desarrollado por VillanovaAI. Se trata de un modelo de vision-lenguaje (image-text-to-text) con arquitectura MoE (Mixture of Experts) de 15.496.439.744 parametros totales y A3B (aproximadamente 3.000 millones de parametros activos por token segun la nomenclatura), orientado a comprension de documentos, OCR y conversacion multimodal.

El modelo esta disenado especificamente para el ecosistema de cinco lenguas europeas (ingles, italiano, aleman, espanol y frances), con especial enfasis en el contexto europeo. La publicacion de la version GGUF facilita su despliegue en entornos de borde (edge), incluyendo telefonos moviles con NPU (Snapdragon 8 Elite) y GPUs de consumo, mediante llama.cpp y llama-server.

Su relevancia actual radica en que combina un modelo MoE multimodal europeo de codigo abierto (licencia Apache 2.0) con cuantizaciones listas para produccion, algo poco habitual en el ecosistema de modelos de vision-lenguaje. El repositorio incluye el proyector multimodal (`mmproj`) necesario para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal vision-lenguaje; arquitectura exacta no disponible |
| Parametros totales | 15.496.439.744 |
| Parametros activos | ~3B (deducido de la nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible (se menciona KV prefill de hasta 16384 tokens en benchmarks) |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_0, Q4_K_M (mencionadas); proyector en F16 |
| Idiomas soportados | Ingles (en), italiano (it), aleman (de), espanol (es), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF F16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) con capacidades multimodales de vision-lenguaje, segun las etiquetas del repositorio (`moe`, `vision-language`, `multimodal`). La nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos sobre un total de 15,5 mil millones. El repositorio GGUF incluye un proyector multimodal independiente (`mmproj-Villanova2-15B-A3B-VL-F16.gguf`) necesario para el procesamiento de imagenes.

El modelo base (Villanova2-15B-A3B-VL) fue entrenado por VillanovaAI en el marco del proyecto descrito en el articulo arXiv 2612.35911, titulado "Villanova2: Building Competitive Open LLMs for Five European Languages", cuyo objetivo es construir LLMs abiertos competitivos para cinco lenguas europeas. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`, `image-text-to-text`).
- Comprension de imagenes y documentos: OCR y extraccion de informacion estructurada (el ejemplo oficial extrae numero, fecha y total de una factura en JSON).
- Document understanding y procesamiento de imagenes mixtas con texto.
- Soporte multilingue en cinco lenguas europeas: ingles, italiano, aleman, espanol y frances.
- Despliegue compatible con servidores OpenAI-compatibles mediante `llama-server`.
- Capacidades de razonamiento y funcion-calling: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y recibos: procesar imagenes de documentos financieros y devolver campos estructurados (numero, fecha, total) en JSON; el ejemplo oficial del repositorio demuestra exactamente este flujo con `llama cli --image invoice.png`.
- Digitalizacion de archivos historicos en lenguas europeas: aplicar OCR y transcripcion sobre documentos en italiano, aleman, frances o espanol gracias al soporte multilingue del modelo.
- Atencion al cliente multimodal en dispositivos de borde: desplegar el modelo cuantizado en Q4_0 (8,85 GB) sobre moviles con NPU (Snapdragon 8 Elite, OnePlus 13 con 16 GB) para conversaciones con imagenes adjuntas y bajo consumo (0,60 J/token).
- Asistentes documentales en escritorio con GPU de consumo: usar `Q4_K_M` con Flash Attention en una RTX 4080 SUPER (147,4 t/s en generacion sin prefill, 126,4 t/s con 16384 tokens de KV prefill) para resumir y responder preguntas sobre documentos extensos.
- Automatizacion de flujos empresariales con API compatible OpenAI: levantar `llama-server` en puerto 8080 y sustituir endpoints de proveedores externos en pipelines internos de captura de documentos.
- Aplicaciones de accesibilidad: describir imagenes y leer texto en pantalla para usuarios en alguna de las cinco lenguas soportadas.
- Analisis de formularios y contratos europeos: extraer campos y validar estructura de documentos administrativos multilingues sin salir de la UE en terminos de licencia Apache 2.0.

## Benchmarks y rendimiento

El repositorio publica mediciones de rendimiento con `llama-bench` (batch 1, prompt de 512 tokens, generacion de 128 tokens, 3 repeticiones):

| Dispositivo | Modelo | Cuantizacion | PP (t/s) | TG (t/s) |
|---|---|---|---|---|
| Snapdragon 8 Elite (NPU) | Villanova2-2B | Q4_0 | 913 | 27,4 |
| Snapdragon 8 Elite (NPU) | Villanova2-2B | Q8_0 | 883 | 17,6 |
| Snapdragon 8 Elite (NPU) | Villanova2-15B-A3B | Q4_0 | 378 | 15,3 |
| RTX 4080 SUPER (Vulkan, KV prefill 0) | Villanova2-15B-A3B | Q4_K_M | 5.647 | 147,4 |
| RTX 4080 SUPER (Vulkan, KV prefill 4096) | Villanova2-15B-A3B | Q4_K_M | 5.672 | 146,7 |
| RTX 4080 SUPER (Vulkan, KV prefill 16384) | Villanova2-15B-A3B | Q4_K_M | 4.912 | 126,4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se menciona un consumo de 0,60 J/token en NPU para el modelo de 15B (9,24 W de dispositivo a 15,3 t/s) y huellas de pesos de 1,45 GB (2B Q4_0) y 8,85 GB (15B-A3B Q4_0).

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,85 GB de pesos para `Q4_0`; alrededor de 9-10 GB para `Q4_K_M`; el repositorio completo ocupa 111,3 GB y contiene varias cuantizaciones.
- Proyector multimodal adicional en F16 (tamano exacto no disponible).
- GPU recomendadas: RTX 4080 SUPER funciona con `Q4_K_M` y Flash Attention; GPUs con >= 12 GB de VRAM son adecuadas para las cuantizaciones bajas.
- Moviles: OnePlus 13 (16 GB, Snapdragon 8 Elite, NPU Hexagon) ejecuta `Q4_0` a 15,3 t/s; Galaxy S25 (12 GB) sirve para el 2B.
- Despliegue: `llama cli -hf VillanovaAI/Villanova2-15B-A3B-VL-GGUF:Q8_0` o `llama-server` con las mismas opciones y `--port 8080` para API compatible OpenAI.
- Latencia y throughput: 147,4 t/s de generacion en RTX 4080 SUPER con KV vacio, 126,4 t/s con 16384 tokens de KV prefill (Vulkan, Q4_K_M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Villanova2-15B-A3B-VL (GGUF) | 15,5B totales / ~3B activos | No disponible | 147,4 t/s en RTX 4080 SUPER (Q4_K_M) | Apache 2.0 | HF + llama.cpp |
| Villanova2-2B | No disponible | No disponible | 27,4 t/s en Snapdragon 8 Elite (Q4_0) | Apache 2.0 (por el proyecto) | HF |
| Otros modelos VL europeos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables de terceros con datos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados (MMLU, OCR, MMMU, etc.), por lo que no se puede verificar su rendimiento frente a modelos de referencia.
- El modelo GGUF es una cuantizacion del original; las cuantizaciones de baja precision podem degradar la precision en tareas de OCR y extraccion de documentos.
- El modelo esta entrenado para cinco lenguas (en, it, de, es, fr); el rendimiento fuera de ese conjunto no esta garantizado.
- El repositorio ocupa 111,3 GB, por lo que es necesario descargar solo el archivo de cuantizacion y el proyector deseados.
- Riesgo de alucinacion no evaluado en la informacion disponible; las tareas de extraccion estructurada deben validarse en produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- Las longitudes de contexto maximas no estan declaradas; los benchmarks muestran KV prefill de hasta 16384 tokens, pero no se confirma el limite oficial.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
- Articulo arXiv 2612.35911 ("Villanova2: Building Competitive Open LLMs for Five European Languages"): https://arxiv.org/abs/2612.35911
- llama.cpp: https://github.com/ggerganov/llama.cpp
