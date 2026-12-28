# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de generacion de texto de 1.700 millones de parametros (2.031.739.904 en los pesos completos segun metadatos del Hub) publicado por reaperdoesntknow, investigador vinculado a Convergent Intelligence LLC, sobre la base de Qwen3-1.7B. Su propuesta central es un bucle cognitivo de tres fases sobre unos mismos pesos: una fase de exploracion libre etiquetada explore, una fase de autocrítica adversarial etiquetada examine y una fase de sintesis limpia etiquetada response. No anade parametros ni enrutadores: los distintos modos cognitivos se obtienen condicionando la generacion por rol.

El modelo se ha construido con un pipeline de cuatro etapas: destilacion multimaestro desde tres variantes de Qwen3-30B-A3B (Instruct, Thinking y Coder), refinamiento mediante lo que el autor denomina Discrepancy Calculus (DISC), destilacion de conocimiento topologica (TKD) con ventanas guiadas por topologia desde Qwen3-30B-A3B-Thinking, y finalmente un ajuste supervisado sobre el dataset Opus-4.6-Reasoning-3000x-filtered. Es relevante porque documenta una via poco habitual para introducir razonamiento estructurado y autoverificacion en modelos de bolsillo (1,7B) destinados a entornos edge, con licencia Apache 2.0.

El contexto maximo usado durante el ajuste fue de 2048 tokens, el idioma declarado es unicamente ingles, y existen cuantizaciones GGUF publicadas (F16, Q8_0, Q5_K_M y Q4_K_M) junto a una entrada en Ollama. A fecha de la ultima actualizacion del repositorio (28 de diciembre de 2026) acumula 2016 descargas y 5 me gusta en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 con generacion condicionada por rol en tres fases (explore, examine, response); no es MoE |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 2048 tokens segun la configuracion de entrenamiento declarada; no se especifica el contexto nativo de Qwen3-1.7B |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M en el repositorio GGUF de terceros del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en el repo principal; GGUF en el repo cuantizado |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-1.7B, un transformer decoder-only denso. Encima se define un formato de razonamiento con etiquetas explore, examine y response: la primera contiene derivaciones y especulacion sin restricciones, la segunda realiza autocrítica adversarial y deteccion de errores, y la tercera sintetiza la respuesta final a partir del dialogo interno. El autor describe este diseno como un array de colision multimodelo colapsado en una sola arquitectura, recreando la estructura dialectica mediante generacion condicionada por rol sobre pesos compartidos.

El pipeline de entrenamiento consta de cuatro etapas documentadas. La primera destila Qwen3-30B-A3B en sus variantes Instruct, Thinking y Coder sobre Qwen3-1.7B mediante knowledge distillation ponderada por pruebas, con una amplificacion de perdida de 2,25x sobre los tokens de razonamiento. La segunda aplica el refinamiento DISC (Discrepancy Calculus) para detectar y preservar fronteras estructurales en la distribucion del profesor. La tercera ejecuta una destilacion de conocimiento topologica continua con ventanas guiadas por topologia desde Qwen3-30B-A3B-Thinking: descomposicion de variacion acotada en componente suave, saltos y deriva, amplificacion de posiciones de salto a 3 sigma y un curriculum de cuatro fases de facil a dificil. La cuarta etapa es el ajuste supervisado DualMind sobre Opus-4.6-Reasoning-3000x-filtered, donde la columna thinking del dataset se mapea directamente a explore y la columna solution se divide en examine y response. La configuracion de esa etapa fue: checkpoint base TKD checkpoint-512, 50 por ciento del dataset Opus, longitud maxima de secuencia 2048, batch efectivo 16 (2 x 8 de acumulacion), tasa de aprendizaje 5e-6 con decaimiento coseno, 32 pasos de warmup, 1024 pasos maximos y precision BF16 sobre NVIDIA H100. El autor tambien menciona un fenomeno denominado ghost imprinting, atribuido a los campos residuales de la destilacion secuencial multimanez.

## Capacidades

