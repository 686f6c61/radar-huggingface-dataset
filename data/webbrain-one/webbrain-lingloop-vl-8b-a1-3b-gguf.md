# webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-VL-8B-A1.3B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal LingLoop-VL, publicado por webbrain-one. Combina un backbone de texto Ling-3.0-tiny (aproximadamente 8.000 millones de parametros totales y 1.300 millones activos, arquitectura MoE con lazos) con una torre de vision congelada procedente de Ling-3.0-flash-VL, unida mediante un proyector de 18,88 millones de parametros. El resultado es un modelo image-text-to-text ejecutable en llama.cpp que acepta capturas de pantalla, graficos y documentos ademas de prompts de texto.

La propuesta principal es llevar capacidades de lectura visual a un modelo compacto y de bajo coste de inferencia, pensado para ejecucion local. El backbone de texto es un transformer con mezcla de expertos y bloques de atencion hibridos (KDA y MLA) en el que las capas centrales se aplican dos veces, lo que da nombre a la familia "looped". La torre de vision permanece congelada y solo se entrena el proyector y adaptadores LoRA de bajo rango, lo que reduce drasticamente el coste de entrenamiento.

Es relevante ahora porque ofrece vision multimodal en un paquete de menos de 5 GiB en cuantizacion Q4_K_M, apto para GPU de consumo, y con licencia MIT. La ficha se centra en la build GGUF; los pesos originales en safetensors estan publicados en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con lazos (bailingmoe3_loop) mas torre de vision qwen3_moe_vit congelada y proyector MLP |
| Parametros totales | 7.906.024.864 (aproximadamente 7,9B) |
| Parametros activos | Aproximadamente 1.300 millones (1,3B) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de la model card usan `-c 4096` y `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (aproximadamente 4,6 GiB) y Q6_K (aproximadamente 6,1 GiB); mmproj en BF16 y F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj separado para la parte visual |

## Arquitectura y entrenamiento

El backbone de texto es Ling-3.0-tiny, con unos 8.000 millones de parametros totales y 1.300 millones activos, organizado en 24 capas agrupadas en seis bloques de tipo `[3 KDA + 1 MLA]`. Las capas centrales, de la 4 a la 19, se aplican dos veces (pasada en lazo), lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. Los expertos MoE (128 en total) permanecen congelados durante todo el entrenamiento. La torre de vision es un `qwen3_moe_vit` congelado de 27 capas, 1152 dimensiones ocultas fusionadas a 4608, procedente de Ling-3.0-flash-VL. El proyector tiene la forma `Linear(4608, 3072)`, activacion GELU y `Linear(3072, 1536)`, con 18,88 millones de parametros.

El entrenamiento se realizo en dos etapas. La primera entreno solo el proyector, con el LLM y el adaptador de lazo congelados, sobre 49.920 ejemplos de leyendas, OCR, graficos, pantallas de interfaz y paneles sinteticos. La segunda entreno el proyector junto con 144 adaptadores LoRA de rango 32 sobre las proyecciones MLA y KDA (15,65 millones de parametros) y el adaptador de lazo (12,63 millones), sobre 64.000 ejemplos, de los cuales el 85% fueron multimodales y el 15% texto de repeticion. Los pesos LoRA se fusionaron en la base BF16 antes de exportar a GGUF. El total de datos de entrenamiento asciende a 113.920 ejemplos.

## Capacidades

- Generacion de texto y respuesta a prompts puramente textuales, con calidad mantenida tras el entrenamiento visual.
- Comprension de imagenes: lectura de capturas de pantalla, graficos, documentos y paneles de interfaz.
- OCR de texto exacto en imagenes, incluyendo cadenas concretas y valores numericos.
- Descripcion de escenas y respuesta a preguntas sobre el contenido de una imagen.
- Extraccion de valores de paneles de analitica (etiquetas, botones, cifras).
- Razonamiento aritmetico basico en texto (la model card cita 17 x 23 = 391 como comprobacion).
- Conversacion multi-turno en formato chat.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de navegador y agentes web: el modelo lee capturas de pantalla de paginas y paneles, identifica botones y valores, y permite a un agente decidir la siguiente accion. Es adecuado por su lectura de UI y OCR y por su tamano reducido para ejecucion local.
- Extraccion de datos de documentos escaneados: procesa facturas, formularios y PDFs renderizados como imagen para recuperar texto y cifras clave mediante OCR, sin depender de servicios en la nube.
- Analisis de graficos y paneles de analitica: dado un grafico o dashboard, responde preguntas sobre tendencias y valores concretos, util para informes automatizados.
- Asistente de accesibilidad: describe el contenido de imagenes y pantallas a usuarios con discapacidad visual, con capacidad de leer texto y elementos de interfaz.
- Soporte tecnico con capturas: el usuario envia una captura de error o de configuracion y el modelo la interpreta y responde en texto, aprovechando la ventana de contexto configurable (4096-8192 tokens en los ejemplos).
- Procesamiento por lotes en local: al caber en GPU de consumo en Q4_K_M, permite clasificar y describir grandes volumenes de imagenes en estaciones de trabajo sin coste de API.
- Moderacion o revision de contenido visual: descripcion y lectura de imagenes para tareas de etiquetado y verificacion en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta comprobaciones cualitativas y comparativas internas:

| Prueba | Resultado |
|---|---|
| Coincidencia de respuestas directas frente a LingLoop solo texto (`dev_80`) | 38,75% |
| Respuestas breves frente a LingLoop solo texto (`dev_80`) | 51,25% (sube desde 50,00%) |
| Comprobacion aritmetica en GGUF (17 x 23) | 391 |
| OCR en imagenes no vistas | Correcto ("HELLO 2026", "David Macaulay.") |
| Lectura de panel de interfaz | Correcto ("WebBrain Analytics", "Export CSV", "$482K") |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GiB para Q4_K_M mas el mmproj BF16 (unos 839 MiB); alrededor de 7-8 GiB para Q6_K mas mmproj.
- GPU recomendadas: cualquier GPU con 8 GiB o mas de VRAM; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 funcionan con holgura.
- Cabe en GPU de consumo: si, en modelos con 8 GiB o mas; con Q4_K_M y mmproj BF16 es viable en tarjetas de 8 GiB.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` y `llama-server`; requiere una build con soporte de `bailingmoe3_loop` y `libmtmd` (`ling3vl`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| WebBrain-LingLoop-VL-8B-A1.3B | 7,9B totales / 1,3B activos | No disponible (ejemplos 4096-8192) | Si | MIT | GGUF |
| WebBrain-LingLoop-8B-A1.3B (solo texto) | 7,9B totales / 1,3B activos | No disponible | No | MIT | GGUF |
| WebBrain-LingLoop-2-8B-A1.3B | No disponible | No disponible | Si | MIT | GGUF |
| Ling-3.0-flash-VL (modelo base de la torre) | No disponible | No disponible | Si | MIT | Safetensors |

La comparativa se limita a los modelos de la misma familia citados en la model card; no se dispone de datos de rendimiento de terceros para una comparacion cuantitativa.

## Limitaciones y advertencias

- Los benchmarks publicados son internos y cualitativos; no hay evaluaciones estandar que permitan comparar de forma objetiva con otros modelos.
- La coincidencia de respuestas directas frente al modelo solo texto es del 38,75%, lo que indica que la incorporacion de vision altera parte del comportamiento textual.
- El backbone de texto y los 128 expertos MoE estan congelados; las capacidades de razonamiento y conocimiento dependen de Ling-3.0-tiny y no se mejoran con el entrenamiento visual.
- El entrenamiento se centro en capturas de pantalla, OCR, graficos y paneles; el rendimiento en otros dominios visuales (fotografia natural, imagenes medicas, etc.) no esta documentado.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento.
- Riesgo de alucinacion en OCR y lectura de cifras no cuantificado; se recomienda validacion en produccion.
- Requiere una build especifica de llama.cpp con soporte de `bailingmoe3_loop` y `ling3vl`; las builds estandar pueden no cargar el modelo.
- Licencia MIT, que permite uso comercial, pero conviene revisar las condiciones de los modelos base (Ling-3.0-tiny y Ling-3.0-flash-VL) por si imponen restricciones adicionales.
- El repositorio tiene 0 likes y unas 1.323 descargas, lo que sugiere una adopcion todavia limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B-GGUF
- Pesos safetensors: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B
- Version solo texto GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Version posterior con vision: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF
- Modelo base de texto: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base de vision: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Sitio del autor: https://webbrain.one/
- Repositorio del agente WebBrain: https://github.com/webbrain-one/webbrain
