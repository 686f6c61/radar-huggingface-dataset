# xpmagician14/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`xpmagician14/kanana-1.5-8b-instruct-2505-Persona-LORA` es un adaptador LoRA publicado en Hugging Face por el usuario xpmagician14, obtenido mediante ajuste fino supervisado (TRL/Unsloth) sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`, desarrollado por Kakao Corp. El nombre del repositorio sugiere una personalizacion orientada a "persona", es decir, a dotar al modelo base de un estilo o rol conversacional concreto, aunque la model card no documenta el dataset ni el objetivo exacto del ajuste.

El artefacto pesa aproximadamente 0,1 GB, lo que corresponde a pesos de adaptador LoRA y no a un modelo completo: para utilizarlo hay que cargar el modelo base de 8 000 millones de parametros y aplicar el adaptador encima. La licencia declarada es Apache 2.0 y el unico idioma declarado es ingles (`en`), pese a que el modelo base de Kakao esta orientado originalmente al coreano y al ingles.

Su relevancia practica es limitada: se trata de un repositorio con 0 descargas y 0 "likes", sin documentacion tecnica, sin resultados de evaluacion y sin dataset publicado, por lo que debe tratarse como un experimento personal reproducible pero no auditado. Resulta util como ejemplo de flujo de ajuste con Unsloth y como punto de partida para quien quiera inspeccionar adaptadores LoRA sobre la familia Kanana 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Kanana 1.5; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 8B (8 000 millones) segun su denominacion |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, sin dato explicito) |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors del adaptador; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con las librerias Unsloth y TRL sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`. Un adaptador LoRA congela los pesos del modelo base e introduce matrices de bajo rango en determinadas capas, de modo que solo se almacenan y entrenan esos parametros adicionales: de ahi que el repositorio ocupe 0,1 GB frente a los aproximadamente 16 GB en bf16 que ocuparia un modelo de 8B completo. La carga en produccion requiere, por tanto, el modelo base completo mas el adaptador.

La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango o el alpha del LoRA, las capas objetivo ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modo de razonamiento ni etiquetas think). La unica afirmacion tecnica explicita es que el entrenamiento se realizo con Unsloth, que el autor describe como 2x mas rapido. No hay informacion sobre hiperparametros, semilla, numero de epocas ni proceso de evaluacion.

## Capacidades

- Generacion de texto en ingles heredada del modelo base instruct de Kakao (8B).
- Ajuste de estilo o rol conversacional ("Persona") segun el nombre del repositorio; el contenido concreto de esa persona no esta documentado.
- Conversacion multi-turno supeditada a las capacidades y a la ventana de contexto del modelo base.
- Razonamiento y codigo: no documentado en la informacion disponible, aunque el modelo base Kanana 1.5 Instruct esta orientado a tareas generales de lenguaje.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado; el coreano del modelo base no se declara en este adaptador.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de personajes conversacionales: cargar el modelo base junto con el adaptador LoRA para experimentar con un estilo de respuesta concreto en chatbots de demos o avatares de marca, sin reentrenar los 8B completos.
- Experimentacion academica con LoRA: usar el repositorio como caso de estudio de un flujo Unsloth + TRL sobre un modelo instruct de 8B, reproducible por el bajo coste de almacenamiento del adaptador.
- Comparativa de adaptadores: aplicar y retirar el adaptador sobre el mismo modelo base para medir el delta de comportamiento frente al instruct original en pruebas A/B cualitativas.
- Generacion de texto en ingles para tareas internas no criticas: redaccion de borradores, resumenes o reformulaciones con un tono ajustado, siempre con revision humana por la ausencia de evaluaciones.
- Investigacion sobre sesgos y deriva estilistica: analizar si un ajuste de personalidad no documentado introduce cambios indeseados en el tono o en la factualidad del modelo base.
- Base para un segundo ajuste: partir de este adaptador y continuar el entrenamiento con TRL sobre un dataset propio de dominio, aprovechando la infraestructura de Unsloth para GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador aislado ocupa 0,1 GB, pero hay que sumar el modelo base de 8B. En bf16/fp16 se estiman unos 16 GB de pesos mas la cache KV y overhead (en torno a 18-20 GB en practica para contexto moderado).
- En cuantizacion 8 bits del modelo base: aproximadamente 8-9 GB de VRAM. En 4 bits (por ejemplo GGUF Q4_K_M del base, con el adaptador fusionado): en torno a 5-6 GB.
- GPU recomendadas: para bf16 completo, A100 40/80 GB, H100, L40S o dos RTX 4090 en tensor paralelo; para 8 bits, una RTX 4090 o RTX 3090 de 24 GB funciona con holgura.
- GPU de consumo: si cabe en RTX 4090 y RTX 3090 (24 GB) en 8 bits o en cuantizacion de 4 bits; tambien es viable en GPUs de 12-16 GB con cuantizacion 4 bits del base fusionado con el adaptador.
- Opciones de despliegue: vLLM o TGI con el adaptador como LoRA dinamico sobre el base; transformers con peft para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador en el modelo base y se convierte a GGUF. El tag `text-generation-inference` sugiere compatibilidad declarada con TGI.
- Latencia y throughput estimados: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xpmagician14/kanana-1.5-8b-instruct-2505-Persona-LORA | Adaptador sobre 8B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| kakaocorp/kanana-1.5-8b-instruct-2505 (modelo base) | 8B | No disponible en esta ficha | No disponible en esta ficha | No indicada en la informacion | Hugging Face (repo oficial de Kakao) |
| Adaptadores LoRA genericos de 8B en Unsloth (cualquier instruct 8B) | Adaptador sobre 8B | Depende del base | No disponible | Variable | Hugging Face |
| Modelos instruct 8B de referencia (Llama 3.1 8B Instruct, Qwen2.5 7B Instruct) | 7-8B | Depende del modelo | No comparable sin datos del adaptador | Licencias propias | Hugging Face |

La comparativa cuantitativa no es posible: el autor no publica benchmarks del adaptador y la model card no permite verificar mejoras frente al modelo base Kanana 1.5 Instruct.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al desconocerse el dataset de ajuste, no se puede evaluar si la "persona" introducida refuerza estereotipos o sesgos.
- Riesgo de alucinacion: no evaluado; el ajuste fino puede degradar la precision factual del modelo base sin que existan metricas publicadas.
- Limitaciones de contexto e idioma: solo se declara ingles; el coreano, que el modelo base de Kakao soporta, no aparece en el adaptador. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el uso comercial depende tambien de la licencia del modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`, que no aparece en la informacion proporcionada y debe verificarse.
- Repositorio no auditado: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-30), sin dataset, sin hiperparametros y sin pipeline declarado.
- Requiere el modelo base: no es un modelo autonomo; la descarga del adaptador por separado no es suficiente para la inferencia.
- Caveat de produccion: sin evaluaciones reproducibles, no debe usarse en aplicaciones con impacto en usuarios sin validacion previa y supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/xpmagician14/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (repositorio citado en la model card): https://github.com/unslothai/unsloth
