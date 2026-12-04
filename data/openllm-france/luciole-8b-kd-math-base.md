# OpenLLM-France/Luciole-8B-KD-Math-Base

## Resumen

Luciole-8B-KD-Math-Base es un modelo de lenguaje causal de 8.360 millones de parametros desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. Se entreno en el supercomputador Jean Zay de GENCI, gestionado por IDRIS. El modelo parte de Luciole-23B-Base y se obtiene mediante destilacion de conocimiento siguiendo el enfoque Minitron (Sreenivas et al., 2024), con un objetivo claro: crear un modelo mas pequeno que mejore a Luciole-8B-Base en matematicas manteniendo buena parte de su conocimiento general, sin necesidad de un preentrenamiento completo.

La relevancia de este modelo reside en su estrategia de construccion. Primero se hizo un preentrenamiento continuado de Luciole-23B-Base sobre una mezcla con fuerte peso en matematicas de unos 50 mil millones de tokens, generando un profesor. Ese profesor se podo a unos 14 mil millones de parametros y se entreno por destilacion sobre aproximadamente 112 mil millones de tokens de la mezcla de correccion. Una segunda etapa de poda y destilacion, usando de nuevo el modelo de 23B corregido como profesor, produjo este Luciole-8B-KD-Math-Base.

Es un modelo base (pretrained), no afinado para instrucciones ni alineado con preferencias humanas. Esta pensado como primera pieza de una pipeline de entrenamiento posterior: ajuste por instrucciones, fine-tuning en tareas concretas y alineacion. Su licencia Apache 2.0 y su enfoque bilingue frances-ingles lo hacen especialmente interesante para el ecosistema de IA open source europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Nemotron segun tags; poda y destilacion Minitron sobre Luciole-23B-Base) |
| Parametros totales | 8.360.209.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (mencionada en el ejemplo de codigo con `load_in_4bit`); otras no disponibles |
| Idiomas soportados | Frances e ingles (evaluado en ambos); posibles capacidades residuales en otros idiomas heredadas de Luciole-23B-Base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 8.360 millones de parametros obtenido por poda estructurada y destilacion de conocimiento siguiendo el enfoque Minitron. El proceso consta de dos etapas: en la primera, Luciole-23B-Base se somete a preentrenamiento continuado sobre una mezcla con alto contenido matematico de aproximadamente 50 mil millones de tokens, dando lugar a un profesor corregido. Ese profesor se poda a unos 14 mil millones de parametros y se entrena por destilacion sobre unos 112 mil millones de tokens de la mezcla de correccion. En la segunda etapa se repite poda y destilacion, usando el modelo de 23B corregido como profesor, para llegar a los 8B finales.

La mezcla de correccion empleada para la destilacion contiene mayoritariamente datos en ingles, aunque Luciole-23B-Base se entreno de forma multilingue, por lo que el modelo conserva capacidades en frances e ingles principalmente. La model card indica que se entreno con una proporcion de datos de codigo mucho mayor que Luciole-23B-Base, si bien no esta optimizado para generacion de codigo. No se detallan en la informacion disponible los hiperparametros de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (la model card recomienda explicitamente hacerlo en etapas posteriores).

## Capacidades

- Generacion de texto autoregresiva como modelo base: predice el siguiente token mas probable, sin afinado para instrucciones.
- Razonamiento matematico reforzado respecto a Luciole-8B-Base, gracias al preentrenamiento continuado sobre una mezcla con fuerte peso en matematicas.
- Capacidades bilingues en frances e ingles, con posible conocimiento residual en otros idiomas heredado del modelo de 23B.
- Mayor presencia de datos de codigo que Luciole-23B-Base, aunque no optimizado para generacion de codigo.
- No incluye soporte nativo de tool calling ni function calling (es un modelo base sin afinado para instrucciones).
- No incluye capacidades de agente ni multi-step reasoning de serie; requeriria fine-tuning especifico.
- No dispone de modo thinking, vision ni audio.
- Base adecuada para fine-tuning posterior en instrucciones, tareas matematicas o alineacion con preferencias.

## Casos de uso

