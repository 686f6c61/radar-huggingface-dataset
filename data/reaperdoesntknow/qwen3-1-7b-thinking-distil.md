# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de 2.031.739.904 parametros (1.7B efectivos) desarrollado por Convergent Intelligence LLC (Research Division), publicado en Hugging Face bajo el identificador `reaperdoesntknow/Qwen3-1.7B-Thinking-Distil`. Se trata de un destilado por supervisión (SFT) del maestro Qwen3-30B-A3B-Thinking, cuyo objetivo es transferir los patrones de razonamiento extendido del maestro (cadenas de deliberación largas, backtracking y reevaluación antes de responder) a un estudiante de 1.7B parametros apto para despliegue en el borde (edge).

El modelo parte del checkpoint intermedio `reaperdoesntknow/Disctil-Qwen3-1.7B` y se entrena sobre el dataset longwriter-6k, complementado con datasets de CoT de ecuaciones diferenciales y algebra lineal. La propuesta es un modelo compacto que hereda la tendencia del maestro Thinking a razonar antes de contestar, manteniendo una ventana de contexto de 40.960 tokens y un vocabulario de 151.936 entradas, lo que lo hace interesante para tareas de razonamiento de varios pasos en hardware modesto.

Es relevante ahora porque la familia DistilQwen ocupa un nicho concreto: destilados de un maestro MoE de 30B (3B activos) hacia estudiantes densos de 1.7B, con variantes especializadas (Instruct, Thinking, Coder, uncensored). Este es el modelo con mas descargas del portafolio (2.666 descargas en el momento de la consulta), lo que sugiere traccion practica pese a su escasa validacion externa (1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max position) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Dimension oculta | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension de cabeza | 128 |
| Intermedio FFN | 6.144 |
| Vocabulario | 151.936 |
| Funcion de activacion | SiLU |
| Precisión de entrenamiento | BF16 |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia Qwen3 (`Qwen3ForCausalLM`), con 28 capas, dimension oculta de 2.048, FFN intermedio de 6.144 y atencion con grouped-query attention (16 cabezas Q frente a 8 KV, dimension de cabeza 128). El vocabulario es de 151.936 tokens y la posicion maxima alcanza 40.960 tokens. Los pesos se distribuyen en BF16.

