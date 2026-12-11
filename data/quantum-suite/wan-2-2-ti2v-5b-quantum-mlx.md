# quantum-suite/Wan-2.2-TI2V-5B-Quantum-MLX

## Resumen

Wan 2.2 TI2V 5B Quantum MLX es una cuantizacion en 8 bits del modelo de generacion de video Wan-AI/Wan2.2-TI2V-5B, publicada por el usuario quantum-suite. El modelo original, desarrollado por Wan-AI (Alibaba), genera clips de video cortos a partir de un prompt de texto o de una imagen inicial mas un prompt, y es la variante mas ligera de la familia Wan 2.2. Esta version reduce la descarga de 34 GB a 15,4 GB manteniendo la misma arquitectura.

La relevancia de esta ficha radica en que permite ejecutar generacion de video texto-a-video e imagen-a-video en Apple Silicon mediante el framework MLX, algo que el modelo original en PyTorch no facilita. Incluye el denoiser de 5B y el codificador de texto umT5-XXL cuantizados a 8 bits afines con grupo de 64, mientras que el VAE se mantiene intacto.

No es una publicacion oficial de Wan-AI y los pesos no son compatibles de forma directa con PyTorch o diffusers; estan pensados para cargarse desde las aplicaciones de Quantum Suite a traves de su almacen de modelos. La licencia es Apache 2.0, heredada de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wan 2.2 5B (denoiser text+image to video), codificador umT5-XXL, VAE Wan 2.2 de 48 canales latentes |
| Parametros totales | 5B (denoiser); no disponible el desglose del codificador de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, grupo de 64 (variante q8, unica publicada) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (convertidos desde .pth), estructura q8/ con text_encoder, tokenizer, transformer y vae |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wan 2.2 en su variante TI2V de 5B: un denoiser unico que acepta tanto texto como una imagen inicial para generar video, un codificador de texto umT5-XXL y un VAE con 48 canales latentes. El denoiser y el codificador de texto se han convertido a MLX affine 8-bit con grupo de 64; las capas lineales grandes estan cuantizadas, mientras que embeddings, normalizaciones, sesgos y el VAE no lo estan. El VAE solo se ha convertido de .pth a safetensors sin cambios de valor, y los ficheros del tokenizer son copias byte a byte.

No se realizo entrenamiento, fusion ni ajuste fino: es una conversion de pesos. El autor indica que la conversion se verifico contra el codigo oficial de PyTorch en formas pequenas para cada modulo y de extremo a extremo, con el informe en el repositorio Quantum Image Studio (src/engine/WAN-PORT-NOTES.md). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original en la informacion proporcionada.

## Capacidades

- Generacion de video texto-a-video: produce clips de 704p a 24 fotogramas por segundo a partir de un prompt de texto.
- Generacion de video imagen-a-video: partiendo de una imagen inicial mas un prompt, el clip comienza desde esa imagen.
- Modelo unico para ambas tareas (TI2V), sin necesidad de cargar dos modelos distintos.
- Soporte de los idiomas ingles y chino en los prompts.
- No genera audio.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo generativo de video, no un LLM.

## Casos de uso

- Prototipado de video generativo en Mac: investigadores y desarrolladores pueden generar clips de prueba en Apple Silicon sin depender de GPU NVIDIA, usando el almacen de modelos de Quantum Suite.
- Creacion de storyboards animados: a partir de una imagen clave y un prompt se obtiene una animacion breve que sirve para validar una secuencia antes de producirla.
- Generacion de clips para redes sociales: clips de 704p y 24 fps con 30 pasos como valor por defecto, adecuados para piezas cortas de contenido.
- Iteracion de prompts en diseno conceptual: el bajo coste de descarga (15,4 GB frente a 34 GB) y la ejecucion local permiten probar variaciones de prompt con rapidez.
- Animacion de imagenes fijas: convertir una ilustracion o fotografia en un clip animado manteniendo el primer fotograma fiel a la imagen original.
- Demostraciones y material docente: generar ejemplos de video en entornos con hardware Apple para talleres sobre modelos generativos.
- Previsualizacion en pipelines de produccion: usar los clips generados como referencia de movimiento o composicion antes de rodar o renderizar en herramientas profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si reporta una medicion practica: en un Mac con 96 GB de memoria, un clip de 832 x 480 y 33 fotogramas a 30 pasos tarda 173 segundos, con un pico de memoria MLX de 14,8 GB.

## Requisitos de hardware

- Memoria unificada estimada: pico medido de 14,8 GB de memoria MLX para un clip de 832 x 480 y 33 fotogramas a 30 pasos.
- Hardware objetivo: Apple Silicon con MLX; la medicion se realizo en un Mac con 96 GB de memoria unificada.
- No esta pensado para GPU NVIDIA ni para CUDA; para PyTorch o diffusers debe usarse el modelo original Wan-AI/Wan2.2-TI2V-5B.
- Despliegue: aplicaciones de Quantum Suite (Quantum Image Studio) mediante su almacen de modelos, que descarga, verifica tamanos y hashes y carga por ruta logica (text_encoder/, tokenizer/, transformer/, vae/).
- No es compatible como sustituto directo en vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de difusion de video y no de un LLM.
- Latencia: 173 s por clip de 33 fotogramas en el hardware medido; no se dispone de datos de throughput para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan-2.2-TI2V-5B-Quantum-MLX | 5B (denoiser) | MLX 8-bit | 15,4 GB | Apache 2.0 | Hugging Face (quantum-suite) |
| Wan-AI/Wan2.2-TI2V-5B | 5B (denoiser) | PyTorch (.pth/safetensors) | 34 GB | Apache 2.0 | Hugging Face (Wan-AI) |
| Wan-AI/Wan2.2-T2V-A14B | no disponible | PyTorch | no disponible | Apache 2.0 | Hugging Face (Wan-AI) |

La comparativa se limita a la familia Wan 2.2 porque la informacion proporcionada no incluye datos de otros modelos de video comparables. La diferencia principal entre la version Quantum y la original es el formato (MLX frente a PyTorch) y el tamano (15,4 GB frente a 34 GB), con la misma licencia.

## Limitaciones y advertencias

- No es una publicacion oficial de Wan-AI; es una cuantizacion de terceros (quantum-suite).
- Los pesos no son intercambiables con PyTorch ni diffusers; solo funcionan en las aplicaciones de Quantum Suite.
- Solo se publica la variante q8 (8 bits); no hay versiones de menor precision.
- El modelo no genera audio.
- Solo soporta prompts en ingles y chino.
- Al ser una cuantizacion, puede haber perdida de calidad frente al modelo original en 16 bits; el autor no cuantifica esa diferencia mas alla de la comprobacion visual del clip.
- Riesgo de alucinacion visual: sin imagen inicial, el modelo inventa el primer fotograma, lo que puede alejarse del prompt.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE para la atribucion y la declaracion de cambios.
- No se dispone de informacion sobre sesgos del modelo original en la documentacion proporcionada.
- El rendimiento medido corresponde a un unico equipo (Mac de 96 GB); en equipos con menos memoria el clip o el numero de pasos pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/Wan-2.2-TI2V-5B-Quantum-MLX
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio de codigo Wan 2.2: https://github.com/Wan-Video/Wan2.2
- Repositorio Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
- Tokenizer de referencia (umT5-XXL via Wan2.2-T2V-A14B): https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
