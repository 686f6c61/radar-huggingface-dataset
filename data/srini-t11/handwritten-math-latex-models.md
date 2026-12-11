# srini-t11/handwritten-math-latex-models

## Resumen

`srini-t11/handwritten-math-latex-models` es una colección de pesos ajustados (fine-tuned) para la transcripción de expresiones matemáticas manuscritas a LaTeX. No se trata de un único modelo, sino de un repositorio que agrupa varios experimentos desarrollados como proyecto final de un curso (DS266), todos entrenados sobre el conjunto de datos HME100K, que contiene líneas individuales de matemáticas escritas a mano representadas como tokens LaTeX separados por espacios.

La colección cubre dos familias de enfoques. Por un lado, modelos de reconocimiento óptico de caracteres (OCR) específicos para escritura manuscrita: TrOCR (con variantes de fine-tuning, SFT y un adaptador LoRA), Donut y Pix2Struct, todos ellos modelos encoder-decoder de visión-lenguaje. Por otro lado, adaptadores QLoRA sobre modelos de lenguaje de gran tamaño (Qwen2.5-3B-Instruct y Qwen3-VL-4B-Instruct) que actúan como correctores o rerankers de las predicciones de TrOCR, o que ven directamente la imagen junto con las hipótesis del OCR.

El interés del repositorio es fundamentalmente práctico y comparativo: permite reproducir una comparativa entre arquitecturas clásicas de OCR (TrOCR, Donut, Pix2Struct) y aproximaciones híbridas que combinan OCR con un LLM corrector. El tamaño total del repositorio es de 4,4 GB. No se dispone de información sobre parámetros totales, contexto ni idiomas más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección: TrOCR (encoder ViT + decoder transformer), Donut (Swin encoder + BART decoder), Pix2Struct (ViT encoder + decoder), adaptadores QLoRA sobre Qwen2.5-3B-Instruct y Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (depende del submodelo; el mayor es Qwen3-VL-4B-Instruct, ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base de los adaptadores LLM en 4-bit NF4 con doble cuantización (bitsandbytes); resto de pesos en safetensors sin cuantizar especificada |
| Idiomas soportados | No disponible (la tarea es LaTeX, no lenguaje natural) |
| Licencia | other (se aplican las licencias de los modelos base; Qwen2.5-3B-Instruct bajo Qwen Research License) |
| Formato de pesos | safetensors (adaptadores LoRA/QLoRA y pesos fine-tuned) |

## Arquitectura y entrenamiento

La colección se organiza en dos bloques. El bloque de OCR incluye TrOCR fine-tuned sobre 5.000 imágenes de HME100K, una versión con SFT adicional sobre 10.000 imágenes más, y un adaptador LoRA con rango r=8 sobre el TrOCR original. Se suman Donut fine-tuned y Pix2Struct fine-tuned, ambos sobre el mismo corpus de líneas manuscritas. Todos estos modelos reciben una imagen de una línea matemática y generan la secuencia LaTeX correspondiente.

El bloque de LLM incluye adaptadores QLoRA sobre Qwen2.5-3B-Instruct (4-bit NF4) en tres versiones (V1-V3) que reciben las cuatro mejores hipótesis de TrOCR y aprenden a rerankear o corregir la transcripción. Además, los adaptadores `llm_vision/V4A` y `V4B` sobre Qwen3-VL-4B-Instruct combinan la imagen con las hipótesis de TrOCR para producir la salida final; el mejor checkpoint reportado es el paso 1500 y el final el paso 2025. Los adaptadores se entrenaron y evaluaron con modelos base cuantizados a 4-bit (NF4, doble cuantización), con cómputo fp32 para los modelos de texto y fp16 para V4. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de HME100K, ni si se aplicaron RLHF o DPO.

## Capacidades

- Transcripción de expresiones matemáticas manuscritas (una línea por imagen) a LaTeX.
- Generación de secuencias LaTeX tokenizadas separadas por espacios.
- Reranking y corrección de hipótesis de OCR mediante LLM de texto (Qwen2.5-3B-Instruct).
- Corrección multimodal imagen + hipótesis de OCR mediante Qwen3-VL-4B-Instruct.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: adaptadores LoRA de bajo rango (r=8) para ajuste eficiente; inferencia sobre modelos base cuantizados a 4-bit.

## Casos de uso

- Digitalización de apuntes matemáticos: el pipeline TrOCR + corrector LLM puede convertir líneas manuscritas de cuadernos en LaTeX editable para su publicación o búsqueda.
- Corrección automática de ejercicios: un corrector QLoRA sobre Qwen2.5-3B-Instruct puede rerankear las cuatro hipótesis de TrOCR y seleccionar la más plausible, reduciendo errores de transcripción en entornos educativos.
- Accesibilidad para estudiantes con dificultades motoras: transcripción de expresiones escritas a mano a LaTeX para su uso en editores matemáticos o lectores de pantalla.
- Investigación en OCR matemático: el repositorio permite comparar TrOCR, Donut, Pix2Struct y enfoques híbridos con LLM sobre el mismo corpus HME100K.
- Generación de datasets LaTeX: uso del mejor modelo para etiquetar automáticamente imágenes manuscritas y construir corpus de entrenamiento a mayor escala.
- Integración en editores colaborativos: un servicio de inferencia que recibe capturas de fórmulas y devuelve LaTeX para insertar en documentos tipo Overleaf o Jupyter.
- Reproducción de experimentos académicos: los checkpoints permiten replicar la comparativa del proyecto DS266 con los mismos modelos base cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; los adaptadores LLM se entrenaron y evaluaron sobre bases de 3B y 4B en 4-bit NF4, lo que sugiere un consumo moderado (orientativamente entre 3 y 6 GB para los modelos base cuantizados, aunque no se confirma en la información).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí para los modelos OCR y los adaptadores LLM cuantizados a 4-bit, pero no se confirma en la model card.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama, TGI no mencionados). Los adaptadores requieren cargar el modelo base con bitsandbytes en 4-bit NF4 y doble cuantización para reproducir resultados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrOCR (microsoft/trocr-base-handwritten) | ~334M | No disponible | OCR manuscrito | MIT (modelo base) | Hugging Face |
| Donut (naver-clova-ix/donut-base) | ~200M | No disponible | Document understanding / OCR | MIT (modelo base) | Hugging Face |
| Pix2Struct (google/pix2struct-base) | ~282M | No disponible | Screenshot parsing / OCR | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-3B-Instruct | ~3B | No disponible | LLM texto | Qwen Research License | Hugging Face |
| Qwen3-VL-4B-Instruct | ~4B | No disponible | LLM visión-lenguaje | No disponible | Hugging Face |

