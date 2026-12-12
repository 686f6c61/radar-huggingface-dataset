# quantum-suite/MiniMax-Music3-Quantum-MLX

## Resumen

MiniMax-Music3-Quantum-MLX es una conversión cuantizada del modelo generativo de música MiniMax-Music3, publicada por el colectivo quantum-suite. El modelo original, desarrollado por MiniMax, genera canciones completas a partir de una descripción textual y una letra: voces, instrumentos, hasta seis minutos de duración, estéreo a 44,1 kHz. Esta versión traslada los pesos a MLX, el framework de Apple, con cuantización afín de grupo 64 en tres variantes (8, 6 y 4 bits), pensadas para ejecutarse en Apple silicon a través de la aplicación Quantum Music Composer.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de texto-a-música de gama alta en hardware de consumo Apple (16 GB de memoria unificada recomendados), algo que el modelo original en PyTorch difícilmente permite. Por otro, ilustra una práctica de cuantización cuidadosa: no se cuantiza todo por igual, sino que se preservan en mayor precisión las partes sensibles (decodificador de profundidad a 8 bits en todas las variantes, DiT a 6 bits incluso en q4, codificador de condición y vocoder en float32).

Es importante subrayar que no es un lanzamiento oficial de MiniMax y que no es un reemplazo directo para PyTorch o diffusers: los archivos solo se cargan mediante Quantum Music Composer. El repositorio ocupa 30,0 GB en total, con archivos compartidos de 1,1 GB descargados una sola vez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de audio con LM de 36 capas, DiT de 36 bloques, decodificador de profundidad (LM local de 4 capas), codificador de condición y vocoder Flow-VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, group size 64: q8 (8 bits LM, 6 bits DiT), q6 (6 bits LM, 6 bits DiT), q4 (4 bits LM, 6 bits DiT); decodificador de profundidad a 8 bits en todas |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-Music3 Community License (license_name: minimax-music3-community) |
| Formato de pesos | MLX (uint32 empaquetado + scales/biases bfloat16); manifiesto quantum-model.json con SHA-256 |

## Arquitectura y entrenamiento

El modelo original combina varios componentes: un modelo de lenguaje de 36 capas que procesa la descripción y la letra, un transformer de difusión (DiT) de 36 bloques que genera el audio latente, un decodificador de profundidad (un LM local de 4 capas cuyos estados ocultos condicionan directamente al DiT), un codificador de condición en float32 y un vocoder Flow-VAE que convierte latentes en audio estéreo a 44,1 kHz. El tokenizador es un BPE byte-level de Qwen2. El modelo se apoya en componentes de Qwen3 (Apache-2.0), stable-audio-tools (MIT) y DAC (MIT), según el archivo NOTICE.

Esta conversión no entrena ni ajusta nada: solo cuantiza y reempaqueta. Las reglas de cuantización están documentadas con mediciones: el DiT a 4 bits desplaza la velocidad 2-3 veces más que el propio redondeo bf16 de la referencia, mientras que a 6 bits el desplazamiento es de 0,5-0,8 veces, por eso q4 mantiene el DiT a 6 bits. El decodificador de profundidad se deja a 8 bits en todas las variantes porque a 6 y 4 bits sus estados ocultos se desplazaban 1,5 y 6 veces el redondeo de referencia. El `lm_head` se recorta a las 16.385 filas que el muestreador puede leer (el resto queda enmascarado por el pipeline original). Embeddings, normas y tablas del decodificador de profundidad quedan en bfloat16; las normas, biases y convoluciones 1x1 del DiT, el codificador de condición y el decodificador Flow-VAE permanecen en float32 sin cuantizar.

## Capacidades

