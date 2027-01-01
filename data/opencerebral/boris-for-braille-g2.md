# opencerebral/Boris-For-Braille-G2

## Resumen
Boris-For-Braille-G2 es un modelo de lenguaje causal especializado en braille inglés unificado (UEB) de Grado 2, la variante contraída del braille. Lo desarrolla OpenCerebral y deriva de Boris-2, un modelo base de 144 millones de parámetros, mediante un proceso de dos fases: una edición de pesos en cero pasos de gradiente y un ajuste fino posterior con aproximadamente 15 millones de tokens. El modelo está pensado exclusivamente para continuar texto braille de Grado 2; no es un modelo conversacional ni sigue instrucciones.

Su relevancia radica en que propone una vía barata y reproducible para adaptar un modelo base entrenado en texto convencional a un dominio de codificación tan específico como el braille contraído, manteniendo una fracción muy alta del rendimiento que el modelo original alcanza en inglés estándar (el 93,8 % de la media de cuatro tareas). Además, publica un conjunto de evaluaciones propios, BrailleBench, y versiones convertidas de ARC-E, ARC-C, PIQA y BrailleSwag en Grado 2, lo que facilita la comparación con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) |
| Parametros totales | 144.192.782 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (braille UEB Grado 2) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento
El modelo parte de Boris-2, un transformer causal de 144 millones de parámetros entrenado sobre ClimbMix-400B-Shuffle, FineWeb-Edu y Cosmopedia. La conversion a braille Grado 2 se hizo en dos etapas documentadas por el autor. La primera es un ajuste de vocabulario y edicion de pesos sin pasos de gradiente: se mapean 32.049 de los 32.768 tokens de Boris-2, conservando los 210.938 bigramas y 23.437 trigramas del componente Boris2NGram sin reindexar; se trasplantan 110 embeddings de contracciones y celdas braille en `embed_tokens`; y se sintetizan indicadores de prefijo UEB mediante aritmetica vectorial lineal sobre 4.649 pares de palabras. Con esta edicion, sin entrenamiento adicional, la media de cuatro tareas en Grado 2 pasa de 32,72 a 48,25.

La segunda etapa es un ajuste fino de 488 pasos con unos 15 millones de tokens (el 0,0075 % del preentrenamiento de Boris-2) sobre prosa de ClimbMix, FineWeb-Edu y Cosmopedia traducida a braille con `liblouis` (tabla `en-ueb-g2.ctb`), mas texto sintetico de geometria de puntos, ejecutado en una unica RTX 3060. La `val_loss` en Grado 2 baja de 4,3468 a 2,8560 (perplejidad 4,4 veces menor) y la media de cuatro tareas sube a 50,35. No se documentan fases de RLHF, DPO ni alineamiento por instrucciones.

## Capacidades
- Generacion de texto en braille UEB Grado 2 (contraido) como modelo base de continuacion.
- Mapeo de vocabulario a cadenas braille canonicas segun la tabla `liblouis` `en-ueb-g2.ctb`.
- Manejo de contracciones braille y de indicadores de prefijo (`⠠`, `⠠⠠`, `⠼`).
- Evaluacion de conocimiento y sentido comun en braille mediante los splits `g2` de ARC-E, ARC-C, PIQA, BrailleSwag y BrailleBench.
- No dispone de modo de razonamiento explicito, vision, audio, tool calling ni function calling.
- No soporta conversacion ni seguimiento de instrucciones.

## Casos de uso
- Generacion de corpus braille para pruebas: el modelo puede producir texto braille Grado 2 de forma masiva para construir conjuntos de evaluacion o entrenar otros sistemas, dado que su uso es de continuacion de lenguaje.
- Traduccion asistida por modelo base: como etapa intermedia en pipelines que convierten texto ingles a braille, evaluando y puntuando candidatos de contraccion con las probabilidades del modelo.
- Evaluacion comparativa de codificacion braille: sirve como referencia para medir la calidad de otros conversores o modelos en las tareas de BrailleBench y las versiones braille de benchmarks conocidos.
- Investigacion en edicion de pesos: su pipeline de ajuste de vocabulario y pesos sin pasos de gradiente es replicable para adaptar modelos pequenos a dominios de codificacion poco representados, como tablas de caracteres o alfabetos especiales.
- Desarrollo de interfaces accesibles: como componente de generacion en herramientas que producen contenido braille Grado 2 a partir de texto, siempre con supervision humana y comprobacion de contracciones.
- Deteccion de errores de puntos: con la informacion sintetica de geometria de puntos usada en entrenamiento, el modelo puede apoyar tareas de puntuacion o coherencia de celdas braille, aunque su rendimiento en DotSense (32,06) es bajo.

## Benchmarks y rendimiento

