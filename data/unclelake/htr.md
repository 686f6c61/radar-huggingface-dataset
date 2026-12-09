# unclelake/HTR

## Resumen

HTR es un conjunto de modelos para reconocimiento de escritura manuscrita en vietnamita sobre hojas de examen (phiếu bài giải), publicado por el usuario unclelake en Hugging Face. No se trata de un modelo unico, sino de un repositorio que agrupa varios modelos derivados mediante fine-tuning con LoRA (adaptadores ya fusionados en los pesos) a partir de modelos base distintos: Gemma 4 31B IT como modelo principal del pipeline propuesto, y Qwen3-VL 8B Instruct, OCRia-1 y LightOnOCR 3 1B como modelos de comparacion para lectura celda a celda. Ademas incluye modelos auxiliares entrenados desde cero (U-Net para detectar tachaduras y un clasificador de formularios A/B).

El trabajo corresponde a la tesis de licenciatura de Ly Quoc An (UET-VNU, 2026) y esta orientado a un caso de uso muy concreto: digitalizar respuestas manuscritas de estudiantes en formularios estructurados de examen. La relevancia es acotada: no es un modelo generalista de OCR, sino un artefacto de investigacion academica con datos de entrenamiento no publicados, cero descargas y cero likes en el momento de la consulta, y un tamano de repositorio de 0,4 GB.

La licencia es mixta (Apache-2.0 y OCRia-1 OpenRAIL-M), lo que condiciona el uso comercial segun el submodelo. El idioma declarado es unicamente vietnamita y el pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre modelos base: Gemma 4 31B IT, Qwen3-VL 8B Instruct, OCRia-1, LightOnOCR 3 1B; mas U-Net y clasificador auxiliares |
| Parametros totales | Variable por submodelo: 31B (Gemma 4), 8B (Qwen3-VL), 1B (LightOnOCR 3); OCRia-1 no disponible |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo de despliegue usa fp8 con vLLM y bf16 en el fine-tuning QLoRA |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Mixta: Apache-2.0 y OCRia-1 OpenRAIL-M (mixed-apache-2.0-and-ocria-1-openrail-m) |
| Formato de pesos | Pesos fusionados compatibles con transformers (AutoModelForImageTextToText) y vLLM; no se declara GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo sino varios directorios con adaptadores LoRA ya fusionados en los pesos base, de modo que no se necesita la libreria peft para inferencia. El modelo principal del pipeline propuesto es Gemma 4 31B IT con QLoRA (rango 16, alpha 32, precision bf16). Los modelos de comparacion (Qwen3-VL 8B Instruct, OCRia-1 y LightOnOCR 3 1B) se emplean para lectura celda a celda, y LightOnOCR trabaja a resolucion original de hasta 2352 px. Adicionalmente hay un modelo MiniCPM-OCR-Jev afinado como "AI Judge" que asigna puntuaciones de confianza por celda y selecciona la mejor respuesta entre N candidatas (Best-of-N).

Los modelos auxiliares se entrenaron desde cero: varias versiones de U-Net (v1 a v4) para localizar tachaduras y un clasificador de formularios A/B, ambos bajo licencia MIT. El pipeline descrito consta de cinco pasos. No se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card indica explicitamente que los datos de entrenamiento (hojas de examen manuscritas de estudiantes) no se han divulgado.

## Capacidades

- Reconocimiento de escritura manuscrita en vietnamita sobre formularios de examen estructurados.
- Lectura de imagen a texto (pipeline image-text-to-text) con modelos multimodales.
- Lectura celda a celda mediante los modelos de comparacion (Qwen3-VL, OCRia-1, LightOnOCR).
- Deteccion de tachaduras mediante U-Net auxiliar.
- Clasificacion de tipo de formulario (A/B) mediante clasificador auxiliar.
- Puntuacion de confianza y seleccion Best-of-N mediante el modelo juez (MiniCPM-OCR-Jev).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al vietnamita segun la model card.
- Capacidades especiales (thinking mode, vision, audio): vision si (entrada de imagen); thinking mode y audio no disponibles.

## Casos de uso

