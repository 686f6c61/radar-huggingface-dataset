# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.3000.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.3000.8953` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus sobre el benchmark ALFWorld, un entorno de tareas domesticas en texto derivado de TextWorld. El modelo se ha entrenado mediante SFT supervisado con LlamaFactory sobre 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con un esquema de 8.953 pasos del que se publica la instantanea en el paso 3.000 (equivalentes a 2,25 epocas).

Se trata de un checkpoint intermedio de una investigacion mas amplia sobre aprendizaje por imitacion en entornos agénticos (repositorio `imagined-experience`, rama `repro/srreal`, brazo `IL`). El interes practico del modelo es acotado: no es un modelo generalista, sino una pieza de investigacion para evaluar politicas de agente en ALFWorld. Su relevancia radica en que demuestra que un modelo de 3.6B parametros puede alcanzar un 70,3 % de exito en el split *seen* de ALFWorld con solo SFT, sin RL posterior, y en que publica la trazabilidad completa del entrenamiento (configuracion, hashes de dataset y commit de git).

Arquitectura transformer decoder-only de Llama 3.2, 3.606.752.256 parametros, licencia Llama 3.2 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar; admite cuantizacion estandar de Llama 3.2) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Metodo de entrenamiento | SFT full fine-tune (LlamaFactory) |
| Dataset de entrenamiento | 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) |
| Pasos publicados | 3.000 de 8.953 (2,25 epocas) |
| Batch efectivo | 16 filas por paso |
| Learning rate | 1e-5, cosine con 3 % warmup por etapa |
| Precision | bf16, paged AdamW 8-bit |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3.606.752.256 parametros. No se modifica la arquitectura base: se conservan la atencion con RoPE, el MLP SwiGLU y el tokenizador de Llama 3.2. La longitud maxima de secuencia durante el entrenamiento es de 4.096 tokens.

El entrenamiento se realizo con LlamaFactory en modo SFT y actualizacion completa de pesos (no LoRA), con learning rate 1e-5, esquema cosine con un 3 % de warmup por etapa, bf16 y AdamW 8-bit paginado. El conjunto de datos son 21.335 filas expertas del split `alfworld` de `osunlp/early-experience`, que contienen trayectorias de resolucion de tareas domesticas en texto. El checkpoint publicado corresponde al paso 3.000 de un calendario de 8.953 pasos, es decir, 2,25 epocas sobre ese dataset. El autor indica que el estado del optimizador no se publica y que la configuracion exacta, los hashes del dataset y el commit de git se conservan en la carpeta `resume/` del repositorio.

No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion metodologica del trabajo es de caracter experimental: comparar brazos de entrenamiento (el brazo `ILlong`) dentro de un estudio sobre experiencia imaginada en agentes, con trazabilidad completa de cada checkpoint mediante una convencion de nombres que codifica benchmark, modelo, brazo, batch, etapa y pasos.

## Capacidades

- Generacion de texto autoregresiva en el dominio de tareas domesticas de ALFWorld (manipulacion de objetos, navegacion entre habitaciones, acciones como *take*, *put*, *go to*, *clean*, *heat*, *cool*).
- Razonamiento multi-paso para planificar secuencias de acciones que cumplen un objetivo declarado en lenguaje natural.
- Generacion de acciones en formato de entorno interactivo (observacion -> accion), adecuada para bucles de agente con realimentacion del entorno.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct (generacion de texto, codigo basico, matematicas elementales), aunque no se han evaluado ni documentado en esta ficha.
- Soporte multilingue: no disponible en la documentacion; se asume el de Llama 3.2.
- Tool calling / function calling: no documentado para este checkpoint.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Vision y audio: no soportados (modelo solo texto).

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: el checkpoint sirve como referencia intermedia (paso 3.000 de 8.953) para comparar curvas de exito frente a checkpoints posteriores y frente al modelo base sin ajustar en el split *seen* de ALFWorld.
- Evaluacion de politicas en ALFWorld: con 70,3 % de exito en 128 episodios del split *seen* (semillas 1000+, 50 pasos, temperatura 0,4), es util como linea base para experimentos de RL o de busqueda sobre el mismo entorno.
- Reproduccion de experimentos: la convencion de nombres y la carpeta `resume/` permiten reconstruir el entrenamiento exacto (config, hashes, commit), lo que facilita la replicacion academica.
- Generacion de trayectorias expertas sinteticas: el modelo puede actuar como generador de acciones en episodios de ALFWorld para aumentar datos de entrenamiento de otros agentes.
- Estudio de sobreajuste y generalizacion en entornos TextWorld: al estar entrenado solo con filas expertas y sin RL, permite medir cuanto exito se obtiene unicamente por imitacion supervisada.
- Prototipado de agentes conversacionales de tareas domesticas en texto: integrado en un bucle que parsee acciones y las ejecute en un simulador tipo TextWorld para validar disenos de prompt y de bucle de agente.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 70,3 % | 128 episodios, semillas 1000+ (validacion de verl-agent), 50 pasos, temperatura 0,4, checkpoint paso 3.000 de 8.953 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se proporcionan resultados del modelo base ni de checkpoints posteriores para comparar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas cache KV; con contexto de 4.096 tokens y batch pequeno, el consumo realista ronda 9-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,2 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para evaluacion por lotes; RTX 4090 (24 GB) para inferencia en bf16 con margen amplio.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (via GGUF), Transformers con `AutoModelForCausalLM`. No se documenta compatibilidad especifica con ninguno de ellos en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.3000.8953 | 3,6B | 4.096 | 70,3 % exito (seen, 128 episodios) | llama3.2 | Hugging Face (24 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nominal) | no disponible | llama3.2 | Hugging Face (oficial) |
| Otros checkpoints del mismo estudio (pasos posteriores de 8.953) | 3,6B | 4.096 | no disponible | llama3.2 | no disponible en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (modelos ajustados para ALFWorld) no esta disponible en la informacion proporcionada. Frente al modelo base, el ajuste introduce una especializacion clara en el dominio de ALFWorld a cambio de una ventana de contexto efectiva menor (4.096 tokens durante el entrenamiento) y de un posible deterioro de capacidades generales no medido.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 8.953): no representa el resultado final del entrenamiento y su rendimiento puede mejorar o degradarse en pasos posteriores.
- Especializacion estrecha: entrenado solo con trayectorias de ALFWorld, por lo que su comportamiento fuera de ese dominio no esta evaluado y probablemente sea inferior al del modelo base.
- Riesgo de alucinacion de acciones u objetos no presentes en el entorno; el bucle del agente debe validar las acciones generadas.
- No se documentan sesgos conocidos especificos; hereda los de Llama 3.2, no medidos en esta ficha.
- Idiomas soportados no documentados; el dataset de entrenamiento es en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia Llama 3.2: permite uso comercial bajo condiciones (politica de uso aceptable, atribucion "Built with Llama", umbral de 700 millones de usuarios mensuales para licencia separada). Debe revisarse antes de uso en produccion.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este checkpoint sin reconstruirlo.
- Solo se evalua en el split *seen* de ALFWorld; no hay datos del split *unseen*, que es el que mide generalizacion.
- El resultado de 70,3 % se obtiene con una configuracion concreta de evaluacion (128 episodios, 50 pasos, temperatura 0,4); variaciones en el prompt o en el bucle pueden alterar la cifra.
- Repositorio con 24 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.3000.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del estudio: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, documentos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
