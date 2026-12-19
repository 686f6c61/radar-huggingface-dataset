# srini-t11/handwritten-math-latex-models

## Resumen

`srini-t11/handwritten-math-latex-models` es un repositorio de pesos ajustados (fine-tuned) para la tarea de reconocimiento de matematicas manuscritas y su conversion a LaTeX. Lo publica el usuario `srini-t11` como parte de un proyecto academico (DS266 final project) y agrupa en un unico repositorio de 5,8 GB varios modelos y adaptadores entrenados sobre el conjunto de datos HME100K, compuesto por lineas sueltas de matematicas manuscritas anotadas como tokens LaTeX separados por espacios.

El repositorio no contiene un modelo unico, sino una familia de variantes: TrOCR ajustado, TrOCR con SFT adicional, un adaptador LoRA sobre TrOCR, Donut ajustado, Pix2Struct ajustado y varios adaptadores QLoRA sobre modelos de lenguaje (Qwen2.5-3B-Instruct en modo texto y Qwen3-VL-4B-Instruct en modo vision) que reordenan o corrigen las cuatro mejores hipotesis de TrOCR. La propuesta es relevante para desarrolladores que necesiten un pipeline de OCR matematico a LaTeX con verificacion o correccion mediante LLM, aunque se trata de un experimento academico sin descargas ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogenea: encoder-decoder de vision-lenguaje (TrOCR, Donut, Pix2Struct) y adaptadores LoRA/QLoRA sobre transformers (Qwen2.5-3B-Instruct, Qwen3-VL-4B-Instruct) |
| Parametros totales | No disponible de forma agregada; los pesos base de referencia son TrOCR base (~334 M), Donut base (~200 M), Pix2Struct base (~282 M), Qwen2.5-3B-Instruct (3,09 B) y Qwen3-VL-4B-Instruct (~4 B) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en los pesos publicados; los adaptadores QLoRA se entrenaron y evaluaron con bitsandbytes 4-bit NF4 con doble cuantizacion (fp32 para modelos de texto, fp16 para V4) |
| Idiomas soportados | No disponible; el dominio es notacion matematica LaTeX |
| Licencia | other (se aplican las licencias de los modelos base; Qwen2.5-3B-Instruct esta bajo Qwen Research License) |
| Formato de pesos | safetensors (adaptadores LoRA/QLoRA y checkpoints ajustados) |

## Arquitectura y entrenamiento

El repositorio combina dos enfoques. Por un lado, modelos de reconocimiento de texto en imagen ajustados de extremo a extremo sobre HME100K: TrOCR (base `microsoft/trocr-base-handwritten`) entrenado con 5.000 imagenes, una segunda variante con SFT sobre 10.000 imagenes adicionales, un adaptador LoRA de rango 8 sobre TrOCR, Donut (base `naver-clova-ix/donut-base`) y Pix2Struct (base `google/pix2struct-base`). Por otro, adaptadores QLoRA sobre LLMs que actuan como reranker o corrector: `llm_text/V1-V3` sobre Qwen2.5-3B-Instruct en 4-bit NF4 reciben las cuatro mejores hipotesis de TrOCR y eligen o corrigen la salida; `llm_vision/V4A` y `V4B` sobre Qwen3-VL-4B-Instruct ven ademas la imagen original junto con las hipotesis de TrOCR.

Todos los modelos se entrenaron sobre HME100K, con transcripciones en LaTeX tokenizado separado por espacios. Los adaptadores LLM se entrenaron y evaluaron sobre modelos base cuantizados a 4-bit NF4 con doble cuantizacion (computo fp32 para los de texto y fp16 para V4), y la model card indica que deben cargarse del mismo modo para reproducir los resultados. No se detallan el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Reconocimiento de lineas de matematicas manuscritas y transcripcion a LaTeX (TrOCR, Donut, Pix2Struct).
- Reranking y correccion de hipotesis OCR mediante LLM de texto (Qwen2.5-3B-Instruct con adaptadores QLoRA).
- Correccion multimodal con acceso a la imagen original (Qwen3-VL-4B-Instruct con adaptadores QLoRA en V4A y V4B).
- Pipeline de multiples hipotesis: TrOCR genera las cuatro mejores candidatas y el LLM selecciona o corrige.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades multilingues generales.

## Casos de uso

