# ronke21/rlcl-gemma-2-9b-it-chem-s123

## Resumen

`ronke21/rlcl-gemma-2-9b-it-chem-s123` es un ajuste fino (fine-tuning) del modelo `google/gemma-2-9b-it` de Google, publicado por el usuario `ronke21` en Hugging Face. El nombre y las etiquetas indican que se trata de un experimento de RLCL (Reinforcement Learning with Curriculum Learning, o similar) orientado al dominio quimico ("chem") con una semilla o configuracion concreta ("s123"), y que el autor esta estudiando fenomenos de olvido catastrófico ("forgetting") durante el ajuste.

El modelo conserva la arquitectura y el tamano del Gemma 2 9B Instruct original: aproximadamente 9.240 millones de parametros, con pesos en formato safetensors y compatibilidad con `transformers` y `text-generation-inference`. El ajuste se realizo mediante LoRA y posteriormente se fusiono en los pesos base ("lora-merged"), lo que permite desplegarlo como un modelo denso estandar sin adaptadores separados.

Es relevante como ejemplo de investigacion aplicada sobre olvido catastrófico y ajuste especializado en dominios cientificos, aunque su adopcion en produccion es limitada: el repositorio tiene acceso restringido (gated), no declara licencia ni idiomas, y no cuenta con descargas ni valoraciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atencion alterna local/global y logit soft-capping |
| Parametros totales | 9.241.705.984 (~9,24 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha (el base Gemma 2 9B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el base admite cuantizacion a 8 y 4 bits) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-9b-it |
| Tamano del repositorio | 18,5 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | rlcl, forgetting, lora-merged, conversational |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it`, un transformer decoder-only de 9,24 mil millones de parametros. Gemma 2 introduce mejoras sobre Gemma 1 como la intercalacion de capas de atencion local (ventana deslizante) y atencion global, el uso de logit soft-capping para estabilizar el entrenamiento y la destilacion de modelos mas grandes durante el preentrenamiento. El modelo base fue entrenado con datos web multilingues y ajustado con instrucciones y preferencias humanas (RLHF) por parte de Google.

El ajuste especifico de este repositorio se realizo mediante LoRA y se fusiono en los pesos finales, segun la etiqueta `lora-merged`. Las etiquetas `rlcl` y `forgetting`, junto con el sufijo `chem` y `s123`, sugieren un experimento de ajuste curricular con refuerzo sobre un corpus de quimica, disenado para medir cuanto conocimiento general del modelo base se pierde tras la especializacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si se aplico DPO o RLHF adicional. Tampoco se documentan innovaciones tecnicas propias mas alla del procedimiento de ajuste y fusion de LoRA.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Gemma 2 9B IT.
- Razonamiento y respuesta a preguntas, presumiblemente reforzados en el dominio quimico segun el nombre del modelo.
- Generacion de codigo y matematicas basicas, capacidades presentes en el modelo base.
- Soporte multilingue limitado a lo que herede del base (no declarado en la ficha).
- Posible soporte de tool calling y agentes, no verificado en esta ficha.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistencia en consultas de quimica: el modelo puede responder preguntas sobre conceptos, reacciones y formulaciones gracias al ajuste en el dominio, aunque la falta de benchmarks impide garantizar su fiabilidad frente al base.
- Investigacion sobre olvido catastrófico: sirve como punto de comparacion en estudios que miden la degradacion de capacidades generales tras un ajuste especializado, dado su etiquetado explicito como experimento de "forgetting".
- Prototipado de asistentes cientificos: puede integrarse en demos de laboratorio o herramientas internas de documentacion tecnica donde el acceso restringido y la ausencia de garantias de produccion sean aceptables.
- Evaluacion de tecnicas de fusion de LoRA: al estar los adaptadores fusionados en los pesos, es util para comparar el comportamiento de checkpoints fusionados frente a adaptadores separados.
- Generacion de texto en pipelines de `transformers` o TGI: su compatibilidad con `text-generation-inference` y `endpoints_compatible` permite desplegarlo en infraestructura estandar de inferencia.
- Base para nuevos ajustes incrementales: al mantener la estructura de Gemma 2 9B IT, puede reutilizarse como punto de partida en experimentos posteriores de especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18-20 GB, coherente con los 18,5 GB del repositorio y los 9,24 B de parametros.
- En cuantizacion de 8 bits: en torno a 10-12 GB de VRAM; en 4 bits: aproximadamente 6-8 GB (estimaciones basadas en el tamano del modelo, no verificadas en esta ficha).
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o dos RTX 4090 en configuracion multi-GPU.
- Cabe en GPU de consumo en cuantizacion de 4 bits (RTX 4090, RTX 3090) y potencialmente en GPUs de 12-16 GB con cuantizacion agresiva.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF a partir del checkpoint (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-chem-s123 | 9,24 B | No disponible (base: 8.192) | No disponible | Gated, 0 descargas |
| google/gemma-2-9b-it | 9,24 B | 8.192 tokens | Gemma Terms of Use | Publico (gated) |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Llama 3.1 Community License | Publico (gated) |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.768 tokens | Apache 2.0 | Publico |

Frente al modelo base, este checkpoint anade una especializacion en quimica a costa de un posible olvido de capacidades generales, sin benchmarks que cuantifiquen el intercambio. Frente a Llama 3.1 8B Instruct y Mistral 7B Instruct, ofrece un contexto menor (heredado de Gemma 2) y una licencia no declarada, lo que complica su uso comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y respetar los terminos de Gemma.
- Acceso restringido (gated): requiere aprobacion en Hugging Face, lo que limita la reproducibilidad.
- Riesgo de olvido catastrófico: el propio etiquetado ("forgetting") indica que el ajuste puede haber degradado capacidades generales del modelo base.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de su rendimiento en quimica ni en tareas generales.
- Sin documentacion de datos de entrenamiento: se desconoce la composicion del corpus, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion en contenidos cientificos: sin validacion, las respuestas sobre quimica deben tratarse con cautela.
- Idiomas no declarados: no se garantiza un soporte multilingue fiable.
- Repositorio con 0 descargas y 0 likes: no hay senales de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-chem-s123
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
