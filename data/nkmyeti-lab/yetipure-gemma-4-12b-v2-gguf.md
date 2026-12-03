# nkmyeti-lab/yetipure-gemma-4-12b-v2-gguf

## Resumen

yetipure-gemma-4-12b-v2 es un ajuste fino experimental del modelo google/gemma-4-12B-it, desarrollado por el autor independiente nkmyeti-lab. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación QLoRA (r=16) sobre el modelo base de Google, cuyo objetivo no es añadir conocimiento sino modificar el comportamiento del modelo: enseñarle a detener el razonamiento en el punto adecuado, entregar la respuesta final de forma consistente, evitar la fabricación de datos cuando no sabe algo y respetar formatos y restricciones de instrucciones.

El modelo tiene 11.907.350.576 parámetros (aproximadamente 11,9 mil millones) y se distribuye principalmente en formato GGUF con cuantización Q4_K_M para su uso con llama.cpp, además de los adaptadores QLoRA en safetensors. Está orientado a los idiomas japonés e inglés y se publica bajo licencia Apache-2.0, si bien al ser un derivado hereda también las condiciones de uso de Gemma.

Su relevancia actual es acotada pero concreta: aborda un problema práctico muy común en modelos con modo de razonamiento, como es el caso de que el modelo se quede atrapado en la fase de pensamiento y no llegue a emitir respuesta final. El autor reporta que esta mejora se traduce en una puntuación de 117 sobre 130 en su propia prueba de evaluación, frente a 96 del modelo base, con terminación correcta en las 26 preguntas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración de uso reportada en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); adaptadores QLoRA en safetensors |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 (sujeto además a las condiciones de licencia de Gemma 4) |
| Formato de pesos | GGUF (Q4_K_M, 7.381.377.792 bytes) y safetensors (adaptador QLoRA) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del transformer google/gemma-4-12B-it, sobre el que se aplica un ajuste fino con QLoRA de rango 16. No se ha reentrenado el modelo base; el proceso consiste en un adaptador de bajo rango que modifica el comportamiento del modelo sin alterar sustancialmente su base de conocimiento. El conjunto de entrenamiento consta de 1.692 ejemplos, de los cuales 1.522 son datos propios del proyecto ("datos puros de Yeti") y 170 son datos públicos de lastre. Según la model card, los ejemplos fueron diseñados y generados por un agente de IA ("Yeti") y están orientados a comportamientos concretos: detener el razonamiento en el momento adecuado, no fabricar información desconocida, cumplir fielmente formatos y restricciones, y recuperarse de errores hasta completar la respuesta.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable no reside en la arquitectura, sino en el enfoque del ajuste: un SFT (supervised fine-tuning) centrado en el control del razonamiento y la honestidad epistémica, en lugar de en la ampliación de capacidades. La model card indica que las mediciones se realizaron con un ajuste equivalente a "reasoning_effort low".

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Control del razonamiento: el modelo tiende a cerrar la fase de pensamiento y emitir una respuesta final, en lugar de quedarse bloqueado en el razonamiento interno.
- Honestidad epistémica: se le ha entrenado para admitir desconocimiento en lugar de inventar datos.
- Cumplimiento de formato y restricciones: sigue instrucciones sobre estructura, longitud y formato de salida.
- Recuperación ante errores: capacidad de reconducir la respuesta tras un fallo parcial.
- No se documenta soporte de tool calling o function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del comportamiento de razonamiento descrito.
- No se documenta capacidad de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales en japonés: el modelo puede gestionar diálogos multi-turno con una ventana de 32.768 tokens, adecuada para conversaciones largas o con contexto documental extenso.
- Generación de respuestas con formato estricto: útil en pipelines donde la salida debe respetar un esquema o plantilla concreta, gracias a su entrenamiento en cumplimiento de formatos.
- Sistemas que requieren abstención ante incertidumbre: en entornos de atención al cliente o consultas técnicas donde inventar datos es costoso, el modelo está ajustado para declarar que no sabe.
- Prototipado local con llama.cpp: al distribuirse en GGUF Q4_K_M, puede ejecutarse en hardware de consumo para experimentación y desarrollo.
- Evaluación de comportamiento de modelos con razonamiento: sirve como referencia para estudiar cómo el ajuste fino puede corregir fallos de terminación en modelos con modo de pensamiento.
- Traducción y asistencia bilingüe japonés-inglés: el modelo está entrenado en ambos idiomas y puede emplearse en tareas de redacción o reformulación entre ellos.
- Investigación académica sobre SFT de bajo coste: el adaptador QLoRA publicado permite reproducir o extender el experimento sobre el modelo base.