- Digitalizacion de apuntes y cuadernos de matematicas: las variantes TrOCR, Donut y Pix2Struct convierten lineas manuscritas en LaTeX listo para editar en un editor de formulas; el adaptador LLM de texto puede reordenar las cuatro hipotesis y reducir errores de transcripcion.
- Correccion asistida de OCR en produccion: el pipeline de cuatro candidatas mas reranker permite descartar hipotesis con baja confianza sin reentrenar el modelo de vision, integrandolo en un servicio que devuelva la opcion mas probable o marque las lineas dudosas.
- Conversion de examenes y ejercicios resueltos a formato digital: el modelo de vision V4 (Qwen3-VL-4B) puede revisar la imagen original cuando el texto OCR no es coherente con la notacion esperada.
- Investigacion academica en OCR matematico: el repositorio sirve como linea base comparable entre arquitecturas (TrOCR frente a Donut y Pix2Struct) sobre el mismo conjunto HME100K.
- Prototipado de demos web: el repositorio incluye la carpeta `server/` con el codigo de la demo y un script de instalacion para un servidor Ubuntu, lo que facilita desplegar una prueba de concepto.
- Generacion de datasets LaTeX etiquetados: la salida en tokens LaTeX separados por espacios puede usarse para construir corpus de entrenamiento de modelos de matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los modelos de vision ajustados (TrOCR, Donut, Pix2Struct base) caben en GPU consumer de 4-8 GB en fp32/fp16. Los adaptadores QLoRA sobre Qwen2.5-3B-Instruct en 4-bit NF4 requieren aproximadamente 4-6 GB de VRAM; Qwen3-VL-4B-Instruct en 4-bit NF4 requiere aproximadamente 6-10 GB segun el procesamiento de imagen.
- GPU recomendadas: RTX 3090, RTX 4090 o superiores para ejecutar el pipeline completo (vision mas LLM de correccion); A100 o H100 para entrenamiento o evaluacion en lote.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para los modelos de vision y 10-12 GB para el pipeline completo con el modelo de vision Qwen3-VL-4B cuantizado.
- Opciones de despliegue: los modelos de vision pueden servirse con Hugging Face Transformers; los adaptadores QLoRA requieren bitsandbytes con cuantizacion NF4 y doble cuantizacion. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `srini-t11/handwritten-math-latex-models` | Familia heterogenea (base de 200 M a 4 B) | No disponible | OCR de matematicas manuscritas a LaTeX | other (licencias base) | Hugging Face, 0 descargas |
| `microsoft/trocr-base-handwritten` | ~334 M | No disponible | OCR de texto manuscrito generico | MIT (modelo base) | Hugging Face |
| `naver-clova-ix/donut-base` | ~200 M | No disponible | Comprension de documentos | MIT (modelo base) | Hugging Face |
| `google/pix2struct-base` | ~282 M | No disponible | Comprension de imagenes y documentos | Apache 2.0 (modelo base) | Hugging Face |

La diferencia principal respecto a los modelos base es el ajuste especifico sobre HME100K para notacion matematica LaTeX y la capa de correccion con LLM, no disponible en los modelos base por separado.

## Limitaciones y advertencias

- Proyecto academico sin descargas ni likes: no hay evidencia externa de calidad ni validacion independiente.
- Entrenado exclusivamente sobre HME100K (lineas sueltas de matematicas manuscritas); el rendimiento fuera de ese dominio, con documentos completos o notacion no matematica, no esta documentado.
- La licencia es `other` y los pesos derivados heredan las licencias de los modelos base; Qwen2.5-3B-Instruct esta bajo Qwen Research License, con restricciones para uso comercial que deben revisarse antes de produccion.
- Los adaptadores QLoRA se entrenaron y evaluaron con cuantizacion 4-bit NF4 y doble cuantizacion; cargarlos en otro regimen puede degradar los resultados.
- Riesgo de alucinacion en la etapa de correccion LLM: el reranker puede seleccionar o generar LaTeX sintacticamente valido pero incorrecto respecto a la imagen.
- No se documentan sesgos, idiomas soportados ni limites de contexto.
- No se especifica el pipeline de inferencia ni scripts de carga para cada variante, salvo el codigo de la demo en `server/`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/srini-t11/handwritten-math-latex-models
- Modelo base TrOCR: https://huggingface.co/microsoft/trocr-base-handwritten
- Modelo base Donut: https://huggingface.co/naver-clova-ix/donut-base
- Modelo base Pix2Struct: https://huggingface.co/google/pix2struct-base
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset HME100K: no disponible en la informacion proporcionada
