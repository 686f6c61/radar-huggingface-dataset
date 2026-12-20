# strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF

## Resumen

Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF es una cuantizacion GGUF del codificador de texto Qwen3-VL-8B-Instruct, publicada por el usuario strangelab en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo de texto, sino un componente de inferencia diseñado específicamente para actuar como prompt encoder en pipelines de generacion de imagenes ejecutados con stable-diffusion.cpp (sd-cli): concretamente Qwen Image 2.1 Turbo e Ideogram 4.6 dev. El paquete elimina las cabezas de salida del vocabulario y la plantilla de chat embebida, conservando 398 tensores con sus bytes originales, lo que reduce el archivo a 4.517.274.592 bytes (un 10,2 % menos que el Q4_K_M original de Qwen, de 5.027.784.800 bytes).

La relevancia practica es de despliegue: un unico archivo de 4,52 GB sirve simultaneamente para ambos modelos de imagen, reduce la descarga combinada un 5,2 % en Qwen Image 2.1 Turbo (9,39 GB frente a 9,90 GB) y un 4,6 % en Ideogram 4.6 dev (10,66 GB frente a 11,17 GB), e incluye una VAE BF16. El autor reporta coincidencia RGB exacta (diferencia maxima de canal 0 sobre 255) en las seis pruebas realizadas, lo que indica equivalencia funcional con el codificador original en los casos medidos, no mejora de calidad ni ahorro de memoria.

El modelo base es Qwen3-VL-8B-Instruct (7.568.405.504 parametros segun metadatos del Hub), con soporte declarado de ingles y chino. El repositorio ocupa 9,0 GB y acumula 581 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL (codificador de texto/prompt encoder); arquitectura interna detallada no disponible |
| Parametros totales | 7.568.405.504 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: Qwen-Image-2.1-Encoder-Only-Q4_K_M.gguf) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo del encoder | 4.517.274.592 bytes (4,52 GB) |
| Tamano del repo | 9,0 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct-GGUF (relacion: quantized) |
| Libreria | gguf |
| Pipeline | text-to-image |
| Tensores conservados | 398 (con bytes originales) |
| Elementos eliminados | Pesos de salida del vocabulario y plantilla de chat embebida |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion Q4_K_M de Qwen3-VL-8B-Instruct orientada a inferencia de prompts. El autor no ha entrenado el modelo desde cero: parte de los pesos GGUF de Qwen y aplica una poda estructural especifica. Concretamente, se eliminan los pesos de la proyeccion de salida del vocabulario y la plantilla de chat embebida, y los 398 tensores restantes se conservan byte a byte sin recuantizar. El resultado es un codificador capaz de transformar texto (y potencialmente entradas multimodales, aunque la vision queda desactivada en el uso previsto) en embeddings que alimentan al denoiser del modelo de difusion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del autor mas alla de la poda descrita. El autor advierte que las pruebas realizadas miden unicamente tamano de descarga y acuerdo de salida (coincidencia RGB), y que no demuestran menor uso de memoria, mayor velocidad de generacion ni mejor calidad de imagen.

## Capacidades

- Codificacion de prompts de texto para modelos de difusion: convierte indicaciones textuales en embeddings consumibles por Qwen Image 2.1 Turbo e Ideogram 4.6 dev dentro de sd-cli.
- Compatibilidad dual: el mismo archivo sirve para los dos modelos de imagen citados, sin necesidad de descargar un encoder distinto para cada uno.
- Soporte multilingue limitado a ingles y chino, coherente con los prompts de prueba del autor (dos en ingles y uno en chino).
- Compatibilidad con edicion de imagen de referencia: se ha probado con una edicion de referencia en Ideogram 4.6 dev y con la misma edicion repetida usando VAE FLUX.2 Klein BF16.
- No genera texto: el autor indica explicitamente que este encoder no puede generar texto y recomienda omitir comandos automaticos de chat u Ollama.
- Vision desactivada en el uso previsto: el CLI puede avisar de que la vision esta deshabilitada; los prompts de texto funcionan sin proyecto de vision.
- Tool calling, function calling y razonamiento multi-paso: no disponibles en este artefacto, ya que las cabezas de salida y la plantilla de chat han sido eliminadas.

## Casos de uso