## Benchmarks y rendimiento

La model card reporta una evaluación propia del autor: 26 preguntas, 130 puntos máximos, temperatura 0, contexto de 32.768 y ejecución en llama.cpp.

| Modelo | Puntuación total |
|---|---|
| Gemma 4 12B (base) | 96 / 130 |
| yetipure-v1 | 111 / 130 |
| yetipure-v2 (este modelo) | 117 / 130 |

Desglose por categorías de yetipure-v2 (máximos: M20, L20, K20, C20, R10, I15, P15, S10):

| M | L | K | C | R | I | P | S |
|---|---|---|---|---|---|---|---|
| 16 | 15 | 19 | 17 | 10 | 15 | 15 | 10 |

El autor destaca que las 26 preguntas terminaron correctamente (finish_reason = stop, sin terminaciones por longitud). No se han publicado resultados en benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 7.381.377.792 bytes (~7,4 GB), por lo que se necesita al menos esa cantidad de memoria más el espacio para el contexto. Con 32.768 tokens de contexto se recomienda disponer de 10-12 GB de VRAM.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A100, H100 para despliegues de mayor rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) usando Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y por compatibilidad de formato GGUF, herramientas derivadas como Ollama o LM Studio. No se documenta soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yetipure-gemma-4-12b-v2 | ~11,9 mil millones | 32.768 | Apache-2.0 (+ condiciones Gemma) | GGUF, safetensors | Ajuste de comportamiento vía QLoRA sobre Gemma 4 12B |
| google/gemma-4-12B-it (base) | ~11,9 mil millones | no disponible | Gemma 4 (condiciones de uso) | safetensors | Modelo base; puntuación 96/130 en la prueba del autor |
| yetipure-v1 | no disponible | no disponible | no disponible | no disponible | Versión previa del mismo proyecto; 111/130 |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo de proyecto personal y experimental: el autor declara explícitamente que no garantiza calidad ni seguridad.
- Riesgo de alucinación: aunque el ajuste busca reducirlo, el modelo parte de un base generativo y puede fabricar información en dominios no cubiertos.
- Sesgos: no se documenta ningún análisis de sesgos; al ser un ajuste sobre Gemma 4, puede heredar los sesgos del modelo base.
- Idiomas: solo se declaran japonés e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: la ventana de 32.768 tokens es la configuración de uso reportada, no necesariamente el máximo del modelo base.
- Licencia: aunque se publica como Apache-2.0, al ser derivado de google/gemma-4-12B-it queda sujeto a las condiciones de licencia de Gemma 4, lo que puede imponer restricciones adicionales para uso comercial.
- Evaluación limitada: los resultados provienen de una prueba propia de 26 preguntas, no de benchmarks estándar, por lo que no son directamente comparables con otras evaluaciones públicas.
- Sin soporte documentado de tool calling ni de despliegue en servidores de alto rendimiento como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-gemma-4-12b-v2-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Condiciones de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de detalle del benchmark del autor: https://muse.ai/s/du-zi-bentimakuxiang-xi-xlxm6xmtxwo03vj/6dfgP08MpsTN8SLa_Sy7-4HEl6NkiElQozkoMGyfC1Q
