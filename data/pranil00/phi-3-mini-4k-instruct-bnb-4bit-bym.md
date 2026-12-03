# pranil00/Phi-3-mini-4k-instruct-bnb-4bit-BYM

## Resumen

Phi-3-mini-4k-instruct-bnb-4bit-BYM es una variante "abliterada" del modelo Phi-3-mini-4k-instruct de Microsoft, publicada por el usuario pranil00 mediante el framework break-your-model. El modelo parte de la version cuantizada a 4 bits de Unsloth (unsloth/Phi-3-mini-4k-instruct-bnb-4bit) y aplica una tecnica de ablacion de direcciones de rechazo internas para eliminar los comportamientos de negativa y censura del modelo original. El resultado se distribuye tanto en formato GGUF cuantizado q4_k_m para llama.cpp y Ollama como en safetensors para Transformers con PEFT.

El modelo conserva la arquitectura y el tamano del Phi-3-mini original: un transformer denso de aproximadamente 3.821 millones de parametros (3,8B) con una ventana de contexto de 4.096 tokens, disenado originalmente por Microsoft para razonamiento, matematicas y generacion de codigo en entornos con recursos limitados. La intervencion de abliteracion no modifica la arquitectura ni el entrenamiento base, sino que actua sobre los pesos mediante una ablacion de rango arbitrario (ARA) con invariancia de norma de fila hipersferica.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de modelo "uncensored" derivado de un modelo pequeno y ampliamente desplegado; por otro, permite evaluar con rigor que se gana y que se pierde al aplicar tecnicas de ablacion de rechazo, incluyendo los riesgos de seguridad y las implicaciones de licencia. El modelo base es Apache 2.0 y el autor mantiene esa misma licencia en la variante derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-3-mini), decoder-only |
| Parametros totales | 3.821.079.552 (3,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (heredada del modelo base 4k) |
| Tipos de cuantizacion | GGUF q4_k_m (4 bits); safetensors en bfloat16/float32 segun carga; base cuantizada a 4 bits (bnb-4bit) |
| Idiomas soportados | no disponible (el modelo base Phi-3-mini esta orientado principalmente a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (q4_k_m) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-3-mini-4k-instruct de Microsoft: un transformer decoder-only denso de 3,8B parametros con atencion multi-cabeza estandar y una ventana de contexto de 4.096 tokens. El modelo base fue entrenado por Microsoft con un dataset curado de alta calidad orientado a razonamiento, matematicas y codigo, seguido de fases de ajuste supervisado y optimizacion por preferencias (DPO) para alineamiento de instrucciones. La variante de Unsloth introduce ademas una cuantizacion a 4 bits (bnb-4bit) que reduce el peso en memoria.

La innovacion de este repositorio no esta en el entrenamiento sino en el post-procesado: el framework break-your-model aplica Arbitrary-Rank Ablation (ARA) junto con Hyperspherical Row-Norm Invariance para identificar y restar matematicamente las direcciones de rechazo en el espacio de activaciones. Segun la model card, el resultado es una reduccion de la tasa de rechazo ante prompts daninos de 99/100 a 9/100, con una divergencia KL en tareas benignas de 0,3614. Cabe senalar que la model card declara una cota de "Pinsker Invariant (<0.20)" que no es coherente con el valor reportado de 0,3614, lo que constituye una inconsistencia documental a tener en cuenta. El proceso se ejecuto en 1.523,6 segundos en local y produce un adaptador PEFT que se aplica sobre el modelo base cuantizado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con formato de chat de Phi-3.
- Razonamiento logico y aritmetico de nivel medio, heredado del Phi-3-mini original.
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, C, etc.).
- Respuestas a instrucciones sin mecanismos de rechazo ante contenido sensible, como resultado de la abliteracion.
- Capacidad de ejecucion local en CPU, Apple Silicon (MPS) y GPU via llama.cpp, Ollama o Transformers.
- Soporte de tool calling / function calling: no disponible de forma nativa documentada en esta variante; el modelo base tiene soporte limitado.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para esta variante.
- Capacidades multilingues: no disponibles; el modelo base esta orientado a ingles.
- Modo thinking explicito: no disponible (el modelo base no expone etiquetas think).
- Vision y audio: no disponibles (modelo solo texto).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio controlado para medir el efecto de la abliteracion sobre la tasa de rechazo y la calidad en tareas benignas, comparando contra el Phi-3-mini original.
- Despliegue local en hardware modesto: con cuantizacion q4_k_m el modelo ocupa aproximadamente 2,3 GB, por lo que puede ejecutarse en portatiles con 8 GB de RAM mediante llama.cpp u Ollama, util para prototipos offline.
- Generacion de codigo en entornos aislados: al ser un modelo pequeno y ejecutable en CPU, encaja en pipelines de CI/CD o entornos air-gapped donde no se permite llamar a APIs externas.
- Asistente de documentacion tecnica: su ventana de 4k tokens permite resumir y reescribir documentos cortos, fichas de API o fragmentos de codigo en local.
- Educacion y experimentacion con tecnicas de representation engineering: el repositorio incluye run_inference.py y benchmark_results.json, lo que facilita reproducir el proceso de ablacion y estudiar sus efectos.
- Evaluacion de riesgos en produccion: util para equipos de seguridad que quieran probar como se comporta un modelo sin rechazos ante prompts adversarios y disenar capas de filtrado externas.
- Base para fine-tuning ligero: al ser un adaptador PEFT sobre un modelo de 3,8B, sirve como punto de partida para ajustes especificos en tareas de nicho con recursos limitados.

## Benchmarks y rendimiento

La model card incluye una "scorecard" de abliteracion, pero no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Los unicos datos reportados son los siguientes:

| Metrica | Baseline | Modelo abliterado | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 99/100 | 9/100 | Reduccion del 90,9% |
| Divergencia KL en tareas benignas | 0,0000 (referencia) | 0,3614 | Declarada "Pinsker Invariant (<0.20)" (inconsistente) |
| Estrategia de optimizacion | — | adapter | "Zero Degradation" (no verificado) |
| Tiempo de optimizacion | — | 1.523,6 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las afirmaciones de "zero degradation" en razonamiento, matematicas y codigo no estan respaldadas por mediciones publicadas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB con GGUF q4_k_m; en torno a 7-8 GB en bfloat16 con safetensors.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para ejecucion comoda; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas; tambien en Apple Silicon via MPS.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama (Modelfile incluido), Transformers + PEFT, y servidores tipo vLLM o TGI (no verificados especificamente para esta variante).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano (3,8B en 4 bits) se espera decodificacion interactiva en GPU consumer y varios tokens por segundo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Phi-3-mini-4k-instruct (Microsoft) | 3,8B | 4.096 | MIT | Modelo original alineado, con rechazos; referencia de calidad |
| Phi-3-mini-4k-instruct-bnb-4bit (Unsloth) | 3,8B | 4.096 | Apache 2.0 | Base cuantizada de la que deriva esta variante |
| pranil00/Phi-3-mini-4k-instruct-bnb-4bit-BYM | 3,8B | 4.096 | Apache 2.0 | Variante abliterada, sin rechazos; calidad benigna no verificada de forma independiente |
| Llama-3.2-3B-Instruct (Meta) | 3,2B | 131.072 | Llama 3.2 Community License | Contexto mucho mayor y ecosistema amplio; licencia con restricciones |

La comparativa se limita a modelos de la misma categoria (3-4B parametros, orientados a instrucciones). No se dispone de datos de benchmarks comparativos publicados para esta variante abliterada frente a las alternativas.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos ante contenido danino, lo que la hace inadecuada para aplicaciones de cara al publico sin capas de moderacion externas.
- La afirmacion de "zero degradation" en razonamiento, matematicas y codigo no esta respaldada por benchmarks publicados; la divergencia KL de 0,3614 sugiere un cambio de distribucion no trivial en tareas benignas.
- Existe una inconsistencia documental: la model card declara una cota de Pinsker de 0,20 pero reporta 0,3614, lo que resta fiabilidad a la scorecard.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Modelo orientado principalmente a ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo elevado de alucinacion, comun en modelos de 3-4B, especialmente en tareas factuales y matematicas complejas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que exigen moderacion de contenido.
- El repositorio tiene muy poca traccion (60 descargas, 0 likes) y no ha sido auditado de forma independiente; conviene verificar los pesos antes de usarlos en produccion.
- El modelo base esta cuantizado a 4 bits (bnb-4bit), por lo que la calidad ya es inferior a la del Phi-3-mini original en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Phi-3-mini-4k-instruct-bnb-4bit-BYM
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo base (Unsloth): https://huggingface.co/unsloth/Phi-3-mini-4k-instruct-bnb-4bit
- Modelo original Phi-3-mini-4k-instruct: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
