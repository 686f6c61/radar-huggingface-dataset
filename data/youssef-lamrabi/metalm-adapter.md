# youssef-lamrabi/metalm-adapter

## Resumen

MetaLM adapter es un adaptador LoRA de rango 32 entrenado sobre el modelo base swiss-ai/Apertus-8B-Instruct-2509, un modelo de 8.000 millones de parametros orientado a generacion de texto e instrucciones. Lo desarrolla el usuario de Hugging Face youssef-lamrabi y esta disenado especificamente para la aplicacion MetaLM, un agente bioinformatico que lo descarga y sirve automaticamente con vLLM en el primer arranque bajo el nombre de modelo `metalm`.

El adaptador no es un modelo autonomo: requiere el modelo base Apertus-8B-Instruct-2509 para funcionar. Su tarea concreta es generar notas cortas de analisis (proposito y trampas de cada paso) dentro del flujo de trabajo del agente bioinformatico de MetaLM. El repositorio ocupa 0,3 GB, lo que corresponde al peso de los tensores LoRA en formato safetensors, no al modelo completo.

Su relevancia radica en que ejemplifica el patron de especializacion mediante PEFT/LoRA para dominios cientificos concretos (metagenomica y bioinformatica) sobre modelos generalistas, con un despliegue pensado para inferencia con vLLM y carga dinamica de adaptadores. La licencia es personalizada (metalm-adapter-terms) y restringe la redistribucion de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: Apertus-8B-Instruct-2509) |
| Parametros totales | No disponible (adaptador LoRA de rango 32; modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | metalm-adapter-terms (licencia personalizada, `other`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 acoplado a swiss-ai/Apertus-8B-Instruct-2509, un modelo de 8.000 millones de parametros de tipo transformer decoder-only con ajuste por instrucciones. Al tratarse de un adaptador PEFT, los pesos originales del modelo base permanecen congelados y solo se entrenan las matrices de bajo rango insertadas en las capas de atencion y proyeccion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el adaptador. La model card indica unicamente que el adaptador esta especializado en generar notas breves de analisis (proposito y errores frecuentes de cada paso) para el agente bioinformatico de MetaLM, lo que sugiere un ajuste supervisado sobre datos de ese dominio concreto. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en el dominio de bioinformatica y metagenomica.
- Produccion de notas breves de analisis: proposito de cada paso y trampas o errores frecuentes.
- Integracion como modulo de razonamiento dentro de un agente bioinformatico multi-paso (MetaLM).
- Servido mediante vLLM con carga de adaptadores LoRA (`--enable-lora --max-lora-rank 32`).
- Capacidades generales heredadas del modelo base Apertus-8B-Instruct-2509 (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de analisis metagenomico: el adaptador genera notas de proposito y advertencias para cada paso de un pipeline bioinformatico, ayudando al investigador a interpretar que hace cada herramienta y donde puede fallar.
- Agente bioinformatico automatizado (MetaLM): se sirve junto al modelo base en vLLM y actua como el modelo `metalm` que razona sobre los pasos del flujo de trabajo.
- Documentacion automatica de pipelines: dado un paso de analisis, el adaptador redacta una nota concisa sobre su objetivo y sus riesgos, util para generar documentacion interna de laboratorio.
- Formacion y onboarding de personal de laboratorio: las notas generadas sirven como explicaciones breves de cada etapa de un analisis metagenomico.
- Revision de errores en flujos bioinformaticos: el adaptador señala trampas conocidas de cada paso, funcionando como lista de comprobacion durante la revision de un analisis.
- Despliegue ligero con LoRA dinamico: al ocupar solo 0,3 GB, permite servir multiples adaptadores especializados sobre un mismo modelo base en vLLM sin duplicar el peso del modelo de 8B.
- Integracion en entornos de investigacion con recursos limitados: al compartir el modelo base entre adaptadores, reduce el coste de VRAM frente a servir varios modelos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador suma 0,3 GB al modelo base de 8B. Como referencia general, un modelo de 8B en FP16 requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve swiss-ai/Apertus-8B-Instruct-2509 --enable-lora --max-lora-rank 32 --lora-modules metalm=yousseflm/metalm-adapter`). Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en el modelo base swiss-ai/Apertus-8B-Instruct-2509 (8B parametros, licencia propia del base), pero no se han facilitado cifras que permitan una comparacion cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MetaLM adapter (este) | LoRA rango 32 sobre base 8B | No disponible | metalm-adapter-terms | Hugging Face (0 descargas) |
| Modelo base Apertus-8B-Instruct-2509 | 8B | No disponible | Licencia del base | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar swiss-ai/Apertus-8B-Instruct-2509 como base; sin el, el adaptador no es utilizable.
- Licencia restrictiva: los terminos metalm-adapter-terms prohiben redistribuir los pesos del adaptador y limitan su uso a MetaLM; el modelo base mantiene su propia licencia.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo de generacion de texto, existe riesgo inherente de afirmaciones incorrectas sobre pasos bioinformaticos, que conviene verificar.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no estan especificados.
- Dominio muy acotado: el adaptador esta especializado en notas de analisis para el agente bioinformatico de MetaLM, por lo que su rendimiento fuera de ese dominio no esta garantizado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Caveat para produccion: la licencia y el caracter experimental del adaptador deben revisarse antes de cualquier despliegue comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/youssef-lamrabi/metalm-adapter
- Modelo base: https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509
- Licencia del adaptador: https://huggingface.co/youssef-lamrabi/metalm-adapter/blob/main/LICENSE
- Repositorio alternativo mencionado en la model card: https://huggingface.co/yousseflm/metalm-adapter
