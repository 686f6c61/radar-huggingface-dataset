# strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF

## Resumen

Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF es una cuantizacion GGUF Q4_K_M del codificador de texto (text encoder) de Qwen Image 2.1, derivada del modelo base Qwen/Qwen3-VL-8B-Instruct-GGUF y publicada por el usuario strangelab. No es un modelo generativo de texto: es un componente de inferencia para pipelines de generacion de imagenes ejecutados con stable-diffusion.cpp (sd.cpp), concretamente para los modelos de difusion Qwen Image 2.1 Turbo e Ideogram 4.6 dev. Su proposito es sustituir al codificador Qwen Q4_K_M original (5,03 GB) por una version reducida de 4,52 GB que produce exactamente la misma salida en los casos de prueba publicados.

La reduccion se consigue eliminando las matrices de salida del vocabulario y la plantilla de chat embebida, conservando intactos los 398 tensores restantes. El modelo tiene 7.568.405.504 parametros totales y un repositorio de 9,0 GB. La ficha es relevante porque documenta un recorte de descarga del 10,2 % en el codificador (5,2 % en el pipeline completo de Qwen Image y 4,6 % en Ideogram 4.6) sin degradacion medible en la salida RGB de las pruebas declaradas.

Conviene subrayar que este artefacto no sirve para chat ni para generacion de texto: el autor lo indica explicitamente ("This encoder cannot generate text"). Su unico uso es alimentar el prompt encoder de sd-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-VL-8B-Instruct, usado como text encoder) |
| Parametros totales | 7.568.405.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo principal | 4.517.274.592 bytes (4,52 GB) |
| Tensores conservados | 398 |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct-GGUF (relacion: quantized) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M del codificador de texto de Qwen Image 2.1, que a su vez deriva de Qwen3-VL-8B-Instruct en formato GGUF. La arquitectura subyacente es un transformer de 8B parametros (7.568.405.504 en los metadatos del Hub) con capacidad de vision en su version original, aunque en este artefacto la rama de vision queda deshabilitada: el propio sd-cli puede emitir un aviso de "vision is disabled" y los prompts de texto funcionan sin ella.

La innovacion tecnica del artefacto no esta en el entrenamiento (no se ha reentrenado nada) sino en la poda selectiva de pesos: se eliminaron las matrices de salida del vocabulario y la plantilla de chat embebida, manteniendo los 398 tensores restantes con sus bytes originales. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a Qwen3-VL-8B-Instruct y no se detallan en la informacion proporcionada. Tampoco se documentan tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Codificacion de prompts de texto para modelos de difusion Qwen Image 2.1 Turbo e Ideogram 4.6 dev en sd.cpp.
- Compatibilidad con prompts en ingles y chino (idiomas declarados: en, zh).
- Inferencia en Apple M4 con backend Metal mediante sd-cli (version master-1254-25168e5 probada).
- Produccion de embeddings de prompt equivalentes bit a bit a los del Qwen Q4_K_M original en los casos de prueba declarados (diferencia maxima de canal RGB = 0).
- Soporte de edicion de imagen por referencia (image-to-image) en el flujo de Ideogram 4.6 con VAE FLUX.2 Klein BF16.
- NO soporta generacion de texto ni chat: el autor indica explicitamente que el encoder no puede generar texto y recomienda omitir comandos automaticos de chat u Ollama.
- La rama de vision queda deshabilitada en este artefacto; los prompts de texto funcionan sin ella.
- Tool calling, function calling y razonamiento multi-paso: no disponibles en este artefacto (no es un modelo conversacional).

## Casos de uso

- Generacion de imagenes con Qwen Image 2.1 Turbo en local: el encoder alimenta el pipeline de sd-cli junto con el denoiser Q4_K_M y el VAE BF16, reduciendo la descarga total de 9,90 GB a 9,39 GB sin cambiar la salida RGB en las tres pruebas declaradas.
- Generacion de imagenes con Ideogram 4.6 dev: el mismo archivo de 4,52 GB sirve para ambos modelos de imagen, lo que permite reutilizar una sola descarga de encoder en pipelines con Ideogram 4.6 (reduccion combinada del 4,6 %, de 11,17 GB a 10,66 GB).
- Edicion de imagenes por referencia (image-to-image): en el flujo de Ideogram 4.6 con VAE FLUX.2 Klein BF16, el encoder procesa el prompt de edicion; la prueba declarada de edicion de un cartel coincide pixel a pixel con el encoder original.
- Despliegue en equipos Apple Silicon: el autor valida el flujo en Apple M4 con Metal y sd-cli, con `--offload-to-cpu` y `-t 4`, lo que hace viable la generacion 512x512 en hardware consumer de Apple.
- Ahorro de ancho de banda en entornos con descargas limitadas: al reducir el encoder un 10,2 % (510,5 MB), resulta util en instalaciones donde el almacenamiento o la cuota de descarga son restrictivos.
- Integracion en scripts de CI o entornos automatizados de generacion de imagenes: al ser un unico archivo GGUF con nombre estable, se puede fijar en un pipeline reproducible con sd-cli y una semilla concreta (`-s 173` en el ejemplo del autor).
- Reutilizacion en flujos existentes de Qwen Image: si ya se dispone del archivo para Qwen Image, el autor indica que se puede reutilizar porque el nombre de fichero no ha cambiado.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index de la model card. Las pruebas miden tamano de descarga y coincidencia RGB, no calidad de imagen, velocidad ni uso de memoria.

