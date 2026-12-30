# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen

Sico-GUI-2B-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs el 5 de diciembre de 2026. El modelo base es un agente GUI para Android desarrollado por Microsoft Sico, disenado para operar un telefono a partir de capturas de pantalla y emitir acciones estructuradas (tap, type, scroll, navigate, answer) hasta completar una tarea de extremo a extremo.

La relevancia de esta version reside en el despliegue local en hardware Apple Silicon: reduce el peso a 1,75 GB (frente a los 1,88 GB de la variante de 4 bits y los 2,66 GB de la de 8 bits) manteniendo el codificador de vision en BF16, lo que permite ejecutar un agente GUI multimodal de 2B con 262.144 tokens de contexto en portatiles y equipos de sobremesa con GPU integrada.

El modelo deriva de Qwen3.5-2B mediante siete rondas de co-evolucion datos-modelo, una metodologia en la que las interacciones del agente alimentan la siguiente iteracion del conjunto de entrenamiento. La cuantizacion se realizo con OBS (optimizacion basada en el error de reconstruccion por capa) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), cuantizado desde Qwen3.5-2B |
| Parametros totales | 2B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (OBS, metodo de calibracion del cuantizador); codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX (mlx-lm / mlx-vlm) |
| Tamano del repositorio | 1,8 GB (pesos cuantizados: 1,75 GB) |
| Fecha de creacion | 5 de diciembre de 2026 |
| Ultima actualizacion | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM decoder-only multimodal que toma como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Fue afinado desde Qwen/Qwen3.5-2B a lo largo de siete rondas de co-evolucion datos-modelo ejecutadas entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 (3,2 dias de computo total).

La cuantizacion de Xylolabs aplica OBS a los pesos de texto, manteniendo el codificador de vision en BF16. Segun la model card, la evaluacion se realizo en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y midiendo la divergencia KL frente al modelo BF16 en tres conjuntos: WikiText-2, chat en texto plano (sin plantilla de chat) y texto retenido. Para 3 bits: KL de 0,135475 en WikiText-2 con coincidencia top-1 del 81,45 %, KL de 0,194375 en chat en texto plano y KL de 0,135396 en texto retenido con top-1 del 81,19 %. La model card registra una correccion el 22 de diciembre de 2026 de los nombres de tensores de vision en `model-00001-of-00001.safetensors`, por lo que conviene volver a descargar copias anteriores a esa fecha.

## Capacidades

- Generacion de texto multimodal: procesa captures de pantalla junto con texto de instruccion y devuelve razonamiento, resumen de paso y accion estructurada.
- Agente GUI para Android: emite acciones tap, type, scroll, navigate y answer en formato JSON etiquetado en XML.
- Razonamiento multi-paso: mantiene un historial de resumenes de pasos previos como entrada para continuar tareas largas.
- Soporte de tool calling / function calling mediante el bloque de accion estructurado.
- Contexto de 262.144 tokens, suficiente para cadenas de interaccion prolongadas con multiples capturas.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).
- Capacidad especial: entrada de imagen (captura de pantalla) con codificador de vision conservado en BF16.

## Casos de uso

- Automatizacion de pruebas end-to-end de aplicaciones Android: el modelo puede recibir la captura de cada estado de pantalla y emitir la siguiente accion dentro de un bucle de exploracion, sustituyendo scripts de UI basados en selectores fragiles.
- Agentes de accesibilidad para usuarios con movilidad reducida: traduce una instruccion en lenguaje natural en la secuencia de toques y escrituras necesaria, con 262.144 tokens de contexto para mantener el estado de la tarea.
- Asistentes de atencion al cliente dentro de la app: el modelo observa la pantalla del usuario, localiza el flujo correcto y ejecuta las acciones de navegacion hasta resolver la consulta.
- Generacion de datos sinteticos de interaccion: registrando pares (captura, accion) de las trazas del agente puede alimentar rondas adicionales de co-evolucion datos-modelo sobre el modelo base.
- Evaluacion de interfaz y deteccion de fricciones: el modelo puede recorrer un flujo de onboarding y registrar donde se bloquea o interpreta mal los elementos de pantalla.
- Despliegue en portatil Apple Silicon para demonstraciones offline: con 1,75 GB de pesos y MLX, el agente se ejecuta en un Mac sin GPU dedicada, adecuado para pruebas de concepto y laboratorios.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al modelo BF16, segun la model card (des-cuantizacion a PyTorch, medida en NVIDIA H200):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Retenido KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

No se han publicado resultados de benchmarks de tareas GUI (por ejemplo, tasa de exito en AndroidWorld) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 1,75 GB de pesos en 3 bits mas la cache KV para 262.144 tokens de contexto; el codificador de vision se mantiene en BF16 y anade huella aparte.
- Plataforma objetivo: Apple Silicon (serie M1, M2, M3, M4) con MLX; los pesos son ficheros MLX con safetensors y no se pueden cargar directamente en CUDA.
- Cabe en GPU de consumo Apple con memoria unificada de 8 GB o superior; para contexto completo de 262.144 tokens se requiere mas memoria por la cache KV.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (Neywa-Labs/mlx-vlm). No se distribuyen pesos GGUF ni formatos para vLLM o TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Observaciones |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-3bit | 2B | 262.144 | MLX safetensors, 3 bits | MIT | KL 0,135475 en WikiText-2, top-1 81,45 % |
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX safetensors, 4 bits | MIT | 1,88 GB, top-1 88,77 % |
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | MLX safetensors, 6 bits | MIT | 2,19 GB, top-1 95,31 % |
| microsoft/Sico-GUI-2B | 2B | 262.144 | PyTorch / safetensors (BF16) | MIT | Modelo base original, referencia de calidad |

## Limitaciones y advertencias

- El 3-bit introduce una perdida medible frente al BF16: top-1 del 81,45 % frente al 97,77 % del 8-bit; para tareas criticas conviene evaluar la variante de 4 o 6 bits.
- La cuantizacion esta optimizada para MLX (Apple Silicon). En CUDA requiere des-cuantizar a PyTorch, como hizo el propio autor para medir la precision, con la perdida de rendimiento que ello implica.
- Es un modelo especifico de GUI Android; no esta orientado a generacion de texto general ni a codigo.
- Riesgo de alucinacion de acciones: un tap sobre un elemento inexistente o una escritura en un campo erroneo puede tener consecuencias en un telefono real; se recomienda supervision y entornos aislados.
- El contexto de 262.144 tokens es el del modelo base; no hay datos de rendimiento en el limite ni de estabilidad de las acciones en cadenas largas.
- Idiomas soportados no disponibles; la model card del modelo base esta orientada a tareas de usuario en texto sin detallar cobertura linguistica.
- Se corrigio un defecto en los nombres de tensores de vision el 22 de diciembre de 2026: descargas anteriores a esa fecha son defectuosas.
- Licencia MIT: permite uso comercial, pero el modelo base es propiedad de Microsoft y conviene revisar los avisos de notificacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-3bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de co-evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B, https://huggingface.co/microsoft/Sico-GUI-4B, https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.5-2B
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
