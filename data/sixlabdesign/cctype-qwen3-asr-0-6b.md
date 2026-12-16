# SIXlabdesign/cctype-qwen3-asr-0.6b

## Resumen

`SIXlabdesign/cctype-qwen3-asr-0.6b` es un espejo y redistribucion del modelo de reconocimiento automatico del habla (ASR) `Qwen/Qwen3-ASR-0.6B`, desarrollado por el equipo Qwen (Alibaba Cloud, Tongyi Lab). El modelo combina un codificador de audio con un modelo de lenguaje Qwen3 de 0,6 mil millones de parametros que genera la transcripcion directamente, con puntuacion, en 30 idiomas y 22 dialectos del chino. Ademas acepta contexto en texto libre (por ejemplo, listas de nombres propios y terminos tecnicos) que utiliza durante la transcripcion para reducir errores en entidades.

Este repositorio concreto no es un entrenamiento nuevo: Sixlab lo replica byte a byte y anade una copia cuantizada en 8 bits para **ccVox**, una aplicacion nativa de dictado para macOS que ejecuta el modelo con MLX sobre Apple Silicon. Su relevancia practica es que ofrece una ruta de inferencia local en Mac con dos variantes de pesos (`original/` en bfloat16 y `8bit/` en MLX) y mediciones propias de latencia y tasa de error de caracteres.

La licencia es Apache 2.0, la misma que el modelo original, y el repositorio ocupa 2,7 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (caracteristicas tipo Whisper: 128 bins log-mel, ventana de 25 ms, hop de 10 ms) + modelo de lenguaje Qwen3 de 0,6B |
| Parametros totales | 0,6B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin modificar (`original/`) y MLX 8 bits con grupos de 64 (`8bit/`) |
| Idiomas soportados | 30 idiomas y 22 dialectos del chino; la model card declara zh y en; se destaca el manejo de chino e ingles mezclados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX; `original/` con nombres de clave de Qwen `thinker.…` y convoluciones en layout PyTorch, `8bit/` con nombres MLX, convoluciones channels-last y capa de salida atada a los embeddings) |

Datos adicionales del repositorio:

| Aspecto | Valor |
|---|---|
| Tamano de `original/` | aprox. 1,9 GB |
| Tamano de `8bit/` | aprox. 840 MB |
| Libreria | mlx |
| Pipeline | automatic-speech-recognition |
| Tokenizador | Qwen2 byte-level BPE (`vocab.json`, `merges.txt`, `tokenizer_config.json`) |
| Formato de prompt | plantilla de chat de Qwen; contexto en el turno system, audio en el turno user; respuesta con formato `language Chinese<asr_text>…` |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder implicito: un codificador de audio extrae caracteristicas con la misma configuracion que Whisper (128 bins log-mel, ventana de 25 ms, hop de 10 ms) y esas representaciones alimentan un modelo de lenguaje Qwen3 de 0,6B que escribe la transcripcion de forma autorregresiva, incluyendo puntuacion. El prompt se construye con la plantilla de chat de Qwen: el contexto opcional (nombres, terminos) va en el turno de sistema y el audio en el turno de usuario. La salida incluye una etiqueta de idioma seguida del texto transcrito.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del espejo no los detalla y remite al modelo original. La innovacion destacable a nivel de uso es el **contexto en texto libre**: el usuario puede pasar una lista de nombres y terminos que el modelo consulta al transcribir, lo que mejora la exactitud en vocabulario especifico. Sixlab anade una cuantizacion afim de MLX sobre todas las capas lineales y de embeddings con grupos de 64, implementada en `Tools/qwen3-asr/quantize.py` del repositorio ccVox, y verificada contra la implementacion de referencia `mlx-qwen3-asr` (texto identico en las frases de prueba en ambas variantes).

## Capacidades

- Transcripcion de voz a texto con puntuacion automatica.
- Cobertura de 30 idiomas y 22 dialectos del chino, con buen comportamiento en chino e ingles mezclados en la misma frase.
- Contexto en texto libre (lista de nombres y terminos) que el modelo usa durante la transcripcion.
- Salida con etiqueta de idioma y texto transcrito en el formato `language <idioma><asr_text>…`.
- Ejecucion local en Apple Silicon mediante MLX.
- Dos variantes de pesos: bfloat16 sin modificar y 8 bits, con la misma precision reportada en las pruebas del autor.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la propia transcripcion.

## Casos de uso

- **Dictado nativo en macOS**: es el caso para el que se creo el repositorio; ccVox lo ejecuta con MLX sobre Apple Silicon y ofrece las variantes original y 8 bits, con 310-490 ms por frase de 4-8 s de voz.
- **Transcripcion de reuniones en chino e ingles**: el modelo maneja frases mezcladas en ambos idiomas con una tasa de error de caracteres del 1,6-2,4 % en las pruebas del autor sobre frases dictadas.
- **Transcripcion con vocabulario especifico**: pasar listas de nombres propios, marcas o terminos tecnicos como contexto en el turno de sistema reduce errores en entidades que un ASR generico suele deformar.
- **Subtitulado y notas de voz en movil o portatil**: la variante 8 bits ocupa unos 840 MB y procesa una frase de 4-8 s en 310 ms en un Apple M3, lo que permite transcripcion casi en tiempo real en local sin conexion.
- **Aplicaciones de accesibilidad**: dictado por voz en sistemas macOS para usuarios con dificultades de escritura, con inferencia completamente local y sin enviar audio a la nube.
- **Procesado por lotes de audio corto**: integracion en scripts o servicios que transcriban notas de voz, mensajes de voz o clips cortos en chino o ingles, aprovechando la licencia Apache 2.0 para uso comercial.
- **Transcripcion en entornos sin conectividad**: al ejecutarse con MLX en local, es adecuado para escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech, etc.) en la informacion disponible. El autor si publica una medicion propia de ccVox sobre 10 frases dictadas en chino y 10 frases mixtas chino-ingles (un solo hablante, Apple M3, vocabulario como contexto, activaciones float16):

