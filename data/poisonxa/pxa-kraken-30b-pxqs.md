# poisonxa/PXA-Kraken-30B-PXQS

## Resumen

PXA Kraken 30B PXQS es una cuantizacion en formato propietario PXQS (un GGUF modificado) del modelo nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink, a su vez derivado de Muse Glimmer 1.5 30B de Meta. Lo publica PXA Labs bajo el identificador poisonxa/PXA-Kraken-30B-PXQS y esta orientado a tareas de agentes y generacion de codigo con tool calling en hardware modesto: un solo archivo de 10,95 GB que ocupa unos 7,6 GB en GPU (mas 1,9 GB opcionales de decodificacion especulativa integrada) y que segun el autor rinde con solidez en tarjetas de 11 GB como la GTX 1080 Ti.

El modelo tiene 27.854.794.240 parametros segun los metadatos del Hub (etiquetado comercialmente como 30B), soporta modo de razonamiento configurable en cuatro niveles (low, medium, high, xhigh), ventanas de contexto de hasta 262.144 tokens con drafting en tarjetas de 16 GB, y capacidad de vision mediante un archivo mmproj separado en Q8_0. Es relevante porque combina un modelo de 30B con arquitectura de decodificacion especulativa empaquetada en un unico fichero y lo hace ejecutable en GPUs consumer antiguas (Pascal y Volta) con throughput de 60 a 134 tokens por segundo.

