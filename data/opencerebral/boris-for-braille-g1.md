# opencerebral/Boris-For-Braille-G1

## Resumen
Boris-For-Braille-G1 es un modelo de lenguaje causal de 144 millones de parametros desarrollado por OpenCerebral, derivado directamente de Boris-2 mediante una conversion sin perdida a braille Unicode de seis puntos (UEB Grado 1, no contraido). No se ha entrenado ni modificado ningun peso: toda la adaptacion al braille reside en el `tokenizer.json`, con un normalizador y un decodificador implementados en Rust que operan de forma bidireccional. El objetivo es dotar a un modelo pequeno de capacidad nativa para leer y generar braille UEB Grado 1 (U+2800–U+283F) manteniendo distribuciones de tokens casi identicas a las del modelo original en texto en ingles. Es relevante por su enfoque de "paridad sin reentrenamiento": consigue una media de 53,75 en `acc_norm` en cuatro tareas braille convertidas, ligeramente por encima del propio Boris-2 en ingles (53,66), con un coste de descarga de solo 0,6 GB. La longitud de contexto es de 2048 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (SwiGLU, atencion multi-cabeza con 8 cabezas de 64) con conv Canon de 3 tomas sobre QKV y tabla de n-gramas bigrama/trigrama antes del bloque 2 |
| Parametros totales | 143,7 M (metadatos del Hub: 144.192.782); 111,9 M en bloques, 16,8 M en embeddings atados y 15,0 M en tabla de n-gramas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se declaran cuantizaciones oficiales) |
| Idiomas soportados | ingles (en); entorno braille UEB Grado 1 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda integramente la arquitectura y los pesos de Boris-2: 31 capas de ancho d512, 8 cabezas de atencion de dimension 64, capas feed-forward SwiGLU con dimension interna 1664 y un vocabulario ByteLevel BPE de 32.768 tokens. Como peculiaridades destacan una convolucion Canon causal de 3 tomas aplicada a las proyecciones QKV y una tabla exacta de bigramas y trigramas insertada antes del bloque 2, que aporta unos 15,0 M de parametros. El total de 143,7 M se reparte en 111,9 M de bloques, 16,8 M de embeddings atados y los 15,0 M de la tabla de n-gramas.

La adaptacion al braille no implica entrenamiento: se han realizado 0 pasos de ajuste sobre Boris-2. El normalizador de entrada deja pasar ASCII en ingles sin cambios y convierte braille Unicode UEB Grado 1 (espacios U+2800, indicadores numericos, terminadores de Grado 1, mayusculas de letra, palabra y pasaje, y puntuacion UEB) a ASCII antes del BPE ByteLevel, con una paridad de tokens del 99,87 % al 100,0 % frente a conversiones de `liblouis` en ARC y PIQA Grado 1. El decodificador ejecuta el decodificador ByteLevel original, fusiona piezas entre fronteras de tokens y emite braille Unicode UEB Grado 1 oficial segun ICEB. No se documentan datos de entrenamiento del modelo base ni procesos de RLHF o DPO.

