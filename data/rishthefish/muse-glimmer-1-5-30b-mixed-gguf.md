# RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF

## Resumen
Muse Glimmer 1.5 30B Mixed GGUF es una cuantizacion en precision mixta, solo de texto, del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el autor RishTheFish. Empaqueta los pesos del modelo en un unico archivo GGUF de 10,74 GB, frente a los 55,71 GB del checkpoint BF16 original (una reduccion del 80,72%), lo que permite ejecutar un modelo de unos 27.850 millones de parametros en equipos con memoria unificada modesta, como un MacBook Air de 24 GB. El problema que resuelve es el de la huella de memoria en inferencia local: el autor midio 12,43 GiB de pico con el servidor llama-server junto a un modelo draft opcional de 1,88 GB. Es relevante ahora porque permite desplegar un modelo de casi 28.000 millones de parametros en macOS y Apple Silicon con llama.cpp, a costa de una perdida acotada de calidad medida en CommonsenseQA (-1,88 puntos porcentuales) y WikiText-2 (perplejidad 15,62 frente a 14,58). El modelo no incorpora vision ni draft; el GGUF solo contiene pesos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas, segun el procedimiento de cuantizacion del autor); tipo concreto no disponible |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia; el autor sugiere 8.192 si falta memoria |
| Tipos de cuantizacion | GGUF de precision mixta; combina matrices IQ2_XS (GSQ-RCO), 2,5 bpw (Ora Computing) y UD-IQ2_XXS (Unsloth), tabla de entrada en Q3_K y correcciones en 104 tensores de normalizacion; cache K/V documentada en q8_0 |
| Idiomas soportados | no disponible (los metadatos del Hub no enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico Muse-Glimmer-1.5-30B-Mixed.gguf) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de 52 capas con matrices de atencion y feed-forward, segun se desprende del proceso de cuantizacion descrito: el autor midio combinaciones de matrices de atencion y feed-forward contra activaciones del modelo BF16 original y selecciono 312 matrices bajo un unico limite de tamano de archivo. Los datos de preentrenamiento, el numero de tokens, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones de arquitectura interna del modelo base.

La innovacion destacable es la metodologia de cuantizacion mixta: en lugar de usar una unica precision por tipo de tensor, se elige por matriz la combinacion de esquemas (IQ2_XS, 2,5 bpw, UD-IQ2_XXS) que mejor conserva las activaciones observadas, se reconstruye la tabla de entrada en Q3_K y se aplican correcciones a 104 tensores de normalizacion. Se menciona el uso de imatrix (etiqueta del repositorio) y de los datos de calibracion del modelo base. El resultado es un unico GGUF autosuficiente que no requiere modelos fuente ni runtimes personalizados, aunque si una compilacion de llama.cpp con soporte para Muse Glimmer (el autor uso llama-server 0.9.0). Opcionalmente se le anade el draft model DFlash-2 INT4 (1,88 GB) para decodificacion especulativa, con `--spec-draft-n-max 4`.