| Benchmark (Grado 2) | Items | Boris-2 (UTF-8 G2) | G1 (sobre G2) | G2 editado en pesos | G2 ajustado (`main`) | Referencia Boris-2 en ingles |
|---|---:|---:|---:|---:|---:|---:|
| ARC-E-Braille | 2.376 | 25,84 | 29,80 | 51,01 | 54,29 | 59,68 |
| ARC-C-Braille | 1.172 | 22,44 | 23,21 | 30,97 | 30,03 | 31,74 |
| PIQA-Braille | 1.838 | 52,99 | 54,24 | 67,63 | 69,86 | 72,96 |
| BrailleSwag | 10.042 | 29,60 | 28,13 | 43,37 | 47,21 | 50,24 |
| Media de 4 tareas | 15.428 | 32,72 | 33,85 | 48,25 | 50,35 | 53,66 |
| BrailleBench ContractionBench | no disponible | no disponible | no disponible | no disponible | 70,49 | no disponible |
| BrailleBench DotSense | no disponible | no disponible | no disponible | no disponible | 32,06 | no disponible |
| BrailleBench BrailleQA | no disponible | no disponible | no disponible | no disponible | 32,50 | no disponible |

Todos los valores son `acc_norm` en zero-shot, con pesos bfloat16 y normalizacion por longitud de caracteres o celdas, declarados por el autor (verificados: no). No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 144 millones de parametros, en bfloat16 el modelo ocupa unos 0,29 GB de pesos, mas memoria para activaciones y contexto; en cuantizacion de 8 bits, unos 0,15 GB, y en 4 bits, unos 0,08 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el propio autor lo ajusto en una RTX 3060.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4090, tarjetas de portatiles con 4 GB o mas y, previsiblemente, en hardware integrado.
- Opciones de despliegue: `transformers` (libreria oficial indicada, con `custom_code`); no se documentan soporte directo en vLLM, llama.cpp, Ollama ni TGI, y la existencia de codigo personalizado complica su conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay modelos comparables publicados en la informacion disponible. Como referencia interna de la propia familia OpenCerebral:

| Modelo | Parametros | Tarea | Media 4 tareas G2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Boris-For-Braille-G2 | 144,2 M | Braille UEB Grado 2 | 50,35 | Apache 2.0 | Hugging Face |
| Boris-For-Braille-G1 | no disponible | Braille UEB Grado 1 | 33,85 (sobre G2) | Apache 2.0 | Hugging Face |
| Boris-2 (raw UTF-8 G2) | 144,2 M | Texto UTF-8 de G2 | 32,72 | no disponible | Hugging Face |
| Boris-2 (ingles) | 144,2 M | Ingles estandar | 53,66 | no disponible | Hugging Face |

## Limitaciones y advertencias
- Modelo base: no sigue instrucciones ni mantiene conversacion; cualquier uso requiere plantillas de continuacion y supervision.
- Riesgo de alucinacion y de contracciones incorrectas, especialmente en Dominio DotSense (32,06) y BrailleQA (32,50), donde el rendimiento es bajo.
- Rendimiento inferior al de Boris-2 en ingles estandar: 50,35 frente a 53,66 en la media de cuatro tareas.
- Solo ingles y solo braille UEB Grado 2; no cubre Grado 1 con calidad competitiva ni otros idiomas.
- Longitud de contexto no documentada, lo que limita la planificacion de inferencia con textos largos.
- Requiere `trust_remote_code` por el codigo personalizado (`Boris2NGram`, `boris2`), con la precaucion de seguridad habitual.
- Licencia Apache 2.0: permite uso comercial, pero el rendimiento bajo en tareas de comprension aconseja no usarlo en produccion sin validacion.
- Los benchmarks son declarados por el autor y no estan verificados; no hay comparativas independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/opencerebral/Boris-For-Braille-G2
- Organizacion en Hugging Face: https://huggingface.co/opencerebral
- Modelo base Boris-2: https://huggingface.co/opencerebral/Boris-2
- Version Grado 1: https://huggingface.co/opencerebral/Boris-For-Braille-G1
- Dataset BrailleBench: https://huggingface.co/datasets/opencerebral/BrailleBench
- Dataset ARC-E-Braille: https://huggingface.co/datasets/opencerebral/ARC-E-Braille
- Dataset ARC-C-Braille: https://huggingface.co/datasets/opencerebral/ARC-C-Braille
- Dataset PIQA-Braille: https://huggingface.co/datasets/opencerebral/PIQA-Braille
- Dataset BrailleSwag: https://huggingface.co/datasets/opencerebral/BrailleSwag
- Wiki de Kunix: https://wiki.kunix.org/
- Sitio de OpenCerebral: https://oc.kunix.org/
- Licencia: https://huggingface.co/opencerebral/Boris-For-Braille-G2/blob/main/LICENSE