- Generacion de texto en ingles con fases internas de razonamiento explicitas (explore, examine, response) que el usuario puede solicitar en el prompt.
- Autocrítica estructurada: la fase examine esta disenada para detectar errores en la propia derivacion antes de responder.
- Razonamiento extendido y derivacion creativa, segun el autor, frente a la variante DualMind orientada a logica formal.
- Resolucion de problemas de matematicas y demostraciones, con el ejemplo de la card sobre el teorema del valor medio.
- Generacion de codigo, heredada de la destilacion desde la variante Coder de Qwen3-30B-A3B.
- Capacidad de writer/redaccion larga por el uso del dataset zai-org/LongWriter-6k en el linaje de entrenamiento (segun los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni razonamiento multimodal en la informacion disponible.
- Multilingue no declarado: el campo language del Hub lista solo en.

## Casos de uso

- Demostraciones matematicas verificables: el modelo puede recibir un enunciado y generar la exploracion completa, la autocrítica y la respuesta final en un unico flujo, lo que facilita revisar el razonamiento de forma separada y auditable.
- Generacion de codigo con revisión interna: en un pipeline de asistencia al desarrollo, la fase examine puede funcionar como paso de verificacion de la solucion antes de emitir el codigo final, reduciendo errores sintacticos o de logica.
- Tutorizacion en entornos educativos de bajo coste: al caber en una GPU de consumo con cuantizacion Q4_K_M, puede desplegarse en aulas o estaciones de trabajo sin servidores dedicados.
- Prototipado rapido de agentes de razonamiento en edge: el formato de tres fases permite alimentar frameworks que consumen trazas de razonamiento como texto estructurado sin necesidad de modelos de 30B o mas.
- Generacion de explicaciones largas y ensayos tecnicos: la combinacion de Opus-4.6-Reasoning y LongWriter-6k apunta a contenido extenso y coherente en ingles.
- Evaluacion de tecnicas de destilacion: el modelo y su paper asociado sirven como referencia empirica para investigadores que comparan destilacion estandar frente a TKD y DISC en modelos de menos de 2B.
- Investigacion sobre autoverificacion en modelos pequenos: la tres fases hacen facil comparar la calidad de la respuesta antes y despues de la autocrítica con prompts identicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (solo pesos): alrededor de 4,1 GB en BF16/F16 para 2.031 millones de parametros; aproximadamente 2,1 GB en Q8_0, 1,4 GB en Q5_K_M y 1,2 GB en Q4_K_M (estimaciones calculadas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: H100 80 GB para inferencia de alta concurrencia o referencia; A100 40/80 GB, L40S o RTX 6000 Ada para servidores; cualquier GPU con 6-8 GB de VRAM es suficiente con cuantizacion para uso individual.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070/4080/4090 y GPUs integradas con memoria unificada suficiente usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: la card muestra codigo de Transformers con AutoModelForCausalLM y bfloat16; GGUF disponible para llama.cpp y Ollama con el comando ollama run reaperdoesntrun/DualMinded-1.7B; vLLM y TGI no estan documentados explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en H100 segun la card, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Fortaleza declarada | Disponibilidad |
|---|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2,03B (dense) | 2048 en entrenamiento; no se especifica nativo | Ingles | Apache 2.0 | Razonamiento extendido y derivacion creativa; SFT con Opus-4.6-Reasoning | HF repo principal, GGUF y Ollama |
| DualMind (misma familia) | ~2B (dense, base Qwen3-1.7B) | No especificado; checkpoint base TKD final | Ingles | Apache 2.0 | Logica formal y pruebas estructuradas; SFT con LogicInference_OA y CoT por heuristica | HF repo y coleccion DualMind |
| Qwen3-1.7B (modelo base) | 1,7B | Contexto nativo de Qwen3 no disponible en la informacion | Multilingue (no enumerado en esta ficha) | Apache 2.0 | Modelo generalista de referencia | HF Hub oficial |
| Qwen3-30B-A3B (profesor) | 30B totales / 3B activos (MoE) | Contexto nativo no disponible en la informacion | Multilingue | Apache 2.0 | Profesor de razonamiento usado en la destilacion | HF Hub oficial |

La comparativa se limita a la familia documentada en la card porque no se han proporcionado datos de benchmarks ni de modelos externos equivalente de forma detallada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara ingles en los metadatos del Hub; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto reducido: la configuracion de entrenamiento usa 2048 tokens; no hay evidencia publicada de que tolere contextos mas largos sin degradacion.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de factibilidad; como todo modelo pequeno con trazas de razonamiento destiladas, puede generar pasos plausibles pero incorrectos.
- Sesgos: no se documentan evaluaciones de sesgo ni auditorias de seguridad.
- Formatos de razonamiento no estandar: las etiquetas explore, examine y response no son compatibles con formatos de chat habituales (ChatML, tool calling) y requieren prompts especificos, tal como muestra la card.
- Benchmarks ausentes: no hay tablas comparativas publicadas, por lo que la afirmacion de "razonamiento extendido" no tiene validacion cuantitativa verificable.
- Procedencia dudosa de datos: el dataset Opus-4.6-Reasoning-3000x-filtered es de terceros y no se detalla su licencia o procedencia; el usuario debe verificar los termos de uso del dataset antes de redistribuir o desplegar comercialmente.
- Estado de mantenimiento: la actualizacion mas reciente del repo es del 28 de diciembre de 2026; el autor no documenta politicas de soporte.
- Fases de autocrítica no garantizan correccion: la estructura explore/examine/response es una convencion de formato, no un mecanismo verificado de validacion matematica.

## Enlaces

- Repo principal: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Repo GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper DOI (DualMind): https://doi.org/10.57967/hf/8184
- Paper DOI (Structure Over Scale): https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
