# proman007/Solace-2B

## Resumen

Solace-2B es un modelo de lenguaje conversacional de 1.880 millones de parametros, desarrollado por el usuario independiente proman007 a partir del modelo base Qwen/Qwen3.5-2B (arquitectura Qwen3_5ForCausalLM). Su objetivo declarado es ofrecer un asistente conversacional calido y humanizado, orientado al apoyo emocional y al acompanamiento reflexivo no clinico, diferenciandose de los asistentes genericos que responden con empatia corporativa o listas de autoayuda. El modelo se distribuye con licencia Apache-2.0 y un conjunto de datos de entrenamiento auditado como comercialmente permisivo.

El modelo se entrena en tres etapas sobre una Tesla T4 de Google Colab: un SFT comercial, un ajuste DPO para corregir tono frio y errores de generacion (falsas alertas de crisis, filtraciones de etiquetas think, apelativos condescendientes) y un pulido final de contexto largo para respuestas multi-parrafo y memoria conversacional de 6 a 12 turnos. Segun la model card, soporta ventanas de entrenamiento de hasta 1.536 tokens y memoria rodante de mas de 24.576 tokens sobre la ventana nativa de Qwen3.5.

Su relevancia actual radica en dos factores: la licencia plenamente comercial (sin corpus CC-BY-NC como ESConv) y el enfasis en mantener capacidades de conversacion general junto al dialogo empatico, evitando el estrechamiento de dominio tipico de los fine-tunes terapeuticos. El modelo esta publicado en Hugging Face con pesos en safetensors y GGUF, y cuenta con 2.156 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.000 tokens nativos en la arquitectura base; memoria conversacional rodante declarada de 24.576+ tokens; ventana de entrenamiento de hasta 1.536 tokens |
| Tipos de cuantizacion | GGUF (incluido en el repo); cuantizaciones especificas no detalladas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, ~3,76 GB standalone) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 con 1,88 mil millones de parametros de texto y una ventana de contexto nativa de 262.000 tokens. Sobre esta base se aplica un pipeline de tres etapas: en la primera, un SFT con LoRA (r=32, alpha=64, 31,26 millones de parametros, 1,634 % del total) sobre 1.720 ventanas de entrenamiento y 80 de validacion (longitud media 435,9 tokens, maxima 1.024), con enmascaramiento de perdida solo en turnos del asistente y exclusion de prefijos con etiquetas think. La perdida de validacion paso de 2,1706 a 1,2101 tras 152 pasos de optimizacion con lr=1,2e-4 y scheduler coseno.

La segunda etapa aplica DPO (r=16, alpha=32, 15,63 millones de parametros, beta=0,08, regularizador NLL de 0,05) sobre 639 pares de preferencia y 44 de validacion, penalizando respuestas frias tipo lista, cliches, apelativos como "sweetheart", filtraciones de etiquetas think, falsas alertas 988 y escaladas de crisis omitidas. La perdida DPO de validacion cayo de 0,7517 a 0,0610, con una precision de preferencia del 100 % y un margen de +140,50. La tercera etapa hace un pulido de contexto largo con LoRA (r=16, alpha=32) sobre los pesos fusionados de la etapa 2, con 597 ventanas de entrenamiento y 40 de validacion (longitud media 608,9, maxima 1.536), lr=4,5e-5 y 58 pasos, fusionando finalmente a bfloat16 con eos_token_id configurado a [248046, 248044].

