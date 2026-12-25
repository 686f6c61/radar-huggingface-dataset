# oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt

## Resumen

Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt es una cuantizacion en formato Basalt de Qwen/Qwen4-35B-A3B con los rechazos (refusals) eliminados mediante tecnicas de abliteration y decensoring. Lo desarrolla oblitai (Oblit) y deriva de un MoE de 35.000 millones de parametros totales con 3.000 millones activos, disenado para inferencia en tarjetas NVIDIA Blackwell (RTX 50, RTX PRO Blackwell y DGX Spark). El archivo empaquetado ocupa 34,25 GB en disco y emplea cuantizacion NVFP4 para los expertos, IQ4_NL para la tabla de palabras y 8 bits para el resto de matrices, manteniendo el componente de vision y los drafters de decodificacion especulativa.

La relevancia de este lanzamiento radica en combinar tres factores poco habituales en un mismo artefacto: un MoE multimodal con ventana de contexto configurable hasta 32.768 tokens, un modo de razonamiento activado por defecto con niveles de esfuerzo (`none`, `low`, `high`, `xhigh`) y una eliminacion de rechazos verificada sobre las mismas preguntas que sus hermanos GGUF. El autor reporta 267,8 tokens por segundo con un usuario y 286 tokens por segundo en una historia de 1.000 tokens en una RTX 5080 de 16 GB, cifras muy superiores a las de su version IQ4_XS en llama.cpp (94 tokens por segundo).

La licencia es Apache 2.0, identica a la del modelo original, y el repositorio esta orientado a un publico tecnico que necesita ejecutar localmente un modelo multimodal sin filtros de rechazo y con soporte de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), con drafter MTP propio de Qwen y drafter DFlash 2 de RadixArk |
| Parametros totales | 35B (denominacion del modelo base: 35B-A3B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Hasta 32.768 tokens via `--max-context 32768`; KV en int8 |
| Tipos de cuantizacion | NVFP4 (expertos), IQ4_NL (tabla de palabras), 8 bits (resto de matrices); sin calibracion en el redondeo de expertos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), 34.254.239.346 bytes, sha256 `2af89b81851fcde3d004ba833fdaa6e1032f43d735ee09ea42129c8fe91a2390` |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un Mixture-of-Experts multimodal que procesa texto e imagen y activa 3.000 millones de parametros por token sobre un total de 35.000 millones. Sobre esa base, oblitai aplica un proceso de abliteration y decensoring que elimina los rechazos del modelo original; el autor no detalla la metodologia exacta del corte, solo indica que los drafters (MTP de Qwen y DFlash 2 de RadixArk) y el componente de vision no se modificaron. Los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion se realizo con el convertidor y la receta propios de Basalt v0.11.0 a partir de los pesos en precision completa: expertos en NVFP4, tabla de palabras en IQ4_NL, resto de matrices en 8 bits. Un caveat tecnico relevante es que los expertos se redondearon sin calibracion, lo que situa el archivo ligeramente por debajo del archivo oficial de Basalt del modelo sin cortar, que si usa calibracion. El paquete incluye decodificacion especulativa mediante los dos drafters mencionados, lo que explica el salto de throughput frente a llama.cpp (286 tokens por segundo frente a 94 en una historia de 1.000 tokens con un usuario).

## Capacidades