- Generación de música completa a partir de descripción textual y letra: voces, instrumentos y mezcla.
- Canciones de hasta seis minutos de duración.
- Salida de audio estéreo a 44,1 kHz.
- Generación texto-a-audio (pipeline_tag: text-to-audio).
- Tres niveles de cuantización para equilibrar calidad y memoria en Apple silicon.
- Ejecución local en hardware Apple mediante MLX y Quantum Music Composer.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Producción musical asistida en local: un compositor describe el estilo, el estado de ánimo y la instrumentación, aporta la letra, y obtiene una maqueta de hasta seis minutos en su Mac sin enviar material a la nube, gracias a la ejecución MLX en memoria unificada.
- Prototipado rápido de jingles y sintonías: la variante q4 (8,8 GB de descarga) permite iterar varias propuestas en un equipo de 16 GB antes de decidir cuál refinar con q8.
- Bandas sonoras para vídeo y podcast: el modelo genera pistas estéreo a 44,1 kHz que se pueden montar directamente en un editor, con la ventaja de que la generación es reproducible y local.
- Docencia e investigación en generación musical: al estar cuantizado y documentado con mediciones de desplazamiento de pesos, sirve para estudiar el impacto de la cuantización en modelos de difusión de audio.
- Creación de contenido para redes: generación de canciones cortas a partir de una letra y una descripción, con la obligación de mostrar "MiniMax-Music3" en la interfaz si el uso es comercial.
- Experimentación con hardware Apple: validar el rendimiento de MLX en un pipeline multimodal (LM + DiT + vocoder) y comparar q8, q6 y q4 en términos de memoria pico (11,2, 9,4 y 9,2 GB respectivamente para una canción de 30 segundos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de memoria pico de proceso para una canción de 30 segundos:

| Variante | Tamano de sus archivos | Descarga con compartidos | Memoria pico (cancion de 30 s) |
|---|---|---|---|
| q8 | 11,8 GB | 12,9 GB | 11,2 GB |
| q6 | 9,4 GB | 10,5 GB | 9,4 GB |
| q4 | 7,7 GB | 8,8 GB | 9,2 GB |

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB.
- VRAM/memoria estimada: 11,2 GB (q8), 9,4 GB (q6) y 9,2 GB (q4) de pico de proceso para una canción de 30 segundos; la duración mayor probablemente incremente el uso.
- Hardware objetivo: Apple silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en equipos Apple de 16 GB o más; los de 8 GB quedan por debajo del mínimo recomendado.
- Despliegue: exclusivamente mediante Quantum Music Composer (Quantum Suite) y su almacén de modelos compartido; no es compatible con vLLM, llama.cpp, Ollama, TGI ni diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-Music3-Quantum-MLX | Texto-a-música, cuantizado MLX | no disponible | MiniMax-Music3 Community | Hugging Face, solo vía Quantum Music Composer | Variantes q8/q6/q4 para Apple silicon |
| MiniMaxAI/MiniMax-Music3 | Texto-a-música, original | no disponible | MiniMax-Music3 Community | Hugging Face, PyTorch/diffusers | Referencia oficial; requiere más memoria |
| Alternativas de texto-a-música | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial de MiniMax; la conversión la realiza un tercero (quantum-suite) y no cuenta con validación del autor original.
- La variante q4 es claramente más lossy: el LM baja a 4 bits y la propia model card advierte de pérdida de calidad frente a q8.
- No es un reemplazo directo para PyTorch ni diffusers; solo se carga mediante Quantum Music Composer.
- Licencia restrictiva: el uso comercial exige mostrar "MiniMax-Music3" en la interfaz; por encima de 20 millones de dólares de ingresos anuales derivados del producto se necesita autorización escrita de MiniMax.
- La política de uso aceptable (Exhibit A) prohíbe infracción de derechos de terceros, suplantación sin consentimiento y uso militar, y exige divulgar el contenido generado por máquina cuando se haga público.
- Riesgo de alucinación y de resultados musicales incoherentes no cuantificado en la información disponible; no hay benchmarks publicados.
- Idiomas soportados no documentados; el comportamiento multilingüe de la letra no está verificado.
- Sin datos de sesgos conocidos ni de evaluación de seguridad del modelo original.
- El repositorio ocupa 30,0 GB y requiere descargar 1,1 GB de archivos compartidos además de la variante elegida.
- Dependencia de una aplicación concreta (Quantum Music Composer) para el uso práctico, lo que limita la integración en pipelines propios.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/MiniMax-Music3-Quantum-MLX
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Revisión concreta del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3/tree/1b525ccb685ae809f33027c51c351eeb5833cf72
- Repositorio del conversor: https://github.com/exalandru/Quantum-Music-Composer
- Licencia: archivo LICENSE del repositorio
- Avisos de terceros: archivo NOTICE del repositorio
