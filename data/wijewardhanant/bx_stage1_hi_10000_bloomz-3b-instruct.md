# WijewardhanaNT/bx_stage1_hi_10000_BLOOMZ-3B-instruct

## Resumen

`bx_stage1_hi_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado por el usuario WijewardhanaNT sobre el modelo base `bigscience/bloomz-3b`. Se trata, por tanto, de un fine-tuning parcial (no de un modelo completo) que hereda la arquitectura y el conocimiento del BLOOMZ-3B original y anade pesos entrenados mediante PEFT. El repositorio contiene pesos en formato safetensors y esta etiquetado como `text-generation` dentro del ecosistema `transformers`/PEFT.

El interes practico de esta publicacion es limitado pero identificable: permite reproducir un ajuste de instrucciones sobre un modelo multilingue de 3.000 millones de parametros sin necesidad de reentrenar todos los pesos, lo que reduce requisitos de memoria y tiempo de entrenamiento. Sin embargo, la model card esta practicamente vacia (todos los campos aparecen como `[More Information Needed]`), no se declara licencia ni idiomas, el repositorio no registra descargas ni likes y el nombre del checkpoint sugiere un experimento intermedio (fase 1, 10.000 pasos) de un flujo de trabajo personal.

La relevancia actual es, por tanto, la de un artefacto experimental de bajo perfil: util como referencia para quien quiera inspeccionar una configuracion LoRA sobre BLOOMZ-3B, pero sin garantias documentadas de calidad, licencia o rendimiento que permitan recomendarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (base: `bigscience/bloomz-3b`) |
| Parametros totales | No disponible en la ficha del adaptador; el modelo base BLOOMZ-3B tiene 3.000 millones de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base BLOOMZ-3B soporta 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador) |
| Idiomas soportados | No disponibles (el modelo base BLOOMZ-3B es multilingue, con enfasis en 46 idiomas naturales y 13 lenguajes de programacion) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA generado con PEFT 0.21.0 y montado sobre `bigscience/bloomz-3b`. BLOOMZ-3B es un transformer decoder-only con atencion causal, entrenado originalmente mediante instrucciones multilingues a partir de BLOOM-3B. El adaptador anade matrices de bajo rango en determinadas capas, de modo que la inferencia debe realizarse cargando primero el modelo base y despues aplicando los pesos LoRA.

No hay informacion publicada sobre el conjunto de datos utilizado, el numero de tokens de entrenamiento, el rango de LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas como RLHF o DPO. El nombre del checkpoint (`stage1_hi_10000`) sugiere un entrenamiento en una etapa concreta y 10.000 pasos o ejemplos, pero se trata de una inferencia a partir del nombre y no de un dato documentado. Tampoco hay informacion sobre hiperparametros, precision de entrenamiento (fp16, bf16, etc.) ni infraestructura utilizada.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base BLOOMZ-3B.
- Ajuste de instrucciones en la medida en que lo aporte el adaptador LoRA entrenado.
- Capacidad multilingue potencial, heredada del base (no verificada en la ficha).
- El modelo base BLOOMZ-3B esta disenado para seguir instrucciones y tareas de generacion generalista.
- No hay evidencia publicada de soporte de tool calling, function calling ni de agentes multi-paso.
- No hay informacion sobre modo de razonamiento explicito, vision, audio ni capacidades especiales.
- No se documenta soporte de system prompt ni de plantillas de chat especificas.

## Casos de uso

- Evaluacion experimental de adaptadores LoRA: sirve para estudiar como un adaptador entrenado con 10.000 pasos sobre BLOOMZ-3B modifica el comportamiento del modelo base, comparandolo con el base sin adaptador.
- Prototipado academico de fine-tuning de bajo rango: util para replicar un flujo PEFT 0.21.0 sobre un modelo de 3B en entornos con GPU de gama media.
- Generacion de texto exploratoria en investigacion: el modelo puede emplearse en tareas de continuacion de texto bilingue o multilingue para estudiar el efecto del ajuste.
- Pruebas de traslado entre idiomas: dado que el base es multilingue, el adaptador puede evaluarse en tareas ligeras de generacion en castellano y otras lenguas, aunque la ficha no confirme resultados.
- Base para un segundo ciclo de entrenamiento: al ser un checkpoint de "fase 1", puede reutilizarse como punto de partida para un siguiente ajuste supervisado o DPO.
- Comparativa de metodologias PEFT: util como ejemplo de un adaptador LoRA frente a otros enfoques (QLoRA, adaptadores completos) en experimentos de investigacion reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa una fraccion del repo de 12,3 GB; el peso completo corresponde mayoritariamente al modelo base.
- Inferencia en fp16 requiere aproximadamente 6-7 GB de VRAM para el base de 3B, mas la sobrecarga del adaptador y de la cache KV.
- Cuantizacion a 8 bits reduce la huella a unos 3,5-4 GB; a 4 bits, a unos 2-2,5 GB, permitiendo ejecucion en GPUs consumer como RTX 3060 12 GB, RTX 3070, RTX 4060 Ti o superiores.
- En RTX 4090 o A100/H100 se ejecuta con holgura, con margen para lotes mayores o mayor longitud de contexto.
- Despliegue posible con `transformers` + `peft` (cargando base + adaptador) y, tras fusionar el LoRA, con vLLM, TGI o llama.cpp si se convierte a GGUF.
- No se han publicado medidas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `WijewardhanaNT/bx_stage1_hi_10000_BLOOMZ-3B-instruct` | ~3B (base) + LoRA | No disponible (base: 2.048) | No disponible | Adaptador experimental sin documentar |
| `bigscience/bloomz-3b` | 3B | 2.048 | BigScience Open RAIL-M | Modelo base con instrucciones multilingues, con model card completa |
| `tiiuae/falcon-7b-instruct` | 7B | 2.048 | TII Falcon LLM License | Alternativa instruida popular en la misma epoca |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128K | Llama 3.2 Community License | Modelo mas reciente con contexto y soporte de chats bien documentado |

La comparativa muestra que el adaptador carece del nivel de documentacion y licenciamiento de los modelos de referencia, por lo que cualquier uso productivo deberia ir acompanado de una evaluacion independiente y de la verificacion de la licencia del modelo base BLOOMZ-3B.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, hiperparametros, evaluaciones ni uso previsto.
- Licencia no declarada: el uso comercial es incierto y queda sujeto a la licencia del modelo base `bigscience/bloomz-3b` (BigScience Open RAIL-M), que impone restricciones de uso responsable.
- Repositorio sin descargas ni likes: senal de bajo uso comunitario y ausencia de validacion externa.
- Al ser un adaptador, la inferencia requiere cargar el modelo base; no es un modelo autonomo y cualquier problema del base (sesgos, alucinaciones, calidad multilingue desigual) persiste.
- Riesgo de alucinacion y de sesgos heredados del modelo base BLOOMZ-3B, sin filtros adicionales documentados.
- No hay garantia de que el adaptador no degrade el rendimiento del base en algunas tareas.
- El nombre del checkpoint sugiere un entrenamiento parcial; no se debe asumir convergencia ni calidad final.
- No hay informacion sobre seguridad, toxicidad, evaluaciones de red teaming ni recomendaciones de uso responsable.

## Enlaces

- Hugging Face: https://huggingface.co/WijewardhanaNT/bx_stage1_hi_10000_BLOOMZ-3B-instruct
- Modelo base: https://huggingface.co/bigscience/bloomz-3b
- Paper referenciado en los tags (ML Impact): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
