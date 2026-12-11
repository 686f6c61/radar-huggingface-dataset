# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.2000.5308

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct orientado a la resolucion de tareas del benchmark ALFWorld (entornos domesticos de TextWorld). Lo publica el usuario patrickamadeus como parte de un experimento de investigacion sobre "experiencia imaginada" (imagined-experience), un proyecto que estudia como generar trayectorias de reflexion sinteticas para mejorar el aprendizaje por imitacion en agentes. El checkpoint publicado corresponde al paso 2.000 de un schedule de 5.308 pasos, es decir, aproximadamente 0,75 epocas sobre 42.457 filas de entrenamiento.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 parametros reales segun safetensors) y se entrena con SFT supervisado mediante LlamaFactory. La innovacion principal no esta en la arquitectura, sino en la composicion del dataset: mezcla 21.335 filas expertas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base.

Es relevante ahora porque demuestra que un modelo pequeno de 3B, ajustado con datos de reflexion sintetica de alta calidad, alcanza un 83,6% de exito en ALFWorld (split seen, 128 episodios, 50 pasos, temperatura 0,4). Es un artefacto de investigacion reproducible: incluye la configuracion exacta, hashes de dataset y commit de git en el directorio `resume/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Etapa de entrenamiento | paso 2.000 de 5.308 (0,75 epocas) |
| Dataset de entrenamiento | 42.457 filas (21.335 expertas + 21.122 de reflexion) |
| Hiperparametros | lr 1e-5, cosine con 3% warmup, bf16, paged AdamW 8-bit, seed 1 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion causal estandar, pesos en bf16 y tokenizer de Llama 3. No hay innovaciones de atencion (no es linear attention, no es MoE, no es SSM). El ajuste es full fine-tune, no LoRA ni QLoRA, segun indica la model card.

El entrenamiento usa LlamaFactory con SFT supervisado. La innovacion esta en el dataset: se combinan 21.335 filas expertas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.122 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales en el entorno, filtradas posteriormente con el modelo base (referencias D-108 y D-122 del proyecto). El schedule total es de 5.308 pasos con batch efectivo de 16 filas por paso, lo que equivale a 0,75 epocas sobre las 42.457 filas. El checkpoint publicado es un snapshot intermedio en el paso 2.000, no el modelo final del schedule. La configuracion exacta, los hashes de dataset y el commit de git se guardan en `resume/`.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (TextWorld): navegacion entre habitaciones, manipulacion de objetos, coccion, limpieza, examinacion.
- Planificacion multi-paso dentro de entornos textuales con acciones discretas.
- Razonamiento de tipo reflexivo: el modelo fue entrenado con filas de reflexion que describen alternativas y sus resultados, por lo que tiende a evaluar opciones antes de actuar.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; hereda el formato del base Instruct pero no se documenta.
- Capacidades de agente: si, orientado especificamente a agentes que operan en entornos textuales con observaciones y acciones.
- Capacidades multilingues: no declaradas; el entrenamiento es en ingles (ALFWorld es un benchmark en ingles).
- Capacidades especiales: no hay modo thinking explicito, ni vision, ni audio. El modelo no usa etiquetas think.

## Casos de uso

- Investigacion en agentes LLM para entornos textuales: sirve como baseline reproducible para comparar estrategias de sintesis de datos de reflexion frente a SFT puro con datos expertos. El checkpoint intermedio permite estudiar la curva de aprendizaje en el paso 2.000.
- Evaluacion de tecnicas de "experiencia imaginada": el modelo es el artefacto de salida de un experimento que mezcla trayectorias expertas con reflexiones sinteticas generadas por un modelo mayor (Qwen3.8-27B-FP8), util para replicar o extender el metodo.
- Agente de planificacion en dominios domesticos simulados: se puede integrar en entornos tipo TextWorld o ALFWorld para tareas de limpieza, coccion y organizacion, con 83,6% de exito en el split seen.
- Generacion de trayectorias de entrenamiento: el modelo puede usarse para producir rollouts que alimenten pipelines de RL o de imitacion en proyectos de investigacion.
- Prototipado de agentes con restricciones de hardware: al ser un modelo de 3B, cabe en GPUs de consumo y permite iterar rapidamente en entornos de investigacion con presupuesto limitado.
- Estudio de transferencia de capacidades: comparar el rendimiento en ALFWorld de este checkpoint frente al base Instruct sin ajustar para medir la ganancia del SFT especifico de dominio.
- Reproducibilidad de experimentos: el directorio `resume/` con config, hashes y commit permite reproducir el entrenamiento y auditar la procedencia de los datos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, 50 pasos, temp 0,4) | Tasa de exito | 83,6 (checkpoint paso 2.000 de 5.308) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generales. Tampoco se ofrecen comparaciones con el modelo base sin ajustar ni con otras variantes del mismo experimento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 8-bit: unos 4 GB de pesos; en 4-bit: unos 2 GB de pesos. No se han publicado cuantizaciones oficiales, habria que generarlas.
- GPU recomendadas: A100 40GB, H100, L40S para inferencia en bf16 con buen throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion 8-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversion), transformers con accelerate. No hay GGUF publicado en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRq38) | 3,6B | 4.096 (entrenamiento) | 83,6 | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia Qwen3 en tamano 3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con el base Instruct es la mas relevante, pero no se han publicado en la informacion disponible los resultados del base sin ajustar en ALFWorld, por lo que no se puede cuantificar la ganancia del SFT. No se dispone de datos de otros modelos ajustados especificamente para ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del base Llama 3.2 3B Instruct; no se han documentado evaluaciones de sesgo especificas para este checkpoint.
- Riesgo de alucinacion: alto en dominios fuera de ALFWorld, ya que el ajuste es de dominio especifico y el modelo no fue entrenado para tareas generales. En el entorno ALFWorld el riesgo se mitiga por la observacion textual del entorno.
- Limitaciones de contexto: el entrenamiento usa max length de 4.096 tokens, aunque el base soporta 128K. El modelo puede degradarse con contextos mas largos de los vistos en entrenamiento.
- Limitaciones de idioma: el entrenamiento es en ingles (ALFWorld); no se declaran idiomas soportados y el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial (politica de uso aceptable de Meta) y obligaciones de atribucion. Es necesario revisar los terminos de la licencia Llama 3.2 antes de cualquier uso en produccion.
- Caveat de produccion: es un checkpoint intermedio (paso 2.000 de 5.308), no el modelo final del schedule. El autor indica que los pesos son un snapshot a mitad de entrenamiento, por lo que el rendimiento puede no ser el optimo del experimento.
- Caveat de reproducibilidad: el estado del optimizador no se publica, solo los pesos; el entrenamiento completo no es reproducible bit a bit desde este repo.
- Caveat de evaluacion: el 83,6% se mide en el split seen con 128 episodios, una muestra relativamente pequena; la varianza de la estimacion no se reporta.
- Uso previsto: artefacto de investigacion, no un modelo de proposito general. No se recomienda su uso como asistente conversacional ni para tareas fuera del dominio ALFWorld.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencia experta: osunlp/early-experience (alfworld/expert_sft.jsonl), referenciado en la model card
- Documentacion del proyecto: report/DESIGN.md, report/DECISIONS.md (D-107, D-108), HF_UPLOAD.md en el repositorio de GitHub
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
