# Tomoali/d1-2B-ryzen-ai-npu

## Resumen

Tomoali/d1-2B-ryzen-ai-npu es una conversion a ONNX Runtime del modelo LiquidAI/d1-2B (familia LFM3, con arquitectura "liquid" y pipeline image-text-to-text), cuantizada y empaquetada para ejecutarse en la NPU de los procesadores AMD Ryzen AI. La publica el usuario Tomoali y su proposito es ofrecer inferencia local de un modelo vision-lenguaje de 2B parametros dentro de los PCs con Ryzen AI, usando el stack onnxruntime en lugar de GPUs dedicadas.

El modelo base, LiquidAI/d1-2B, es un checkpoint "decision" de Liquid AI: un modelo pequeno orientado a tareas de decision y clasificacion sobre texto e imagen, con soporte de conversacion en ingles y japones. La version de Tomoali anade los artefactos ONNX y la integracion con la NPU Ryzen AI, de modo que el modelo se ejecuta en hardware de portatil y escritorio sin tarjeta grafica.

Es relevante ahora sobre todo como caso de estudio de despliegue de VLM pequenos en NPUs x86, pero el propio autor ha marcado el repositorio como obsoleto: recomienda una alternativa independiente llamada Artlite, que segun sus mediciones es entre 1,36 y 2,92 veces mas rapida en un Ryzen AI 7 PRO 350. Para nuevos proyectos, la informacion disponible indica que Artlite es la opcion preferida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid LFM3 (familia "liquid"), pipeline image-text-to-text, con codigo personalizado; convertida a ONNX |
| Parametros totales | 2B (segun el nombre del checkpoint base LiquidAI/d1-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se declara como version cuantizada del modelo base, sin detalle del esquema) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | lfm1.0 (LFM Open License v1.0) para pesos y checkpoint; el wrapper de runtime independiente es MIT |
| Formato de pesos | ONNX (onnxruntime), repositorio de 2,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LiquidAI/d1-2B, de la familia LFM3 de Liquid AI, orientada a tareas de decision y a entrada imagen-texto. Incluye codigo personalizado (`custom_code`) y se distribuye en formato ONNX para su ejecucion con onnxruntime, con un backend especifico para la NPU de los procesadores Ryzen AI. El repositorio ocupa 2,4 GB, lo que es consistente con pesos de 2B parametros mas artefactos de cuantizacion y runtime.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La unica innovacion de despliegue descrita por el autor es la conversion para ejecucion en NPU Ryzen AI, actualmente superada en rendimiento por Artlite segun la tabla comparativa de la propia model card.

## Capacidades

- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto (por ejemplo capturas de pantalla).
- Tareas de decision: el tag `decision` y la denominacion d1 indican un enfoque a clasificacion y decision supervisada sobre la entrada, incluyendo preguntas multiples sobre un mismo texto o imagen.
- Conversacion multi-turno: el tag `conversational` apunta a soporte de dialogos.
- Multilingue limitado: ingles y japones.
- Ejecucion en NPU Ryzen AI via onnxruntime, con un wrapper de runtime independiente bajo licencia MIT.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, audio o generacion de video: no disponible en la informacion.

## Casos de uso

- Clasificacion de capturas de pantalla en escritorio: el modelo procesa capturas y responde a un conjunto de preguntas sobre ellas; en la tabla de la model card se muestra un caso de 1.758 tokens de entrada con 24 preguntas resueltas en 472-644 ms, lo que encaja en flujos de automatizacion de UI en un PC Ryzen AI.
- Asistentes locales sin GPU: un VLM de 2B en ONNX cabe en un portatil con NPU Ryzen AI y no requiere tarjeta grafica dedicada, util para entornos con restricciones de privacidad donde la inferencia debe quedarse en local.
- Preguntas y respuestas sobre documentos con imagenes: combinando texto e imagen de entrada se pueden resolver preguntas concretas sobre formularios o documentos escaneados, dentro de los idiomas soportados (ingles y japones).
- Filtrado y triaje de contenido visual: al estar orientado a decision, se puede usar para etiquetar imagenes o pantallas segun criterios predefinidos con respuestas de opcion multiple.
- Prototipado de pipelines ONNX + NPU para desarrolladores: sirve como referencia de integracion con onnxruntime en Ryzen AI, aunque el autor indica que Artlite es hoy mejor opcion.
- Evaluacion comparativa de runtimes: el propio autor documenta latencias y throughput de ambos runtimes sobre el mismo modelo, lo que lo convierte en un banco de pruebas reproducible para comparar backends de NPU.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si publica mediciones de latencia y throughput del runtime en un Ryzen AI 7 PRO 350, comparando la version 0.3.0 con Artlite:

