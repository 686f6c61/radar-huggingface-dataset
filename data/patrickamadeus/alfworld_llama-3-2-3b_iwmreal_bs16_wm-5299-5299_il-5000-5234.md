# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de hogar en el entorno ALFWorld (TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como artefacto de investigacion del repositorio `imagined-experience`, centrado en el uso de un modelo del mundo (world model) para generar transiciones sinteticas antes del ajuste supervisado con trayectorias expertas.

El modelo se entrena en dos fases secuenciales: primero con 84.780 filas de world model `(estado, accion) -> siguiente observacion` (una epoca completa, 5.299 pasos con batch efectivo de 16) y despues con 21.335 filas expertas de ALFWorld (3,75 epocas, 5.234 pasos programados). Los pesos publicados son un snapshot del paso 5.000 de esa segunda fase, no el checkpoint final.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de RL/SFT para agentes textuales en entornos de decision secuencial, con una metrica declarada de 78,9 de exito en 128 episodios del split `seen` de ALFWorld. No es un modelo de proposito general ni un chat instructivo al uso, sino un checkpoint de investigacion de 3,6 mil millones de parametros con licencia Llama 3.2 y contexto de entrenamiento de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, full fine-tune) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en la model card (heredados de Llama 3.2, sin evaluacion declarada) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6 mil millones de parametros con atencion causal estandar, y aplica un full fine-tune (no LoRA) mediante LlamaFactory SFT. La configuracion declarada es: learning rate 1e-5, schedule coseno con 3% de warmup por fase, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento tiene dos etapas encadenadas. La etapa 1 (`WM.5299.5299`) usa 84.780 filas de world model que mapean `(estado, accion)` a la siguiente observacion real; el dataset combina transiciones expertas con alternativas propuestas por `Llama-3.2-3B-Instruct` y sus resultados reales. Se completa una epoca en 5.299 pasos con batch efectivo de 16. La etapa 2 (`IL.5000.5234`) parte de los pesos de la etapa 1 y entrena sobre 21.335 filas expertas liberadas (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`), 3,75 epocas en un schedule de 5.234 pasos. Los pesos publicados corresponden al paso 5.000 de esa segunda fase, es decir, un snapshot intermedio. No se documenta RLHF, DPO ni decodificacion especulativa; la innovacion tecnica es el uso del world model para aumentar el dataset de imitacion antes del ajuste con expertos.

## Capacidades

- Generacion de texto autoregresiva sobre observaciones de ALFWorld (descripciones de habitaciones, inventarios, estados de objetos).
- Prediccion de transiciones de entorno en el formato `(estado, accion) -> siguiente observacion`, aprendida en la etapa de world model.
- Planificacion y ejecucion de acciones de agente en tareas de hogar textuales (buscar, coger, colocar, abrir, calentar, limpiar, examinar).
- Razonamiento multi-paso dentro de un episodio de hasta 50 pasos de interaccion, segun la evaluacion declarada.
- Herencia de las capacidades instructivas de Llama 3.2 3B Instruct (generacion, comprension de instrucciones), aunque no se evaluan de forma independiente en esta model card.
- Soporte de tool calling / function calling: no disponible de forma explicita; el modelo se usa como policy en un bucle de agente, no via API de herramientas.
- Capacidades multilingues: no disponibles ni evaluadas; el entrenamiento es en ingles (ALFWorld).
- Capacidades especiales: no dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en agentes textuales: el checkpoint sirve como linea base reproducible para comparar estrategias de aumento de datos (world model frente a imitacion pura) en ALFWorld, gracias a que el nombre codifica pasos, batch y fases del schedule.
- Evaluacion de world models: la etapa 1 permite estudiar la calidad de prediccion de transiciones `(estado, accion) -> observacion` en entornos TextWorld, un problema de modelado de dinamica con estados parcialmente observables.
- Generacion de datos sinteticos de agente: el modelo puede proponer acciones alternativas a las expertas para luego filtrarlas con el entorno real, replicando el pipeline descrito en la model card.
- Reproduccion de experimentos de SFT: el repositorio incluye `resume/` con configuracion exacta, hashes de dataset y commit de git, lo que facilita reentrenar o continuar desde el paso 5.000 hasta 5.234.
- Estudio de politicas de imitacion en tareas de hogar: util para analizar curvas de exito frente a numero de pasos en un dominio con acciones discretas y horizonte de 50 pasos.
- Docencia y formacion en RL para LLM: ejemplo completo y de bajo coste (3B, batch 16, contexto 4K) de un pipeline world-model + imitation learning sobre un benchmark estandar.
- Punto de partida para fine-tune en dominios cercanos: al ser un full fine-tune de Llama 3.2 3B Instruct, puede reutilizarse como inicializacion para otros entornos textuales con estructura similar.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (split `seen`) | Tasa de exito | 78,9 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del paso 5.000 de 5.234 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas frente a otros checkpoints. El unico dato de rendimiento es el 78,9 de exito en ALFWorld `seen` declarado por el autor.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos (el repo ocupa 7,2 GB en safetensors), mas overhead de activaciones y cache KV; con 4.096 tokens de contexto se recomienda al menos 10-12 GB.
- VRAM en cuantizacion 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,2-2,5 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a batch alto; para inferencia de un solo episodio, RTX 3090, RTX 4090 o L4 son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 sin problemas; en GPUs de 8-12 GB es necesario cuantizar.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp/Ollama requieren convertir los safetensors a GGUF, paso no documentado por el autor. El bucle de agente con ALFWorld se ejecuta tipicamente con frameworks tipo verl-agent.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de tokens por segundo ni de latencia por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234` | 3,6 B | 4.096 (entrenamiento) | 78,9 de exito en `seen` (128 episodios) | llama3.2 | Hugging Face, 27 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 (nativo) | no disponible en la informacion | llama3.2 | Hugging Face |
| Otros checkpoints de agente sobre ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma categoria (checkpoints de agente para ALFWorld). La comparacion con el modelo base solo es posible a nivel de parametros, contexto y licencia, no de rendimiento en la tarea.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 5.000 de 5.234), no el checkpoint final del schedule; el rendimiento puede variar al completar los 234 pasos restantes.
- El modelo esta especializado en ALFWorld (dominio de hogar textual en ingles); fuera de ese dominio su comportamiento instructivo no esta evaluado y probablemente este degradado respecto al modelo base.
- Riesgo de alucinacion de observaciones: al haberse entrenado como world model, puede generar transiciones plausibles pero inexistentes si se usa fuera del bucle real del entorno.
- Evaluacion limitada: 128 episodios del split `seen`, sin resultados en `unseen`, sin intervalos de confianza ni comparacion con lineas base.
- Licencia Llama 3.2: uso comercial permitido bajo los terminos de la licencia de Meta, con obligaciones de atribucion y politica de uso aceptable; conviene revisar el texto completo antes de desplegar.
- No se publican datos de idiomas, sesgos ni evaluaciones de seguridad; el entrenamiento en ingles y sobre un dominio estrecho puede introducir sesgos especificos del entorno.
- No se documentan variantes cuantizadas ni recetas de conversion a GGUF, lo que anade trabajo si se quiere ejecutar en hardware de consumo.
- El repositorio tiene 27 descargas y 0 likes, sin senales de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.5000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Dataset de filas expertas: `osunlp/early-experience`, fichero `alfworld/expert_sft.jsonl` (referenciado en la model card)
- Framework de entrenamiento: LlamaFactory (SFT)
- Framework de evaluacion: verl-agent (validacion de ALFWorld, semillas 1000+)
