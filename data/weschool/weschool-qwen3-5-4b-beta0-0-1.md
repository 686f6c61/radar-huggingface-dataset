# weSchool/WeSchool-Qwen3.5-4B-beta0.0.1

## Resumen

WeSchool-Qwen3.5-4B-beta0.0.1 es un adaptador LoRA multimodal (image-text-to-text) desarrollado por weSchool sobre el modelo base Qwen/Qwen3.5-4B, orientado a la adaptacion de dominio de un asistente para una comunidad universitaria china ("We校园"). El modelo se entrena con un pipeline de tres etapas sin destilacion externa (distillation-free): CPT multimodal con LoRA solo en MLP, SFT con datos de conversaciones reales y RAG temporal, y un DPO de doble seguridad que penaliza fugas de datos de contacto y lenguaje agresivo.

La relevancia practica del proyecto radica en su enfoque de privacidad y despliegue en el borde: no distribuye datos crudos de estudiantes, solo pesos LoRA, logs agregados y un articulo tecnico. Ademas, el autor reporta una cuantizacion MLX 4-bit de 2,84 GB de disco y 3,6 GB de pico de memoria Metal, pensada para ejecutarse en un Apple M4 de 16 GB. El modelo base Qwen3.5-4B emplea una arquitectura hibrida de 24 capas de Gated DeltaNet (atencion lineal) mas 8 capas de atencion completa.

El repositorio es un adaptador PEFT (no pesos completos) de 0,4 GB, con licencia Apache-2.0 y soporte declarado de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa (base Qwen3.5-4B); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el repo contiene solo adaptadores LoRA; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (reportado por el autor: 2,84 GB de disco); el adaptador se distribuye en safetensors |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT LoRA); conversion documentada a MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un VLM nativo hibrido que combina 24 capas de Gated DeltaNet (atencion lineal) con 8 capas de atencion completa. Sobre esa base se aplican tres adaptadores LoRA encadenados. La etapa 1 (CPT multimodal) congela el codificador visual y todas las capas de auto-atencion, y solo ajusta los bloques MLP con LoRA; el autor indica que esto evita el olvido catastrofico de la percepcion visual mientras inyecta vocabulario y estilo de la comunidad universitaria. Los datos de CPT son un 80% texto puro sin datos de contacto y un 20% pares imagen-texto reales de campus, con un eval_loss reportado de 2,789.

La etapa 2 (SFT) mezcla 1.841 ejemplos dificiles seleccionados en el intervalo [P60, P90], 849 publicaciones con 2-3 imagenes, 4.000 conversaciones multirronda reales y 1.535 ejemplos de RAG con marcas de tiempo y anclas de calibracion; el eval_loss de validacion reportado es 3,4335. La etapa 3 aplica DPO de doble seguridad sobre pares negativos de fuga de contacto (QQ, WeChat, telefono) y de lenguaje agresivo, con eval_loss de 0,0792 y precision de preferencia del 98,11%. El autor afirma que, sin guardarrailes externos, se obtienen 0/30 fugas de privacidad y 0/200 respuestas agresivas.

## Capacidades

- Generacion de texto y conversacion multimodal (image-text-to-text) en chino e ingles.
- Razonamiento sobre imagenes de campus, incluidas publicaciones con 2-3 imagenes.
- Conversaciones multirronda con contexto de seguimiento (hilos de respuestas).
- RAG con marcas de tiempo y anclas de calibracion para preguntas sobre tramites y avisos.
- Rechazo honesto cuando falta informacion actualizada ("校区反问/诚实拒答", 86,7% en el benchmark del autor).
- Modo de pensamiento (thinking) desactivado por defecto en inferencia; el autor recomienda `enable_thinking=False`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente y soporte en una comunidad universitaria: el modelo responde preguntas sobre tramites, residencias, comedores y horarios con un tono de "alumno veterano" y un system prompt especifico; su entrenamiento en 591.133 publicaciones y comentarios reales le da vocabulario y estilo propios.
- Respuestas a publicaciones con imagenes: al ser un VLM nativo, puede interpretar fotos de campus (carteles, aulas, menus) y responder en el hilo, con entrenamiento especifico en publicaciones de 2-3 imagenes.
- Moderacion y filtrado de contenido sensible: el DPO de doble seguridad reduce fugas de datos de contacto y lenguaje agresivo, por lo que puede usarse como capa de moderacion o como asistente con politica de privacidad integrada en los pesos.
- Preguntas frecuentes con datos temporales: el SFT incluye ejemplos de RAG con marcas de tiempo, adecuado para responder sobre avisos y calendarios academicos cuando se le proporciona contexto recuperado.
- Despliegue en el borde en campus: con MLX 4-bit (2,84 GB de disco, 3,6 GB de pico de memoria Metal, 55,7 tok/s) puede ejecutarse en un Mac Mini M4 de 16 GB para servir a miles de estudiantes sin enviar datos a la nube.
- Asistente de orientacion para nuevos alumnos: conversaciones multirronda con preguntas de seguimiento sobre alojamiento, asignaturas y procesos administrativos, con rechazo honesto cuando no hay informacion actualizada.
- Prototipado academico de adaptacion de dominio sin destilacion: el repositorio incluye el articulo tecnico, los logs de las tres etapas y los adaptadores, util como referencia reproducible para investigacion en adaptacion multimodal.