| Ryzen AI 7 PRO 350 | Tokens de entrada | v0.3.0 | Artlite | v0.3.0 (tok/s) | Artlite (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|---:|---:|
| Texto corto, 3 preguntas | 123 | 97 ms | 41 ms | 1.265 | 3.003 | 2,37x |
| Texto, 3 preguntas | 676 | 177 ms | 113 ms | 3.824 | 5.986 | 1,57x |
| Texto, 3 preguntas | 1.244 | 281 ms | 180 ms | 4.431 | 6.900 | 1,56x |
| Imagen, 4 preguntas | 431 | 305 ms | 105 ms | 1.412 | 4.119 | 2,92x |
| Captura de pantalla, 24 preguntas | 1.758 | 644 ms | 472 ms | 2.731 | 3.722 | 1,36x |

No hay datos de calidad o precision en los benchmarks disponibles.

## Requisitos de hardware

- El objetivo de ejecucion declarado es la NPU de procesadores AMD Ryzen AI; las mediciones publicadas se hicieron en un Ryzen AI 7 PRO 350.
- VRAM estimada: no disponible. El modelo se ejecuta en NPU, no en GPU, y el repo pesa 2,4 GB.
- GPU recomendadas: no disponible; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Ejecucion en GPU de consumo: no documentada; el diseno apunta a hardware Ryzen AI con NPU.
- Opciones de despliegue: onnxruntime con el backend de NPU Ryzen AI y el wrapper de runtime del proyecto (licencia MIT); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entre 41 y 644 ms por consulta completo segun la tabla anterior, con 3 a 24 preguntas sobre el mismo contexto de 123 a 1.758 tokens.
- Throughput: entre 1.265 y 4.431 tok/s en la version 0.3.0, y entre 3.003 y 6.900 tok/s en Artlite, en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Tomoali/d1-2B-ryzen-ai-npu | 2B | no disponible | en, ja | lfm1.0 | Obsoleto; el autor recomienda Artlite |
| LiquidAI/d1-2B | no disponible (checkpoint base de 2B) | no disponible | no disponible | lfm1.0 (segun base_model) | Modelo base oficial |
| LiquidAI/d1-2B-ONNX | 2B | no disponible | no disponible | lfm1.0 (segun base_model) | Version ONNX oficial, base de esta conversion |
| Artlite (LF2-2B decision) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Recomendado por el autor del repo |

El dato clave de la comparativa es el rendimiento relativo con Artlite, ya expuesto en la tabla de benchmarks: Artlite es entre 1,36 y 2,92 veces mas rapido con el mismo modelo en el mismo Ryzen AI 7 PRO 350.

## Limitaciones y advertencias

- El repositorio esta marcado como OBSOLETE por su propio autor y enlaza a un repositorio de GitHub archivado; no deberia usarse en nuevos proyectos.
- Licencia restringida: la LFM Open License v1.0 limita el uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD; hay que leer la licencia completa antes de usarlo en produccion.
- Idiomas limitados a ingles y japones; no hay soporte documentado de castellano.
- Tarea sesgada a decision y preguntas multiples; no se documenta generacion abierta, codigo, matematicas ni tool calling.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni longitudes de contexto maximas.
- El proyecto no esta afiliado a Liquid AI ni a AMD, y no redistribuye los DLL del SDK de AMD.
- La calidad de salida no esta evaluada con benchmarks en la informacion disponible; solo hay mediciones de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tomoali/d1-2B-ryzen-ai-npu
- Repositorio archivado del proyecto: https://github.com/tomhda/d1-2b-ryzen-ai-npu
- Alternativa recomendada (Artlite, documentacion del modelo): https://github.com/artlite-project/artlite/blob/main/docs/models/lfm3.md#d1-2b-decision-model
