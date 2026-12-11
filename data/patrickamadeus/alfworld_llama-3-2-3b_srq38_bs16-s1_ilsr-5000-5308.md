# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el benchmark ALFWorld, un entorno de tareas domesticas de tipo TextWorld. El modelo no es un asistente general, sino un checkpoint de investigacion especializado en la resolucion de tareas de agente dentro de ALFWorld, orientado a experimentos de aprendizaje por experiencia e imitacion con reflexion.

El entrenamiento combina 21.335 filas expertas liberadas por osunlp (early-experience, alfworld/expert_sft.jsonl) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base. El checkpoint publicado corresponde al paso 5.000 de un schedule de 5.308 pasos, es decir, 1,88 epocas sobre 42.457 filas, con un tamano efectivo de lote de 16 filas por paso.

Se trata de un artefacto de investigacion reproducible (run srralfq38_s1, rama repro/srreal de github.com/patrickamadeus/imagined-experience) y no de un modelo listo para produccion. Su interes radica en documentar una receta concreta de SFT sobre Llama-3.2-3B para tareas de agente, con resultado reportado de 87,5 de exito en 128 episodios del split seen de ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del modelo base no indicado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta varios idiomas, pero el ajuste esta orientado a ALFWorld en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.000 de 5.308 (1,88 epocas sobre 42.457 filas) |
| Descargas / likes | 26 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parametros. No se introduce ninguna modificacion arquitectonica: se conserva la pila de atencion y el tokenizador del modelo base. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 1. El lote efectivo es de 16 filas por paso, donde cada paso equivale a una actualizacion del optimizador.

Los datos de entrenamiento de la etapa 1 (ILSR) combinan filas expertas y filas de reflexion mezcladas y barajadas: 21.335 filas expertas liberadas por osunlp (alfworld/expert_sft.jsonl) y 21.122 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados reales, filtradas con el modelo base (decisiones D-108 y D-122 del proyecto). En total, 42.457 filas, lo que equivale a 1,88 epocas. El checkpoint publicado es una instantanea del paso 5.000 de un schedule de 5.308 pasos, por lo que el entrenamiento no esta completado. No se documenta RLHF ni DPO; el proceso es exclusivamente SFT supervisado sobre trayectorias expertas y reflexiones.

## Capacidades

- Generacion de texto y razonamiento de agente dentro de ALFWorld: el modelo esta especializado en producir acciones validas para tareas domesticas de TextWorld.
- Planificacion multi-paso: entrenado con trayectorias expertas y reflexiones, esta pensado para secuencias de acciones con observaciones intermedias.
- Uso de herramientas implicito: en ALFWorld las acciones son comandos sobre el entorno (ir, coger, examinar, etc.), no tool calling generico de APIs.
- Capacidades multilingues: no disponible; el ajuste esta orientado a ALFWorld, que opera en ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.
- No se documenta soporte de function calling generico ni de agentes fuera del entorno ALFWorld.

## Casos de uso

- Investigacion en aprendizaje por imitacion y reflexion: el checkpoint sirve para reproducir y comparar la receta ILSR (expertos + reflexiones) frente a variantes, ya que el autor publica la configuracion exacta en resume/.
- Evaluacion de agentes en ALFWorld: util para medir el exito en el split seen con el protocolo del autor (128 episodios, 50 pasos, temperatura 0,4) y contrastar con otras variantes del mismo proyecto.
- Baseline para ajustes finos de Llama-3.2-3B en entornos TextWorld: sirve como punto de partida para experimentos con otros benchmarks de agente.
- Estudio de la calidad de datos sinteticos: las filas de reflexion generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base permiten analizar el impacto de datos sinteticos en el rendimiento final.
- Reproducibilidad de experimentos: el repo incluye resume/ con la configuracion de entrenamiento, hashes del dataset y commit de git, lo que facilita replicar el run srralfq38_s1.
- Analisis de checkpoints intermedios: al ser una instantanea del paso 5.000 de 5.308, permite estudiar la evolucion del rendimiento a lo largo del schedule.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni otras tareas generales: el ajuste esta acotado a ALFWorld y no hay evidencia de rendimiento fuera de ese dominio.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (split seen) | 87,5 de exito | 128 episodios, protocolo de validacion de verl-agent (semillas 1000+), 50 pasos, temperatura 0,4, pesos en la actualizacion 5.000 de 5.308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se dispone de comparaciones con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB para pesos; en 4 bits, en torno a 2,5 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor evalua con 50 pasos y temperatura 0,4, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308 | 3,6 B | 4.096 (entrenamiento) | 87,5 de exito (split seen) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | no disponible en la informacion | no disponible | llama3.2 | Hugging Face |
| Otros ajustes de ALFWorld del mismo proyecto | no disponible | no disponible | no disponible | llama3.2 | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento se limita al resultado reportado por el autor.

## Limitaciones y advertencias

- El checkpoint corresponde al paso 5.000 de 5.308: el entrenamiento no esta completado y el rendimiento puede diferir del modelo final.
- Especializacion estrecha: el modelo esta ajustado para ALFWorld y no hay evidencia de que mantenga capacidades generales del modelo base (chat, codigo, matematicas) tras el full fine-tune.
- Riesgo de alucinacion: en tareas de agente, el modelo puede generar acciones invalidas o no disponibles en el entorno; el 12,5% de fallos reportado en el split seen refleja este riesgo.
- Sesgos: no se documentan analisis de sesgos; al estar entrenado sobre datos de ALFWorld y reflexiones generadas por otro modelo, puede heredar sesgos de ambos.
- Limitaciones de idioma: el ajuste esta orientado a ALFWorld en ingles; no se garantiza un comportamiento correcto en castellano.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere aceptar los terminos de Meta; conviene revisarla antes de cualquier uso en produccion.
- Uso en produccion no recomendado: es un artefacto de investigacion con 26 descargas y sin pipeline declarado; no hay garantias de soporte ni de mantenimiento.
- El estado del optimizador no se publica (se queda en la maquina de entrenamiento), lo que limita reanudar el entrenamiento desde este checkpoint sin reconstruirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.5000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (alfworld/expert_sft.jsonl)
- Documentacion de la convencion de nombres: HF_UPLOAD.md en github.com/patrickamadeus/imagined-experience
- Documentos de diseno y decisiones: report/DESIGN.md (Amendment 2026-11-30) y report/DECISIONS.md (D-107, D-108, D-122) en el repositorio del proyecto
