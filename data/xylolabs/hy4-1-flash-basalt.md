# Xylolabs/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es un empaquetado en cuantizacion NVFP4 de Hy4.1-flash, el modelo multimodal de la familia Hunyuan de Tencent, realizado por Xylolabs para su runtime Basalt. El original es un modelo de 220B parametros totales (de los cuales 64B corresponden a tablas Engram) con solo 12B parametros activos por token, lo que lo situa en la categoria de MoE de bajo coste con ventana de contexto de hasta 1M tokens. Acepta de forma nativa texto e imagen y genera texto.

El pack de Xylolabs ocupa 157,0 GB e incluye vision y el drafter DFly2.1 para decodificacion especulativa. Su interes tecnico esta en la fidelidad respecto a los pesos BF16 originales: la model card reporta un KL medio de 0,0295 frente a 0,0330 de los otros tres packs NVFP4 publicados, con un Top-1 del 95,43 %. Es una pieza relevante ahora porque permite ejecutar un modelo multimodal de 220B con solo 157 GB de disco y, segun el autor, cargas en 37 segundos y entre 23 y 80 tok/s en una DGX Spark.

El modelo no tiene descargas ni apenas difusion en el momento de redactar esta ficha (0 descargas, 0 likes), y su licencia es la Tencent Hy License 1.0, no una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de 42 capas: 1 capa densa de feed-forward y 41 capas MoE, con iHC (identity Hyper-Connections) |
| Parametros totales | 220B (incluye 64B de parametros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo original; la configuracion de ejemplo de Basalt usa max-context 4096 |
| Tipos de cuantizacion | NVFP4 (este pack); otros packs publicados en GGUF, INT4, MLX, EXL3, Sushi y Strata |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other", nombre tencent-hy-license) |
| Formato de pesos | Archivo .basalt (`Hy4.1-flash-NVFP4.basalt`); el original en safetensors/BF16 |
| Tamano del pack | 157,0 GB (156,96 GB) |
| Modalidad | Image-text-to-text (texto e imagen de entrada, texto de salida) |
| Libreria / runtime | Basalt 0.11.0 (build con CUDA 13 en Linux); la model card de Tencent menciona vLLM, SGLang y Transformers para el original |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 42 capas: una capa densa de feed-forward seguida de 41 capas MoE, con identity Hyper-Connections (iHC) para el intercambio de informacion entre capas. El modelo combina 220B parametros totales con 12B activos por token, de modo que el coste de inferencia se acerca al de un modelo de 12B mientras la capacidad almacenada corresponde a 220B. Parte de esos 220B son parametros Engram (64B), tablas que el runtime de Basalt puede leer directamente desde disco mediante la opcion `--ple-io direct`.

El autor del pack no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO o SFT), por lo que esos datos estan no disponibles en la informacion proporcionada. Lo que si documenta la model card de Tencent es la existencia de un drafter DFly2.1 para decodificacion especulativa, disponible en el repo de Hugging Face y activable/inactivable en Basalt mediante `--spec 8` / `--spec 0`. La cuantizacion NVFP4 persigue reducir el tamano frente a BF16 manteniendo la distribucion de salida del original, medida mediante divergencia KL frente a los pesos BF16 de Tencent en cuatro conjuntos (propias respuestas, WikiText-2, held-out y thinking).

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagen y texto como entrada y devuelve texto.
- Conocimiento general y trabajo de conocimiento cotidiano (segun las "Key Improvements" del modelo base).
- Desarrollo frontend, segun la model card de Tencent.
- Computer use (uso de ordenador), segun la model card de Tencent.
- Ventana de contexto de hasta 1M tokens en el modelo original, lo que habilita tareas de contexto muy largo.
- Decodificacion especulativa mediante el drafter DFly2.1 incluido en el pack.
- El modelo base publica soporte de despliegue con vLLM y SGLang, ademas de la libreria Transformers.
- No disponible: soporte explicito de tool calling o function calling, modo thinking detallado, audio o video, en la informacion proporcionada. La tabla de fidelidad menciona una metrica "Thinking KL", lo que sugiere un modo de razonamiento, pero sin mas detalles.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: la ventana de hasta 1M tokens del modelo base permite procesar informes extensos con graficos y tablas sin trocear el contenido, algo util para equipos de auditoria o legal.
- Revision de interfaces y maquetacion: dado su foco en desarrollo frontend, puede recibir capturas de pantalla de una UI y generar codigo HTML/CSS o descripciones de los cambios necesarios para el ciclo de diseno a implementacion.
- Automatizacion de tareas de escritorio (computer use): el modelo base declara capacidades de uso de ordenador, por lo que encaja en pipelines de agentes que interpretan pantallas y deciden acciones sobre aplicaciones.
- Asistencia en conocimiento cotidiano de empresa: la model card destaca mejoras en trabajo de conocimiento, lo que lo hace candidato a asistentes internos que responden consultas sobre documentacion, aunque requiere revisar la licencia antes de un despliegue comercial.
- Evaluacion de cuantizaciones para investigacion: este pack sirve como referencia cuantizada de bajo tamano (157 GB frente a BF16) para equipos que comparan perdida de calidad mediante KL y Top-1 en tareas multimodales.
- Despliegue en hardware de borde de altas prestaciones: en una DGX Spark el pack carga en 37 segundos y genera entre 23 y 80 tok/s, lo que permite prototipos locales de un modelo de 220B silo para pruebas internas.
- Generacion con contexto medio en inferencia con decodificacion especulativa: la configuracion de ejemplo (`--spec 8 --suffix-draft 0`) con 4096 tokens de contexto sirve para medir el efecto del drafter DFly2.1 en latencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card de este pack publica, en cambio, una evaluacion de fidelidad de cuantizacion frente a los pesos BF16 de Tencent (KL menor es mejor; Top-1 es la frecuencia con la que ambos eligen el mismo token):