La pega principal es la dependencia del runtime propietario PXA 6.1 o superior: el formato PXQS no lo abren otras herramientas como llama.cpp u Ollama, lo que limita su portabilidad. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformador de 30B segun model card; no se detalla si es denso o MoE) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens con drafting en GPU de 16 GB; 32.768 en GTX 1080 Ti (seleccion automatica por PXA) |
| Tipos de cuantizacion | PXQS (formato GGUF propietario); archivo principal 10,95 GB en disco / ~7,6 GB en GPU; mmproj para vision en Q8_0 |
| Idiomas soportados | ingles como idioma principal; responde en el idioma de entrada (alemán, francés, español, ruso y chino verificados por el autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | PXQS (GGUF modificado, solo compatible con runtime PXA); decodificacion especulativa embebida en el propio fichero |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna detallada (tipo de atencion, capas, atencion lineal, MoE o denso, datos de entrenamiento, composicion del dataset, si se empleo RLHF o DPO). Lo que si se documenta es que el modelo base es `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink`, un fine-tuning sobre Muse Glimmer 1.5 30B de Meta orientado a generacion de codigo y pensamiento eficiente, y que PXA Labs realiza la cuantizacion a PXQS.

La innovacion tecnica destacable es el empaquetado del modelo junto con un módulo de decodificación especulativa (el "drafting" de Meta, en principio sin modificar, según la model card) dentro de un único fichero, de modo que el runtime PXA activa automáticamente la especulación cuando el espacio en la GPU lo permite. Eso reporta acceleraciones sobre el modelo Muse normal: 102 tokens/s frente a unos 52 en una Tesla V100, y 60-71 tokens/s en GTX 1080 Ti y P100. Además se ofrece un modo de razonamiento en cuatro niveles (low, medium, high, xhigh, sin opción de desactivarlo) que controla la longitud de la cadena de razonamiento internamente. La visión se activa cargando aparte el fichero `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,06 GB en disco, ~2 GB en memoria) en la misma carpeta.

## Capacidades

- Generacion de codigo y reparacion iterativa sobre pruebas: segun el autor, en 72 tareas de programacion multi-paso (ejercicios Python de Exercism) el modelo escribe ficheros, ejecuta los tests y corrige errores hasta superarlos, con 5,3 rondas de media.
- Tool calling y function calling: 72 de 72 tareas de agente sin una llamada a herramienta fallida (dato del autor).
- Razonamiento en modo multi-paso con etiquetas think internas (PXA-labs implementa los niveles low/medium/high/xhigh; no se puede desactivar del todo).
- Capacidad de vision: lectura de capturas de pantalla mediante el fichero mmproj Q8_0.
- Ventana de contexto larga: 262.144 tokens en tarjetas de 16 GB con drafting activo; el autor afirma haber probado una entrada de 204.000 tokens en una P100 sin perder hechos.
- Multilingue limitado: responde en el idioma de la pregunta; se comprobaron cinco idiomas además del inglés, aunque está "made for English".
- Modo conversacional y endpoints compatibles (tags `conversational`, `endpoints_compatible`).
- No se documenta capacidad de audio, ni de generación de imagen, ni de visión de vídeo.

## Casos de uso

- **Agentes de coding autónomos en pipelines de CI/CD**: un agente que recibe una issue, edita el repositorio, ejecuta la suite de tests y itera hasta que pasa. Adecuado por la combinación de tool calling fiable, ventana de contexto amplia y pensamiento de alto nivel para jobs largos.
- **Asistente de desarrollo local en portátiles o estaciones con GPU de 11 GB**: por ejemplo, en una RTX 4090 o una GTX 1080 Ti, con el modelo cabe en 7,6 GB en VRAM y genera a 60-134 tokens/s según la tarjeta, lo que permite ciclos de codigo conversacionales locales sin depender de la nube.
- **Automatizacion de escritorio con lectura de capturas**: usando el mmproj Q8_0, el modelo puede interpretar screenshots de UI (formularios, mensajes de error, menús) y ejecutar tool calls correspondientes para rellenar o corregir un flujo de trabajo.
- **Atencion tecnica en inglés o multilingüe**: chats multi-turno con 32.768 a 262.144 tokens de contexto permiten arrastrar documentación, tickets previos y logs en una misma conversación; el autor verificó respuestas correctas en aleman, frances, espanol, ruso y chino.
- **Bots de ingeniería en entornos corporativos con restricciones de nube**: se puede desplegar completamente on-premise en una P100 o V100 (tarjetas comunes en servidores antiguos) con licencia Apache-2.0, lo que simplifica la auditoría legal.
- **Generacion asistida de parches y refactorizaciones con tests que fallan**: el modelo está entrenado para "leer qué falló y volver a intentarlo", por lo que encaja en bucles automáticos de reparación de código (SWE-bench-like) cuando los pasos por job no superan unos pocos intentos.
- **Procesamiento de documentos largos con preguntas de hecho**: la ventana de 262.144 tokens y el throughput sostenido (~38 a 21 tokens/s entre el inicio y 200K en P100) lo hacen valido para extracción de hechos sobre manuales o contratos.

## Benchmarks y rendimiento

Resultados reportados por el autor de la model card (el modelo base se mide frente al propio Kraken con los mismos tests y ajustes):

| Prueba | Muse Glimmer 1.5 30B (archivo normal, 12 GB) | PXA Kraken 30B PXQS (7,6 GB en GPU) |
|---|---|---|
| 192 tareas difíciles (HumanEval+, MBPP+, BFCL; subconjunto) | 164 | 164 |
| Longitud media de respuesta (con razonamiento) | 287 tokens | 249 tokens |
| 72 jobs de programación multi-paso (Exercism, high think) | 72 | 72 |
| 192 tareas en GTX 1080 Ti / P100 / V100 | -- | 164 / 165 / 162 |

Throughput en una sola tarjeta con drafting (tokens/s):

| GPU | Texto común | Código | Lectura (~3.000 tokens) |
|---|---|---|---|
| Tesla V100 16 GB | 102 | 134 | 1.036 |
| Tesla P100 16 GB | 62 | 73 | 226 |
| GTX 1080 Ti 11 GB | 60 | 71 | 290 |

Nota del autor: los enlaces son PCIe 3.0 x4; no se han probado tarjetas RTX. Sobre P100, la velocidad baja de 38 tokens/s al inicio de contexto a 21 tokens/s a 200.000 tokens. En 28 jobs de terminal (hasta 40 pasos, un intento, sin internet), Kraken resolvió 8 y PXA Zoom Mini 13; el autor atribuye el resultado a que Kraken agoto los pasos. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, livecodebench completo, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: ~7,6 GB del modelo + ~1,9 GB de decodificacion especulativa en uso (el autor indica que cabe en una GPU de 11 GB). Con visión activa, añadir ~2 GB del mmproj Q8_0.
- **GPU recomendadas**: Tesla V100 16 GB (mejor throughput, 102-134 tokens/s), P100 16 GB (62-73 tokens/s), GTX 1080 Ti 11 GB (60-71 tokens/s). No se han publicado pruebas en RTX (3090, 4090, A6000, H100), aunque en principio un RTX 4090 (24 GB) o RTX 3090 (24 GB) debería alojar el fichero con holgura.
- **Cabe en consumer GPU**: sí, en tarjetas de 11 GB o más (GTX 1080 Ti documentada; previsiblemente RTX 2080 Ti, 3080 12 GB, 4070 Ti, 4080, 4090, aunque sin validación oficial).
- **Despliegue**: solo runtime PXA 6.1 o superior (repositorio github.com/poisonxa16/pxa). También abre, con rendimiento inferior, PXA 6.0.1. No es compatible con llama.cpp, Ollama, vLLM, TGI ni LM Studio según la model card ("otros programas no abren PXQS").
- **Latencia / throughput**: ver tabla de benchmarks; el "arranque simple" (plain start) en Linux sobre V100 alcanza 102 tokens/s en texto común y 134 en código; el tiempo de lectura de 3.000 tokens es de 1.036 tokens/s en V100.
- **Contexto en GPU**: el propio runtime ajusta la ventana (262.144 tokens en 16 GB con drafting; 32.768 en GTX 1080 Ti).

## Comparativa con modelos similares

| Modelo | Parámetros (Hub) | Contexto | Agenda | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|---|
| PXA Kraken 30B PXQS | 27.854.794.240 | Hasta 262.144 (16 GB) / 32.768 (1080 Ti) | 192 tareas difíciles: 164/192; 72/72 jobs | Apache-2.0 | Solo PXA 6.1+ (formato PXQS); 1.686 descargas |
| PXA Zoom Mini PXQS | no disponible | no disponible | 28 terminal jobs: 13/28 frente a 8/28 de Kraken | no disponible | PXA (mismo repo del mismo autor) |
| PXA-Qwen4-35B-A3B-PXQS | no disponible | no disponible | no disponible | no disponible | PXA (orientado a conversación y redacción) |
| Muse Glimmer 1.5 30B (archivo normal, 12 GB) | no disponible | no disponible | 192 tareas: 164/192 | Apache-2.0 | GGUF estándar (compatible con llama.cpp) |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (fine-tune) |

## Limitaciones y advertencias

- **Solo funciona con PXA 6.1 o superior**: el formato PXQS es propietario y no se abre con llama.cpp, Ollama, vLLM ni TGI. La dependencia del runtime de un único autor es un riesgo de mantenimiento relevante.
- **Rendimiento en tareas de terminal largas discreto**: en 28 jobs de hasta 40 pasos, Kraken resolvió 8 mientras que PXA Zoom Mini resolvió 13; el autor apunta a que "se queda sin pasos", lo que sugiere límites de razonamiento prolongado.
- **Inglés como idioma base**: aunque responde en otros idiomas, no se publican evaluaciones cuantitativas; la precisión fuera del inglés no está garantizada.
- **Pensamiento siempre activo**: no se puede desactivar el modo think; los cuatro niveles consumen cuota de contexto y tokens de salida, algo a tener en cuenta en escenarios de baja latencia.
- **Riesgo de alucinación**: no hay datos publicados sobre tasas de alucinación; en un modelo de 30B orientado a código, es previsible error en APIs poco frecuentes y documentación no vista.
- **Sesgos**: no se documentan evaluaciones de sesgo ni de seguridad.
- **Licencia Apache-2.0**: permite uso comercial con atribución y avisos (NOTICE incluido en el repo). Conviene revisar el NOTICE por los componentes empaquetados (drafting de Meta y mmproj de ggml-org, ambos Apache-2.0).
- **Compatibilidad de vision limitada**: la lectura de imágenes exige el mmproj separado y 2 GB adicionales de memoria; sin él no hay visión.
- **Windows y RTX sin validar**: el autor declara solo pruebas en Linux con V100, P100 y 1080 Ti y no haber probado tarjetas RTX.
- **Ventana de contexto depende del hardware**: aunque el modelo soporta hasta 262.144, en tarjetas de 11 GB el runtime reduce a 32.768, lo que puede truncar conversaciones largas sin aviso explícito del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poisonxa/PXA-Kraken-30B-PXQS
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Repositorio del runtime PXA: https://github.com/poisonxa16/pxa
- Fichero de decodificación especulativa de Meta (GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio ggml-org con mmproj: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Modelo hermano PXA Zoom Mini PXQS: https://huggingface.co/poisonxa/PXA-Zoom-Mini-PXQS
- Modelo hermano conversacional: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
- Miniatura del modelo: https://huggingface.co/poisonxa/PXA-Kraken-30B-PXQS/resolve/main/kraken.jpg