## Capacidades
- Generacion de texto conversacional en un unico GGUF, pensado para servir con `--jinja` y plantilla de chat.
- Razonamiento y respuesta a preguntas de sentido comun: 77,50% de acierto en CommonsenseQA (320 preguntas) frente al 79,38% del BF16.
- Ejecucion de tareas de chat con "low reasoning effort" segun la evaluacion del autor (24 tareas de desarrollo, 18 correctas en menos de un minuto, 23 de 24 en cinco minutos con draft).
- Generacion de codigo, matematicas, tool calling, capacidades de agente y multilingue: no disponible, no se documentan en la informacion proporcionada.
- Modo de razonamiento de baja intensidad citado en la evaluacion del autor; no se especifica si existe un modo thinking explicito ni se documentan etiquetas think.
- Solo texto: el GGUF no incluye codificador de vision ni encoder de audio.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible` del Hub).

## Casos de uso
- Inferencia local en MacBook Air: el modelo ocupa 10,74 GB en disco y alcanza un pico de 12,43 GiB con el servidor, por lo que cabe en un Mac de 24 GB de memoria unificada con contexto de 16.384 tokens y cache q8_0. Es adecuado para asistencia offline en portatiles Apple Silicon.
- Servidor HTTP personal con llama-server: la configuracion documentada expone la API en `127.0.0.1:8080` con modo `--offline`, util para prototipar aplicaciones de chat locales sin dependencias de nube.
- Experimentacion con decodificacion especulativa: el modelo sirve como verificador junto al draft DFlash-2 INT4 (1,88 GB) mediante `--spec-type draft-dflash`, un escenario realista para medir ganancias de velocidad con modelado de drafting en llama.cpp.
- Evaluacion comparativa de cuantizaciones: al derivarse de tres cuantizaciones (ISTA-DASLab GSQ-RCO, Ora Computing 2,5 bpw y Unsloth UD-IQ2_XXS), permite comparar perplejidad (WikiText-2: 15,62 frente a 14,58 de BF16) y tasa de acierto en CommonsenseQA en un mismo entorno de ejecucion.
- Respuesta a preguntas de conocimiento general en local: con un 77,50% en CommonsenseQA sobre 320 preguntas, encaja en asistentes de consulta factual simple que no pueden enviar datos a servicios externos.
- Banco de pruebas de memoria y rendimiento en Apple Silicon: el autor solicita reportes de chips, memoria, version de llama.cpp y velocidad; util para equipos que calibran despliegues en macOS (6,72 tokens/s de mediana en M5 MacBook Air; 6,23 tokens/s agregado).
- Inferencia en maquinas con 16 GB de memoria unificada: el autor pide explicitamente reportes para 16 GB y recomienda bajar `--ctx-size` a 8192 y prescindir del draft, un caso de uso realista para portatiles de gama base.

## Benchmarks y rendimiento

| Medicion | BF16 original | Mixed GGUF |
|---|---:|---:|
| Peso en disco (texto) | 55,71 GB | 10,74 GB |
| CommonsenseQA (320 preguntas, 5 opciones) | 79,38% | 77,50% |
| Perplejidad WikiText-2 (96 pasajes) | 14,58 | 15,62 |

Diferencia de precision emparejada en CommonsenseQA: -1,88 puntos porcentuales, con intervalo descriptivo del 95% de -4,69 a +0,94 puntos. Mixed acerto 7 preguntas que BF16 fallo y fallo 13 que BF16 acerto. La perplejidad cubre 9.216 tokens predichos de pasajes cortos de entrenamiento. No hay mediciones comparables de velocidad ni memoria para BF16.

Rendimiento en un M5 MacBook Air de 24 GB con el draft DFlash-2: 6,72 tokens/s de mediana en generacion (excluye procesamiento del prompt), 6,23 tokens/s agregados sobre todos los tokens generados, 12,43 GiB de pico de memoria del servidor (incluye el draft) y 23 de 24 tareas correctas en cinco minutos. En 24 tareas de desarrollo, con 16.384 tokens de contexto y hasta 8.192 tokens generados, 18 se resolvieron en menos de un minuto. El autor advierte que los resultados corresponden a un solo Mac y a una carga pequena. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: aproximadamente 10,74 GB solo para los pesos; el autor midio 12,43 GiB de pico con llama-server, draft incluido y sin contar el resto de macOS. Sin el draft el margen es mayor.
- GPU recomendadas: no se documentan GPU dedicadas (A100, H100, RTX 4090); el desarrollo y las mediciones se hicieron en Apple Silicon (M5 MacBook Air de 24 GB).
- Cabe en GPU de consumo: si, en Apple Silicon con 16 GB o 24 GB de memoria unificada (el autor pide reportes para ambas configuraciones); con 16 GB recomienda contexto de 8.192 y no usar el draft.
- Opciones de despliegue: llama.cpp, en concreto llama-server 0.9.0 o posterior con soporte para Muse Glimmer. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Parametros de ejecucion de referencia: `--ctx-size 16384 --parallel 1 --cache-ram 0 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --batch-size 512 --ubatch-size 128`.
- Decodificacion especulativa opcional: draft DFlash-2 INT4 Q4_K de 1,88 GB con `--spec-draft-n-max 4`, `--spec-draft-ngl all` y muestreo greedy; el almacenamiento total sube a 12,62 GB.
- Latencia y throughput estimados: 6,72 tokens/s de mediana de generacion y 6,23 tokens/s agregados en M5 con draft; 18 de 24 tareas resueltas en menos de un minuto en ese equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Calidad reportada | Licencia |
|---|---|---|---|---|---|
| RishTheFish Muse-Glimmer-1.5-30B-Mixed | 27,85 mil millones | 16.384 tokens en la config de referencia | GGUF unico, 10,74 GB | CommonsenseQA 77,50%; WikiText-2 15,62 | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 27,85 mil millones | no disponible | BF16, 55,71 GB | CommonsenseQA 79,38%; WikiText-2 14,58 | Apache 2.0 (derivada) |
| ISTA-DASLab Muse-Glimmer-1.5-30B GSQ-RCO (IQ2_XS) | 27,85 mil millones | no disponible | GGUF | no disponible | no disponible |
| Ora Computing Muse-Glimmer-1.5-30B (2,5 bpw) | 27,85 mil millones | no disponible | GGUF | no disponible | no disponible |
| Unsloth Muse-Glimmer-1.5-30B UD-IQ2_XXS | 27,85 mil millones | no disponible | GGUF | no disponible | no disponible |

Las tres cuantizaciones restantes son fuentes del archivo Mixed; no se proporcionan sus mediciones de calidad ni sus tamanos de archivo. No hay comparativas con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias
- Solo texto: el GGUF excluye el codificador de vision; el modelo base podria tener capacidades que esta version no incluye.
- Diferencia de calidad medible frente a BF16: -1,88 puntos en CommonsenseQA, con intervalo que incluye cero; la perplejidad sube 1,04 puntos en WikiText-2.
- Riesgo de alucinacion: la propia model card advierte que las respuestas generadas pueden ser incorrectas y pide revisar la politica de uso (USAGE_POLICY.md).
- Metodologia de evaluacion limitada: 320 preguntas de CommonsenseQA, 96 pasajes de WikiText-2 y 24 tareas de chat en un solo Mac; no hay benchmarks generales.
- Rendimiento de 6-7 tokens/s puede ser insuficiente para aplicaciones interactivas de alta demanda; depende del equipo y de la longitud de la conversacion.
- La cuantizacion es una derivacion independiente: algunos clientes muestran el nombre heredado GSQ-RCO; el archivo distribuido es el derivado Mixed.
- Requiere una version de llama.cpp con soporte para Muse Glimmer; versiones antiguas no cargaran el archivo.
- Idiomas soportados no disponibles: no se garantiza un comportamiento multilingue equilibrado.
- Licencia Apache 2.0 favorable a uso comercial, pero las etiquetas no aclaran restricciones heredadas del modelo base; existe politica de uso adicional.
- Descargas y likes nulos en el momento de la consulta: proyecto reciente (creado y actualizado el 30 de diciembre de 2026) con validacion comunitaria limitada.
- El pico de memoria de 12,43 GiB incluye el draft y excluye el resto de macOS; el consumo total del sistema es mayor.

## Enlaces
- Hugging Face: https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF
- Descarga directa del GGUF: https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Mixed.gguf?download=true
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pagina de discusion: https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF/discussions
- Revision de la model card (enlace a USAGE_POLICY.md): https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF/blob/main/USAGE_POLICY.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Draft DFlash-2 INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/916bf4e6737f6e99751310a7d4c569f21da516aa/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- Cuantizacion fuente ISTA-DASLab GSQ-RCO IQ2_XS: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantizacion fuente Ora Computing 2,5 bpw: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Cuantizacion fuente Unsloth UD-IQ2_XXS: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
