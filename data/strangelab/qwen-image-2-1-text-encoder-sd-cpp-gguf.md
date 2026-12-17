# strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF

## Resumen

Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF es una version recortada y cuantizada del codificador de texto Qwen3-VL-8B-Instruct, publicada por el usuario strangelab para su uso como prompt encoder en el motor stable-diffusion.cpp (sd.cpp). No es un modelo generativo autonomo: actua como el componente que convierte el prompt textual en embeddings que alimentan al denoiser de Qwen Image 2.1 Turbo. El paquete elimina las cabezas de salida de vocabulario y la plantilla de chat embebida, conservando los 398 tensores restantes con sus bytes originales.

El modelo base es Qwen/Qwen3-VL-8B-Instruct-GGUF, con 7.568.405.504 parametros (aproximadamente 7,57 mil millones). El archivo publicado esta en cuantizacion Q4_K_M y pesa 4,52 GB, frente a los 5,03 GB del Q4_K_M original de Qwen, lo que supone un ahorro de descarga del 10,2 % en el encoder y del 5,2 % en el conjunto (denoiser + VAE). Su relevancia es practica: permite reducir el peso de descarga de un pipeline de generacion de imagenes en local sin alterar los pixeles producidos en las pruebas realizadas.

La ficha describe un artefacto especializado para text-to-image, no un asistente conversacional. Cualquier instruccion de chat o de despliegue como servidor LLM es inaplicable a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-VL-8B-Instruct, recortada como encoder de texto) |
| Parametros totales | 7.568.405.504 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo: Qwen-Image-2.1-Encoder-Only-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El artefacto parte de Qwen3-VL-8B-Instruct, un modelo de la familia Qwen3-VL de 8 mil millones de parametros con capacidad de vision-lenguaje, y lo reempaqueta como codificador de prompt para Qwen Image 2.1. El proceso de adaptacion consiste en eliminar las cabezas de salida de vocabulario y la plantilla de chat embebida, manteniendo intactos los 398 tensores restantes. El resultado es un GGUF Q4_K_M de 4,52 GB que se carga con la opcion `--llm` de sd-cli.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La model card no documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del recorte de pesos y la cuantizacion Q4_K_M. El autor advierte que la reduccion de tamano no implica necesariamente una reduccion de memoria en tiempo de ejecucion, ya que la aplicacion ya omite los pesos no utilizados.

## Capacidades

- Codificacion de prompts de texto para generacion de imagenes con Qwen Image 2.1 Turbo en stable-diffusion.cpp.
- Soporte de prompts en ingles y chino (idiomas declarados: en, zh).
- Integracion con sd-cli mediante el flag `--llm`.
- Compatibilidad con el flujo de muestreo de Qwen Image 2.1 Turbo (schedule de 8 pasos, Euler, cfg-scale 1.0 en el ejemplo de la model card).
- No es un modelo de chat: no genera texto ni sirve como asistente conversacional.
- No se ha probado con imagenes de referencia, edicion ni otros runtimes distintos de sd.cpp.
- El CLI puede avisar de que la vision esta desactivada; los prompts de texto funcionan sin proyector de vision.

## Casos de uso

- Generacion de imagenes local en macOS con Metal: usar el encoder junto al denoiser Q4_K_M de Qwen Image 2.1 Turbo y el VAE BF16 para producir imagenes de 512 x 512 con el schedule de 8 pasos, reduciendo la descarga total a 9,39 GB.
- Pipelines de text-to-image en entornos con ancho de banda limitado: el ahorro de 510,5 MB en la descarga del encoder y del 5,2 % en el conjunto facilita distribuir el modelo en maquinas con almacenamiento o red restringidos.
- Reproduccion de resultados de referencia: el encoder produce pixeles identicos (diferencia maxima de canal RGB de 0 sobre 255) a los del Q4_K_M original de Qwen en los tres prompts de prueba, lo que permite validar pipelines existentes sin cambiar el encoder.
- Despliegue en Apple Silicon (M4 Metal): el ejemplo de la model card usa `--offload-to-cpu`, `--rng cpu` y 4 hilos, configuracion adecuada para equipos consumer con memoria unificada.
- Evaluacion de cuantizaciones alternativas: el repo documenta que un encoder Q3_K_M de 4,12 GB produjo pixeles distintos en el prompt del bol de limones, por lo que este Q4_K_M sirve como referencia de fidelidad frente a cuantizaciones mas agresivas.
- Integracion en flujos de trabajo de stable-diffusion.cpp: sustituir el encoder original de Qwen3-VL-8B-Instruct por este archivo en scripts de sd-cli sin modificar el resto del pipeline (denoiser y VAE).

## Benchmarks y rendimiento

Los datos declarados por el autor en el model-index miden acuerdo con el encoder original, no calidad de imagen. Se obtuvieron con tres prompts fijos (dos en ingles y uno en chino), 512 x 512, Qwen Image 2.1 Turbo, Apple M4 Metal y sd-cli 25168e5.

