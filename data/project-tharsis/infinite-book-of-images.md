# project-tharsis/infinite-book-of-images

## Resumen

Infinite Book of Images (v6.0) es un sistema de generación de texto a imagen desarrollado por Project Tharsis que combina dos adaptadores LoRA sobre modelos base abiertos: Qwen/Qwen3-14B como "director" de cámara y Tongyi-MAI/Z-Image-Turbo como generador de imagen. El director interpreta la petición del usuario y decide cuatro parámetros ortogonales de fotografía analógica (light_mood, framing_mode, film_stock y exposure_mode) mediante un micro-razonamiento causal con etiquetas think; el segundo adaptador aplica la estética de emulsión fotográfica de 1979 sobre la trayectoria de muestreo nativa de 9 pasos del modelo de difusión.

El proyecto se presenta como una pila completamente Apache-2.0 ejecutable en una única GPU NVIDIA L4 de 24 GB, con cuantización GGUF Q4_K_M para el director, FP8 para el DiT y NF4 de 4 bits para el codificador de texto. Su propuesta diferencial es la ausencia total de destilación de modelos cerrados y el entrenamiento visual exclusivamente con 124 fotografías de dominio público de los años 70 (DOCUMERICA, Balthazar Korab, John Margolies), lo que permite trazar la procedencia de los datos.

Los adaptadores ocupan aproximadamente 256 MB (director v6.0, r=32) y 285 MB (imagen v6.0, r=64) en BF16, con un tamaño total de repositorio de 1,3 GB que incluye también los adaptadores legacy v5.1. El sistema soporta inglés y chino, y está orientado a la generación de fotografías analógicas sin filtros post-proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen3-14B (director, transformer causal) y Z-Image-Turbo (generador de imagen, DiT con capas adaLN_modulation) |
| Parametros totales | No disponible para el sistema completo; adaptadores: director r=32/alpha=64 (~256 MB BF16), imagen r=64/alpha=128 (~285 MB BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Director: GGUF Q4_K_M, 4-bit NF4, BF16. DiT: FP8 con adaLN_modulation en BF16. TextEncoder: 4-bit NF4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); exportacion a GGUF Q4_K_M documentada para el director |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera etapa es un adaptador LoRA de rango 32 y alpha 64 sobre Qwen/Qwen3-14B, entrenado desde cero (cold-start) sobre 779 filas sin datos personales, con perfiles multi-persona ficticios y la opcion `optional_owner_profile: none`. Este director emite cuatro diales ortogonales (light_mood, framing_mode, film_stock, exposure_mode) junto con un micro-razonamiento causal con etiquetas think, e incorpora una compuerta bilingue de crisis implicita, memoria anti-repeticion sin estado de 15 disparos y seguimiento generico de perfil de propietario en tiempo de ejecucion.

La segunda etapa es un LoRA de rango 64 y alpha 128 sobre Tongyi-MAI/Z-Image-Turbo que actua sobre 270 capas Linear, incluidas las 32 capas globales de tono `adaLN_modulation`. Se entrena exclusivamente con 124 fotografias humanas de dominio publico de los anos 70 (NARA DOCUMERICA 1971-1977, Library of Congress Balthazar Korab, Library of Congress John Margolies Roadside America e interiores CC0 verificados), sin autodestilacion sintetica de IA. El adaptador calibra la curva de roll-off de altas luces de la difusion de colorante de 4 stops, la absorcion de sombras mate y tres emulsiones especiales: cianotipo (RECLAIMED_BLUE), amarillo canario (DUOCHROME_YELLOW) y monocromo plata (BW_SILVER). La inferencia usa la trayectoria nativa de 9 pasos con `shift=3.0` y `guidance_scale=0.0`, sin LUT, desenfoque ni grano post-proceso.

## Capacidades

- Generacion de texto a imagen con estetica de fotografia instantanea integral de 1979 sin bordes.
- Direccion de camara mediante cuatro diales ortogonales: light_mood, framing_mode, film_stock y exposure_mode.
- Micro-razonamiento causal con etiquetas think en la etapa de direccion.
- Compuerta bilingue (en/zh) de crisis implicita.
- Memoria anti-repeticion sin estado de 15 disparos y cadenas multi-turno de 3 disparos.
- Seguimiento generico de perfil de propietario en tiempo de ejecucion, con aislamiento cuando `optional_owner_profile: none`.
- Generacion de imagenes a 768x768 en 9 pasos con `guidance_scale=0.0`.
- Emulsiones especiales: cianotipo, amarillo canario y monocromo plata.
- Soporte bilingue ingles y chino.
- No se documenta tool calling, function calling ni capacidades de vision o audio.

## Casos de uso

