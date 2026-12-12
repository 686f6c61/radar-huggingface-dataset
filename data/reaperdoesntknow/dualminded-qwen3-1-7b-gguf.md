# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la distribucion en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow. Se trata de un modelo de lenguaje de 1.700 millones de parametros (2.031.739.904 parametros reales en safetensors) construido sobre Qwen3-1.7B y afinado mediante SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, compuesto por trazas de razonamiento de Claude Opus 4.6.

El modelo implementa la arquitectura DualMind, una estructura de razonamiento en tres fases explicitas: explore (razonamiento libre), examine (autocritica adversarial) y response (sintesis limpia). La variante "DualMinded" se distingue de la original DualMind en que emplea directamente la columna de pensamiento de Opus en lugar de un troceado heuristico del chain-of-thought, lo que produce transiciones cognitivas mas limpias y cadenas de razonamiento mas largas y estructuradas.

Su relevancia actual reside en que ofrece razonamiento estructurado en un modelo de 1.7B parametros cuantizado para inferencia local en CPU y GPU de gama baja, con licencia Apache 2.0. Esta pensado para despliegue en el borde (edge) mediante llama.cpp, Ollama o LM Studio, con tamanos de archivo que van de 1.1 GB (Q4_K_M) a 3.4 GB (F16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con esquema de razonamiento DualMind en tres fases |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo fuente esta en SafeTensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de destilacion documentada por el autor: Qwen3-1.7B → DistilQwen3 → Disctil → checkpoint TKD-512 → SFT DualMind v2 sobre Opus-4.6-Reasoning-3000x-filtered. La base TKD (Topological Knowledge Distillation) proviene de una destilacion con reconocimiento de topologia desde Qwen3-30B-A3B-Thinking sobre datos de chain-of-thought de fisica. Sobre ese checkpoint se aplica un SFT que introduce la estructura DualMind.

La innovacion principal es la separacion explicita del razonamiento en tres fases mediante etiquetas: explore (razonamiento sin restricciones, derivado de las trazas de pensamiento de Opus), examine (autocritica adversarial) y response (sintesis final limpia). A diferencia de la variante DualMind original, que troceaba heuristicamente el CoT de LogicInference_OA, DualMinded mapea directamente la columna thinking de Opus a la fase explore, lo que segun el autor produce transiciones cognitivas mas limpias. El autor afirma que las fronteras estructurales detectadas por el operador de discrepancia DISC durante el entrenamiento quedan fijadas en los pesos y se preservan tras la cuantizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni detalles sobre RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento estructurado en tres fases (explore, examine, response) con autocritica adversarial intermedia.
- Cadenas de razonamiento extendidas y derivacion creativa, gracias al entrenamiento sobre trazas de Opus 4.6.
- Razonamiento matematico y formal (el ejemplo de la model card aborda la demostracion de que los autovalores de una matriz simetrica real son reales).
- Inferencia local en CPU y GPU de gama baja gracias a las cuantizaciones GGUF.
- Compatibilidad con runtimes GGUF: llama.cpp, Ollama, LM Studio y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; la fase examine constituye un mecanismo interno de refinamiento.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver demostraciones y problemas paso a paso invocando la fase explore y refinando con examine, adecuado para entornos sin conexion o con requisitos de privacidad.
- Tutoria educativa en el borde: despliegue en Ollama sobre un portatil para generar explicaciones razonadas de conceptos cientificos, con la fase response ofreciendo una sintesis limpia para el estudiante.
- Prototipado rapido de agentes de razonamiento: al caber en 1.1 GB (Q4_K_M), permite iterar sobre pipelines de chain-of-thought en maquinas de desarrollo sin GPU dedicada.
- Generacion de explicaciones auditables: la separacion explore/examine/response permite inspeccionar el razonamiento intermedio y la autocritica, util en entornos donde se requiere trazabilidad del proceso.
- Filtrado y refinamiento de datos sinteticos: el modelo puede generar trazas de razonamiento estructuradas que sirvan como datos de entrenamiento para modelos mayores o para destilacion inversa.
- Evaluacion de tecnicas de autocritica: investigadores pueden estudiar el efecto de la fase examine sobre la calidad final comparandola con la variante DualMind entrenada en LogicInference.
- Despliegue en dispositivos con recursos limitados: con Q4_K_M (1.1 GB) es viable en Raspberry Pi de gama alta, mini-PC o telefonos con llama.cpp, para tareas de razonamiento breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.4 GB en F16, 1.8 GB en Q8_0, 1.3 GB en Q5_K_M y 1.1 GB en Q4_K_M (tamanos de archivo indicados por el autor; la VRAM real anade overhead de contexto KV).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM para Q4_K_M; RTX 3060, RTX 4060 o superiores para Q8_0 con contexto amplio. No requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF.
- Parametros de inferencia recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict entre 512 y 1024.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 2.031.739.904 | no disponible | GGUF | Apache 2.0 | Entrenado sobre trazas de Opus 4.6; razonamiento en tres fases |
| DualMind (original) | no disponible | no disponible | BF16 | Apache 2.0 | Entrenado sobre LogicInference_OA; enfocado a logica formal |
| DualMind-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Version cuantizada del original; CPU/GPU de 6 GB |
| Dualmind-Qwen-1.7B-Thinking | no disponible | no disponible | BF16 | Apache 2.0 | Variante con deliberacion extendida |

Los tres modelos de la familia comparten la base TKD y difieren en el dataset de SFT. No se dispone de datos de benchmarks para comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de bucles de enumeracion: el propio autor recomienda repeat_penalty 1.3 para mitigarlo, lo que sugiere una tendencia conocida a repetir listas.
- El razonamiento en tres fases depende de que el prompt invoque correctamente la etiqueta explore; un uso incorrecto del formato puede degradar la calidad.
- Riesgo de alucinacion inherente a un modelo de 1.7B parametros, especialmente en tareas de conocimiento factual.
- Las capacidades de tool calling y uso como agente no estan documentadas, por lo que no deben asumirse en produccion.
- La cadena de destilacion incluye datos derivados de Claude Opus 4.6; conviene revisar las condiciones de uso de dichos datos sinteticos para despliegues comerciales, aunque la licencia del modelo es Apache 2.0.
- El modelo fuente esta en BF16; las cuantizaciones Q4_K_M y Q5_K_M pueden introducir perdida de calidad en cadenas de razonamiento largas.
- No se han publicado resultados de benchmarks independientes, por lo que las afirmaciones de calidad del autor no estan verificadas externamente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo fuente (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind original: https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Dualmind-Qwen-1.7B-Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Paper de metodologia (DOI): https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Paper "Discrepancy Calculus" (DOI): https://doi.org/10.57967/hf/8194
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
