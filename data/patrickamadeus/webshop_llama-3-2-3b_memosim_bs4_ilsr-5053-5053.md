# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053 es un ajuste fino completo (full fine-tune) del modelo instructivo Llama-3.2-3B-Instruct de Meta, especializado en la tarea WebShop de compra en linea. Lo desarrolla el usuario de Hugging Face patrickamadeus como parte de su proyecto de investigacion imagined-experience, orientado al entrenamiento de agentes que operan en entornos web simulados. El modelo no es un asistente general: es un checkpoint de investigacion concebido para resolver episodios de navegacion y compra dentro del benchmark WebShop.

El modelo parte de los 3.212.749.824 parametros de Llama-3.2-3B-Instruct y se entrena con supervisión completa sobre una mezcla de filas expertas y filas de reflexion generadas por un modelo profesor (Qwen3.8-27B-FP8). La nomenclatura del repositorio codifica la receta exacta: arm MemoSim, batch efectivo de 4, y una unica etapa ILSR completada hasta el paso 5.053 de 5.053 (una epoca sobre 20.212 filas). Es relevante ahora porque documenta una metodologia reproducible de destilacion de experiencias para agentes, con configuracion, hashes de dataset y commit de git incluidos en el repo.

La publicacion es de tipo "weights only": no incluye el estado del optimizador ni una model card convencional con instrucciones de uso. Esta pensada para investigadores que quieran reproducir o auditar el entrenamiento, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento); contexto nativo de Llama-3.2-3B no indicado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA), entrenado originalmente por Meta. Sobre esa base se aplica un ajuste fino completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3% de warmup, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se ejecuta en una unica etapa con batch efectivo de 4 filas por paso.

El dataset de la etapa ILSR combina 15.678 filas expertas del conjunto osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, actuando este ultimo como world model. Las filas de reflexion se filtran con el modelo base segun los criterios D-108 y D-122 del proyecto. El total de 20.212 filas se baraja y se recorre durante una epoca completa (5.053 pasos). La innovacion principal es metodologica: destilacion de experiencias de reflexion generadas por un modelo profesor mas grande hacia un agente pequeno, con trazabilidad completa de configuracion, hashes de dataset y commit de git en el directorio `resume/`.

## Capacidades

- Generacion de texto y razonamiento dentro de episodios de compra en linea (WebShop): seleccion de productos, navegacion por catalogo y finalizacion de compra.
- Ejecucion de acciones de agente en entorno simulado con horizonte de 15 pasos.
- Aprendizaje por imitacion de trayectorias expertas y de reflexiones generadas por un modelo profesor.
- Razonamiento multi-paso orientado a objetivos sinteticos de compra.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct (generacion, instrucciones), aunque el ajuste fino esta fuertemente especializado en WebShop.
- Soporte de tool calling: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes web: el modelo sirve como referencia reproducible para estudiar como la destilacion de reflexiones de un modelo profesor afecta al exito en tareas de compra simuladas, con la receta completa en `resume/`.
- Reproduccion de experimentos: al incluir configuracion, hashes de dataset y commit, permite replicar el entrenamiento y comparar la curva de aprendizaje hasta el paso 5.053.
- Baseline para ablaciones: util como punto de partida para comparar variantes del arm MemoSim u otras estrategias de generacion de datos de reflexion.
- Evaluacion de politicas de agente: con 256 episodios de validacion y semillas fijas (1000+), sirve para medir success rate y score de forma estandarizada en WebShop.
- Estudio de destilacion profesor-alumno: caso concreto de transferencia desde Qwen3.8-27B-FP8 hacia un Llama de 3B en un dominio acotado.
- Docencia y prototipado: modelo pequeno (3B) que cabe en hardware modesto para experimentar con agentes de compra sin infraestructura grande.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en WebShop: 256 episodios con el protocolo de validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos y temperatura 0,4.

| Metrica | Resultado |
|---|---|
| Success rate | 37,9 |
| Score | 55,7 |
| Checkpoint evaluado | actualizacion 5.053 de 5.053 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones a partir del tamano de parametros; el autor no publica cuantizaciones).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF, no incluido en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053 | 3,21B | 4.096 (entrenamiento) | Agente WebShop (investigacion) | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en la informacion | Asistente general | llama3.2 | Hugging Face, ampliamente usado |
| Qwen3.8-27B-FP8 (profesor) | no disponible | no disponible | World model / generacion de reflexiones | no disponible | no disponible |

La comparativa con otros agentes especificos de WebShop no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no es un asistente general; su rendimiento fuera de WebShop no esta evaluado y probablemente degradado respecto al base.
- Solo pesos: no incluye estado del optimizador ni model card de uso; el autor indica explicitamente que es "weights only".
- Riesgo de alucinacion: alto fuera del dominio de compra; dentro de WebShop, las acciones pueden ser invalidas y el exito reportado es del 37,9%, no garantizado.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base y los del dataset de experiencias expertas.
- Limitaciones de contexto: entrenado con max length de 4.096 tokens; episodios mas largos pueden truncarse.
- Idiomas: no documentados; el ajuste fino se realiza sobre datos en ingles (WebShop).
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de Meta antes de cualquier uso en produccion.
- Reproducibilidad: depende del acceso a los datasets referenciados (osunlp/early-experience) y del codigo del repositorio imagined-experience.
- Fecha del checkpoint: creado el 2026-12-05; verificar que las dependencias del pipeline sigan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Referencia de evaluacion (verl-agent): no disponible como enlace en la informacion proporcionada.
