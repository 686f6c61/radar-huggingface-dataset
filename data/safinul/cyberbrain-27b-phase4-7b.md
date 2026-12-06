# Safinul/CYBERBRAIN-27B-PHASE4-7B

## Resumen

CYBERBRAIN-27B-PHASE4-7B es un adaptador LoRA publicado por el usuario Safinul sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. A pesar del nombre comercial, no se trata de un modelo de 27B parametros: es un adaptador PEFT de aproximadamente 1,3 GB que se aplica sobre un transformer de 7B parametros. El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, segun indica la model card.

El modelo resuelve el problema de especializacion de un modelo de codigo ya existente mediante un ajuste fino ligero, lo que permite distribuir unicamente los pesos del adaptador en lugar del modelo completo. Es relevante para quienes quieran experimentar con personalizaciones de Qwen2.5-Coder sin reentrenar desde cero, aunque la documentacion publicada es extremadamente escasa: no hay informacion sobre el dataset de entrenamiento, la licencia, los idiomas soportados ni resultados de evaluacion.

La ficha se construye a partir de los metadatos de Hugging Face y de la model card, complementados con las caracteristicas conocidas del modelo base Qwen2.5-Coder-7B-Instruct, que se indican explicitamente como heredadas del base y no verificadas para este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 1,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-Coder-7B-Instruct soporta hasta 32.768 tokens nativos, ampliable a 131.072 con YaRN |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizacion GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5-Coder esta orientado a codigo y soporta decenas de lenguajes de programacion, con capacidades multilingues en lenguaje natural |
| Licencia | no disponible (la model card incluye el campo "licence: license" sin especificar; el base Qwen2.5-Coder-7B-Instruct usa Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, TRL 1.17.1, Transformers 5.22.2, PyTorch 2.11.0+cu130 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal, RoPE, GQA (grouped query attention) y SwiGLU en las capas feed-forward. El adaptador es un LoRA entrenado con SFT mediante TRL, lo que implica que solo se actualizan matrices de bajo rango inyectadas en las capas del modelo base, dejando congelados los pesos originales.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la configuracion del LoRA (rango, alpha, capas objetivo) ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional. Toda la informacion sobre el proceso de entrenamiento se limita a las versiones de framework y a la indicacion de que se uso SFT.

## Capacidades

- Generacion de texto y codigo: hereda del base Qwen2.5-Coder-7B-Instruct la capacidad de completar, explicar y refactorizar codigo en multiples lenguajes.
- Razonamiento sobre codigo: el base esta entrenado para tareas de generacion, correccion y depuracion; el adaptador puede alterar o reforzar estos comportamientos, pero no hay evaluacion publicada.
- Tool calling y function calling: el base Qwen2.5-Coder-Instruct soporta plantillas de herramientas; no se confirma que el adaptador las preserve.
- Modo conversacional: el pipeline declarado es text-generation con formato conversacional (roles user/assistant).
- Capacidades multilingues: no documentadas para el adaptador; el base cubre varios idiomas naturales ademas de lenguajes de programacion.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de codigo especializado: aplicar el adaptador sobre Qwen2.5-Coder-7B-Instruct para obtener un comportamiento afinado a un dominio concreto (por ejemplo, un estilo de codigo o un framework interno) sin reentrenar el base completo.
- Prototipado rapido de fine-tuning: servir como ejemplo reproducible de pipeline SFT con TRL y PEFT para equipos que quieran construir sus propios adaptadores sobre modelos Qwen.
- Experimentacion academica: comparar el comportamiento del base frente al adaptador en tareas de generacion de codigo para estudiar el efecto del SFT ligero.
- Despliegue con recursos limitados: al tratarse de un adaptador de 1,3 GB, se puede cargar junto al base en una unica GPU consumer (por ejemplo, RTX 4090 con cuantizacion 4-bit) para entornos de desarrollo.
- Generacion de codigo en pipelines internos: integrar el modelo en herramientas de autocompletado o revision de codigo, siempre que se valide antes la calidad del adaptador.
- Investigacion sobre personalizacion: usar el adaptador como punto de partida para merges con otros LoRA o para experimentos de model merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: el adaptador solo requiere ~1,3 GB adicionales sobre el modelo base. El base Qwen2.5-Coder-7B-Instruct en FP16 ocupa aproximadamente 15 GB; en 8-bit ~8 GB; en 4-bit ~4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para FP16 en contextos moderados; RTX 4060 Ti 16 GB o similar para cuantizacion 4-bit.
- Cabe en GPU consumer: si, con cuantizacion, en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF).
- Latencia y throughput: no disponibles para este adaptador; dependen del backend y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CYBERBRAIN-27B-PHASE4-7B (este) | 7B base + LoRA | no disponible | no disponible | Hugging Face, 79 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado |
| Codestral-22B (Mistral AI) | 22B | 32.768 | MNPL (no comercial) | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128.000 | DeepSeek License | Hugging Face |

La comparativa con el base es la mas directa: el adaptador anade especializacion pero carece de documentacion sobre su efecto real. Frente a Codestral o DeepSeek-Coder-V2, el modelo de este repositorio es mas pequeno y su licencia no esta clara, lo que limita su uso en produccion.

## Limitaciones y advertencias

- Documentacion muy incompleta: no hay dataset, hiperparametros, evaluacion ni licencia explicita; el uso comercial es incierto.
- El nombre "27B" es enganoso: el modelo real es un adaptador sobre un base de 7B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el adaptador no ha sido evaluado para reducir este riesgo.
- Sesgos: no documentados; hereda los sesgos del base Qwen2.5-Coder-7B-Instruct y los del dataset de SFT, que se desconoce.
- Contexto e idiomas: no verificados para el adaptador; conviene comprobar el comportamiento real antes de usarlo en produccion.
- Compatibilidad: requiere cargar el base y el adaptador con PEFT; el ejemplo de la model card contiene un placeholder ("model=None") que no funciona tal cual.
- Advertencia de seguridad: el nombre "CYBERBRAIN" y la ausencia de documentacion sugieren un experimento personal, no un modelo listo para produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Safinul/CYBERBRAIN-27B-PHASE4-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
