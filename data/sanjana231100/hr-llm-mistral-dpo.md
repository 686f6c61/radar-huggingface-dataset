# sanjana231100/hr-llm-mistral-dpo

## Resumen

hr-llm-mistral-dpo es un adaptador LoRA sobre Mistral-7B-v0.1, desarrollado por el usuario sanjana231100, especializado en preguntas y respuestas sobre recursos humanos y desarrollo profesional. Forma parte del proyecto hr-llm-alignment, un pipeline de alineamiento en tres fases (SFT, modelo de recompensa y DPO) que busca adaptar un modelo generalista de 7 mil millones de parametros a un dominio vertical concreto mediante tecnicas de bajo coste computacional.

El modelo no es un modelo completo, sino un adaptador PEFT que debe aplicarse sobre el checkpoint SFT del mismo autor, que a su vez se monta sobre Mistral-7B-v0.1. Esta arquitectura de adaptadores encadenados implica que el usuario debe cargar el modelo base, fusionar el adaptador SFT y despues aplicar este adaptador DPO. El repositorio ocupa solo 0,1 GB, coherente con un adaptador LoRA de rango 16 sobre proyecciones q/k/v/o.

Su relevancia es limitada y experimental: se trata de un ejercicio academico o de portafolio con cero descargas y cero likes en el momento de la consulta, evaluado sobre solo 201 prompts de test. Los resultados publicados muestran que el DPO no mejora al SFT en metricas de solapamiento (ROUGE-L y BERTScore bajan ligeramente) y que la ganancia del SFT sobre el modelo base es marginal segun el juez LLM. Es util como referencia metodologica de alineamiento DPO en dominios pequenos, no como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1) con adaptador LoRA (r=16, alpha=32, dropout 0.05) sobre proyecciones q/k/v/o |
| Parametros totales | 7 mil millones (modelo base); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Mistral-7B-v0.1 soporta 32k tokens, pero el adaptador no documenta contexto propio) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-v0.1, un transformer decoder-only de 7 mil millones de parametros con atencion de ventana deslizante y activacion SwiGLU. Sobre el se entrena un adaptador LoRA de rango 16, alpha 32 y dropout 0.05, aplicado a las proyecciones de query, key, value y output. El pipeline de alineamiento consta de tres etapas: primero un SFT sobre pares de pregunta-respuesta de RRHH y carrera, despues un modelo de recompensa entrenado con pares de preferencia (precision reportada de 0,612) y finalmente DPO sobre 2.435 pares de preferencia. El adaptador DPO se entrena sobre el modelo SFT ya fusionado, lo que obliga a cargar y fusionar ambos adaptadores en secuencia.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion tecnica principal es la aplicacion de DPO en un dominio vertical pequeno, pero el propio autor reconoce que el modelo de recompensa tiene una precision baja (0,612) y que la evaluacion se limita a 201 prompts, lo que limita la solidez de las conclusiones.

## Capacidades

- Generacion de texto en el dominio de RRHH y desarrollo profesional (preguntas sobre politicas, entrevistas, carrera).
- Respuesta a preguntas de tipo conversacional multi-turno, aunque sin documentacion sobre gestion de contexto largo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el entrenamiento parece centrado en ingles por el tipo de dataset, pero no se confirma.
- No se documenta modo thinking, vision ni audio.
- Alineamiento DPO orientado a preferencias humanas en el dominio HR, con ganancia medida de 73 victorias frente a 8 derrotas y 120 empates frente al SFT en juicio por pares.

## Casos de uso

- Prototipado de asistentes de RRHH: el adaptador puede generar respuestas plausibles a preguntas frecuentes sobre politicas internas y procesos de seleccion, util para validar un pipeline de alineamiento antes de invertir en datos y computo.
- Investigacion sobre DPO en dominios pequenos: sirve como caso de estudio reproducible del pipeline SFT + reward model + DPO, con codigo y evaluacion publicados en el repositorio GitHub del autor.
- Generacion de borradores de respuestas a candidatos: el modelo puede producir textos iniciales sobre expectativas salariales o procesos de entrevista que un reclutador revisa y edita.
- Educacion y formacion interna: respuestas orientativas sobre desarrollo de carrera y preparacion de entrevistas, siempre con supervision humana.
- Evaluacion comparativa de tecnicas de alineamiento: util para replicar el experimento y contrastar el efecto del DPO frente al SFT en metricas de solapamiento y juicio LLM.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,1 GB), puede combinarse con otros adaptadores o servir de punto de partida para experimentos con datasets HR mas amplios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 201 prompts de test retenidos:

| Metrica | Base | SFT | DPO |
|---|---|---|---|
| ROUGE-L | 0,131 | 0,446 | 0,429 |
| BERTScore | 0,091 | 0,572 | 0,557 |
| Perplexity | 3,62 | 2,40 | 2,46 |

Juicio LLM por pares:
- DPO frente a SFT: 73 victorias, 8 derrotas, 120 empates.
- SFT frente a base: 46 victorias, 45 derrotas, 110 empates.

El autor senala que el SFT supera claramente al base en metricas de solapamiento y perplejidad, pero el juez LLM apenas lo separa del base. El DPO obtiene puntuaciones ligeramente inferiores al SFT en ROUGE-L y BERTScore, aunque gana en el juicio por pares. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre Mistral-7B-v0.1, los requisitos son los del modelo base. En FP16, aproximadamente 14-16 GB de VRAM; en cuantizacion 4-bit (bitsandbytes o GGUF), entre 4 y 6 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090, 4080 o 4070 Ti para cuantizacion 4-bit u 8-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4-bit, siempre que se cargue y fusione el adaptador SFT antes del DPO.
- Opciones de despliegue: transformers con PEFT (flujo documentado por el autor), vLLM o TGI tras fusionar los adaptadores en un checkpoint completo, y llama.cpp/Ollama si se exporta a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hr-llm-mistral-dpo | 7B (base) + LoRA | no disponible | Adaptador DPO para RRHH | apache-2.0 | Hugging Face (0 descargas) |
| Mistral-7B-Instruct-v0.1 | 7B | 32k | Instrucciones generales | apache-2.0 | Hugging Face |
| Zephyr-7B-beta | 7B | 32k | DPO sobre Mistral | MIT | Hugging Face |
| Llama-3-8B-Instruct | 8B | 8k | Instrucciones generales | Llama 3 Community License | Hugging Face |

Frente a Zephyr-7B-beta, que aplica DPO sobre Mistral-7B con un dataset de preferencias amplio y evaluacion estandar, este adaptador se limita a un dominio pequeno y no publica resultados en benchmarks generales. Frente a Mistral-7B-Instruct, carece de ajuste de instrucciones general y de soporte documentado de tool calling. La comparativa de rendimiento cuantitativo no esta disponible por falta de benchmarks comunes.

## Limitaciones y advertencias

- Riesgo alto de alucinacion en datos especificos: el autor advierte que puede inventar correos de RRHH, detalles de politicas o numeros de telefono.
- No debe usarse para decisiones reales de RRHH ni cuestiones legales; no sustituye el consejo de un profesional.
- Dataset de dominio pequeno y evaluacion sobre solo 201 prompts, lo que limita la validez estadistica de los resultados.
- El modelo de recompensa tiene una precision de 0,612, lo que puede introducir senales de preferencia ruidosas en el DPO.
- El DPO no supera al SFT en ROUGE-L ni BERTScore; la mejora se observa solo en juicio por pares, con 120 empates de 201.
- Requiere cargar y fusionar el adaptador SFT antes del DPO; el campo base_model_name_or_path de adapter_config.json apunta a una ruta local, lo que complica la reproducibilidad.
- Idiomas soportados no documentados; posible sesgo hacia el ingles del dataset de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza experimental del adaptador desaconsejan su despliegue en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/sanjana231100/hr-llm-mistral-dpo
- Repositorio del proyecto: https://github.com/sanjana231100/hr-llm-alignment
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Adaptador SFT (referenciado en la model card): https://huggingface.co/sanjana231100/hr-llm-mistral-sft
