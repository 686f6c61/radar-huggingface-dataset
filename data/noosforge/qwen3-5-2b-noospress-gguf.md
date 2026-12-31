# noosforge/Qwen3.5-2B-Noospress-GGUF

## Resumen

Qwen3.5-2B-Noospress-GGUF es una coleccion de cuantizaciones GGUF de baja memoria del modelo base Qwen/Qwen3.5-2B, publicada por noosforge (Noosforge Laboratory) bajo el proyecto experimental Noospress v0.1.0. El objetivo es ofrecer archivos de entre 768 MB y 1024 MB para equipos con poca RAM o VRAM, optimizando la asignacion de bits por tensor en lugar de aplicar una cuantizacion uniforme.

La cuantizacion se ha realizado con llama.cpp b13846 usando una matriz de importancia (imatrix) obtenida de 250 000 tokens de Wikipedia en ingles y vietnamita, junto con la medicion del efecto de cada tensor mediante `llama-imatrix --dkl-probe` y `llama-quantize --target-size --target-scoring measured`. El autor publica el rendimiento medido en cuatro tareas (lectura, traduccion, function calling y busqueda de hechos en documentos largos) tanto en ingles como en vietnamita.

Es relevante porque demuestra una metodologia reproducible para reducir el tamano de un modelo de 1.881.825.088 parametros hasta un 73% respecto al BF16 (3776 MB) con perdidas documentadas y cuantificadas, y porque los archivos se comparan explicitamente con la cuantizacion Q4_K_M de Unsloth y con el original en BF16. El repositorio ocupa 3,6 GB e incluye varios archivos GGUF de distintos tamanos, etiqueta `<think>` manejada segun la model card del modelo base, e idiomas declarados en ingles y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; el repositorio solo distribuye pesos cuantizados GGUF) |
| Parametros totales | 1.881.825.088 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto por tensor; etiquetas nominales IQ3_S o IQ4_XS (cada archivo mezcla varios tipos); variantes de 1024 MB, 932 MB, 860 MB y 768 MB |
| Idiomas soportados | en, vi (solo estos dos medidos; el autor indica que otros idiomas del modelo base pueden haber perdido mas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, compatible con endpoints) |

## Arquitectura y entrenamiento

El repositorio no reentrena el modelo: cuantiza los pesos de Qwen/Qwen3.5-2B. La arquitectura subyacente del modelo base no se detalla en la informacion proporcionada; los metadatos indican un modelo de texto de aproximadamente 1.881.825.088 parametros, sin la parte de vision (la model card indica "Text only, without the vision part").

El proceso de cuantizacion emplea llama.cpp b13846. Primero se genera una matriz de importancia con 250 000 tokens de Wikipedia en ingles y vietnamita; despues se mide el efecto de cada tensor con `llama-imatrix --dkl-probe` y se cuantiza con `llama-quantize --target-size --target-scoring measured`, de modo que cada tensor recibe una precision distinta segun su impacto medido. Los pesos son byte a byte los medidos; solo se modifico despues la cabecera (etiqueta de tipo y autor), con hashes SHA-256 documentados en `files.json`. El objetivo declarado era perder como maximo 1 punto frente al 4-bit habitual con un 20% menos de tamano; el archivo de 1024 MB no lo cumplio (vietnamita +0,15 puntos, ingles -1,18, con incertidumbre de 2 a 3 puntos). No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y vietnamita.
- Lectura y comprension de documentos largos (tarea de busqueda de hechos evaluada).
- Traduccion (evaluada como una de las cuatro tareas).
- Function calling / tool calling (evaluado como una de las cuatro tareas).
- Uso en llama.cpp, llama-server y Ollama mediante los comandos documentados.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incluye capacidades de vision: los pesos son solo de texto.
- No se detallan capacidades de razonamiento multi-paso, matemáticas o codigo en la informacion disponible.

## Casos de uso

- Despliegue en equipos con RAM limitada: con 945 MB de pico en CPU (archivo 768 MB) o 1040 MB (860 MB), el modelo puede ejecutarse en portatiles antiguos o mini-PC sin GPU dedicada.
- Asistente conversacional local en ingles y vietnamita: el modelo mantiene conversaciones de texto y puede servirse via Ollama con un unico comando, adecuado para aplicaciones de escritorio o prototipos sin conexion.
- Function calling en agentes ligeros: la evaluacion incluye function calling, por lo que puede integrarse en pipelines de automatizacion donde el coste de inferencia deba ser minimo y la precision en llamadas a herramientas sea aceptable.
- Busqueda de hechos en documentos largos: la tarea de "finding a fact in a long document" esta medida; util para resumenes o Q&A sobre corpus pequenos en entornos con poca memoria.
- Traduccion ingles-vietnamita en produccion de bajo coste: con 74,1 puntos en vietnamita en el archivo de 1024 MB, es una opcion para traduccion automatica de bajo presupuesto en esos dos idiomas.
- Evaluacion de metodologias de cuantizacion: investigadores que comparen imatrix con efecto medido por tensor frente a cuantizacion uniforme pueden usar los archivos y el informe del repositorio como referencia reproducible.
- Servidor de inferencia en contenedores con limites estrictos de memoria: llama-server con los archivos de 1024 MB o 860 MB permite fijar un limite de RAM conocido (1491 MB o 1040 MB de pico medido con 4 hilos y texto corto).

## Benchmarks y rendimiento

Resultados medidos por el autor en cuatro tareas (media de lectura, traduccion, function calling y busqueda de hechos; escala 0-100) y memoria pico en CPU con 4 hilos y texto corto:

| Archivo | Tamano | Memoria pico CPU | Cuatro tareas, vietnamita | Cuatro tareas, ingles |
|---|---|---|---|---|
| Qwen3.5-2B-Noospress-1024MB.gguf | 1024 MB | 1491 MB | 74,1 | 81,3 |
| Qwen3.5-2B-Noospress-932MB.gguf | 932 MB | 1400 MB | 64,2 | 73,9 |
| Qwen3.5-2B-Noospress-860MB.gguf | 860 MB | 1040 MB | 65,2 | 73,7 |
| Qwen3.5-2B-Noospress-768MB.gguf | 768 MB | 945 MB | 57,6 | 65,5 |
| Q4_K_M de Unsloth (referencia) | 1281 MB | 1971 MB | 73,9 | 82,5 |
| Original BF16 | 3776 MB | no disponible | 75,1 | 83,9 |

Datos adicionales de la model card: la lectura en vietnamita cae de 71,7 (4-bit habitual) a 69,2 con 1024 MB y a 46,6 con 768 MB (el azar se situa en 25). En CPU, estos archivos escriben entre un 21% y un 46% mas lento que el 4-bit habitual. Todos los resultados individuales, la regla de evaluacion fijada antes de medir y el informe completo estan en el repositorio de GitHub del proyecto.

## Requisitos de hardware

- Memoria pico en CPU: 1491 MB (1024 MB), 1400 MB (932 MB), 1040 MB (860 MB) y 945 MB (768 MB), medido con 4 hilos y texto corto; contextos mas largos requieren mas memoria.
- VRAM estimada en GPU: no disponible de forma explicita; como referencia, el 4-bit Q4_K_M de Unsloth consume 1971 MB de pico en CPU y el BF16 original pesa 3776 MB.
- Tarjetas recomendadas: no disponibles; los archivos estan pensados para CPU y equipos con muy poca memoria, y caben sin problema en cualquier GPU consumer actual con 4 GB o mas de VRAM.
- Despliegue: Ollama (`ollama run hf.co/noosforge/Qwen3.5-2B-Noospress-GGUF:Qwen3.5-2B-Noospress-1024MB.gguf`) y llama.cpp (`llama-server -hf noosforge/Qwen3.5-2B-Noospress-GGUF --hf-file Qwen3.5-2B-Noospress-1024MB.gguf`); al ser GGUF, tambien es compatible con el resto de herramientas de llama.cpp.
- Rendimiento: en CPU, la velocidad de escritura es un 21%-46% inferior a la del 4-bit habitual; el autor recomienda usar 4-bit si hay memoria suficiente porque tambien es mas rapido. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano del archivo | Cuatro tareas (vi / en) | Memoria pico CPU | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-2B-Noospress-1024MB (este) | 1.881.825.088 | 1024 MB | 74,1 / 81,3 | 1491 MB | apache-2.0 |
| Qwen3.5-2B-Noospress-860MB (este) | 1.881.825.088 | 860 MB | 65,2 / 73,7 | 1040 MB | apache-2.0 |
| Qwen3.5-2B Q4_K_M de Unsloth | 1.881.825.088 | 1281 MB | 73,9 / 82,5 | 1971 MB | apache-2.0 |
| Qwen3.5-2B original BF16 | 1.881.825.088 | 3776 MB | 75,1 / 83,9 | no disponible | apache-2.0 |
| unsloth/Qwen3.5-2B-GGUF (tamanos equivalentes, 2 de marzo de 2026) | 1.881.825.088 | equivalente | el autor indica que los archivos Noospress son mas cercanos al original en ambos idiomas | no disponible | apache-2.0 |

La informacion no proporciona datos de benchmarks detallados (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos de 2B fuera de la familia Qwen3.5-2B.

## Limitaciones y advertencias

- Solo se han medido ingles y vietnamita; el resto de idiomas del modelo base puede haber perdido mas calidad.
- Con 2.000 millones de parametros, el modelo afirma hechos erroneos con seguridad (alucinacion), segun advierte el propio autor.
- El archivo de 1024 MB no cumplio el objetivo declarado de perder como maximo 1 punto frente al 4-bit habitual en ingles (-1,18 puntos, con incertidumbre de 2 a 3 puntos).
- El archivo de 768 MB presenta una perdida grande: 57,6 en vietnamita y 65,5 en ingles, con lectura en vietnamita de 46,6 frente a 71,7 del 4-bit.
- Los archivos son un 21%-46% mas lentos escribiendo en CPU que el 4-bit habitual; si hay memoria, el autor recomienda el 4-bit.
- La memoria pico indicada corresponde a texto corto con 4 hilos; contextos largos requieren mas RAM.
- Las etiquetas "IQ3_S" o "IQ4_XS" de los archivos solo indican el tipo mas frecuente; cada archivo mezcla varios tipos de cuantizacion.
- Version experimental 0.1.0 del proyecto Noospress; el autor no garantiza soporte a largo plazo.
- La licencia apache-2.0 permite uso comercial, pero deben cumplirse los terminos del modelo base Qwen/Qwen3.5-2B y la atribucion correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/noosforge/Qwen3.5-2B-Noospress-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Repositorio Noospress: https://github.com/Noosforge-Laboratory/noospress
- Informe de resultados: https://github.com/Noosforge-Laboratory/noospress/blob/main/results/REPORT.md
- README en vietnamita: https://github.com/Noosforge-Laboratory/noospress/blob/main/README.vi.md
