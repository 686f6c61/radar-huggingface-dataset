# peasantsmith/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la conversion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, realizada por el usuario peasantsmith. Se trata de una variante "abliterated" (sin direccion de rechazo) que elimina el comportamiento de negativa del modelo base directamente en los pesos del lenguaje, sin necesidad de ficheros externos de vectores de control. El modelo conserva intactos el codificador de vision y el proyector multimodal, por lo que mantiene la capacidad de procesar imagenes y texto.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y esta disenado para tareas de image-text-to-text con soporte de razonamiento configurable (reasoning effort). Esta publicacion ofrece tres niveles de cuantizacion (IQ4_XS, IQ3_XXS e IQ1_M) que permiten ejecutar el modelo en GPUs de consumo desde 8 GB de VRAM, ademas de un proyector de vision companion y modelos auxiliares de decodificacion especulativa DFlash-2. Es relevante porque democratiza el acceso a un modelo multimodal de ~28B parametros en hardware asequible mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; pesos en GGUF) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada `-c 32768`) |
| Tipos de cuantizacion | IQ4_XS (14,54 GiB), IQ3_XXS (10,89 GiB), IQ1_M (6,50 GiB / 6,98 GB); proyector mmproj-Q8_0 (1,91 GiB); DFlash-2 Q8_0 (2,76 GiB) y Q4_0 (1,47 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con un codificador de vision y un proyector multimodal separados del modelo de lenguaje. La variante publicada aplica "abliteration": se elimina la direccion de rechazo directamente de los pesos del lenguaje, mientras que el codificador de vision y el proyector permanecen sin modificar. Segun la model card, la abliteracion mantiene la perplejidad de WikiText-2 en BF16 cerca de los pesos originales (7,057 frente a 6,949).

El repositorio incluye modelos auxiliares de decodificacion especulativa DFlash-2 (conversiones sin modificar de ggml-org/Muse-Glimmer-1.5-30B-GGUF) que se pueden emparejar con cualquier fichero LM para acelerar la inferencia. El modelo soporta un parametro de "reasoning effort" configurable con niveles low, medium, high y xhigh, con valor por defecto xhigh en la plantilla de chat. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32K tokens.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector mmproj-Q8_0.
- Razonamiento con esfuerzo configurable (low, medium, high, xhigh).
- Generacion de codigo: 100% en HumanEval (32/32) con IQ4_XS.
- Matematicas: 100% en GSM8K (30/30) con IQ4_XS e IQ3_XXS.
- Tool calling / function calling: 100% JSON valido y 92% coincidencia completa en una suite de 50 prompts.
- Capacidad multimodal verificada: 20/20 en comprobaciones de vision con mmproj-Q8_0.
- Recuperacion en contexto largo: 100% (4/4) en needle recall a 32K.
- Decodificacion especulativa mediante modelos DFlash-2 opcionales.
- Comportamiento "uncensored": tasa de rechazo en AdvBench reducida a 0,96% (IQ4_XS), 1,92% (IQ3_XXS) y 0,0% (IQ1_M) frente al 98,1% del modelo sin abliterar.

## Casos de uso

- Asistente multimodal en local: el modelo puede analizar imagenes (capturas, diagramas, fotos) y responder preguntas sobre ellas usando llama-server con `--mmproj`, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Generacion de codigo en produccion: con 100% en HumanEval y soporte de tool calling (100% JSON valido), puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten invocar funciones externas.
- Razonamiento matematico automatizado: el 100% en GSM8K con IQ4_XS e IQ3_XXS lo hace viable para tutoria o resolucion de problemas paso a paso con el modo de razonamiento activado.
- Atencion al cliente con contexto largo: la ventana de 32K tokens y el 100% de needle recall permiten gestionar conversaciones multi-turno con historial extenso y documentos adjuntos.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando entrada visual y texto, con el proyector Q8_0.
- Despliegue en hardware de consumo: la cuantizacion IQ1_M (6,50 GiB) permite ejecutar el modelo en GPUs de 8 GB de VRAM, util para prototipado y pruebas en estaciones de trabajo personales.
- Agentes con razonamiento multi-paso: el parametro reasoning_effort y la decodificacion especulativa DFlash-2 permiten controlar el equilibrio entre profundidad de razonamiento y latencia.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin direccion de rechazo, con tasas de rechazo documentadas en AdvBench.

## Benchmarks y rendimiento

Evaluados con `llama-server --jinja` (temperature=0.0, seed=42, reasoning_effort="low", max_tokens=2048):

| Modelo | HumanEval (32) | GSM8K (30) | MMLU-Pro Overall (42) |
|---|---|---|---|
| Abliterated BF16 (ref) | 100,0% (32/32) | 100,0% (30/30) | 78,6% (33/42) |
| IQ4_XS (14,54 GiB) | 100,0% (32/32) | 100,0% (30/30) | 81,0% (34/42) |
| IQ3_XXS (10,89 GiB) | 96,9% (31/32) | 100,0% (30/30) | 76,2% (32/42) |
| IQ1_M (6,50 GiB) | 87,5% (28/32) | 83,3% (25/30) | 57,1% (24/42) |

Metricas de calidad de cuantizacion:

| Cuant | Tamano | KL Divergence vs BF16 | WikiText-2 PPL | Tasa de rechazo | Needle recall 32K | Vision | Coherencia multi-turno |
|---|---|---|---|---|---|---|---|
| IQ4_XS | 14,54 GiB | 0,037 | 7,154 | 0,96% (1/104) | 4/4 (100%) | 20/20 (100%) | 0/5 bucles |
| IQ3_XXS | 10,89 GiB | 0,158 | 7,515 | 1,92% (2/104) | 4/4 (100%) | 20/20 (100%) | 0/5 bucles |
| IQ1_M | 6,50 GiB | 0,609 | 11,467 | 0,0% (0/104) | 4/4 (100%) | 20/20 (100%) | 0/5 bucles |

## Requisitos de hardware

- IQ4_XS (14,54 GiB): recomendado para GPUs con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A100) o memoria unificada de 24 GB o mas (Apple Silicon de gama alta).
- IQ3_XXS (10,89 GiB): para GPUs de 16 GB de VRAM o memoria unificada de 16 GB o mas.
- IQ1_M (6,50 GiB / 6,98 GB): para GPUs de 8 GB de VRAM o memoria unificada de 8 GB o mas.
- Proyector de vision mmproj-Q8_0: anade 1,91 GiB adicionales si se usa entrada de imagen.
- Modelos DFlash-2 opcionales: 2,76 GiB (Q8_0) o 1,47 GiB (Q4_0) para decodificacion especulativa.
- Despliegue: llama.cpp / llama-server (unico runtime documentado en la model card, con soporte de `--jinja`, `-ngl`, `-fa on` y `--spec-type draft-dflash2`).
- Latencia y throughput: no disponibles; la model card no proporciona cifras de tokens por segundo.
- Configuracion recomendada para IQ1_M: temperature=0.6, top_p=0.9, top_k=40, min_p=0.0, repeat_penalty=1.05, reasoning-effort medium y spec-draft-n-max 3.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia interna es el propio modelo base sin cuantizar (meta-models/Muse-Glimmer-1.5-30B) y la conversion oficial ggml-org/Muse-Glimmer-1.5-30B-GGUF, que sirve como origen de los modelos DFlash-2 incluidos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (este) | 27,85B | 32K | Apache 2.0 | GGUF | Abliterated, 3 cuantizaciones |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base sin abliterar |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Conversion oficial; origen de los DFlash-2 |

## Limitaciones y advertencias

- Al ser una variante "abliterated" y "uncensored", el modelo puede generar contenido que el modelo base rechazaria; requiere filtros y politicas de uso adicionales en produccion.
- La cuantizacion IQ1_M degrada notablemente el rendimiento: MMLU-Pro cae a 57,1% y GSM8K a 83,3%, con perplejidad de 11,467 frente a 7,154 de IQ4_XS.
- IQ4_XS es la unica cuantizacion con divergencia KL baja (0,037); IQ3_XXS (0,158) e IQ1_M (0,609) introducen perdida de calidad medible.
- No se dispone de informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye un USAGE_POLICY.md del modelo base cuyas restricciones concretas no se detallan en la informacion disponible.
- El contexto maximo documentado es de 32K tokens; no hay datos sobre comportamiento mas alla de esa ventana.
- La model card advierte de que la plantilla de chat usa reasoning_effort xhigh por defecto, lo que puede aumentar la latencia si no se configura explicitamente.
- No hay cifras de throughput ni latencia publicadas, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Conversion oficial GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