## Capacidades
- Generacion de texto en ingles sobre contexto de hasta 2048 tokens, en modo continuacion de texto (es un modelo base, no ajustado a instrucciones ni a chat).
- Lectura y escritura nativa de braille UEB Grado 1 en Unicode (U+2800–U+283F) a traves del tokenizador, sin reentrenamiento.
- Normalizacion de entrada braille a ASCII y emision de braille oficial ICEB UEB Grado 1 a la salida.
- Exportacion de braille generado a BRF (North American Braille ASCII, 40x25, con `\r\n`, saltos de pagina `\x0c` y cabecera opcional `ESC D` de Index Braille) y a XML PEF mediante `emboss.py`.
- Razonamiento basico y respuesta a tareas de opcion multiple evaluadas en formato braille (ARC-E, ARC-C, PIQA, BrailleSwag).
- Deteccion y respeto de capitalizacion UEB (indicadores de letra, palabra y pasaje) y de secuencias numericas.
- No dispone, segun la informacion disponible, de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Generacion de libros y apuntes en braille Grado 1: el modelo puede continuar o completar texto educativo y narrativo en braille sin contraer, escribiendo directamente braille Unicode; la exportacion a BRF permite llevar el resultado a una impresora de relieve sin pasos intermedios.
- Accesibilidad en interfaces de lectura: conversion y autocompletado de contenido en braille no contraido para lectores principiantes o para idiomas donde el Grado 1 es el estandar, usando el contexto de 2048 tokens para mantener coherencia en parrafos y listas.
- Higiene y normalizacion de corpus braille: dado que el normalizador traduce braille UEB Grado 1 a ASCII y el decodificador vuelve a braille, el modelo puede usarse como referencia de conversion y verificacion de ficheros braille con indicadores de mayuscula, numeros y puntuacion.
- Evaluacion comparativa de modelos en braille: las tareas BrailleBench (DotSense, ContractionBench, BrailleQA) y las versiones braille de ARC, PIQA y BrailleSwag permiten medir paridad contra Boris-2 en ingles; con 0,6 GB de descarga es viable ejecutar barridos completos en una sola GPU de consumo.
- Investigacion en tokenizacion multimodal de escritura: el caso ilustra como un tokenizador Rust con normalizador y decodificador bidireccionales puede anadir un sistema de escritura completo sin modificar pesos; util como linea base para experimentos similares con otros sistemas de escritura.
- Traduccion asistida ASCII a braille para material didactico: partiendo de texto en ingles ya disponible, el modelo en modo continuacion puede producir la version braille Grado 1 alineada con el original, y el script `emboss.py` genera directamente ficheros PEF para imprentas de relieve.
- Protocolo y documentacion tecnica en braille no contraido: generacion de notas breves, etiquetas y procedimientos en braille para paneles fisicos o documentacion de taller, donde el Grado 1 es preferible por legibilidad y facilidad de edicion.

## Benchmarks y rendimiento
Resultados declarados por el autor (zero-shot, pesos en bfloat16, `acc_norm` normalizado por longitud de caracteres/celdas, conjuntos de validacion y test completos):

| Benchmark | Items | Boris-2 (ingles) | Boris-2 (UTF-8 G1 crudo) | Boris for Braille (G1) |
|---|---:|---:|---:|---:|
| ARC-E-Braille | 2.376 | 59,68 | 27,27 | 59,89 |
| ARC-C-Braille | 1.172 | 31,74 | 23,04 | 32,08 |
| PIQA-Braille | 1.838 | 72,96 | 52,23 | 73,07 |
| BrailleSwag | 10.042 | 50,24 | 28,83 | 49,95 |
| Media de 4 tareas | 15.428 | 53,66 | 32,84 | 53,75 |

En Grado 2 contraido (splits completos `g2`), esta variante G1 obtiene una media de 33,85, cercana al 32,72 de Boris-2 en UTF-8 crudo, motivo por el que existe la version especifica Boris-For-Braille-G2.

BrailleBench (capacidades nativas en braille, `acc_norm`):

