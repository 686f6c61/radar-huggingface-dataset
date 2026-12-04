# SarthakRawool/MAGI-2-preview-MLX-LowMem

## Resumen

MAGI-2 preview es un modelo de generación de vídeo a partir de texto desarrollado por Sand AI, con una particularidad poco habitual en su categoría: genera de forma conjunta el vídeo y su pista de audio en una sola pasada. Se trata de un transformer de difusión (DiT) de 40 capas y 30.000 millones de parámetros con arquitectura de mezcla de expertos (MoE), que produce clips de 10 segundos a 12,5 fotogramas por segundo con sonido estéreo a 44,1 kHz. La ficha que nos ocupa, sin embargo, no es el modelo original, sino una conversión comunitaria a MLX orientada a Macs con Apple Silicon.

Esta conversión, publicada por SarthakRawool bajo el paraguas del proyecto Shuttrr, reempaqueta los pesos para que puedan ejecutarse en hardware de Apple con memoria unificada. Los expertos MoE se almacenan en NVFP4 y el resto de tensores en bf16, manteniendo los tensores bf16 idénticos byte a byte a la release original. La innovación práctica es el streaming por capas: Shuttrr lee una capa del transformer cada vez desde el SSD, de modo que la generación completa cabe por debajo de 8 GB de memoria pico pese a que el repositorio ocupa 124,7 GB.

Es relevante ahora porque demuestra que un modelo de vídeo-audio de escala 30B puede ejecutarse en un equipo de sobremesa de Apple sin GPU dedicada, a costa de tiempos de generación largos (unos 12,5 minutos para un clip de 10 segundos en un Mac Studio M5 Max de 64 GB). No es una release oficial de Sand AI y no cuenta con su respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con mezcla de expertos (MoE) |
| Parametros totales | 30 000 millones (transformer); el text encoder Qwen3.5-27B suma aparte |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (text encoder Qwen3.5-27B, primeras 62 capas + tokenizer) |
| Tipos de cuantizacion | Expertos MoE en NVFP4; resto de tensores en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 con Stability AI Community License para el audio VAE (uso comercial limitado a empresas con ingresos anuales inferiores a 1 M USD) |
| Formato de pesos | safetensors (repositorio MLX, un fichero por capa) |
| Tamano del repositorio | 124,7 GB (unos 116 GB de pesos) |
| Componentes | Transformer DiT 67 GB; text encoder Qwen3.5-27B 46 GB; VAE de vídeo Wan2.2 2,6 GB; VAE de audio Stable Audio Open 1.0 0,3 GB |
| Salida | Video de 10 s a 12,5 fps con audio estéreo a 44,1 kHz |
| Libreria | mlx |
| Modelo base | sand-ai/MAGI-2-preview |

## Arquitectura y entrenamiento

El núcleo es un transformer de difusión de 40 capas con 30.000 millones de parámetros y arquitectura MoE, en el que los expertos se almacenan en NVFP4 y el resto de componentes en bf16. El pipeline completo combina cuatro piezas: el DiT generador, un text encoder Qwen3.5-27B (las primeras 62 capas más el tokenizer, tal como lo distribuye Sand AI), un VAE de vídeo basado en Wan2.2 y un VAE de audio basado en Stable Audio Open 1.0. La generación de vídeo y audio se realiza de forma conjunta, no en dos etapas independientes.

La conversión a MLX no altera los valores numéricos: los tensores bf16 son idénticos byte a byte a la release original y solo se reempaquetan para el formato de MLX. La innovación de esta build es el streaming por capas desde SSD, que permite ejecutar el modelo sin cargar los 116 GB de pesos en memoria a la vez. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de vídeo a partir de texto con una duración fija de 10 segundos y 12,5 fps.
- Generación conjunta de audio sincronizado con el vídeo, en estéreo a 44,1 kHz.
- Soporte de prompts estructurados en formato JSON propios de Sand AI, aunque también acepta una frase simple.
- Control mediante parámetros de generación: pasos de difusión, seed, shift, guidance de vídeo y guidance de audio.
- Resolución configurable (por ejemplo, 256x448 o 448x256).
- Ejecución en Apple Silicon con memoria unificada mediante streaming de capas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Prototipado de clips cortos con audio para redes sociales: el modelo genera en una sola pasada 10 segundos de vídeo con sonido, lo que evita tener que sincronizar por separado una pista de audio generada con otro modelo.
- Previsualización de storyboards sonoros: un equipo de producción puede convertir una descripción textual en un clip de referencia con audio para validar ritmo y ambiente antes de rodar.
- Generación de material de prueba para pipelines de postproducción: clips con audio permiten probar herramientas de edición, mezcla o subtitulado sin depender de material real.
- Experimentación en investigación sobre modelos de difusión multimodal: el repositorio permite estudiar el comportamiento de un DiT MoE que genera vídeo y audio de forma conjunta en hardware de consumo.
- Creación de contenido para demos y presentaciones: la resolución baja y la duración fija encajan en loops de fondo o animaciones de apoyo en charlas y prototipos de producto.
- Evaluación de despliegue en Apple Silicon: sirve como banco de pruebas para medir latencia, memoria pico y viabilidad del streaming por capas en Macs de distinta configuración.
- Generación de ambientes sonoros breves: el VAE de audio permite obtener pistas de ambiente sincronizadas con la escena descrita, útiles para maquetas de videojuegos o animáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí incluye mediciones de rendimiento de inferencia en un Mac Studio M5 Max de 64 GB con Shuttrr:

