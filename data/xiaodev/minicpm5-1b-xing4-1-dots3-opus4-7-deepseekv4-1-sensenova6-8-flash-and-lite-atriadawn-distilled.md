# XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled

## Resumen

MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled es un modelo de razonamiento de 1.000 millones de parametros derivado de `openbmb/MiniCPM5-1B` mediante destilacion offline. Lo publica el usuario XiaoDev en Hugging Face bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional en chino e ingles, con enfasis en cadenas de razonamiento (CoT) para preguntas de dominio profesional.

El metodo combina dos ramas de SFT offline: una entrenada con 8.124 trazas de razonamiento de Opus 4.7 y otra con 6.384 trazas del conjunto RDG (HanReason Mosaic 228K). Los dos conjuntos de pesos resultantes se interpolan con una fusion 88/12 sobre el modelo base. El autor reporta una mejora de 6,12 puntos porcentuales en MMLU-ProX-Lite-zh (de 143/588, 24,32 %, a 179/588, 30,44 %), evaluado con decodificacion greedy, 0-shot y un presupuesto de 1.024 tokens de razonamiento.

Su relevancia practica es acotada pero clara: demuestra un flujo de destilacion reproducible de bajo coste sobre un modelo de 1B, con un motor de decodificacion propio (Mosaic Decode) que alcanza 319,79 tok/s en una RTX 4060 Laptop. El propio autor advierte de que la escala es el techo y que un 30 % en examenes profesionales no es una precision fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag `llama`), modelo base MiniCPM5-1B |
| Parametros totales | 1.000 millones (1B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; el autor menciona inferencia en BF16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-1B`, un transformer denso de 1B parametros con arquitectura tipo Llama. Sobre esa base se aplica una destilacion offline por ramas: la rama A se entrena con SFT sobre 8.124 trazas de razonamiento de Claude Opus 4.7 (pensamiento extendido mas respuesta final, del dataset `lordx64/reasoning-distill-claude-opus-4-7-max`), y la rama B sobre 6.384 trazas CoT del conjunto RDG, extraido de HanReason Mosaic 228K (228.000 registros pregunta-respuesta-CoT en chino procedentes de seis modelos; el muestreo de entrenamiento tomo 160 registros por dominio en 42 dominios). Los dos conjuntos de pesos se interpolan con una fusion 88/12 y se integran en el modelo base.

No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset final, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones de atencion o decodificacion en el propio modelo; la innovacion de inferencia reside en Mosaic Decode, un motor de decodificacion BF16 para Windows desarrollado por el autor, que acelera la generacion respecto a Transformers (49,53 tok/s con Transformers frente a 319,79 tok/s con Mosaic Decode en una RTX 4060 Laptop).

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante cadenas de pensamiento destiladas (etiquetas think presentes en los datos de entrenamiento).
- Resolucion de preguntas de opcion multiple de dominio profesional, especialmente en chino (evaluado en MMLU-ProX-Lite-zh).
- Conversacion multi-turno (tag `conversational`).
- Capacidad bilingue chino-ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento configurable.

## Casos de uso

- Prototipado de asistentes conversacionales en chino: el modelo puede gestionar dialogos multi-turno basicos en un entorno de desarrollo, con un coste de inferencia minimo al tratarse de 1B parametros en BF16.
- Experimentacion academica con destilacion de razonamiento: sirve como referencia reproducible para comparar tecnicas de SFT offline y fusion de pesos (88/12) sobre un modelo base pequeno.
- Evaluacion de motores de inferencia: por su tamano, es un banco de pruebas adecuado para medir throughput de vLLM, llama.cpp, Ollama o Mosaic Decode en GPU de gama consumer.
- Generacion de explicaciones educativas en chino: puede producir justificaciones paso a paso para preguntas de examenes de nivel profesional, utiles como borrador para revision humana.
- Clasificacion y respuesta a preguntas de opcion multiple en pipelines de evaluacion: integrable en scripts de benchmark para medir modelos destilados frente a sus bases.
- Despliegue en entornos con recursos muy limitados: al caber en GPU consumer y en CPU con cuantizacion, es apto para demos locales o entornos educativos sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este modelo | Diferencia |
|---|---|---|---|
| MMLU-ProX-Lite-zh (588 preguntas, 0-shot, greedy, presupuesto de 1.024 tokens) | 143/588 (24,32 %) | 179/588 (30,44 %) | +6,12 pp |

El autor indica que la mayoria de asignaturas mejoran respecto al modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2-3 GB para pesos mas overhead, coherente con un modelo de 1B parametros (el repositorio ocupa 2,2 GB).
- GPU recomendadas: cualquier GPU consumer moderna; el autor reporta 319,79 tok/s en una RTX 4060 Laptop con Mosaic Decode y 49,53 tok/s con Transformers en el mismo equipo.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; Mosaic Decode (motor BF16 para Windows); llama.cpp u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: 319,79 tok/s pico con Mosaic Decode y 49,53 tok/s con Transformers en RTX 4060 Laptop (BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B (base) | 1B | no disponible | 24,32 % en MMLU-ProX-Lite-zh | Apache 2.0 | Hugging Face (openbmb) |
| Este modelo (destilado) | 1B | no disponible | 30,44 % en MMLU-ProX-Lite-zh | Apache 2.0 | Hugging Face (XiaoDev) |
| Alternativas de 1B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de 1B comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El propio autor advierte de que la escala es el techo: un 30 % en examenes profesionales no es una precision fiable para uso en produccion.
- Riesgo de alucinacion elevado en tareas de conocimiento factual, dado el tamano de 1B parametros y el rendimiento moderado en MMLU-ProX-Lite-zh.
- Sesgos conocidos: no documentados; los datos de destilacion provienen de trazas de modelos propietarios y de un dataset chino, lo que puede introducir sesgos linguisticos y culturales hacia el chino.
- Cobertura idiomatica limitada a chino e ingles; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de destilacion tienen sus propias licencias (HanReason Mosaic 228K es CC BY-SA 4.0; las trazas de Opus 4.7 son Apache 2.0), lo que conviene revisar antes de redistribuir derivados.
- El nombre del modelo y la model card contienen referencias a versiones y modelos que no se corresponden con el identificador final del repositorio, lo que puede generar confusion en la trazabilidad.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de trazas de Opus 4.7: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset HanReason Mosaic 228K: https://www.kaggle.com/datasets/xiaodev/hanreasonmosaic228k
- Dataset de evaluacion MMLU-ProX-Lite: https://huggingface.co/datasets/li-lab/MMLU-ProX-Lite
- Motor de decodificacion Mosaic Decode: https://github.com/xiaodev0-star/Mosaic-Decode
