# rahulsharmavishwakarma/vesper-quill-0.8b-MLX-8bit

## Resumen

Vesper Quill 0.8B MLX 8-bit es una version cuantizada a 8 bits en formato MLX del modelo Vesper Quill 0.8B, desarrollado por rahulsharmavishwakarma. Se trata de un modelo especializado en post-procesamiento de texto dictado (ASR): anade puntuacion y mayusculas (truecasing) a transcripciones sin anadir contenido nuevo, en 21 idiomas mas Hinglish y Tanglish. Esta construido sobre Qwen3.5-0.8B con licencia Apache-2.0.

La relevancia de esta variante concreta es su formato MLX, pensado para ejecucion eficiente en Apple Silicon. Con un tamano de repositorio de 0.9 GB (848 MB segun la model card), el modelo mantiene practicamente el mismo rendimiento que el original en bf16 (Punct F1 de 78.8 frente a 78.9, y una tasa de fallo del 0.92 % frente al 0.80 %), lo que lo convierte en una opcion practica para desplegar en portatiles y equipos Mac sin GPU dedicada.

El modelo esta orientado a un caso de uso muy concreto y bien delimitado: limpiar y formatear salidas de sistemas de reconocimiento automatico del habla antes de mostrarlas al usuario o almacenarlas. No es un modelo de proposito general, sino una herramienta de una sola tarea con soporte multilingue amplio, incluyendo un conjunto notable de idiomas indios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-0.8B) |
| Parametros totales | no disponible (el nombre indica 0.8B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (cuantizacion afina, group size 64) |
| Idiomas soportados | 21 idiomas: en, hi, bn, ta, te, kn, ml, mr, gu, pa, or, ur, de, es, fr, it, ja, nl, pl, pt, ru; mas Hinglish y Tanglish |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (8-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen3.5-0.8B, sobre el que se ha realizado un ajuste especifico para la tarea de puntuacion y truecasing de texto dictado. La model card no detalla la arquitectura interna del modelo base ni el proceso de ajuste (fine-tuning) empleado. Se sabe que la variante aqui descrita es una cuantizacion afina a 8 bits con group size 64, generada con mlx-lm 0.32.2 para Apple Silicon.

Los datos de entrenamiento estan publicados en el dataset Vesper Quill data (enlace en la seccion de enlaces). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que la plantilla de chat mantiene siempre desactivado el modo de razonamiento (etiquetas think), lo que sugiere que el modelo base dispone de esa capacidad pero se desactiva para esta tarea.

## Capacidades

- Puntuacion automatica de texto dictado: inserta signos de puntuacion (comas, puntos, signos de interrogacion y exclamacion) en transcripciones sin puntuar.
- Truecasing: aplica mayusculas correctas a nombres propios, inicios de frase y acronimos.
- Post-procesamiento de ASR: disenado especificamente para limpiar salidas de sistemas de reconocimiento automatico del habla.
- Restriccion de contenido: el modelo no anade contenido nuevo al texto; solo formatea el existente.
- Multilingue: cobertura de 21 idiomas, con enfasis en idiomas indicos (hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punjabi, oriya, urdu) y europeos/asiaticos (ingles, aleman, espanol, frances, italiano, japones, neerlandes, polaco, portugues, ruso).
- Soporte de Hinglish y Tanglish (mezclas de hindi/ingles y tamil/ingles).
- Generacion de texto conversacional (pipeline text-generation).
- Modo de razonamiento (etiquetas think) disponible en el modelo base pero desactivado por la plantilla de chat.
- No se menciona soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Post-procesamiento de dictado en aplicaciones de notas de voz: el modelo recibe la transcripcion cruda de un ASR y devuelve el texto con puntuacion y mayusculas, listo para guardar o mostrar al usuario. Es adecuado porque su tarea es exactamente esa y no introduce contenido adicional.
- Integracion en pipelines de transcripcion de reuniones: tras la salida del ASR, se pasa cada segmento por el modelo para obtener actas legibles. Su soporte de 21 idiomas permite usarlo en equipos internacionales.
- Accesibilidad para personas con discapacidad motora: sistemas de entrada por voz que necesitan texto bien formateado para ser utilizable en correos, documentos o mensajes.
- Localizacion en idiomas indicos: aplicaciones de dictado para hindi, tamil, telugu, bengali, etc., donde los ASR suelen producir texto sin puntuar y el modelo aporta el formateo.
- Despliegue en dispositivos Apple: al estar en formato MLX 8-bit (848 MB), puede ejecutarse en Mac con Apple Silicon para aplicaciones de escritorio de dictado sin depender de la nube, lo que reduce la latencia y protege la privacidad del audio transcrito.
- Preprocesamiento para sistemas posteriores: textos dictados que alimentan motores de busqueda, resumen o traduccion, donde la puntuacion y las mayusculas mejoran la calidad de la entrada.
- Generacion de subtitulos: limpieza de transcripciones para subtitulado en video, anadiendo puntuacion y mayusculas para mejorar la legibilidad.

## Benchmarks y rendimiento

La model card proporciona resultados de la tarea especifica (puntuacion y truecasing) sobre un subconjunto fijo de 3.138 prompts de los tests reservados, medidos en un Apple M5 Pro:

| Modelo | Tamano | Punct F1 | Fail % |
|---|---:|---:|---:|
| Vesper Quill 0.8B MLX 8-bit | 848 MB | 78.8 | 0.92 |
| Vesper Quill 0.8B (bf16 original) | no disponible | 78.9 | 0.80 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0.9 GB (848 MB segun la model card); en formato MLX 8-bit la huella en memoria es del orden de 1 GB, aunque no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (se menciona medicion en Apple M5 Pro). No se indica compatibilidad con GPU NVIDIA ni AMD en la informacion disponible.
- Cabe en hardware consumer: si, en equipos Apple Silicon (Mac con chip M). No se especifican modelos concretos de GPU NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate` documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. La model card solo indica que el rendimiento coincide con el original en la metrica de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vesper Quill 0.8B MLX 8-bit | 0.8B (sin verificar) | no disponible | Puntuacion y truecasing de dictado, MLX 8-bit | Apache-2.0 | Hugging Face |
| Vesper Quill 0.8B (bf16) | 0.8B (sin verificar) | no disponible | Puntuacion y truecasing de dictado, bf16 | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (post-procesamiento de ASR). No disponible.

## Limitaciones y advertencias

- Tarea muy especifica: el modelo esta disenado para puntuar y capitalizar texto dictado; no es un modelo de proposito general y su uso fuera de esa tarea no esta garantizado.
- Riesgo de alucinacion: aunque la model card afirma que no anade contenido, la tasa de fallo del 0.92 % indica que existe un pequeno porcentaje de casos en los que el modelo puede alterar o fallar en el formateo.
- Contexto e idioma: no se especifica la longitud de contexto; el soporte de 21 idiomas esta declarado, pero no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B (tambien Apache-2.0 segun la model card).
- Formato MLX: esta variante solo es directamente utilizable en entornos Apple Silicon con mlx-lm; para otros entornos habria que usar el modelo base en bf16 u otra cuantizacion.
- Recuento de parametros sin verificar: el tamano de 0.8B proviene del nombre del modelo y no de un recuento verificado.
- Modo de razonamiento desactivado: la plantilla de chat mantiene siempre desactivadas las etiquetas think, por lo que no se aprovecha esa capacidad del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b-MLX-8bit
- Modelo base: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/rahulsharmavishwakarma/vesper-quill-data
- Codigo y resultados completos: https://github.com/rahulsharmavishwakarma/quill
