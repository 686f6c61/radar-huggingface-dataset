# RuvenRVN/german-hook-pacing-gelectra-base

## Resumen

german-hook-pacing-gelectra-base es un clasificador de frases en aleman desarrollado por RuvenRVN para detectar los "beats" retoricos de guiones de video: BODY, HOOK, TWIST, EMPHASIS y CTA. Se construye sobre el modelo base deepset/gelectra-base (Electra en aleman) y se distribuye en formato ONNX para ejecucion local en CPU sin dependencia de GPU. Su proposito es sustituir heuristicas fragiles basadas en palabras clave y puntuacion por comprension semantica del guion.

La version actual (v4) se entreno anadiendo 257 frases etiquetadas manualmente por un asistente de IA a partir de guiones de video alemanes, y anade un desplazamiento fijo sobre la clase BODY para controlar falsos positivos. El modelo procesa guiones de unas 100 frases en aproximadamente dos segundos en CPU, lo que lo hace adecuado para herramientas de edicion de video asistida como CreatorFlow.

La relevancia practica reside en que las etiquetas de beat retorico permiten automatizar tareas editoriales (identificar ganchos, giros, enfasis y llamadas a la accion) en pipelines de creacion de contenido, con licencia MIT y despliegue sencillo via ONNX Runtime. El repositorio ocupa 0,6 GB e incluye tokenizador, configuracion de etiquetas y dos variantes del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer encoder) sobre deepset/gelectra-base, exportado a ONNX |
| Parametros totales | no disponible (el modelo base es gelectra-base; el repo ocupa 0,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | FP32 (model.onnx, 440 MB) e int8 dinamica QUInt8 solo MatMul (model_int8.onnx, 184 MB, version v2) |
| Idiomas soportados | aleman (de) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx v4 FP32; model_int8.onnx v2) |

## Arquitectura y entrenamiento

El modelo parte de deepset/gelectra-base, un transformer encoder basado en Electra entrenado en aleman, y se afina como clasificador de secuencias con cinco clases (id2label en `label_config.json`). La inferencia se realiza mediante ONNX Runtime con optimizacion completa de grafo (`ORT_ENABLE_ALL`) y proveedor de ejecucion CPU. La longitud maxima de entrada es de 160 tokens.

Los datos de entrenamiento se apoyan en los datasets `emilpartow/german-parliament-speeches` y `HuggingFaceFW/fineweb-2`, y en frases etiquetadas de guiones de video alemanes. La version v4 anadio 257 frases nuevas respecto a v3, etiquetadas individualmente por un asistente de IA (Claude) y no por un panel humano. Ademas, la salida BODY recibe un offset fijo calibrado solo sobre frases de entrenamiento para no aumentar falsos positivos. La cuantizacion int8 de v2 se aplico solo a operaciones MatMul con cuantizacion dinamica QUInt8, manteniendo un 98,33 % de paridad de argmax frente a PyTorch.

## Capacidades

- Clasificacion de frases en aleman en cinco etiquetas: BODY (narracion factual, transiciones), HOOK (ganchos de curiosidad, preguntas hipoteticas), TWIST (reversiones contrastivas), EMPHASIS (cifras impactantes, escalas extremas) y CTA (llamadas a la accion).
- Deteccion semantica de beats retoricos frente a expresiones regulares basadas en palabras clave o signos de puntuacion.
- Ejecucion 100 % local en CPU con ONNX Runtime, sin GPU.
- Procesamiento por lotes de segmentos de guion con salida de probabilidades por clase.
- Inferencia rapida: 0,09 s a 0,28 s para 11-30 segmentos en CPU.
- No soporta generacion de texto, razonamiento abierto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Edicion asistida de guiones de YouTube en aleman: clasificar cada frase para marcar automaticamente donde estan el gancho inicial, los giros y las llamadas a la accion, y asi priorizar cortes o reescrituras.
- Integracion en herramientas tipo CreatorFlow: el modelo esta pensado para sustituir heuristicas de regex en el flujo de trabajo de edicion; la salida se compara con umbrales de confianza (TWIST 0,65; EMPHASIS 0,70; CTA 0,70).
- Control de calidad editorial automatizado: detectar guiones sin HOOK o sin CTA antes de grabar y marcar el problema en una revision previa.
- Analisis de retencion en contenido corto: localizar en transcripciones o subtitulos los segmentos de enfasis (cifras, escalas extremas) que pueden servir como cortes de clips virales.
- Clasificacion de transcripciones por lotes: procesar grandes volumenes de subtitulos o transcripciones en CPU en entornos con limitaciones de GPU, con una latencia inferior a 0,3 s por guion corto.
- Pipeline de moderacion editorial o curacion de contenido: señalar segmentos con CTA o afirmaciones de enfasis extremo para revision manual o para extraer patrones de estilo.
- Investigacion sobre retorica digital: anotacion semiautomatica de corpus de discursos o guiones alemanes en las cinco categorias definidas, aprovechando la licencia MIT y el despliegue sin GPU.