El entrenamiento es una destilacion por SFT (no por logits) usando TRL `SFTTrainer` sobre el dataset longwriter-6k, con longitud maxima de secuencia de 4.096 tokens, precision BF16 y hardware NVIDIA H100. El maestro es Qwen3-30B-A3B-Thinking (MoE con 3B activos) y el estudiante parte de `reaperdoesntknow/Disctil-Qwen3-1.7B`. La eleccion de SFT directo frente a KD a nivel de logits se justifica en la model card por la estructura de las muestras de longwriter-6k: el valor esta en como el maestro aborda, reconsidera y resuelve, no solo en las probabilidades del token final. El autor menciona ademas un pipeline alternativo (TopologicalQwen) con descomposicion BV, deteccion de saltos y ordenacion curricular, del que este modelo es la variante SFT-directa.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento extendido: hereda del maestro Thinking la tendencia a deliberar antes de responder, con cadenas de razonamiento largas, backtracking y reevaluacion.
- Generacion de texto largo: entrenado sobre longwriter-6k y con max seq de 4.096, admite generaciones de 1.024 a 2.048 tokens con coherencia.
- Razonamiento matematico y cientifico: los datasets de CoT de ecuaciones diferenciales y algebra lineal sugieren cobertura de dominios cuantitativos.
- Capacidad multilingue: no documentada en la informacion disponible, aunque el tokenizador Qwen3 cubre un vocabulario amplio.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el razonamiento extendido es un ingrediente, pero no hay evidencia de entrenamiento en uso de herramientas.
- Modo thinking: si, segun la model card, con "etiquetas think" heredadas del maestro.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido en el borde: el modelo puede resolver problemas de algebra lineal y ecuaciones diferenciales paso a paso, aprovechando las trazas CoT del entrenamiento, en dispositivos con poca VRAM.
- Generacion de documentacion tecnica larga: con 4.096 tokens de entrenamiento y contexto de 40.960, es adecuado para redactar guias o informes de 1.000-2.000 tokens manteniendo estructura y coherencia.
- Tutor educativo con explicaciones razonadas: el sesgo deliberativo del maestro permite explicar el porque de cada paso, util en plataformas de aprendizaje que requieren justificar respuestas.
- Prototipado rapido de asistentes conversacionales: al caber en GPU de consumo y estar en safetensors BF16, se puede desplegar en local para iterar sobre prompts y plantillas de chat sin coste de API.
- Analisis de problemas con incertidumbre: tareas donde el modelo debe reconocer ambiguedad, replantear y corregirse (por ejemplo, revision de borradores o depuracion logica) se benefician del patron de backtracking destilado.
- Filtrado y resumen de razonamientos en pipelines de datos: puede usarse como generador de cadenas de razonamiento sinteticas para aumentar datasets de entrenamiento de modelos mayores, dado su coste bajo por token.
- Evaluacion offline en entornos air-gapped: la licencia Apache 2.0 y el formato safetensors permiten integrarlo en infraestructura propia sin dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 6-8 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,1 GB de pesos; en 4 bits, aproximadamente 1,1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: NVIDIA H100 fue el hardware de entrenamiento; para inferencia, A100 40 GB o L40S permiten contexto completo de 40.960 tokens con holgura. Una RTX 4090 (24 GB) maneja el modelo en BF16 con contexto largo sin problema.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantizacion, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti. Tambien es viable en CPU via llama.cpp si se generan pesos GGUF, aunque no se publican oficialmente.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. vLLM, llama.cpp, Ollama y TGI son tecnicamente viables pero no estan documentados por el autor.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un modelo denso de 1.7B en BF16 sobre una RTX 4090 suele superar las decenas de tokens por segundo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | 2,03B (denso) | 40.960 | Apache 2.0 | Destilado SFT del maestro Thinking 30B-A3B |
| Qwen3-1.7B (base oficial) | 1,7B (denso) | 32.768 (segun familia Qwen3) | Apache 2.0 | Modelo original de Alibaba, sin destilacion Thinking |
| TopologicalQwen (mismo autor) | ~1,7B | no disponible | no disponible | Variante con pipeline TKD completo (BV + DualMind) |
| Qwen3-1.7B-Coder-Distilled-SFT (mismo autor) | ~1,7B | no disponible | no disponible | Destilado del maestro Coder, orientado a descomposicion jerarquica |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este modelo ni para las variantes del mismo autor en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de que la destilacion Thinking mejore tareas medibles frente al Qwen3-1.7B base.
- Riesgo de bucles de razonamiento: la model card recomienda repetition penalty de 1,1-1,2 precisamente porque el modelo puede quedar atrapado en cadenas largas; en produccion conviene monitorizar la longitud de salida.
- Sesgos: no documentados. Al derivar de Qwen3 y de un dataset (longwriter-6k) sin analisis de sesgo publicado, se heredan los sesgos del maestro y del corpus sin mitigacion conocida.
- Alucinacion: no hay evaluacion de factualidad; el enfasis en razonamiento extendido puede aumentar la verbosidad y la aparente plausibilidad de respuestas incorrectas.
- Idiomas: no se especifica cobertura; el uso en castellano no esta validado y podria degradarse frente al ingles.
- Tool calling y agentes: no documentados, por lo que no deberia asumirse soporte fiable de function calling en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como investigacion.
- Madurez: 1 like y un unico autor sin validacion de la comunidad; conviene tratarlo como experimental y validar en el caso de uso concreto antes de desplegarlo.
- Fecha de creacion en el repositorio (2026-03-27) y actualizacion (2026-12-09) segun los metadatos de Hugging Face; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base intermedio: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Variante uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Variante Coder: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Variante base uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
