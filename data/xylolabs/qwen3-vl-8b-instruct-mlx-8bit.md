# Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo original es un modelo vision-lenguaje de 8.000 millones de parametros orientado a tareas de image-text-to-text en modo conversacional (instrucciones), y esta version cuantizada reduce el peso del repositorio a 8,7 GB manteniendo, segun la model card, una divergencia KL media de 0,0018 frente a la referencia en BF16 y una concordancia top-1 del 98,0 % en WikiText-2.

La relevancia de esta variante es practica: permite ejecutar un modelo multimodal de 8B en Macs con memoria unificada de 16 GB o superior mediante la libreria `mlx` y `mlx-lm`, con ventanas de contexto de 8K en equipos de 16 GB y de 32K en configuraciones de 24 GB o mas. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la cuantizacion introduce una perdida de calidad medible que conviene tener en cuenta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 8B (segun el nombre del modelo base Qwen3-VL-8B-Instruct); recuento sin verificar |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8K en equipos de 16 GB de memoria unificada; 32K en equipos de 24 GB o mas (segun la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 6, 4 y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`, cuantizacion de 8 bits) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 8 bits del checkpoint `Qwen/Qwen3-VL-8B-Instruct` (revision `0c351dd0`), realizada con el stack de MLX de Apple para ejecucion nativa en Apple Silicon. La model card no documenta el proceso de cuantizacion en detalle (calibracion, granularidad de grupos, tratamiento de capas de vision frente a capas de lenguaje), por lo que esos datos no estan disponibles.

La evaluacion de calidad se realiza comparando contra la referencia en BF16 mediante divergencia KL media y concordancia top-1 en tres conjuntos: WikiText-2, datos de chat y prosa reservada (held-out). Para la variante de 8 bits los valores son KL de 0,001815 y top-1 del 98,00 % en WikiText-2; KL de 0,001494 y top-1 del 98,39 % en chat; y KL de 0,001720 y top-1 del 98,16 % en held-out. El autor publica ademas variantes de 6, 4 y 3 bits con sus metricas correspondientes, lo que permite elegir el compromiso entre memoria y fidelidad.

## Capacidades

- Generacion de texto conversacional con instrucciones (variante Instruct del modelo base).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`): descripcion de imagenes, respuesta a preguntas visuales y conversaciones multimodales.
- Razonamiento multimodal de un solo turno o multiturno dentro de la ventana de contexto disponible (8K o 32K segun hardware).
- Capacidades de codigo, matematicas y tool calling heredadas del modelo base Qwen3-VL-8B-Instruct, aunque la model card de esta cuantizacion no las detalla explicitamente.
- Ejecucion local en Apple Silicon mediante `mlx` y `mlx-lm`, sin dependencia de GPU NVIDIA ni de servicios en la nube.
- No se documentan en la informacion disponible capacidades de audio, modo thinking explicito ni soporte de agentes multi-paso mas alla de lo heredado del modelo base.

## Casos de uso

- Asistente visual local en macOS: integrar el modelo en una aplicacion de escritorio para describir capturas de pantalla, diagramas o fotos sin enviar datos a la nube, aprovechando la ejecucion nativa con MLX en Macs de 16 GB o mas.
- Accesibilidad: generar descripciones alternativas de imagenes en un flujo de publicacion o gestion de contenidos, con la ventaja de que el procesamiento ocurre en el propio equipo del usuario.
- Analisis de documentos con imagenes: extraer informacion de capturas, graficos o formularios escaneados en una conversacion multiturno dentro de la ventana de 32K en equipos de 24 GB o superiores.
- Prototipado de aplicaciones multimodales: validar prompts y flujos de image-text-to-text en local antes de desplegar en infraestructura con GPU, usando la variante de 8 bits como aproximacion fiel al BF16 (98 % de concordancia top-1).
- Educacion y soporte tecnico con imagenes: responder preguntas sobre fotografias de productos, errores de pantalla o diagramas tecnicos en un chat conversacional.
- Investigacion en eficiencia de cuantizacion: el autor publica metricas KL y top-1 para 8, 6, 4 y 3 bits, lo que convierte este repositorio en un punto de referencia para estudiar el impacto de la cuantizacion en modelos multimodales.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local con MLX, es adecuado para organizaciones que no pueden enviar imagenes a APIs externas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente a la referencia en BF16:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,001815 | 98,00 % | 0,001494 | 98,39 % | 0,001720 | 98,16 % | - |
| Xylolabs MLX 6-bit | 7,086 | 0,002354 | 97,72 % | 0,002118 | 97,98 % | 0,001506 | 98,06 % | 7/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,024397 | 93,12 % | 0,023631 | 93,02 % | 0,019273 | 93,75 % | - |
| Xylolabs MLX 3-bit | 4,315 | 0,085923 | 88,31 % | 0,075547 | 88,67 % | 0,065867 | 88,39 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, vision) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el repositorio ocupa 8,7 GB en disco; la model card indica que la variante de 8 bits cabe en equipos con 16 GB de memoria unificada (MacBook Air, Mac mini) con contexto de 8K, y en equipos de 24 GB o mas (MacBook Pro, Mac mini, Mac Studio) con contexto de 32K.
- GPU recomendadas: exclusivamente Apple Silicon (serie M). No es compatible con GPU NVIDIA o AMD mediante el formato MLX.
- Equipos consumer compatibles: MacBook Air y Mac mini de 16 GB; MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra de 24 GB a 256 GB.
- Opciones de despliegue: `mlx` y `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit --prompt "Hello"`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (BF16) | 8B | No disponible | Safetensors | Apache 2.0 | Hugging Face |
| Xylolabs MLX 8-bit (este) | 8B | 8K / 32K segun hardware | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 8B | No disponible | MLX 6-bit | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 8B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |

Frente al modelo base en BF16, esta variante reduce el tamano a 8,7 GB (frente a un BF16 de aproximadamente 16 GB para 8B) con una concordancia top-1 del 98 % en las tres metricas evaluadas. Frente a las variantes de 4 y 3 bits del mismo autor, la de 8 bits ofrece una fidelidad claramente superior (98 % frente a 93 % y 88 % de top-1) a cambio de casi el doble de memoria, por lo que es la opcion recomendada cuando el equipo dispone de 16 GB o mas. No se dispone de datos comparativos con modelos multimodales de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia medible frente al BF16 (KL media de 0,0018 en WikiText-2); aunque pequena, puede acumularse en tareas sensibles a la precision.
- El modelo solo se ejecuta en Apple Silicon mediante MLX; no es desplegable en infraestructura con GPU NVIDIA sin reconvertir los pesos.
- La ventana de contexto efectiva depende del hardware: 8K en equipos de 16 GB y 32K en equipos de 24 GB o mas, segun la model card.
- No se documentan los idiomas soportados ni sesgos conocidos en la informacion disponible.
- El recuento de parametros de 8B procede del nombre del modelo base y no ha sido verificado; el tamano real de los pesos es de 8,7 GB en disco.
- La model card no detalla el proceso de cuantizacion ni si las capas de vision reciben el mismo tratamiento que las de lenguaje, lo que puede afectar al rendimiento en tareas visuales.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct antes de un uso comercial en produccion.
- El modelo puede alucinar contenido, especialmente en tareas visuales con imagenes ambiguas o de baja calidad; se recomienda validacion humana en flujos criticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