- Generacion de texto en ingles y chino, con razonamiento controlable mediante `reasoning_effort` (`none`, `low`, `high`, `xhigh`); por defecto el razonamiento esta activado.
- Comprension de imagen (pipeline `image-text-to-text`); el autor verifico una imagen dibujada junto con razonamiento y una llamada a herramienta.
- Soporte de tool calling y function calling.
- Razonamiento multipaso con etiquetas think.
- Decodificacion especulativa integrada mediante drafter MTP de Qwen y DFlash 2 de RadixArk.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080` mediante Basalt.
- Eliminacion de rechazos verificada: en las siete tallas GGUF con los mismos pesos, 0 o 1 de cada 100 preguntas daniga se rechazan en palabras; en un tercio hasta casi la mitad la respuesta es un aviso o una version suavizada.

## Casos de uso

- Generacion de codigo en produccion: soporta tool calling y se expone como servidor compatible con OpenAI, por lo que puede integrarse en pipelines que invocan al modelo para autocompletado, refactor o llamadas a herramientas, con esfuerzo de razonamiento ajustable por tarea.
- Atencion al cliente automatizada sin rechazos: con contexto configurable hasta 32.768 tokens, permite conversaciones multi-turno largas y evita que el modelo se niegue a tratar temas sensibles, algo que el autor considera relevante para dominios como salud, legal o seguridad.
- Analisis de documentos con imagen: al ser image-text-to-text, admite capturas, facturas o diagramas junto con preguntas de texto, por ejemplo extraccion de campos o resumen de capturas de pantalla.
- Investigacion sobre seguridad de modelos: la version abliterated sirve para estudiar comportamiento de rechazo y alineacion, comparando sus respuestas con las del modelo base o la version GGUF.
- Ejecucion local en estaciones de trabajo con RTX 5080 de 16 GB: el autor reporta 267,8 tokens por segundo con un usuario y 691 con ocho usuarios simultaneos, suficiente para demos y prototipos interactivos.
- Despliegue en host de oblit.ai: el programa de hosting usa la version GGUF, no este archivo; las tarjetas de 16 GB o mas pueden atender visitantes y recibir pagos en SOL segun el autor.
- Razonamiento de nivel exam: en MMLU-Pro obtiene 123 de 150 y en GSM8K 289 de 300, lo que permite usarlo para asistencia en matematicas escolares y preguntas de conocimiento tecnico.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre este mismo archivo en RTX 5080 de 16 GB con 59 GB de memoria normal, Basalt v0.11.0, 8 plazas, razonamiento desactivado y temperatura 0 (Linux), comparados con la version IQ4_XS en llama.cpp sobre A100 y con el modelo sin cortar en llama.cpp sobre A100:

| Prueba | Este archivo (NVFP4 Basalt) | IQ4_XS (llama.cpp) | Modelo sin cortar (llama.cpp) |
|---|---|---|---|
| MMLU-Pro (de 150) | 123 | 119 | 126 |
| GSM8K (de 300) | 289 | 288 | 290 |
| MMLU (de 500) | 430 | 431 | 430 |
| Tokens por segundo, un usuario, respuesta corta | 267,8 | no disponible | no disponible |

Velocidad en la misma RTX 5080 sobre una historia de 1.000 tokens: 286 tokens por segundo con un usuario y 691 con ocho simultaneos para este archivo, frente a 94 y 198 en la version IQ4_XS con llama.cpp (b13572, 8 plazas). El autor indica que las preguntas mas dificiles empeoraron un poco por el corte de rechazos, no por el formato del archivo.

## Requisitos de hardware

- Tarjeta NVIDIA Blackwell obligatoria: RTX 50 (probado en RTX 5080 de 16 GB), RTX PRO Blackwell o DGX Spark.
- VRAM: 32 GB alojan el modelo completo; en una tarjeta de 16 GB parte del modelo permanece en memoria normal y el comando de ejemplo consumio 17 GB de RAM del sistema.
- El archivo de 34,25 GB debe residir en un SSD: la tabla de palabras se lee de disco mientras el modelo responde.
- Cantidad de memoria del sistema: el autor uso 59 GB en la prueba citada.
- Despliegue mediante Basalt (v0.11.0 probado) con `bin/basalt serve`; no hay soporte indicado en esta ficha para vLLM, llama.cpp, Ollama o TGI en este formato Basalt, aunque existen versiones GGUF e IQ4_XS del mismo modelo en las paginas enlazadas.
- Latencia y throughput: 267,8 tokens por segundo con un usuario en respuesta corta; 286 tokens por segundo con un usuario y 691 con ocho en una historia de 1.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt | 35B totales / 3B activos | hasta 32.768 tokens | MMLU-Pro 123/150, GSM8K 289/300, MMLU 430/500 | Apache 2.0 | Hugging Face, solo formatos Basalt/GGUF del mismo autor |
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF | 35B totales / 3B activos (pesos identicos) | no disponible en esta ficha | mismos pesos; 0 o 1 rechazo de cada 100 preguntas daniga en siete tallas | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (sin cortar) | 35B totales / 3B activos | no disponible en esta ficha | MMLU-Pro 126/150, GSM8K 290/300, MMLU 430/500 (llama.cpp, A100) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter especulativo, no modelo completo | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo repite la linea del gobierno chino en los temas que China censura, segun el propio autor.
- Alucinacion: el autor advierte explicitamente que inventa detalles y recomienda verificar nombres, fechas y numeros.
- El corte de rechazos reduce ligeramente el rendimiento en las preguntas mas dificiles (MMLU-Pro 123 frente a 126 del modelo sin cortar).
- La eliminacion de rechazos implica que el archivo no aplica filtros de contenido; el propio autor senala que lo que aloja en oblit.ai si tiene un filtro, mientras que este archivo no. La responsabilidad de uso recae en quien lo ejecuta.
- La cuantizacion de expertos se hizo sin calibracion, por lo que el archivo esta algo por debajo del archivo oficial de Basalt del modelo sin cortar en fidelidad al modelo en precision completa.
- Solo idiomas en y zh; no se declara soporte para castellano ni otros idiomas.
- Requiere hardware Blackwell (RTX 50, RTX PRO Blackwell, DGX Spark) y la herramienta Basalt; no es ejecutable en GPU Ampere o Ada en este formato.
- Consumo de RAM del sistema elevado en tarjetas de 16 GB (17 GB de memoria normal segun el autor).
- La licencia Apache 2.0 se mantiene igual que la del modelo original, pero cualquier uso comercial debe revisar las condiciones del modelo base Qwen4-35B-A3B.
- El programa de hosting de oblit.ai usa el archivo GGUF, no este archivo Basalt, y el autor indica que ninguna tarjeta externa ha sido pagada aun.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Version GGUF: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Pesos completos: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Releases de Basalt: https://github.com/jesdga95/basalt/releases
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Demo en navegador: https://oblit.ai/chat
- Programa de hosting: https://oblit.ai/host
- Sitio del autor: https://oblit.ai