La comparativa es aproximada: los parámetros de los modelos OCR base son orientativos y no se confirman en la información proporcionada. Este repositorio no publica métricas comparativas propias.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre HME100K (líneas individuales de matemáticas manuscritas); no se garantiza su funcionamiento en otros dominios o formatos.
- No se han publicado métricas de evaluación ni benchmarks en la información disponible.
- Los adaptadores QLoRA requieren cargar el modelo base en 4-bit NF4 con doble cuantización para reproducir resultados; otras configuraciones pueden degradar el rendimiento.
- La licencia es "other" y se aplican las licencias de los modelos base; Qwen2.5-3B-Instruct está bajo Qwen Research License, lo que puede restringir el uso comercial.
- Riesgo de alucinación en el corrector LLM: puede generar LaTeX sintácticamente válido pero incorrecto respecto a la imagen.
- Idiomas soportados no documentados; la tarea es LaTeX, no lenguaje natural.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria.
- No se especifican limitaciones de contexto ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/srini-t11/handwritten-math-latex-models
- Demo Space: https://huggingface.co/spaces/srini-t11/handwritten-math-latex
- Modelo base TrOCR: https://huggingface.co/microsoft/trocr-base-handwritten
- Modelo base Donut: https://huggingface.co/naver-clova-ix/donut-base
- Modelo base Pix2Struct: https://huggingface.co/google/pix2struct-base
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