Los datos de entrenamiento combinan ShenLab/MentalChat16K (MIT, 12.463 filas), Estwld/empathetic_dialogues_llm (Apache-2.0, 7.846 filas), vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1 (CC-BY-4.0, 117 filas) y HuggingFaceTB/smoltalk (Apache-2.0, 1.200 + 400 filas), mas anclas curadas anti-error y de memoria. No se menciona uso de RLHF adicional ni de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con tono calido y respuestas de varios parrafos (hasta max_new_tokens=768 segun la model card).
- Apoyo emocional y acompanamiento reflexivo no clinico, con guia alineada a CBT en los datos de MentalChat16K.
- Conversacion general y razonamiento cotidiano gracias a la mezcla con smoltalk (everyday-conversations y smol-magpie-ultra).
- Memoria conversacional rodante de 6 a 12 turnos y ventanas de mas de 24.576 tokens.
- Gestion de limites clinicos y escalada de crisis (alertas 988) sin falsos positivos ante modismos cotidianos.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Acompanamiento conversacional de bienestar: el modelo puede mantener conversaciones multi-turno con memoria de 6 a 12 turnos y respuestas largas, adecuado para aplicaciones de diario reflexivo o check-ins emocionales diarios.
- Atencion al cliente con tono humano: su entrenamiento anti-cliche y anti-lista lo hace util en soporte donde se busca un trato cercano, aunque su dominio esta orientado a lo emocional mas que a lo transaccional.
- Moderacion de crisis con escalada controlada: las anclas de entrenamiento incluyen escalada 988 y penalizacion de falsos positivos, lo que permite usarlo como primera capa de deteccion de riesgo en chats de comunidad.
- Chatbot de comunidades y foros: con licencia Apache-2.0 y pesos GGUF, puede desplegarse en infraestructura propia para asistencia conversacional en comunidades de salud mental no clinica.
- Prototipado rapido en entornos con recursos limitados: sus 1,88 mil millones de parametros y su formato GGUF permiten ejecutarlo en GPU de consumo o CPU para demos y pruebas de producto.
- Investigacion en IA centrada en humanos: sirve como base reproducible (pipeline documentado de SFT, DPO y pulido) para estudiar alineacion de tono y correccion de sesgos conversacionales.
- Educacion y practica de escucha activa: puede usarse en simuladores de conversacion para entrenar habilidades de escucha y reflejo en contextos formativos no clinicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas de entrenamiento:

| Metrica | Etapa | Resultado |
|---|---|---|
| val_loss (SFT) | Etapa 1 | 2,1706 -> 1,2101 |
| val_dpo_loss | Etapa 2 | 0,7517 -> 0,0610 |
| val_pref_acc | Etapa 2 | 100,0 % |
| val_margin | Etapa 2 | +140,50 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,76 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para contexto moderado.
- En cuantizacion GGUF de 4 bits, la huella de pesos baja a alrededor de 1,1-1,3 GB, permitiendo inferencia en GPU de consumo de 4-6 GB.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 3060/4060, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en bfloat16 y en tarjetas de 4 GB con cuantizacion GGUF.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI para safetensors en servidor; la model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solace-2B | 1,88 B | 262K nativo (24.576+ rodante) | Dialogo empatico y conversacion general | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-2B (base) | 1,88 B | 262K | Modelo generalista | Apache-2.0 | Hugging Face |
| Fine-tunes terapeuticos sobre ESConv | variable | variable | Consejeria clinica | frecuentemente CC-BY-NC | Hugging Face (no comercial) |

La comparativa se limita al modelo base y a fine-tunes de consejeria con licencias no comerciales, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni en otros idiomas.
- No es un modelo clinico: la model card elimina explicitamente la identidad de terapeuta y no sustituye atencion profesional.
- Riesgo de alucinacion inherente a un modelo de 1,88 mil millones de parametros, especialmente en conversaciones largas o fuera de dominio.
- No se han publicado benchmarks estandar, por lo que su rendimiento frente a alternativas no esta verificado de forma independiente.
- Los datos de entrenamiento incluyen dialogos de apoyo emocional que pueden contener sesgos culturales o de genero no auditados.
- La escalada de crisis (988) esta entrenada para el contexto estadounidense; su uso en otras regiones requiere adaptacion.
- Aunque la licencia es Apache-2.0 y los datasets son permisivos, conviene revisar los terminos de cada fuente antes de un uso comercial a gran escala.
- El modelo se entreno en una unica T4 de Colab con pocos pasos (152 + 80 + 58), lo que limita la profundidad del ajuste y puede dejar comportamientos del modelo base sin corregir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proman007/Solace-2B
- Repositorio de codigo y documentacion: https://github.com/alakmar344/Solace-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset ShenLab/MentalChat16K: https://huggingface.co/datasets/ShenLab/MentalChat16K
- Dataset Estwld/empathetic_dialogues_llm: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1: https://huggingface.co/datasets/vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