- Generacion de imagenes con Qwen Image 2.1 Turbo en local: el encoder se pasa a sd-cli mediante la bandera `--llm` junto al denoiser Q4_K_M y la VAE BF16, y permite generar imagenes de 512x512 con 8 pasos, CFG 1.0 y muestreo Euler. Es adecuado porque el autor ha verificado coincidencia RGB exacta con el encoder original en tres prompts fijos.
- Generacion de imagenes con Ideogram 4.6 dev: el mismo archivo de 4,52 GB actua como prompt encoder para Ideogram 4.6 dev, reduciendo la descarga combinada un 4,6 %. Resulta util para usuarios que ya tienen el denoiser de Ideogram y quieren evitar descargar el encoder Qwen completo.
- Edicion de imagen con referencia: el autor ha probado una edicion de referencia (edicion de un cartel) con Ideogram 4.6 dev y VAE FLUX.2 Klein BF16, obteniendo coincidencia RGB exacta con el encoder original. Sirve para flujos image-to-image que requieren un codificador de prompt ligero.
- Despliegue en equipos con almacenamiento o ancho de banda limitados: al ahorrar 510,5 MB frente al Q4_K_M de Qwen, es adecuado para entornos donde la descarga inicial condiciona el despliegue, como estaciones de trabajo con disco reducido o conexiones lentas.
- Pipelines de generacion de imagenes en Apple Silicon: las pruebas del autor se ejecutaron en Apple M4 con backend Metal y sd-cli 25168e5, por lo que el artefacto esta validado en ese entorno concreto.
- Sustitucion directa en instalaciones existentes de sd.cpp: el nombre de archivo se ha mantenido estable entre ediciones, de modo que un usuario que ya tenia el encoder para Qwen Image puede reutilizarlo sin cambiar scripts ni argumentos del CLI.
- Integracion en automatizaciones de generacion por lotes: al ser un unico archivo GGUF compatible con sd-cli, puede encadenarse en scripts que generen imagenes a partir de prompts fijos en ingles o chino.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor. Todas las metricas figuran como no verificadas (`verified: false`). Las pruebas miden acuerdo de salida y tamano de descarga, no calidad de imagen ni velocidad.

Prueba 1: Qwen Image 2.1 Turbo, tres prompts fijos (dos en ingles, uno en chino), 512x512, Apple M4 Metal, sd-cli 25168e5.

| Metrica | Valor |
|---|---|
| Encoder Q4_K_M original de Qwen (bytes) | 5.027.784.800 |
| Encoder solo Q4_K_M de este repo (bytes) | 4.517.274.592 |
| Reduccion de descarga (bytes) | 510.510.208 |
| Reduccion de descarga del encoder (%) | 10,2 |
| Total con denoiser Q4_K_M y VAE BF16 (bytes) | 9.392.349.400 |
| Reduccion combinada (%) | 5,2 |
| Prompts de texto fijos (recuento) | 3 |
| Coincidencias RGB exactas con el Q4_K_M original (recuento) | 3 |
| Diferencia maxima absoluta de canal RGB (0 a 255) | 0 |

Prueba 2: Ideogram 4.6 dev, dos prompts de texto y una edicion de referencia, Apple M4 Metal, 512x512, sd-cli 25168e5.

| Metrica | Valor |
|---|---|
| Total original: Qwen Q4_K_M con Ideogram 4.6 Q4_K_M y VAE FLUX.2 (bytes) | 11.172.997.876 |
| Total compacto: Q4_K_M con Ideogram 4.6 Q4_K_M y VAE FLUX.2 (bytes) | 10.662.487.668 |
| Reduccion combinada de descarga (%) | 4,6 |
| Casos de Ideogram 4.6 (recuento) | 3 |
| Coincidencias RGB exactas con el Qwen Q4_K_M original (recuento) | 3 |
| Diferencia maxima absoluta de canal RGB (0 a 255) | 0 |

Prueba 3: Ideogram 4.6 dev, misma edicion de cartel repetida con VAE FLUX.2 Klein BF16, Apple M4 Metal, 512x512, sd-cli 25168e5.