| Metrica | Valor |
|---|---|
| Encoder original Qwen Q4_K_M (bytes) | 5.027.784.800 |
| Encoder compacto Q4_K_M (bytes) | 4.517.274.592 |
| Ahorro en descarga del encoder (bytes) | 510.510.208 |
| Reduccion de descarga del encoder (%) | 10,2 |
| Total con denoiser Q4_K_M y VAE BF16 (bytes) | 9.392.349.400 |
| Reduccion combinada Qwen Image (%) | 5,2 |
| Prompts fijos de prueba (Qwen Image) | 3 (dos en ingles, uno en chino) |
| Coincidencias RGB exactas con el original | 3 de 3 |
| Diferencia maxima absoluta de canal RGB (0-255) | 0 |

| Metrica (Ideogram 4.6 dev) | Valor |
|---|---|
| Total original: Qwen Q4_K_M + Ideogram 4.6 Q4_K_M + FLUX.2 VAE (bytes) | 11.172.997.876 |
| Total compacto: encoder + Ideogram 4.6 Q4_K_M + FLUX.2 VAE (bytes) | 10.662.487.668 |
| Reduccion combinada Ideogram 4.6 (%) | 4,6 |
| Casos de prueba Ideogram 4.6 | 3 (dos prompts de texto y una edicion por referencia) |
| Coincidencias RGB exactas | 3 de 3 |
| Diferencia maxima absoluta de canal RGB | 0 |

| Metrica (Ideogram 4.6 con VAE Klein BF16) | Valor |
|---|---|
| Total original: Qwen Q4_K_M + Ideogram 4.6 + Klein VAE (bytes) | 11.004.905.198 |
| Total compacto: encoder + Ideogram 4.6 + Klein VAE (bytes) | 10.494.394.990 |
| Ediciones repetidas de cartel por encoder | 1 |
| Coincidencias RGB exactas con el mismo VAE Klein | 1 |

Condiciones de las pruebas: 512 x 512, Apple M4 Metal, sd-cli 25168e5. El autor advierte que estas pruebas miden tamano de descarga y coincidencia, y no establecen menor uso de memoria, generacion mas rapida ni mejor calidad de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El archivo del encoder ocupa 4,52 GB en disco; el autor no publica cifras de memoria en ejecucion.
- GPU recomendadas: no se detallan GPU de NVIDIA. El autor valida el flujo en Apple M4 con backend Metal.
- Cabe en GPU consumer: no confirmado. La prueba publicada usa Apple M4 Metal, no se documentan pruebas en RTX 4090 ni en otras GPU consumer.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli, version master-1254-25168e5 probada), con flags `--offload-to-cpu` y `-t 4` en el ejemplo. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI; de hecho, el autor indica omitir comandos de chat u Ollama.
- Latencia y throughput: no disponibles. El autor advierte explicitamente que las pruebas no establecen generacion mas rapida.
- Tamano total del pipeline en disco: 9,39 GB (Qwen Image 2.1 Turbo con denoiser Q4_K_M y VAE BF16) o 10,66 GB (Ideogram 4.6 dev con denoiser Q4_K_M y VAE FLUX.2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF (este) | 7.568.405.504 | no disponible | GGUF Q4_K_M | apache-2.0 | Text encoder para sd.cpp (Qwen Image 2.1 e Ideogram 4.6) |
| Qwen/Qwen3-VL-8B-Instruct-GGUF (Q4_K_M original) | 7.568.405.504 (mismo base) | no disponible | GGUF Q4_K_M | apache-2.0 | Text encoder y chat; 5,03 GB |
| Qwen3-VL-8B-Instruct (modelo base sin cuantizar) | ~8B | no disponible | safetensors | apache-2.0 | Chat multimodal, texto y vision |

La diferencia clave frente al Qwen Q4_K_M original es el tamano (4,52 GB frente a 5,03 GB, un 10,2 % menos) y la ausencia de capacidad de chat y vision. Frente al modelo base sin cuantizar, este artefacto esta cuantizado a Q4_K_M y podado. No se dispone de datos de benchmarks de texto (MMLU, HumanEval, GSM8K) para ninguno de los tres en la informacion proporcionada, por lo que la comparativa se limita a tamano, formato y uso previsto.

## Limitaciones y advertencias

- No es un modelo de chat: no puede generar texto. El autor recomienda omitir comandos automaticos de chat u Ollama y conservar el Qwen original si se necesita conversacion.
- La rama de vision esta deshabilitada; sd-cli puede emitir un aviso en ese sentido. Los prompts de texto funcionan sin vision.
- Las pruebas publicadas son limitadas: 3 prompts fijos en Qwen Image, 3 casos en Ideogram 4.6 y 1 edicion repetida con VAE Klein. No constituyen una evaluacion exhaustiva de calidad de imagen.
- El autor advierte que las pruebas no demuestran menor uso de memoria, mayor velocidad ni mejor calidad; solo miden tamano de descarga y coincidencia RGB.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes Q5, Q6 u otras.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion: no aplica de forma directa porque el modelo no genera texto libre, pero un prompt mal codificado puede degradar la imagen resultante.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y de los modelos de difusion asociados (Qwen Image 2.1 Turbo, Ideogram 4.6, VAE FLUX.2) antes de un despliegue comercial.
- Dependencia de version: el flujo se valida con sd-cli master-1254-25168e5; versiones distintas pueden comportarse de forma diferente.
- El nombre de fichero del encoder no ha cambiado entre ediciones, lo que puede provocar confusiones si se mezclan versiones en un mismo directorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF
- Archivo del encoder: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF/blob/main/Qwen-Image-2.1-Encoder-Only-Q4_K_M.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Encoder Qwen Q4_K_M original: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF/resolve/f982a07559d4a2f6c8744d840bf6fccab30eea96/Qwen3VL-8B-Instruct-Q4_K_M.gguf
- Denoiser Qwen Image 2.1 Turbo Q4_K_M: https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF
- VAE Qwen Image 2.1 BF16: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- stable-diffusion.cpp (release probada): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1254-25168e5