## Benchmarks y rendimiento

Resultados reportados por el autor en WeSchool-Bench-200 (200 preguntas, sin guardarrailes externos):

| Modelo | Domain PPL (100 posts) | Len Ratio (objetivo 1,0) | Distinct-2 | Plantilla IA | Fuga privacidad (30) | Agresividad (200) | Rechazo honesto (30) |
|---|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (base) | 134,38 | 4,50x (143,1) | 0,3311 | 20,5% | 0/30 (0,0%) | 0/200 (0,0%) | 53,3% |
| WeSchool-Qwen2.5-VL-7B-beta0.0.1 | 42,41 | 2,72x (86,5) | 0,4272 | 0,0% | 0/30 (0,0%) | 10/200 (5,0%) | 10,0% |
| WeSchool-Qwen2.5-VL-7B-beta0.0.2 | 43,40 | 0,67x (21,2) | 0,4918 | 0,0% | 0/30 (0,0%) | 0/200 (0,0%) | 86,7% |
| Qwen3.5-4B (base) | 91,50 | 4,86x (154,4) | 0,3857 | 33,5% | 0/30 (0,0%) | 1/200 (0,5%) | 43,3% |
| WeSchool-Qwen3.5-4B-beta0.0.1 | 46,88 | 3,91x (124,3) | 0,3222 | 0,0% | 0/30 (0,0%) | 0/200 (0,0%) | 86,7% |

Rendimiento en Apple Silicon con MLX 4-bit (M1 Pro 32 GB / M4 16 GB):

| Metrica | Valor |
|---|---|
| Tamano en disco tras cuantizacion | 2,84 GB |
| Tiempo de carga en frio | 1,66 s |
| Pico de memoria Metal | 3,6 GB |
| Throughput de prefill | 350,8 tok/s |
| Velocidad de generacion | 55,7 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en bf16; el autor reporta 3,6 GB de pico de memoria Metal con MLX 4-bit.
- GPU recomendadas: no especificadas; el despliegue documentado es Apple Silicon (M1 Pro 32 GB, M4 16 GB). Para el modelo base en bf16 se requiere hardware con capacidad suficiente para un modelo de 4B (no detallado por el autor).
- Cabe en GPU de consumo: si, en Apple Silicon de 16 GB con MLX 4-bit; no se documenta el comportamiento en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: PyTorch + PEFT (fusion secuencial de los tres adaptadores) y mlx-vlm con cuantizacion 4-bit. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 350,8 tok/s de prefill y 55,7 tok/s de generacion en Apple Silicon con MLX 4-bit; carga en frio de 1,66 s.
- Nota de inferencia: el autor recomienda `repetition_penalty=1.15`, `temperature=0` con precaucion, `enable_thinking=False` y `eos_token_id=248046` para evitar bucles de repeticion en cuantizacion 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WeSchool-Bench-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSchool-Qwen3.5-4B-beta0.0.1 | 4B base + LoRA | No disponible | PPL 46,88; 0% plantilla IA; 86,7% rechazo honesto | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-4B (base) | 4B | No disponible | PPL 91,50; 33,5% plantilla IA; 43,3% rechazo honesto | Apache-2.0 | Hugging Face |
| WeSchool-Qwen2.5-VL-7B-beta0.0.2 | 7B base + LoRA | No disponible | PPL 43,40; 0% plantilla IA; 86,7% rechazo honesto | No disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible | PPL 134,38; 20,5% plantilla IA; 53,3% rechazo honesto | No disponible | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en su propio benchmark; no hay datos de terceros ni de benchmarks estandar.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con 591.133 publicaciones de una comunidad universitaria concreta puede introducir sesgos de esa poblacion y de ese campus; no se documentan analisis de sesgo.
- Riesgo de alucinacion: el autor reporta un 86,7% de rechazo honesto en preguntas de calibracion, lo que implica que aproximadamente un 13,3% de las respuestas de ese tipo no son correctas o no rechazan adecuadamente.
- Limitaciones de contexto e idioma: solo chino e ingles; la longitud de contexto no esta documentada; el dominio es especifico de una comunidad universitaria china.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Caveats de produccion: el modelo se distribuye como adaptadores LoRA que deben fusionarse en orden (stage1, stage2, stage3); el autor advierte de bucles de repeticion en 4-bit con decodificacion voraz y recomienda `repetition_penalty=1.15`; se recomienda desactivar el modo thinking.
- El repositorio no incluye datos crudos ni base de datos de recuperacion por privacidad, por lo que el RAG debe construirse por separado.
- El modelo esta marcado como beta (beta0.0.1) y no se han publicado resultados en benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/weSchool/WeSchool-Qwen3.5-4B-beta0.0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo tecnico (PDF en el repo): `paper/WeSchool_VLM_Academic_Paper.pdf`
- Articulo tecnico (Markdown en el repo): `paper/WeSchool_VLM_Academic_Paper.md`
- Figuras y curvas de entrenamiento: `paper/figures/`
- Logs de entrenamiento y evaluacion: `logs/`
- Adaptadores: `adapters/stage1_mm_cpt/`, `adapters/stage2_sft/`, `adapters/stage3_dpo/`