- Fine-tuning matematico en frances: el modelo sirve como punto de partida para ajustar un asistente de resolucion de problemas matematicos en frances, aprovechando el preentrenamiento continuado sobre mezcla matematica y evitando el coste de un preentrenamiento completo.
- Investigacion en destilacion de conocimiento: util como caso de estudio reproducible del enfoque Minitron en dos etapas (poda + destilacion) sobre un modelo multilingue europeo, comparando la retencion de conocimiento general frente a Luciole-8B-Base.
- Base para ajuste por instrucciones: al ser un modelo pretrained, encaja como sustrato para SFT y DPO/RLHF en dominios como educacion o asistencia tecnica en frances, tal como recomienda la propia model card.
- Generacion de texto aumentada en aplicaciones francesas: integrable en pipelines de completado de frases o generacion de borradores en frances tras un fine-tuning ligero, gracias a su licencia Apache 2.0 y su tamano manejable.
- Entrenamiento de modelos especializados en dominios cientificos o tecnicos: el sesgo hacia datos matematicos lo hace adecuado para fine-tuning en dominios cuantitativos (fisica, estadistica, ingenieria) en frances e ingles.
- Evaluacion comparativa de modelos europeos open source: util en laboratorios que comparan estrategias de compresion y destilacion sobre modelos multilingues de origen frances, con pesos abiertos y trazabilidad completa del linaje (23B -> 14B -> 8B).
- Prototipado de asistentes bilingues frances-ingles: como base para experimentos de investigacion en generacion bilingue, antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo se evaluo en ingles y frances y que el objetivo era mejorar a Luciole-8B-Base en matematicas manteniendo el conocimiento general, pero no se proporcionan cifras concretas (MMLU, GSM8K, HumanEval u otros) en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 16,7 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para comodidad.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 4-5 GB para pesos, aunque la model card no detalla metodos de cuantizacion mas alla de `load_in_4bit`.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en precision completa y throughput alto; RTX 4090 (24 GB) para FP16/BF16 ajustado o cuantizacion; GPUs consumer de 16 GB (RTX 4080, 4060 Ti 16 GB) viables en 4-bit.
- Cabe en GPU consumer: si, especialmente en cuantizacion 4-bit; en FP16 requiere GPUs de 24 GB o mas.
- Opciones de despliegue: transformers (con `device_map="auto"` y `load_in_4bit`), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no se confirma en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luciole-8B-KD-Math-Base | 8,36B | no disponible | Base con destilacion matematica (Minitron) | Apache 2.0 | Hugging Face |
| Luciole-8B-Base | ~8B (segun denominacion) | no disponible | Base multilingue original | Apache 2.0 | Hugging Face |
| Luciole-23B-Base | ~23B | no disponible | Base multilingue de mayor tamano (profesor) | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.1 | 7,24B | 32k (segun documentacion publica) | Base generalista | Apache 2.0 | Hugging Face |

La comparacion con Mistral-7B se incluye como referencia de modelo base europeo de tamano similar; no se dispone de datos de benchmarks que permitan comparar rendimiento de forma objetiva en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta afinado para instrucciones ni alineado; no debe usarse directamente en casos de uso finales sin fine-tuning previo.
- Sesgos conocidos: entrenado sobre grandes volumenes de datos web y, en el caso del frances, sobre obras de dominio publico de otras epocas, lo que puede introducir sesgos temporales y culturales.
- Riesgo de generar contenido toxico u ofensivo pese a los esfuerzos de filtrado del Luciole Training Dataset; se recomienda ajuste por instrucciones y preferencias (DPO, RLHF).
- Riesgo de alucinacion propio de un modelo base sin alineacion.
- Limitaciones de idioma: optimizado para frances e ingles; rendimiento inferior esperado en otros idiomas sin entrenamiento adicional.
- No optimizado para generacion de codigo pese a la mayor proporcion de datos de codigo respecto al 23B.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo requiere fine-tuning y evaluacion de sesgos antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Base
- Modelo base (profesor): https://huggingface.co/OpenLLM-France/Luciole-23B-Base
- Paper Minitron (Sreenivas et al., 2024): https://arxiv.org/pdf/2408.11796
- Dataset de entrenamiento Luciole: https://huggingface.co/datasets/OpenLLM-France/Luciole-Training-Dataset
- OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- BPI France: https://www.bpifrance.fr/
- France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
