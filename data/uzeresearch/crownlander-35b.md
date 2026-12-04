# uzeresearch/Crownlander-35B

## Resumen

Crownlander-35B es un adaptador LoRA publicado por uzeresearch sobre el modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen 3.6 con 35B parametros totales y aproximadamente 3B activos por token (segun la nomenclatura A3B del identificador). El adaptador se ha entrenado mediante Supervised Fine-Tuning (SFT) con la herramienta AutoScientist de Adaption Labs sobre un dataset de instrucciones de codigo denominado Crownlander-35B coding instruction (augmented).

El objetivo del adaptador es especializar el modelo base en tareas de generacion de codigo y respuesta a instrucciones tecnicas, manteniendo el resto de capacidades del modelo original. Se distribuye exclusivamente como pesos LoRA (formato PEFT/safetensors), no como modelo completo, por lo que requiere descargar el modelo base Qwen3.6-35B-A3B y fusionar o cargar el adaptador para su uso.

La relevancia de esta ficha es limitada en terminos de adopcion: el repositorio registra 16 descargas y 0 likes en el momento de la consulta, y la model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni detalles sobre la composicion exacta del dataset de entrenamiento. La licencia figura como "other", lo que obliga a verificar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, familia Qwen 3.6; adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | 35B (modelo base); el adaptador LoRA tiene un numero de parametros no disponible |
| Parametros activos | ~3B (inferido del identificador A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit via bitsandbytes (etiqueta del repo); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | ingles (en), turco (tr) |
| Licencia | other (requiere verificacion de terminos del modelo base Qwen/Qwen3.6-35B-A3B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato nativo de transformers |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.6-35B-A3B, un modelo MoE con 35B parametros totales y aproximadamente 3B activos, lo que permite un coste de inferencia por token muy inferior al de un modelo denso de 35B. El adaptador LoRA se aplica unicamente a las proyecciones q_proj y v_proj de la atencion, con rango r=16, alpha=32 y dropout de 0.1, lo que supone una intervencion de baja capacidad sobre el modelo base.

El entrenamiento se realizo con SFT mediante AutoScientist de Adaption Labs, con los siguientes hiperparametros declarados: 1 epoca, learning rate 3e-5, scheduler coseno con 0.5 ciclos, warmup ratio 0.1, weight decay 0.01, max_grad_norm 1 y batch size "max". El dataset consta de 12.192 filas con una distribucion marcadamente orientada a codigo (74%), seguida de ciencia (6%), tecnologia (4%), roleplay (4%), otros (4%), how-to (2%), matematicas (2%), juegos (1%), analisis y visualizacion de datos (1%) y writing-editing-communication (1%). No se documenta el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de codigo y respuesta a instrucciones tecnicas, principal foco del adaptador (74% del dataset de entrenamiento).
- Razonamiento y conocimiento cientifico y tecnologico, con presencia secundaria en el dataset (6% y 4% respectivamente).
- Generacion de texto general y tareas de escritura y edicion, con cobertura marginal en el dataset (1%).
- Roleplay y conversacion abierta, con un 4% del dataset dedicado a este dominio.
- Tareas de como-hacer (how-to) y matematicas basicas, con 2% del dataset cada una.
- Analisis y visualizacion de datos, con 1% del dataset.
- Soporte multilingue limitado a ingles y turco segun la model card.
- Tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base Qwen3.6-35B-A3B, no verificadas en esta ficha.
- Modo thinking, vision y audio: no documentado.

## Casos de uso

- Asistencia a desarrolladores en generacion de codigo: el adaptador esta especializado en codigo (74% del dataset) y puede emplearse para autocompletar funciones, generar tests unitarios o explicar fragmentos de codigo en ingles y turco.
- Revision de codigo en pipelines de CI/CD: integrado como paso de analisis estatico asistido por LLM, el adaptador puede generar sugerencias de refactorizacion sobre diffs, aunque su ventana de contexto no esta documentada y debe medirse antes de desplegarlo en produccion.
- Generacion de documentacion tecnica: dado el sesgo hacia codigo y tecnologia del dataset, es adecuado para redactar docstrings, READMEs y guias de API a partir de fragmentos de codigo.
- Soporte tecnico en turco e ingles: el adaptador declara soporte para ambos idiomas, lo que permite atender consultas tecnicas de usuarios turcoparlantes con terminologia de programacion.
- Prototipado de asistentes de analisis de datos: con un 1% del dataset dedicado a analisis y visualizacion, puede generar scripts de pandas o matplotlib para tareas exploratorias sencillas.
- Experimentacion academica con LoRA sobre MoE: por su bajo coste de adaptacion (r=16, solo q_proj y v_proj) y su publicacion como adaptador PEFT, es util como referencia para estudiar el efecto del SFT en modelos MoE de 35B.
- Generacion de contenido tecnico divulgativo: la mezcla de ciencia (6%) y tecnologia (4%) permite redactar explicaciones tecnicas para blogs o documentacion interna.

## Benchmarks y rendimiento

La model card unicamente publica una tasa de victoria (win rate) frente al modelo base en el dominio de codigo:

| Dominio | Win rate vs. modelo base |
|---|---|
| code | 48% |

Un win rate del 48% frente al modelo base indica que, en la evaluacion realizada por el autor, el adaptador no supera de forma consistente al modelo original en codigo (por debajo del 50%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MBPP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en BF16: aproximadamente 70 GB para los 35B parametros totales, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 4-bit (bitsandbytes, segun etiqueta del repo): aproximadamente 18-22 GB para los pesos, mas overhead; viable en GPUs consumer de gama alta.
- GPUs recomendadas: A100 80GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizacion 4-bit con margen ajustado.
- Cabe en GPU consumer: si, en configuracion 4-bit sobre RTX 4090/3090; en BF16 requiere GPUs de datacenter o multi-GPU.
- Opciones de despliegue: transformers + peft (fusion con merge_and_unload), vLLM y TGI para el modelo base fusionado; llama.cpp y Ollama requeririan conversion a GGUF del modelo fusionado, no documentada por el autor.
- Latencia y throughput: no disponibles; al tratarse de un MoE con ~3B activos, el throughput por token deberia ser sustancialmente mayor que el de un denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Crownlander-35B (este) | 35B | ~3B | no disponible | other | LoRA safetensors | Adaptador SFT sobre Qwen3.6-35B-A3B, foco en codigo, win rate 48% vs base |
| Qwen/Qwen3.6-35B-A3B (base) | 35B | ~3B | no disponible | no disponible en esta ficha | safetensors | Modelo base sin especializar; referencia directa de comparacion |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- El win rate del 48% frente al modelo base en codigo sugiere que el adaptador no mejora de forma consistente al modelo original; conviene evaluar antes de adoptarlo en produccion.
- La licencia "other" obliga a revisar los terminos del modelo base Qwen/Qwen3.6-35B-A3B y del propio adaptador antes de cualquier uso comercial.
- El adaptador solo modifica q_proj y v_proj con rango 16, lo que limita su capacidad de alterar el comportamiento del modelo base en profundidad.
- El dataset de entrenamiento es pequeno (12.192 filas) y muy sesgado hacia codigo (74%), con dominios como corporate-business o fashion-beauty practicamente ausentes (0%); el rendimiento fuera de codigo puede degradarse respecto al base.
- Soporte idiomatico declarado unicamente para ingles y turco; el comportamiento en castellano no esta documentado.
- No se documenta la longitud de contexto del modelo base ni del adaptador, lo que impide garantizar conversaciones multi-turno largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma documentada (no se menciona RLHF, DPO ni filtros de seguridad).
- No se documentan sesgos conocidos, evaluaciones de seguridad ni pruebas de red-teaming.
- El repositorio tiene un tamano de 0.0 GB y muy baja adopcion (16 descargas, 0 likes), lo que reduce la validacion comunitaria y el soporte disponible.
- La fecha de creacion del repositorio (2026-11-30) es posterior a la fecha actual de referencia habitual; conviene verificar la integridad y procedencia de los artefactos antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uzeresearch/Crownlander-35B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Adaption Labs (herramienta AutoScientist): https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