| Variante | CER chino | CER mixto | Tiempo por frase (4-8 s de voz) |
|---|---|---|---|
| `original/` | 0,0 % | 2,4 % | 490 ms |
| `8bit/` | 0,0 % | 1,6 % | 310 ms |

El autor advierte que, con solo 10 frases, un caracter de diferencia mueve la tasa de error aproximadamente 0,8 puntos, por lo que ambas variantes son practicamente equivalentes en precision. No se proporcionan datos de throughput en otros idiomas ni en otros equipos.

## Requisitos de hardware

- **VRAM / memoria unificada**: aproximadamente 1,9 GB para la variante `original/` en bfloat16 y unos 840 MB para la variante `8bit/`.
- **Plataforma objetivo**: Apple Silicon (macOS) mediante MLX; el autor reporta mediciones en un Apple M3.
- **GPU recomendadas**: no se documentan GPU de NVIDIA; el modelo esta empaquetado para MLX (Apple Silicon). No hay datos sobre CUDA, vLLM ni TGI.
- **Cabe en consumer GPU**: si, en cualquier Mac con Apple Silicon por el tamano de los pesos; no hay informacion sobre GPUs de consumo x86.
- **Opciones de despliegue**: MLX (libreria indicada en el repositorio), implementacion en Swift dentro del repositorio ccVox (`Packages/Qwen3ASR`) y la implementacion de referencia `mlx-qwen3-asr`. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 490 ms por frase de 4-8 s de voz con `original/` y 310 ms con `8bit/` en Apple M3, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `SIXlabdesign/cctype-qwen3-asr-0.6b` | 0,6B | 30 idiomas, 22 dialectos chinos (declarados zh/en) | Apache 2.0 | Hugging Face, MLX | Espejo y cuantizacion 8 bits del modelo de Qwen |
| `Qwen/Qwen3-ASR-0.6B` | 0,6B | 30 idiomas, 22 dialectos chinos | Apache 2.0 | Hugging Face | Modelo original de Qwen; pesos byte a byte identicos a `original/` |
| `SIXlabdesign/ccvox-qwen3-asr-1.7b` | 1,7B | 30 idiomas, 22 dialectos chinos | Apache 2.0 | Hugging Face, MLX | Version mayor del mismo modelo, tambien espejo de Qwen para ccVox |
| Whisper (variantes de 0,7B-1,5B) | 0,7B-1,5B | decenas de idiomas | MIT | Hugging Face, multiples runtimes | No se dispone de comparacion numerica en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento (WER/CER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- **Datos de evaluacion muy limitados**: las cifras de CER y latencia provienen de 10 frases dictadas por un solo hablante en un Apple M3; no son representativas de poblaciones, acentos o condiciones acusticas diversas.
- **Riesgo de alucinacion y traduccion**: el autor indica que una cuantizacion a 4 bits del modelo de 1,7B hacia que, en ocasiones, el modelo respondiera en ingles en lugar de transcribir el chino escuchado; por ese motivo no se ofrece variante de 4 bits. Conviene validar la variante 8 bits en produccion.
- **Idiomas**: aunque la model card declara 30 idiomas y 22 dialectos chinos, los tags del repositorio solo listan zh y en, y no hay evaluacion publicada para el resto.
- **Sin datos de contexto maximo**: no se indica la longitud maxima de audio ni de contexto soportada.
- **Dependencia de plataforma**: el repositorio esta empaquetado para MLX (Apple Silicon); no se documenta soporte para CUDA, vLLM, llama.cpp ni Ollama.
- **Licencia**: Apache 2.0, permisiva para uso comercial, con la obligacion de conservar avisos de licencia y atribucion; el modelo original es obra del equipo Qwen y este repositorio solo lo replica y cuantiza.
- **Sesgos**: no se documentan sesgos especificos; al ser un modelo de reconocimiento del habla, hereda los sesgos de sus datos de entrenamiento, no detallados.
- **Uso en produccion**: al tener 0 descargas y 1 like, la adopcion y el mantenimiento del repositorio no estan contrastados; para produccion conviene partir del modelo oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIXlabdesign/cctype-qwen3-asr-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Variante de 1,7B del mismo autor: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-1.7b
- Implementacion de referencia MLX: `mlx-qwen3-asr` (mencionada en la model card, sin URL directa en la informacion disponible)
- Repositorio ccVox (aplicacion macOS y script de cuantizacion `Tools/qwen3-asr/quantize.py`): mencionado en la model card, sin URL directa en la informacion disponible