- Digitalizacion de examenes manuscritos: el pipeline de cinco pasos procesa hojas de respuesta escaneadas y extrae el texto de cada celda, aprovechando el modelo principal Gemma 4 31B y los lectores celda a celda.
- Correccion automatica asistida: el clasificador de formularios A/B y la lectura estructurada permiten mapear respuestas a preguntas y facilitar la evaluacion por parte del docente.
- Deteccion de tachaduras y respuestas anuladas: el U-Net auxiliar localiza marcas de borrado para descartar o marcar celdas invalidas antes de la transcripcion.
- Control de calidad mediante Best-of-N: el modelo juez asigna confianza por celda y elige la mejor transcripcion entre varias candidatas, util en entornos donde la precision prima sobre la latencia.
- Investigacion academica en OCR de escritura manuscrita: el repositorio sirve como referencia reproducible para comparar Gemma 4, Qwen3-VL, OCRia-1 y LightOnOCR en una misma tarea.
- Prototipado de digitalizacion documental en vietnamita: el web demo y el script de despliegue en vast.ai permiten levantar el pipeline con vLLM y fp8 para pruebas internas.
- Despliegue en produccion de OCR especializado: no recomendado de forma general por la falta de datos de entrenamiento publicados y de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia por tamano, el submodelo Gemma 4 31B en fp8 requiere del orden de 31 GB o mas solo para pesos, mas overhead de activaciones y cache; el submodelo Qwen3-VL 8B es viable en GPUs de 16-24 GB en cuantizaciones bajas, y LightOnOCR 3 1B cabe en GPUs consumer.
- GPU recomendadas: A100 o H100 para el modelo principal de 31B; RTX 4090 o similar para los submodelos de 8B y 1B.
- Cabe en GPU consumer: los submodelos de 1B y 8B si; el de 31B no de forma comoda en consumer.
- Opciones de despliegue: vLLM (el ejemplo de la model card usa `vllm serve ... --quantization fp8`), transformers con `AutoModelForImageTextToText`, y el web demo incluido en el repositorio GitHub (script `demo_web/start_vast.sh` en vast.ai).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTR (Gemma 4 31B IT + LoRA) | 31B | No disponible | OCR manuscrito vietnamita | Apache-2.0 (submodelo) | Hugging Face, 0 descargas |
| HTR (Qwen3-VL 8B + LoRA) | 8B | No disponible | OCR manuscrito vietnamita | Apache-2.0 | Hugging Face |
| HTR (OCRia-1 + LoRA) | No disponible | No disponible | OCR manuscrito vietnamita | OCRia-1 OpenRAIL-M | Hugging Face |
| HTR (LightOnOCR 3 1B + LoRA) | 1B | No disponible | OCR manuscrito vietnamita | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos submodelos ni frente a alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de entrenamiento no publicados: no es posible auditar sesgos ni cobertura del dominio; el modelo se entreno sobre hojas de examen manuscritas de estudiantes.
- Idioma unico: solo vietnamita; no se declara soporte de otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos multimodales; la lectura de celdas puede producir texto plausible pero incorrecto, especialmente con escritura ambigua.
- Licencia mixta: el submodelo derivado de OCRia-1 queda sujeto a las restricciones de uso de la Attachment A de la licencia OCRia-1 OpenRAIL-M, que pueden limitar el uso comercial.
- Artefacto academico: cero descargas y cero likes, sin benchmarks publicados; no hay evidencia de robustez en produccion.
- Contexto no declarado: se desconoce la ventana maxima, lo que dificulta planificar el procesamiento de documentos largos.
- Dependencia de modelos base de terceros: los pesos derivados heredan las limitaciones y terminos de Gemma 4, Qwen3-VL, OCRia-1 y LightOnOCR.
- Repositorio de 0,4 GB: coherente con adaptadores fusionados de baja precision, pero no se detalla la cuantizacion exacta de cada submodelo.

## Enlaces

- Hugging Face: https://huggingface.co/unclelake/HTR
- Repositorio GitHub (codigo, pipeline de 5 pasos, notebook y web demo): https://github.com/Alyn121/HTR
- Modelo base principal: https://huggingface.co/google/gemma-4-31B-it
- Modelo base de comparacion: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base de comparacion: https://huggingface.co/llamaindex/OCRia-1
- Modelo base de comparacion: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base del juez: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