| Pack | Tamano | KL respuestas propias | KL WikiText-2 | KL held-out | KL thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (este) | 156,96 GB | 0,0217 | 0,0386 | 0,0369 | 0,0209 | 95,43 % |
| Provider NVFP4 | 157,05 GB | 0,0253 | 0,0418 | 0,0406 | 0,0242 | 95,14 % |
| jabbatheduck NVFP4 | 158,76 GB | 0,0253 | 0,0418 | 0,0406 | 0,0242 | 95,14 % |
| jesdga NVFP4 | 158,76 GB | 0,0253 | 0,0418 | 0,0406 | 0,0242 | 95,14 % |

Segun el autor, el pack carga en 37 segundos en una DGX Spark y genera entre 23 y 80 tok/s segun el texto. No se detallan en la informacion proporcionada los parametros de batch ni el contexto empleados en esas mediciones.

## Requisitos de hardware

- Almacenamiento: disco SSD local con al menos 157 GB libres; con `--ple-io direct` el runtime lee las tablas Engram desde disco.
- VRAM: no disponible de forma explicita. El pack pesa 156,96 GB y el ejemplo de la model card arranca con `--max-context 4096 --max-running 1 --kv fp16`, lo que sugiere un despliegue con KV cache en fp16 y un unico request concurrente por GPU. El offload parcial de Engram a disco reduce la VRAM necesaria frente al total del pack.
- GPU recomendadas: no se especifican modelos concretos. El autor documenta una DGX Spark (sistema basado en GPU Grace-Blackwell de formato compacto) con 37 s de carga y 23-80 tok/s.
- GPU de consumo: no disponible. El tamano de 157 GB excede la memoria de cualquier GPU de consumo actual en un solo dispositivo, por lo que no cabe en una consumer GPU sin offload a disco.
- Opciones de despliegue: este pack requiere Basalt 0.11.0 (revision 18ccb20b) compilado con CUDA 13 en Linux; el modelo base de Tencent soporta vLLM, SGLang y Transformers, y otros packs del mismo modelo estan en GGUF, INT4, MLX, EXL3, Sushi y Strata.
- Latencia y throughput: 23 a 80 tok/s en DGX Spark segun el texto generado; no hay datos de latencia por token publicados.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Modalidad | Licencia | Tamano del pack | Fidelidad KL |
|---|---|---|---|---|---|---|
| Xylolabs/Hy4.1-flash-Basalt (este) | 220B totales / 12B activos | 1M (original); 4096 en ejemplo | Texto + imagen | Tencent Hy License 1.0 | 156,96 GB | 0,0217 (respuestas propias) |
| Provider/Hy4.1-flash-Basalt | 220B / 12B activos | Igual que el original | Texto + imagen | Tencent Hy License 1.0 | 157,05 GB | 0,0253 |
| jabbatheduck/Hy4.1-flash-Basalt | 220B / 12B activos | Igual que el original | Texto + imagen | Tencent Hy License 1.0 | 158,76 GB | 0,0253 |
| jesdga/Hy4.1-flash-Basalt | 220B / 12B activos | Igual que el original | Texto + imagen | Tencent Hy License 1.0 | 158,76 GB | 0,0253 |
| tencent/Hy4.1-flash (original BF16) | 220B / 12B activos | 1M | Texto + imagen | Tencent Hy License 1.0 | No disponible en la informacion proporcionada | Referencia (0) |

