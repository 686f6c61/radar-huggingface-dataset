# wayne-SFT/Phi-4-mini-instruct-SFT-WebShop

## Resumen

Phi-4-mini-instruct-SFT-WebShop es un checkpoint de ajuste fino supervisado (SFT) sobre microsoft/Phi-4-mini-instruct, publicado por el usuario wayne-SFT. No es un modelo final ni un agente afinado para produccion: es, segun la propia model card, el punto de partida elegido deliberadamente para una campana de aprendizaje por refuerzo (RL) en el entorno WebShop. El autor detuvo el entrenamiento tras solo 30 pasos de optimizacion de una planificacion de 300, con el objetivo de obtener una politica cuya tasa de exito de validacion cayera en una banda predefinida del 20-30 %, en lugar de partir de un modelo saturado.

El modelo hereda la arquitectura Phi-3/Phi-4-mini de Microsoft: un transformer decoder-only de aproximadamente 3.836 millones de parametros (3,8B), con licencia MIT y pesos en formato safetensors (F32, 195 tensores). El ajuste se realizo con entrenamiento de parametros completos (behavior cloning) sobre 9614 filas de datos SFT de WebShop, con una longitud maxima de secuencia de 2432 tokens y un batch global de 64.

Su relevancia es metodologica mas que practica: sirve como referencia reproducible para estudiar como el RL multi-turno parte de una politica con rendimiento moderado. La tasa de exito de validacion reportada es del 28,87 % (media de tres semillas de muestreo: 27,40 %, 30,10 % y 29,10 %) sobre 1000 objetivos de desarrollo de WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3/Phi-4-mini, clase nativa de transformers) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de secuencia de entrenamiento: 2432 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | MIT (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (F32, 195 tensores, sin conversion) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct (revision cfbefacb99257ffa30c83adab238a50856ac3083), un transformer decoder-only denso de 3,8B parametros. El autor elimino la configuracion remote-code del modelo base (config.auto_map) para usar las clases nativas de transformers, manteniendo la arquitectura original sin modificaciones estructurales.

El ajuste fino fue de parametros completos (full-parameter SFT) mediante behavior cloning sobre pares (prompt, respuesta) del dataset ws_sft_div233 (9614 filas de WebShop). Se uso el entrenador fsdp_sft_trainer de verl-agent (commit 20bd331, fsdp2) con AdamW, learning rate maximo de 1e-05, betas [0.9, 0.95], weight decay 0.01, gradient clipping 1 y planificador coseno con warm-up lineal de 30 pasos sobre un total de 300. La planificacion completa era de 2 epocas (150 pasos por epoca) con batch global de 64 filas (micro-batch de 4 en 1 GPU). El checkpoint publicado corresponde al paso 30 de 300 (0,20 epocas), seleccionado mediante una regla fijada de antemano para que la tasa de exito de validacion quedara en la banda 20-30 %. No se menciona RLHF ni DPO; el entrenamiento es exclusivamente SFT.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Phi-4-mini-instruct.
- Ejecucion de tareas agénticas en el entorno WebShop: navegacion de catalogo, busqueda de productos y compra simulada mediante acciones multi-paso (hasta 15 acciones por episodio).
- Razonamiento de instrucciones y seguimiento de objetivos de compra en un entorno web simulado.
- Capacidad de tool calling / function calling: no documentada especificamente para este checkpoint; el modelo base la soporta, pero el ajuste se limita a WebShop.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Punto de partida para experimentos de RL: el caso de uso principal y documentado es iniciar campanas de RL multi-turno en WebShop desde una politica con tasa de exito del 28,87 %, evitando partir de un modelo saturado.
- Reproduccion de estudios de behavior cloning: permite replicar el pipeline SFT (verl-agent, fsdp2) y comparar la curva de aprendizaje entre pasos 5, 10, 15, 20, 25, 30 y 35.
- Baseline de referencia en investigacion sobre agentes web: util como control en comparaciones entre modelos (Llama-3.2-3B, Llama-3.1-8B, Phi-4-mini) sobre el mismo entorno y datos.
- Analisis de la seleccion de checkpoints: sirve para estudiar como la regla de seleccion (banda 20-30 %) afecta al punto de arranque del RL.
- Evaluacion de robustez de politicas agénticas: al tener una tasa de exito moderada y varianza entre semillas (27,40 % a 30,10 %), es util para medir sensibilidad al muestreo.
- Docencia y formacion: ejemplo concreto y reproducible de SFT parcial con datos de WebShop y criterios de parada anticipada.
- No se recomienda su uso directo en produccion de atencion al cliente ni en agentes comerciales reales, dado su caracter de checkpoint intermedio.

## Benchmarks y rendimiento

Los unicos datos publicados son la tasa de exito de validacion en WebShop (objetivos de desarrollo 500-1499, 1000 objetivos, episodios de maximo 15 acciones, muestreo vLLM con temperatura 0,4, top-p 1, sin top-k):

| Metrica | Valor |
|---|---|
| Tasa de exito, semilla 0 | 27,40 % (274/1000) |
| Tasa de exito, semilla 1 | 30,10 % (301/1000) |
| Tasa de exito, semilla 2 | 29,10 % (291/1000) |
| Media de las tres semillas | 28,87 % |

Evolucion por paso de optimizacion (semilla 0):

| Paso | Tasa de exito (semilla 0) |
|---:|---:|
| 5 | 0,20 % |
| 10 | 0,30 % |
| 15 | 8,60 % |
| 20 | 9,30 % |
| 25 | 7,80 % |
| 30 (este checkpoint) | 27,40 % |
| 35 | 30,50 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 15,3 GB solo para pesos (3,836B x 4 bytes), mas overhead de activaciones y cache KV; en la practica, mas de 16 GB.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: A100 o H100 para F32 sin cuantizar; RTX 4090 (24 GB) suficiente para F32 con margen limitado o para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 3090 (24 GB) con cuantizacion; en GPUs de 16 GB probablemente solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag endpoints_compatible) y vLLM (usado por el autor para la evaluacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion con otros puntos de partida SFT del mismo estudio (misma metodologia, distinto modelo base y entorno):

| Modelo | Entorno | Parametros | Pasos SFT | Epocas | Exito validacion (media 3 semillas) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Phi-4-mini-instruct-SFT-WebShop (este) | WebShop | 3,8B | 30 | 0,20 | 28,87 % | MIT |
| Llama-3.2-3B-Instruct-SFT-WebShop | WebShop | 3,2B | 25 | 0,17 | 27,17 % | no disponible |
| Llama-3.1-8B-Instruct-SFT-WebShop | WebShop | 8B | 23 | 0,15 | 24,07 % | no disponible |
| Phi-4-mini-instruct-SFT-ALFWorld | ALFWorld | 3,8B | 20 | 0,40 | 18,51 % | MIT |

No se dispone de comparaciones con modelos afinados de forma completa ni con agentes WebShop de referencia externos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio deliberado: solo 30 de 300 pasos de optimizacion; no es un agente afinado ni un modelo final.
- Tasa de exito moderada (28,87 % de media) y alta varianza entre semillas (27,40 % a 30,10 %), lo que limita su fiabilidad en uso directo.
- Entrenado exclusivamente para WebShop; su comportamiento fuera de ese entorno no esta caracterizado.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Phi-4-mini-instruct.
- Riesgo de alucinacion: no evaluado especificamente para este checkpoint.
- Limitaciones de contexto e idioma: la longitud de contexto no se detalla; el entrenamiento uso secuencias de hasta 2432 tokens y los idiomas soportados no se indican.
- Restricciones de licencia: MIT, pero sujeta a los terminos del modelo base microsoft/Phi-4-mini-instruct, que deben respetarse para uso comercial.
- Pesos en F32 sin conversion: mayor consumo de memoria y disco (17,8 GB de repositorio) que una version cuantizada.
- No apto para produccion sin un RL posterior o un ajuste adicional; el autor lo presenta explicitamente como punto de partida de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Checkpoint hermano en ALFWorld (Phi-4-mini): https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint hermano en WebShop (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint hermano en WebShop (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
- Checkpoint hermano en ALFWorld (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano en ALFWorld (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/main/LICENSE