| Metrica | Valor medido |
|---|---|
| Configuracion | 256x448, 30 pasos, seed 42, 125 fotogramas (10 s), audio 44,1 kHz estereo |
| Tiempo por paso | 17,8-23,9 s (segun carga de GPU del sistema) |
| Tiempo total del clip | 12,5 min (746,8 s: texto 7,5 s, denoise 719,2 s, decode 19,8 s) |
| Memoria pico (denoise) | 7,4 GB |
| Memoria pico (decode) | 5,9 GB |
| Memoria pico (prompt) | 2,2 GB |
| Configuracion recomendada | 448x256, 50 pasos, residencia en streaming, cache 2 GB, shift 7,0, guidance video 5,0, guidance audio 7,0 |
| Tiempo estimado a 50 pasos | unos 20,3 min (estimacion a partir de 23,78 s/paso, no medido) |

## Requisitos de hardware

- Memoria: la generación cabe por debajo de 8 GB de memoria pico gracias al streaming por capas, aunque el repositorio completo ocupa 124,7 GB en disco.
- Hardware objetivo: Macs con Apple Silicon y memoria unificada; la medición de referencia es un Mac Studio M5 Max con 64 GB.
- Almacenamiento: SSD rápido imprescindible, ya que Shuttrr lee una capa del transformer cada vez desde disco.
- GPU dedicadas (A100, H100, RTX 4090): no documentadas para esta build MLX; la build está pensada para Apple Silicon.
- Despliegue: aplicación Shuttrr 0.4.3 o superior; también es posible apuntar el `config.json` de Shuttrr a la carpeta del repositorio descargado.
- Latencia: unos 12,5 minutos por clip de 10 segundos a 30 pasos en el hardware medido; a 50 pasos se estiman unos 20,3 minutos.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un pipeline de difusión en MLX.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación rigurosa. Como referencia estructural, el propio pipeline emplea el VAE de vídeo de Wan2.2 y el VAE de audio de Stable Audio Open 1.0, pero no se aportan parámetros, contexto ni rendimiento de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 preview (MLX LowMem) | 30B (MoE) | no disponible | no disponible | Apache 2.0 + Stability AI Community License (audio VAE) | Hugging Face, build comunitaria |
| sand-ai/MAGI-2-preview | 30B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, release oficial |
| Wan2.2 (VAE de video) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Stable Audio Open 1.0 (VAE de audio) | no disponible | no disponible | no disponible | Stability AI Community License | Hugging Face |

## Limitaciones y advertencias

- No es una release oficial de Sand AI y no cuenta con su respaldo; los posibles fallos deben atribuirse a la conversión comunitaria.
- La licencia del VAE de audio (Stability AI Community License) restringe el uso comercial a organizaciones con ingresos anuales inferiores a 1 M USD; por encima se requiere licencia Enterprise de pago.
- Es obligatorio conservar los ficheros LICENSE y NOTICE con cualquier copia del modelo.
- La calidad a 30 pasos se describe como "rough" (áspera) en la propia model card; la configuración recomendada es de 50 pasos, cuyo tiempo no se ha medido.
- El tiempo de generación es elevado (más de 12 minutos por clip de 10 segundos) y depende de la carga de GPU del sistema.
- Solo se ha medido en un Mac Studio M5 Max de 64 GB; no hay datos para Macs con menos memoria.
- La resolución es baja (256x448 o 448x256) y la duración está fija en 10 segundos a 12,5 fps.
- No se documentan idiomas soportados ni evaluación de sesgos o alucinación visual.
- El rendimiento depende críticamente de la velocidad del SSD por el streaming de capas.
- No se dispone de información sobre el entrenamiento del modelo original (datos, tokens, alineación).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SarthakRawool/MAGI-2-preview-MLX-LowMem
- Modelo base oficial: https://huggingface.co/sand-ai/MAGI-2-preview
- Proyecto Shuttrr: https://github.com/sarthakrawool/shuttrr
- Licencia Stability AI: https://stability.ai/license