No hay datos publicados en la informacion disponible para comparar con modelos de otras familias (Qwen, Llama, DeepSeek, etc.) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos; ademas, el propio pack introduce una perdida de fidelidad frente a los BF16 originales (KL medio 0,0295 y Top-1 de 95,43 %), lo que anade un margen de error respecto al modelo sin cuantizar.
- Sesgos conocidos: no se documenta ningun analisis de sesgos en la informacion proporcionada.
- Idioma: no se detalla la lista de idiomas soportados; la existencia de una version en chino del README sugiere cobertura de chino e ingles, pero no se confirma.
- Restriccion de licencia: la Tencent Hy License, Version 1.0, es una licencia "other" con condiciones adicionales; es necesario revisar el texto de LICENSE y NOTICE antes de cualquier uso comercial.
- Contexto: la ventana de 1M tokens corresponde al modelo base; la configuracion de ejemplo de este pack arranca con 4096 tokens, y no se documenta el contexto maximo real alcanzable con NVFP4 en Basalt.
- Concurrencia: el ejemplo usa `--max-running 1`, indicativo de que el despliegue documentado es de un unico request simultaneo.
- Dependencia de runtime: este pack solo funciona con Basalt (revision concreta 18ccb20b y CUDA 13 en Linux), no con vLLM, SGLang ni llama.cpp. El proyecto no documenta en la model card un plan de soporte a largo plazo para esa revision.
- Madurez: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por terceros.
- `--ple-io direct` obliga a tener las tablas Engram en disco local y puede introducir latencia de E/S no cuantificada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Repositorio Basalt: https://github.com/jesdga95/basalt/tree/18ccb20b15aafc8097c5c0e981a1941edbadda6c
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Lista de packs de Hy4.1-flash: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Pack de Provider: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Pack de jabbatheduck: https://huggingface.co/jabbatheduck/Hy4.1-Flash-Basalt
- Pack de jesdga: https://huggingface.co/jesdga/Hy4.1-flash-Basalt
- Web oficial de Tencent Hy: https://hy.tencent.ai/research/hy4-flash
- GitHub de Tencent Hunyuan Hy4.1-flash: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt/blob/main/NOTICE
- Benchmarks del pack: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt/blob/main/BENCHMARKS.md
- Grafico de fidelidad: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt/resolve/main/accuracy-mean-kl-dark.png
