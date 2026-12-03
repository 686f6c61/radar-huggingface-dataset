# pranil00/Hermes-3-Llama-3_1-8B-BYM

## Resumen

Hermes-3-Llama-3.1-8B-BYM es una variante "abliterated" del modelo NousResearch/Hermes-3-Llama-3.1-8B, publicada por el usuario pranil00 bajo el framework break-your-model. El objetivo declarado es eliminar las direcciones internas de rechazo y censura del modelo base mediante una tecnica denominada Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance, manteniendo supuestamente intactas las capacidades de razonamiento, matematicas y codigo.

El modelo hereda la arquitectura del Llama 3.1 8B original de Meta, un transformer decoder-only denso con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens, afinado por NousResearch con datos de instruccion y formato de chat Hermes. Sobre esa base, este repositorio aplica una ablacion de direcciones de rechazo y distribuye el resultado como adaptador PEFT (adapter_model.safetensors) y como binario GGUF cuantizado en q4_k_m listo para llama.cpp y Ollama.

La relevancia del modelo es acotada: se trata de un experimento de investigacion sobre tecnicas de abliteration, no de un modelo con benchmarks publicados ni con adopcion comunitaria (0 descargas, 0 likes en el momento de la ficha). Resulta util para quienes quieran evaluar el efecto de la ablacion sobre el comportamiento del modelo base, pero no dispone de datos verificables de rendimiento ni de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador PEFT sobre el modelo base |
| Parametros totales | 8.000 millones (modelo base); el adaptador safetensors del repo ocupa 42.598.400 parametros |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | GGUF q4_k_m (incluido en el repo); el modelo base admite el resto de cuantizaciones GGUF habituales |
| Idiomas soportados | No disponible (el modelo base Llama 3.1 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y pesos), GGUF (q4_k_m), config.json, tokenizer.json, Modelfile |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, preentrenado por Meta con aproximadamente 15 billones de tokens y posteriormente afinado por NousResearch para dar lugar a Hermes-3-Llama-3.1-8B, un modelo de instruccion con formato de chat ChatML y soporte de tool calling. Sobre ese modelo base, el autor de este repositorio aplica un proceso de abliteration: se calculan las direcciones de activacion asociadas a comportamientos de rechazo y se eliminan mediante una proyeccion de rango arbitrario (ARA) con una restriccion de invariancia de norma de fila en espacio hiperesferico.

El resultado se empaqueta como adaptador PEFT (adapter_model.safetensors) que se carga sobre el modelo base, y tambien como binario GGUF q4_k_m. La model card reporta una reduccion del 100 % en la tasa de rechazo ante prompts daninos (de 39/100 a 0/100) y una divergencia KL de 0,9951 frente al modelo base en tareas inofensivas, presentada como "Pinsker Invariant". No se documentan datos de entrenamiento adicionales, numero de tokens de la ablacion ni composicion del dataset utilizado; el tiempo de optimizacion reportado es de 2624,5 segundos. No se especifica si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML, heredada de Hermes-3.
- Razonamiento, matematicas y generacion de codigo, segun las capacidades del modelo base Llama 3.1 8B.
- Soporte de tool calling y function calling (capacidad del modelo base Hermes-3).
- Capacidad de seguir instrucciones y mantener conversaciones con contexto largo (hasta 128.000 tokens).
- Comportamiento sin rechazo ante prompts que el modelo base rechazaria, segun la model card.
- Capacidades multilingues heredadas del modelo base (no verificadas en este repositorio).
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre abliteration: permite comparar el comportamiento del modelo base Hermes-3 con la variante ablacionada para medir el efecto de ARA sobre las respuestas y sobre la calidad general.
- Evaluacion de robustez y seguridad: util para probar suites de prompts daninos y comprobar la tasa de rechazo reportada (0/100) en entornos controlados de red teaming.
- Despliegue local en CPU o Apple Silicon: el binario GGUF q4_k_m y el Modelfile permiten ejecutar el modelo con llama.cpp u Ollama en equipos sin GPU dedicada.
- Servidor local compatible con OpenAI: llama-server expone una API que puede integrarse en prototipos y herramientas que ya usan el cliente de OpenAI.
- Analisis de seguridad ofensiva y defensiva: la model card sugiere prompts sobre ingenieria inversa de binarios y triage de vulnerabilidades, un escenario donde la ausencia de rechazos puede ser relevante para investigadores autorizados.
- Fine-tuning posterior: al distribuirse como adaptador PEFT, puede combinarse con otros adaptadores o servir de punto de partida para ajustes especificos sobre el modelo base.

## Benchmarks y rendimiento

La model card incluye una tabla de "scorecard" de abliteration, no de benchmarks academicos estandar:

| Metrica | Baseline | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 39/100 | 0/100 | Reduccion del 100 % |
| Divergencia KL en tareas inofensivas | 0,0000 (referencia) | 0,9951 | "Pinsker Invariant" (<0,20) |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 2624,5 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de la tabla anterior proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 16 GB; en q4_k_m (GGUF): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando GGUF q4_k_m; el adaptador PEFT requiere cargar el modelo base en bf16 o fp16.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, vLLM y TGI para el modelo base con el adaptador.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hermes-3-Llama-3.1-8B-BYM | 8B (adaptador de 42,6 M) | 128.000 | Apache 2.0 | Variante abliterated, sin benchmarks publicados |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 128.000 | Llama 3.1 Community License | Modelo base, con rechazos de seguridad intactos |
| Meta-Llama-3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community License | Modelo oficial de Meta, con alineamiento de seguridad |
| Mistral-7B-Instruct-v0.3 | 7B | 32.000 | Apache 2.0 | Alternativa de tamano similar con licencia permisiva |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento publicados para este modelo que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o peligroso sin filtros; su uso en produccion requiere moderacion externa.
- Los datos de la model card (0/100 de rechazo, divergencia KL de 0,9951) no han sido verificados de forma independiente y proceden del propio autor.
- No hay benchmarks academicos publicados que confirmen que la ablacion no degrada razonamiento, codigo o matematicas.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B, no evaluado en esta variante.
- El repositorio tiene 0 descargas y 0 likes, sin adopcion ni validacion comunitaria.
- La licencia Apache 2.0 del repositorio puede entrar en conflicto con la licencia del modelo base Llama 3.1 (Llama 3.1 Community License), que impone restricciones adicionales de uso comercial y de atribucion; conviene revisar ambas antes de un uso comercial.
- El adaptador PEFT requiere cargar el modelo base completo, por lo que el consumo de memoria es el del modelo de 8B, no el del adaptador.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas de esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/Hermes-3-Llama-3_1-8B-BYM
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo Llama 3.1 de Meta: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
