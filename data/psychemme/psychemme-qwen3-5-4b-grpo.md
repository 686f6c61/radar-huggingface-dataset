# psychemme/PsycheMME-Qwen3.5-4B-GRPO

## Resumen

PsycheMME-Qwen3.5-4B-GRPO es un adaptador LoRA sobre el modelo multimodal Qwen3.5-4B, desarrollado por el grupo de investigacion psychemme para la tarea de comprension social en videos. El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) para mejorar el razonamiento sobre senales sociales, emocionales y de interaccion humana en clips de video, un dominio que los modelos multimodales genericos suelen cubrir de forma superficial.

El modelo no es un modelo base independiente, sino un adaptador PEFT de rango 8 y alpha 32 que se carga sobre Qwen/Qwen3.5-4B mediante la clase `Qwen3_5ForConditionalGeneration` y `AutoProcessor`. Su proposito es servir como componente de referencia reproducible para el benchmark PsycheMME, un conjunto de 1.000 preguntas que evalua ocho capacidades de comprension social a partir de video, contexto textual y transcripcion ASR.

La relevancia actual radica en que aborda una carencia concreta: la evaluacion cuantitativa del razonamiento social multimodal. El adaptador se distribuye bajo licencia Apache-2.0, con el codigo de evaluacion y los datos de entrenamiento publicados, lo que facilita la reproduccion de resultados y su uso como linea base en investigacion sobre video-question answering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se evalua en BF16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text que procesa imagenes y video muestreado como frames junto con texto. El adaptador LoRA tiene rango 8 y alpha 32, y se entreno con 32 actualizaciones del optimizador mediante GRPO, un algoritmo de optimizacion por politica que ajusta el modelo a partir de recompensas comparativas entre respuestas generadas, en lugar de aprendizaje supervisado clasico.

El entrenamiento se realizo sobre el dataset PsycheMME-Training, orientado a comprension social en video. En evaluacion se emplea un muestreo de 1 fps sobre la linea temporal completa, limitado a 64 frames, con decodificacion voraz, semilla 42, BF16 con atencion SDPA y un maximo de 768 tokens nuevos. Las entradas combinan la pregunta, el contexto proporcionado, la transcripcion ASR y los frames muestreados. La metrica final promedia las ocho capacidades evaluadas sobre las 1.000 preguntas del benchmark.

## Capacidades

- Comprension social en video: interpretacion de senales emocionales, intenciones y dinamicas interpersonales en clips.
- Video-question answering de forma libre a partir de un clip y una pregunta en lenguaje natural.
- Razonamiento multimodal que combina frames de video, contexto textual y transcripcion ASR.
- Generacion de respuestas estructuradas con respuesta y justificacion (rationale) para evaluacion con juez automatico.
- Procesamiento de video con muestreo configurable de frames (hasta 64 en evaluacion, 32 en entrenamiento).
- Soporte de integracion via PEFT sobre el modelo base Qwen3.5-4B.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion en comprension social multimodal: el adaptador sirve como linea base reproducible para comparar metodos de razonamiento sobre video en el benchmark PsycheMME, con configuracion de evaluacion publicada.
- Analisis de entrevistas o sesiones clinicas grabadas: el modelo puede responder preguntas sobre senales de apoyo o malestar en un clip, combinando ASR y frames, util para prototipos de asistencia en psicologia.
- Moderacion de contenido en plataformas de video: deteccion de dinamicas de acoso o tension interpersonal mediante preguntas dirigidas sobre fragmentos concretos.
- Formacion en habilidades sociales: generacion de descripciones y justificaciones sobre interacciones grabadas para materiales de entrenamiento o evaluacion.
- Investigacion en aprendizaje por refuerzo aplicado a VLMs: el adaptador documenta un pipeline GRPO con LoRA sobre un modelo multimodal, reutilizable para experimentos de alineacion.
- Evaluacion de modelos multimodales: uso del adaptador y del benchmark como referencia en comparativas internas de modelos de video-question answering.
- Analisis de accesibilidad: generacion de descripciones contextuales de interacciones sociales en video para audiencias que requieren apoyo interpretativo.

## Benchmarks y rendimiento

| Evaluacion | Raw | Reasoning-Verified |
|---|---:|---:|
| Qwen3.5-4B + GRPO | 73.1879 | 52.6159 |

Los resultados corresponden a la evaluacion del paper sobre la poblacion de 1.000 preguntas, promediando las ocho capacidades del benchmark PsycheMME. No se proporcionan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; requiere cargar el modelo base Qwen3.5-4B completo.
- VRAM estimada para inferencia en BF16: en torno a 8-10 GB para el modelo base de 4B, mas overhead de frames y activaciones; no confirmado en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, cabe en GPUs consumer de gama alta con suficiente VRAM.
- Despliegue: el codigo de referencia usa PyTorch con CUDA, PEFT, `AutoProcessor` y la clase `Qwen3_5ForConditionalGeneration`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la evaluacion usa batch size 1 y decodificacion voraz con hasta 768 tokens nuevos.
- Requiere FFmpeg instalado para el procesamiento de video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsycheMME-Qwen3.5-4B-GRPO | 4B (base) + LoRA r=8 | no disponible | Video comprension social (GRPO) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Multimodal generico image-text-to-text | no disponible en la informacion | Hugging Face |
| Alternativas de video-QA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado unicamente en ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Es un adaptador de investigacion con 30 descargas y sin likes; no hay evidencia de uso en produccion.
- El entrenamiento GRPO es muy corto (32 actualizaciones del optimizador), lo que limita la magnitud del ajuste respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, especialmente en interpretaciones sociales subjetivas.
- La evaluacion depende de un juez automatico (Infer, Judge, Score), lo que introduce variabilidad segun el juez empleado.
- El rendimiento cae notablemente en la metrica Reasoning-Verified (52,6) frente a Raw (73,2), lo que sugiere fragilidad en la justificacion del razonamiento.
- Requiere el modelo base Qwen3.5-4B y una revision concreta (`851bf6e...`) para reproducir resultados.
- Licencia Apache-2.0 permite uso comercial, pero los terminos del dataset de benchmark se rigen por condiciones propias.
- No se documentan salvaguardas adicionales ni filtros de contenido.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/psychemme/PsycheMME-Qwen3.5-4B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/psychemme/PsycheMME-Training
- Benchmark: https://huggingface.co/datasets/psychemme/PsycheMME
- Registros de evaluacion: https://huggingface.co/datasets/psychemme/PsycheMME-logs
- Proyecto: https://psychemme.github.io/
- Repositorio GitHub: https://github.com/psychemme/PsycheMME
- Guia de inicio rapido: https://github.com/psychemme/PsycheMME/blob/main/docs/QUICKSTART.md
- Guia de reproducibilidad: https://github.com/psychemme/PsycheMME/blob/main/docs/REPRODUCIBILITY.md
- Paper (arXiv): https://arxiv.org/abs/2610.28625
- FFmpeg: https://ffmpeg.org/download.html
