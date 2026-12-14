# pranavkarra/scorelens-olimpic-30b-lora

## Resumen

ScoreLens OLiMPiC 30B LoRA es un adaptador PEFT (LoRA) entrenado sobre el modelo multimodal Muse Glimmer 30B de Meta. Su proposito concreto es el reconocimiento optico de musica (OMR): recibe una imagen recortada de un sistema de piano (las dos pautas, clave de sol y clave de fa) y devuelve Linearized MusicXML (LMX), una representacion textual que codifica voces, duraciones y sincronizacion temporal para reconstruir ambas pautas. Lo desarrolla Pranav Karra como parte del proyecto ScoreLens.

El adaptador se ha entrenado exclusivamente con imagenes sinteticas derivadas del corpus OLiMPiC (ICDAR 2024), en una unica ejecucion supervisada de un epoch sobre 7.500 sistemas de piano sinteticos, con 160 sistemas reservados para desarrollo. No carga pesos ni ejemplos del checkpoint anterior del mismo autor (sightread-glimmer-30b-lora), por lo que sus resultados deben considerarse independientes de aquel estudio.

Es relevante porque aborda una tarea de nicho con salida estructurada y verificable (MusicXML), donde el modelo base de 30B aporta capacidad de razonamiento visual sobre notacion musical. El adaptador ocupa solo 0,8 GB y 385 millones de parametros entrenables, lo que permite reproducir el ajuste sobre una unica GPU B200 y auditar el resultado con un scorer que compara altura, ataque y duracion tras fusionar ligaduras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (vision-connector + language model) Muse Glimmer 30B |
| Parametros totales | 385.253.376 parametros del adaptador en 734 tensores (el modelo base de 30B no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens de longitud maxima durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; cuantizaciones del base no especificadas) |
| Idiomas soportados | no disponible (la tarea es simbolica sobre notacion musical, no linguistica) |
| Licencia | Apache 2.0 (adaptador); sujeto a la licencia y politica de uso del modelo base |
| Formato de pesos | safetensors (PEFT/LoRA), configuracion PEFT que fija la revision del modelo base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 en BF16 aplicado sobre las atenciones del lenguaje, las proyecciones MLP y el conector de vision del modelo base Muse Glimmer 30B, con alpha 128 y dropout 0,05. El entrenamiento usa perdida solo sobre la completion (completion-only loss), longitud maxima de 4.096 tokens, un epoch, batch efectivo de 4 con 4 microbatches por actualizacion y schedule coseno con learning rate pico de 0,0001. Se ejecuto con la receta White Circle Halo 1.3.1 sin modificar, sobre una Modal B200 y semilla 42, produciendo el checkpoint final en el paso 469 sin seleccion basada en test.

Los datos son 7.500 sistemas de piano sinteticos generados a partir de OLiMPiC, con 160 sistemas de desarrollo reservados. La seleccion de datos y las transformaciones de imagen se publican con atribucion y procedencia bajo CC BY-SA 4.0, mientras que las transcripciones subyacentes de OpenScore Lieder son CC0. El adaptador no reutiliza pesos, escaneos de entrenamiento ni ejemplos GrandStaff del estudio original. La verificacion se realiza con un scorer que compara altura, ataque y duracion tras fusionar ligaduras, con decodificacion greedy hasta 1.536 tokens por sistema y tres demostraciones para el modelo base.

## Capacidades

- Reconocimiento optico de musica: convierte una imagen recortada de un sistema de piano en Linearized MusicXML con voces, duraciones y temporizacion.
- Reconstruccion de dos pautas simultaneas (clave de sol y clave de fa) en una sola pasada.
- Generacion de salida estructurada y verificable (LMX/MusicXML) apta para validacion automatica.
- Razonamiento visual sobre notacion musical (cabezas de nota, plicas, barras, alteraciones) heredado del modelo base multimodal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la tarea es simbolica.
- Modo thinking: la model card referencia la plantilla de esfuerzo de razonamiento de Halo Muse Glimmer, pero no detalla su comportamiento en este adaptador.