| Metrica | Valor |
|---|---|
| Encoder Q4_K_M original de Qwen (bytes) | 5.027.784.800 |
| Encoder only Q4_K_M (bytes) | 4.517.274.592 |
| Reduccion de descarga (bytes) | 510.510.208 |
| Reduccion de descarga del encoder (%) | 10,2 |
| Total con denoiser Q4_K_M y VAE BF16 (bytes) | 9.392.349.400 |
| Reduccion combinada (%) | 5,2 |
| Prompts de texto fijos (recuento) | 3 |
| Coincidencias RGB exactas con el Q4_K_M original (recuento) | 3 |
| Diferencia maxima absoluta de canal RGB (0 a 255) | 0 |

Detalle por prompt (diferencia maxima de canal, escala 0-255):

| Prompt | Semilla | Diferencia maxima de canal |
|---|---|---|
| Bol azul con limones | 173 | 0 |
| Libreria con letrero OPEN | 253 | 0 |
| Tetera y dos tazas (prompt en chino) | 311 | 0 |

El autor senala que un encoder Q3_K_M de 4,12 GB produjo pixeles distintos en el prompt del bol de limones. La comparacion mide acuerdo con el Q4_K_M de Qwen y no calidad de imagen; hardware o software distintos pueden producir pixeles diferentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El archivo del encoder pesa 4,52 GB en Q4_K_M; el conjunto completo (encoder + denoiser Q4_K_M + VAE BF16) ocupa 9,39 GB en disco.
- GPU recomendadas: no disponible. Las pruebas documentadas se realizaron en Apple M4 con backend Metal.
- Cabe en GPU consumer: no confirmado. El ejemplo de la model card usa `--offload-to-cpu` y `--rng cpu`, lo que sugiere ejecucion con descarga parcial a CPU en memoria unificada de Apple Silicon.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli, release master-1254-25168e5). No se ha probado con otros runtimes.
- Latencia y throughput: no disponibles. El ejemplo usa 4 hilos (`-t 4`), 8 pasos y schedule `qwen-image-2.1-turbo`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF (este) | 7.568.405.504 | no disponible | Q4_K_M (4,52 GB) | apache-2.0 | Hugging Face, repo propio |
| Qwen/Qwen3-VL-8B-Instruct-GGUF (original) | 7.568.405.504 | no disponible | Q4_K_M (5,03 GB) | apache-2.0 | Hugging Face, repo oficial de Qwen |
| Qwen3-VL-8B-Instruct Q3_K_M (unsloth) | 7.568.405.504 | no disponible | Q3_K_M (4,12 GB) | apache-2.0 | Hugging Face, repo de unsloth |

La diferencia principal frente al original de Qwen es el recorte de las cabezas de salida de vocabulario y la plantilla de chat, con un ahorro de 510,5 MB en la descarga. Frente al Q3_K_M de unsloth, este Q4_K_M reproduce pixeles identicos al original en las pruebas, mientras que el Q3_K_M mostro diferencias en el prompt del bol de limones.

## Limitaciones y advertencias

- Es un encoder de texto unicamente: no genera texto ni funciona como modelo de chat. Cualquier instruccion de chat u Ollama de la pagina debe ignorarse.
- No usar con `--llm` para otra cosa que no sea text-to-image; el autor lo restringe explicitamente a ese proposito.
- La evaluacion se limita a tres prompts, 512 x 512, Apple M4 Metal y sd-cli 25168e5; no se han probado imagenes de referencia, edicion ni otros runtimes.
- La comparacion mide acuerdo con el Q4_K_M original, no calidad de imagen; hardware o software distintos pueden producir pixeles diferentes.
- El ahorro de descarga no garantiza una reduccion de memoria ni de tiempo de ejecucion, ya que la aplicacion ya omite los pesos no utilizados.
- La reduccion de contexto y el comportamiento con prompts muy largos no estan documentados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica como modelo generativo, pero el encoder puede producir embeddings que reflejen sesgos del modelo base Qwen3-VL-8B-Instruct.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar el aviso NOTICE del repo por los cambios respecto al modelo base.
- El CLI puede avisar de que la vision esta desactivada; los prompts de texto funcionan sin proyector de vision, pero no se ha validado el uso con imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF
- Archivo del encoder: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF/blob/main/Qwen-Image-2.1-Encoder-Only-Q4_K_M.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Denoiser Qwen Image 2.1 Turbo (unsloth): https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF
- VAE BF16 (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Release de sd-cli probada: https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1254-25168e5
- Instrucciones de la app: https://github.com/leejet/stable-diffusion.cpp/blob/25168e5e7ed004ebe3de90a877b0b1bd98217a91/docs/models/qwen_image_2.1.md
- Prompts, hashes y ajustes del benchmark: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF/blob/main/benchmark.json
- Licencia: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF/blob/main/LICENSE
- Cambios respecto al original: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF/blob/main/NOTICE