| Metrica | Valor |
|---|---|
| Total original: Qwen Q4_K_M con Ideogram 4.6 y VAE Klein (bytes) | 11.004.905.198 |
| Total compacto: Q4_K_M con Ideogram 4.6 y VAE Klein (bytes) | 10.494.394.990 |
| Ediciones de cartel repetidas por encoder (recuento) | 1 |
| Coincidencias RGB exactas frente a Qwen con la misma VAE Klein (recuento) | 1 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza del artefacto: un codificador de prompts sin cabezas de generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El archivo del encoder pesa 4,52 GB en Q4_K_M; a ello hay que sumar el denoiser Q4_K_M y la VAE BF16, con un total combinado de 9,39 GB (Qwen Image 2.1 Turbo) o 10,66 GB (Ideogram 4.6 dev). El autor advierte que no ha medido el uso de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Las pruebas del autor se ejecutaron en Apple M4 con backend Metal, no en GPU dedicadas.
- Compatibilidad con GPU de consumo: no confirmada. El despliegue documentado emplea la bandera `--offload-to-cpu`, lo que sugiere que el conjunto completo puede exceder la memoria disponible en el equipo de pruebas.
- Opciones de despliegue: stable-diffusion.cpp mediante sd-cli (release master-1254-25168e5, commit 25168e5). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; de hecho, el autor recomienda omitir los comandos de Ollama y chat.
- Latencia y throughput: no disponibles. El ejemplo de generacion usa 8 pasos, CFG 1.0, muestreo Euler, 4 hilos (`-t 4`) y 512x512, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Funcion | Tamano del archivo |
|---|---|---|---|---|---|---|
| strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF (este) | 7.568.405.504 | No disponible | GGUF (Q4_K_M) | Apache 2.0 | Prompt encoder para sd.cpp (Qwen Image 2.1 e Ideogram 4.6) | 4,52 GB |
| Qwen/Qwen3-VL-8B-Instruct-GGUF (Q4_K_M original) | 7.568.405.504 | No disponible | GGUF (Q4_K_M) | Apache 2.0 | Modelo completo con generacion de texto y chat | 5,03 GB |
| Qwen3-VL-8B-Instruct (pesos originales) | 7.568.405.504 | No disponible | Safetensors | Apache 2.0 | Modelo multimodal completo | No disponible |

La diferencia clave frente al Qwen3-VL-8B-Instruct original es la poda: el artefacto de strangelab no puede generar texto ni mantener conversaciones, pero conserva la funcion de codificacion de prompts con salida identica en las pruebas del autor y reduce el archivo en 510,5 MB. Para usuarios que necesiten chat, el autor recomienda conservar el modelo Qwen original. No se dispone de datos de benchmarks comparativos de calidad de imagen frente a otros encoders.

## Limitaciones y advertencias

- No genera texto: las cabezas de salida del vocabulario y la plantilla de chat han sido eliminadas; no debe usarse como modelo de chat ni con comandos automaticos de Ollama.
- Vision deshabilitada en el uso previsto: el CLI puede emitir una advertencia al respecto; solo se garantiza el funcionamiento con prompts de texto.
- Idiomas limitados a ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Las pruebas del autor son muy reducidas: tres prompts fijos para Qwen Image y tres casos para Ideogram, todos a 512x512 y en Apple M4 Metal. La equivalencia RGB exacta no esta garantizada fuera de esas condiciones.
- Las metricas del model-index estan marcadas como no verificadas por el autor.
- El autor advierte explicitamente que las pruebas miden tamano de descarga y acuerdo de salida, y no demuestran menor uso de memoria, mayor velocidad ni mejor calidad de imagen.
- No se ha medido el consumo de VRAM ni la latencia; el despliegue documentado recurre a `--offload-to-cpu`.
- Compatibilidad de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los modelos complementarios (denoiser de Qwen Image 2.1 Turbo e Ideogram 4.6 dev, y las VAE correspondientes), que se descargan de repositorios distintos.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero un encoder podado podria comportarse de forma distinta con prompts fuera de la distribucion de las pruebas; no hay evaluacion al respecto.
- El nombre de archivo se ha mantenido estable entre ediciones, lo que puede provocar confusiones si se mezclan versiones antiguas y nuevas del encoder.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF
- Archivo del encoder: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF/blob/main/Qwen-Image-2.1-Encoder-Only-Q4_K_M.gguf
- Modelo base (Qwen3-VL-8B-Instruct-GGUF): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Archivo Q4_K_M original de Qwen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF/resolve/f982a07559d4a2f6c8744d840bf6fccab30eea96/Qwen3VL-8B-Instruct-Q4_K_M.gguf
- Denoiser Qwen Image 2.1 Turbo GGUF (unsloth): https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF
- VAE Qwen Image 2.1 BF16 (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Release de sd-cli probada: https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1254-25168e5