## Casos de uso

- Digitalizacion de partituras escaneadas: introducir recortes de sistemas de piano y obtener LMX para reconstruir ambas pautas, reduciendo la transcripcion manual en archivos historicos.
- Investigacion en OMR: usar el adaptador como linea base reproducible (semilla 42, paso 469) para comparar con otros modelos sobre el corpus OLiMPiC y su scorer de altura, ataque y duracion.
- Construccion de datasets musicales estructurados: convertir lotes de imagenes sinteticas en MusicXML para alimentar pipelines de edicion o analisis armonico.
- Verificacion de transcripciones: emplear el scorer incluido para detectar discrepancias de ritmo o compases repetidos antes de publicar una transcripcion.
- Prototipado de herramientas de lectura a primera vista: integrar el adaptador en entornos de practica musical que necesiten una representacion simbolica de lo que aparece en la imagen.
- Ajuste fino sobre dominio propio: partir de este LoRA y reentrenar con imagenes reales o de otros instrumentos, dado su tamano reducido (0,8 GB) y su receta publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe un procedimiento de evaluacion reproducible (scorer que compara altura, ataque y duracion tras fusionar ligaduras, decodificacion greedy hasta 1.536 tokens, tres demostraciones para el base) y el comando `SEED=42 bash sightread/reproduce.sh pranavkarra/scorelens-olimpic-30b-lora`, pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; requiere cargar el modelo base Muse Glimmer 30B (multimodal) ademas del adaptador de 0,8 GB.
- GPU recomendadas: el entrenamiento se realizo en una Modal B200; la verificacion se ejecuta en una B200 con la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.1`.
- Cabe en GPU de consumo: no disponible; un base de 30B en BF16 excede la VRAM tipica de GPU de consumo, aunque cuantizaciones del base no estan documentadas.
- Opciones de despliegue: PEFT sobre el modelo base mediante la libreria `peft`; integracion con vLLM, llama.cpp, Ollama o TGI no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreLens OLiMPiC 30B LoRA | 385 M (adaptador) sobre base 30B | 4.096 (entrenamiento) | OMR a LMX | Apache 2.0 | Hugging Face (repo 0,8 GB) |
| sightread-glimmer-30b-lora (mismo autor) | no disponible | no disponible | OMR a LMX | no disponible | Hugging Face; estudio separado, no reutilizado aqui |
| Modelo base Muse Glimmer 30B | 30B | no disponible | image-text-to-text general | ver licencia del base | Hugging Face (meta-models) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede leer mal el ritmo, repetir un compas o detenerse antes de tiempo; la propia model card recomienda verificar la transcripcion contra la partitura.
- Entrenado solo con imagenes sinteticas de OLiMPiC; el rendimiento sobre escaneos reales, manuscritos o instrumentos distintos del piano no esta documentado.
- No se han publicado cifras de benchmarks ni seleccion de checkpoint basada en test, por lo que no hay garantia cuantificada de calidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en la salida estructurada: posible generacion de compases o voces inexistentes; requiere validacion con el scorer.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso queda sujeto a la licencia y politica de uso del modelo base Muse Glimmer 30B; los datos derivados de OLiMPiC se publican bajo CC BY-SA 4.0.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Muse Glimmer 30B en la revision fijada por la configuracion PEFT.
- Verificar la integridad del tensor file mediante el SHA-256 indicado (`5ce3ac1fc6c71fd4667fb296b5df124c9e618d367ad1f85cb1d85c683e175fed`) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavkarra/scorelens-olimpic-30b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/pranavkarra/scorelens-olimpic-synthetic
- Modelo base Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Checkpoint anterior del autor: https://huggingface.co/pranavkarra/sightread-glimmer-30b-lora
- OLiMPiC (ICDAR 2024): https://github.com/ufal/olimpic-icdar24
- OpenScore Lieder: https://fourscoreandmore.org/openscore/
- Web del autor: https://pranavkarra.me/
- Licencia Creative Commons BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