## Benchmarks y rendimiento

Los datos oficiales (model-index) reportan una metrica de accuracy de 0,7595 sobre 79 frases etiquetadas procedentes de 7 guiones de video alemanes no vistos durante el entrenamiento. La model card detalla resultados comparativos entre versiones:

| Metrica | v2 (model_int8.onnx) | v3 (no publicada) | v4 (model.onnx) |
|---|---|---|---|
| TWIST, EMPHASIS y CTA encontrados | 5 de 21 | 5 de 21 | 15 de 21 |
| Aciertos sobre los reportados | 5 de 7 | 5 de 6 | 15 de 18 |
| Falsos positivos en BODY | 2 de 46 | 1 de 46 | 3 de 46 |
| Accuracy en las cinco etiquetas | 0,734 | 0,684 | 0,759 |

La model card indica que HOOK se reconoce en 9 de 12 casos en v4, uno menos que en v3. La evaluacion de validacion de v2 reporta Macro-F1 0,8316 y accuracy 0,8378, aunque el autor advierte de que el conjunto de evaluacion es pequeno y proviene de pocos canales, por lo que debe interpretarse como una direccion de rendimiento y no como un benchmark solido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: ONNX Runtime con `CPUExecutionProvider`; no requiere GPU.
- VRAM estimada: no aplica en despliegue CPU; para los pesos en memoria, model.onnx ocupa 440 MB y model_int8.onnx ocupa 184 MB.
- GPU recomendadas: no aplica, aunque la model card menciona ejecucion opcional en GPU para evaluacion por lotes (2.200 filas de validacion en aproximadamente 1,9 s, ~38 lotes/s).
- Cabe en cualquier equipo de consumo: el modelo FP32 requiere menos de 0,5 GB de memoria de pesos y es ejecutable en portatiles y contenedores.
- Opciones de despliegue: ONNX Runtime (recomendado); el repositorio usa la libreria `onnxruntime` con tokenizador de `transformers` y descarga via `huggingface_hub`.
- Latencia: 0,09-0,28 s para 11-30 segmentos en CPU; aproximadamente 2 s para un guion de unas 100 frases.
- No se proporcionan datos de throughput para GPU en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| german-hook-pacing-gelectra-base (RuvenRVN) | no disponible (base gelectra-base) | 160 tokens | accuracy 0,7595 en 79 frases propias; Macro-F1 v2 0,8316 en su validacion | MIT | Hugging Face, ONNX |
| deepset/gelectra-base (modelo base) | gelectra-base (deepset) | no disponible en la informacion | no disponible (modelo preentrenado, no clasificador de beats) | MIT | Hugging Face |
| Clasificadores de retorica de guiones en aleman | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado alternativas publicadas equivalentes para clasificar beats retoricos en guiones de video alemanes en la informacion disponible; la comparacion mas cercana es el modelo base deepset/gelectra-base, del que deriva y que no esta afinado para esta tarea.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (79 frases de 7 guiones y pocos canales); los numeros deben leerse como indicativos, no como un benchmark estable.
- Las etiquetas de entrenamiento fueron generadas por un asistente de IA (Claude) y no por anotadores humanos, lo que puede introducir sesgos sistematicos en la definicion de cada beat.
- Riesgo de falsos positivos en BODY: 3 de 46 en v4, superior a v3, aunque el autor lo compensa con un offset fijo.
- La cobertura de HOOK en v4 es ligeramente inferior a v3 (9 de 12 frente a 10 de 12).
- Longitud maxima de 160 tokens: frases o segmentos mas largos se truncan y pueden perder informacion contextual.
- Solo aleman; no soporta otros idiomas.
- La variante int8 solo existe para la version v2, con menor calidad que v4; no hay version cuantizada de v4 porque perdia 3 de los 15 beats detectados.
- Licencia MIT permite uso comercial y no comercial, pero no se ofrecen garantias de exactitud; conviene validar sobre el dominio concreto del usuario antes de produccion.
- La dependencia de ONNX y del tokenizador de transformers requiere versionado de dependencias en despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/RuvenRVN/german-hook-pacing-gelectra-base
- Modelo base: https://huggingface.co/deepset/gelectra-base
- Datasets citados: https://huggingface.co/datasets/emilpartow/german-parliament-speeches
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