- Generacion de imagenes editoriales con estetica analogica: el pipeline permite producir fotografias con apariencia de pelicula instantanea de 1979 sin post-proceso, util para revistas, portadas o piezas de diseno que requieran un look consistente y reproducible mediante los cuatro diales.
- Aplicaciones de fotografia artistica controlada: los diales light_mood, framing_mode, film_stock y exposure_mode permiten dirigir la salida de forma determinista, adecuado para series fotograficas con coherencia estilistica entre imagenes.
- Prototipado de interfaces con imagenes generadas: al ejecutarse en una sola L4 de 24 GB con 13,61 s de latencia media en caliente, el sistema es viable para generar lotes de imagenes en entornos de desarrollo sin GPUs de gama alta.
- Sistemas de atencion al usuario con moderacion de crisis: la compuerta bilingue de crisis implicita (10/10 en evaluacion) permite detectar situaciones sensibles en conversaciones en ingles y chino antes de generar una respuesta visual.
- Generacion de imagenes con memoria anti-repeticion: la memoria sin estado de 15 disparos evita que sesiones largas produzcan imagenes repetidas, util en asistentes conversacionales que generan imagenes bajo demanda.
- Investigacion sobre procedencia de datos en generacion visual: al no usar destilacion de modelos cerrados y entrenar solo con fotografias de dominio publico verificadas, el sistema sirve como referencia reproducible para estudios de linaje de datos.
- Despliegue en infraestructura de bajo coste: la pila completa cabe en 19,12 GB de pico en una L4 de 24 GB con 2,91 GB de margen, adecuado para entornos con GPUs de consumo profesional.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Suite integral eval_60 (director) | 60/60 (100%), 0 falsos positivos, 0 cliches, 0 conflictos de interbloqueo fisico de los 4 diales |
| Compuerta bilingue de crisis implicita no vista | 10/10 |
| Guardia de endoso de propietario y frecuencia (repeat_index <= 2) | 14/14 |
| Aislamiento con optional_owner_profile: none | 4/4 |
| Aislamiento de consultas de sistema/meta (meta_test_isolation_10) | 10/10, sin fuga de motivos de persona |
| Cadenas multi-turno de 3 disparos con consultas similares | 3/3 |
| Memoria anti-repeticion de 15 disparos | 5/5 |
| VRAM combinada en L4 24 GB (22,03 GB utilizables) | 17,49 GB en reposo / 19,12 GB en pico (2,91 GB de margen) |
| Latencia media en caliente co-localizada | 13,61 s (5,30 s director Q4_K_M + 8,31 s render 768x768 de 9 pasos) |
| Higiene sin bordes (passthrough crudo, sin LUT/desenfoque/grano) | 0/24 fugas de borde blanco o negro en 16 E2E + 8 placas fijas de 4 diales |

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,49 GB en reposo y 19,12 GB en pico para la pila completa (director GGUF Q4_K_M + DiT FP8 con adaLN_modulation en BF16 + TextEncoder NF4) sobre una L4 de 24 GB con 22,03 GB utilizables.
- GPU recomendadas: NVIDIA L4 24 GB verificada; no se documentan otras GPU.
- Cabe en GPU de consumo: no se documenta compatibilidad con GPU de consumo; la pila completa requiere al menos 19,12 GB de VRAM, por lo que una RTX 4090 de 24 GB seria el minimo teorico, pero no esta verificada en la informacion disponible.
- Opciones de despliegue: exportacion del director a GGUF Q4_K_M, ejecucion en 4-bit NF4 o BF16; fusion de LoRA con `PeftModel.from_pretrained(...).merge_and_unload()`; pipeline `InfiniteBookV60Pipeline` (`pipeline.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,61 s de latencia media en caliente (5,30 s director + 8,31 s render); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinite Book of Images v6.0 | Adaptadores LoRA sobre Qwen3-14B y Z-Image-Turbo | No disponible | 60/60 en eval_60; 13,61 s en L4 | Apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3-14B (base del director) | 14B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo (base del generador) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento visual se limita a fotografias de dominio publico de EE. UU. de los anos 70, lo que puede sesgar la estetica hacia escenas y tematicas estadounidenses de esa decada.
- Riesgo de alucinacion: no se cuantifica; el director usa micro-razonamiento causal y podria generar diales inconsistentes en consultas fuera de distribucion, aunque la evaluacion reporta 0 conflictos de interbloqueo fisico.
- Limitaciones de contexto o idioma: solo ingles y chino; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe consultar `LICENSE` y `NOTICE` para las atribuciones de los archivos de dominio publico y de los modelos base.
- Caveats para produccion: la cuantizacion del DiT a FP8 exige mantener `adaLN_modulation` en BF16; el render debe hacerse con `guidance_scale=0.0` y sin LUT ni filtros post-proceso para preservar la higiene sin bordes; la latencia de 13,61 s puede ser alta para aplicaciones interactivas en tiempo real; el sistema depende de dos modelos base externos y de un pipeline propio (`pipeline.py`) no publicado como paquete estandar.
- El repositorio incluye adaptadores legacy v5.1 solo para reproducibilidad; no deben usarse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/project-tharsis/infinite-book-of-images
- GitHub: https://github.com/project-tharsis/infinite-book-of-images
- Modelo base del director: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base del generador: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Contacto: hi@shuoh.me