| Tarea | Items | Boris-2 (EN) | Boris for Braille (G1) |
|---|---:|---:|---:|
| DotSense | 262 | 30,92 | 42,75 |
| ContractionBench (equiparado en longitud) | 122 | 24,59 | 36,89 |
| BrailleQA | 40 | 27,50 | 27,50 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 para pesos (143,7 M de parametros) mas la tabla de n-gramas y la memoria de la cache KV para 2048 tokens, que es pequena; en la practica cabe por debajo de 1 GB en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funcionan RTX 3060, RTX 4090, A100 o H100 sin aprovecharlas por cuello de memoria, por lo que en estos aceleradores el limite sera de latencia y no de capacidad.
- Ejecucion en CPU: completamente viable; el modelo es lo bastante pequeno para inferencia interactiva en CPU en tareas cortas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (el tokenizador requiere `tokenizer.json` y el codigo personalizado incluido en el repositorio); para otros motores (vLLM, TGI, llama.cpp, Ollama) no se documenta soporte oficial ni conversion a GGUF, por lo que habria que generarla y validar la paridad del tokenizador.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones. Por tamano (144 M) y contexto (2048), se espera un coste por token muy bajo, pero no hay cifras oficiales que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Braille UEB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris-For-Braille-G1 | 143,7 M | 2048 | Grado 1 nativo en tokenizador | Apache 2.0 | Hugging Face, 0,6 GB |
| Boris-For-Braille-G2 | no disponible | no disponible | Grado 2 contraido | no disponible en la informacion | Hugging Face, enlazado desde la model card |
| Boris-2 | 144 M (mismo peso) | 2048 | Solo ASCII ingles; braille UTF-8 crudo se degrada (32,84 de media) | no disponible en la informacion | Hugging Face |
| Modelos generalistas de 100–200 M en ingles | rango similar | 1024–4096 tipicamente | sin soporte braille | variable | amplia |

En la informacion disponible no se han identificado otros modelos de codigo abierto con soporte braille nativo comparable, por lo que la comparativa se limita a las variantes de la propia familia Boris.

## Limitaciones y advertencias
- Es un modelo base: continua texto, no sigue instrucciones ni mantiene conversaciones de chat; para tareas guiadas hay que disenar prompts de continuacion o aplicar un ajuste posterior.
- No esta adaptado a braille Grado 2 contraido: en los splits `g2` obtiene 33,85 de media, lejos de sus 53,75 en Grado 1; para libros impresos en braille contraido debe usarse Boris-For-Braille-G2.
- Solo cubre el ingles y el braille UEB de seis puntos (U+2800–U+283F); no se documentan soportes multilingues ni otros estandares de braille nacionales.
- La paridad de tokens del normalizador es del 99,87 % al 100,0 % frente a `liblouis` en ARC/PIQA Grado 1, lo que deja un margen residual de discrepancias en casos de entrada no vistos.
- Con 144 M de parametros, el conocimiento factual y la logica de multiples pasos son limitados; BrailleQA obtiene 27,50, la misma cifra que el modelo base, lo que sugiere que el tokenizador no mejora el razonamiento, solo la representacion.
- Riesgo de alucinacion en continuaciones largas tipico de un modelo causal pequeno; conviene verificar el texto braille generado antes de embosserlo.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye `custom_code` y depende de `tokenizer.json` y `build_tokenizer.py`; los pesos por si solos no reproducen el comportamiento braille si se carga un tokenizador alternativo.
- No se documentan sesgos especificos ni evaluaciones de seguridad; la base Boris-2 tampoco dispone de datos de entrenamiento publicados en esta ficha.
- Los resultados de benchmarks son declarados por el autor y figuran con `verified: false` en el model-index.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/opencerebral/Boris-For-Braille-G1
- Organizacion en Hugging Face: https://huggingface.co/opencerebral
- Modelo base Boris-2: https://huggingface.co/opencerebral/Boris-2
- Variante Grado 2 (contraido): https://huggingface.co/opencerebral/Boris-For-Braille-G2
- Dataset BrailleBench: https://huggingface.co/datasets/opencerebral/BrailleBench
- Dataset ARC-E-Braille: https://huggingface.co/datasets/opencerebral/ARC-E-Braille
- Dataset ARC-C-Braille: https://huggingface.co/datasets/opencerebral/ARC-C-Braille
- Dataset PIQA-Braille: https://huggingface.co/datasets/opencerebral/PIQA-Braille
- Dataset BrailleSwag: https://huggingface.co/datasets/opencerebral/BrailleSwag
- Wiki de OpenCerebral: https://wiki.kunix.org/
- Sitio de OpenCerebral: https://oc.kunix.org/
- Licencia Apache 2.0: https://huggingface.co/opencerebral/Boris-For-Braille-G1/blob/main/LICENSE
