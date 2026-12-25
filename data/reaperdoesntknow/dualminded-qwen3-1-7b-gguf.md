# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado en Hugging Face por el usuario reaperdoesntknow. Se trata de un modelo de 1.700 millones de parametros derivado de Qwen3-1.7B mediante una cadena de destilacion de conocimiento y un ajuste supervisado (SFT) sobre trazas de razonamiento de Claude Opus 4.6 (dataset Opus-4.6-Reasoning-3000x-filtered).

Su rasgo distintivo es la arquitectura de "doble mente" (DualMind), que estructura la generacion en tres fases explicitas: exploracion libre (etiqueta explore), autocritica adversarial (etiqueta examine) y sintesis limpia de la respuesta (etiqueta response). Este diseno busca que un modelo pequeno de 1.7B parametros produzca cadenas de razonamiento mas largas y estructuradas que las que generaria un ajuste convencional.

La relevancia practica reside en que el formato GGUF permite ejecutar el modelo en local con llama.cpp, Ollama o LM Studio en hardware de consumo, con cuantizaciones desde 1.1 GB (Q4_K_M) hasta 3.4 GB (F16). El repositorio acumula 5894 descargas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B con esquema DualMind (explore/examine/response) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una linaje de entrenamiento de varias etapas segun la model card: Qwen3-1.7B, DistilQwen3, Disctil, checkpoint 512 de TKD (Topological Knowledge Distillation) y, por ultimo, DualMind SFT v2 sobre Opus-4.6-Reasoning-3000x-filtered. La fase de destilacion (TKD) se realizo desde Qwen3-30B-A3B-Thinking sobre datos de cadena de pensamiento de fisica, y la fase de ajuste supervisado utiliza trazas de razonamiento de Claude Opus 4.6, cuyo campo `thinking` se mapea directamente a la fase de exploracion sin division heuristica.

La innovacion tecnica principal es el bucle de cognicion dual: el modelo genera una fase de exploracion no restringida, despues una fase de autocritica adversarial y finalmente una sintesis de respuesta. Segun la documentacion del autor, el objetivo del entrenamiento era preservar fronteras estructurales detectadas mediante "Discrepancy Calculus" y descomposicion BV, que quedarian codificadas en los pesos y no dependerian de la precision tras la cuantizacion. No se indican en la model card el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO en etapas posteriores.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento estructurado mediante el bucle explore, examine, response.
- Autocritica adversarial explicita en la fase intermedia de razonamiento.
- Derivacion creativa y matematica extendida (el ejemplo de la model card es una demostracion sobre autovalores de matrices simetricas).
- Trazabilidad del razonamiento en tres etapas diferenciadas que el usuario puede inspeccionar.
- Inferencia local en CPU, GPU y entornos edge via GGUF.
- No se documenta soporte de tool calling ni de function calling en la model card.
- No se documenta soporte de agentes autonomos ni de multi-step tool use.
- No hay vision, audio ni modo thinking adicional distinto del esquema DualMind.

## Casos de uso

- **Razonamiento matematico asistido en local**: el modelo puede invocarse con la etiqueta explore al inicio del prompt para generar cadenas de derivacion largas y pasar despues por examine y response, util para entornos donde no se puede enviar codigo o enunciados a una API externa.
- **Prototipado de asistentes conversacionales en edge**: con la cuantizacion Q4_K_M (1.1 GB) cabe en CPU sin GPU dedicada y permite desplegar un chat de asistencia tecnica offline en portatiles o Raspberry Pi.
- **Generacion de texto con trazabilidad cognitiva**: al exponer fases separadas de exploracion, critica y respuesta, el modelo resulta util en escenarios donde se quiere auditar el proceso de razonamiento intermedio y no solo el resultado.
- **Integracion en pipelines con Ollama**: la model card documenta el comando `ollama run reaperdoesntrun/DualMinded-1.7B`, lo que facilita su uso como componente en aplicaciones locales que consumen modelos via Ollama.
- **Investigacion sobre destilacion de conocimiento**: el modelo sirve como caso de estudio para reproducir experimentos de destilacion topologica (TKD) desde modelos teachers de 30B a modelos de 1.7B en formato GGUF.
- **Sustitucion de modelos de 1B-2B en entornos sin red**: con cuantizacion F16 o Q8_0 y 3.4-1.8 GB, el modelo puede usarse en docs offline de un portatil sin GPU para tareas de generacion de texto y explicaciones tecnicas.
- **Evaluacion de metodologias de auto-critica**: el modelo permite comparar el efecto de la fase examine frente a modelos ajustados solo con SFT convencional en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 1.1 GB para Q4_K_M, 1.3 GB para Q5_K_M, 1.8 GB para Q8_0 y 3.4 GB para F16, sin contar el espacio ocupado por el contexto KV cache.
- **GPU recomendadas**: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar F16 o Q8_0; una GPU integrada o CPU puede ejecutar Q4_K_M.
- **Cabe en consumer GPU**: si, en cualquier GPU de gama media con 4-8 GB de VRAM. Con Q4_K_M tambien cabe en CPU sin aceleracion.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- **Latencia y throughput**: no se publican datos de latencia ni de tokens por segundo.
- **Parametros recomendados de generacion** (segun la model card): temperature 0.6, top_p 0.9, repeat_penalty 1.3 y num_predict entre 512 y 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 2.031.739.904 | No disponible | Apache 2.0 | GGUF (F16, Q8_0, Q5_K_M, Q4_K_M) | Variante Opus; loop explore/examine/response |
| DualMind | No disponible | No disponible | Apache 2.0 (segun autor) | BF16 | Misma arquitectura, entrenada sobre LogicInference_OA |
| DualMind-GGUF | No disponible | No disponible | Apache 2.0 (segun autor) | GGUF | Variante LogicInference en GGUF |
| DualMinded-Qwen3-1.7B | 2.031.739.904 | No disponible | Apache 2.0 | SafeTensors | Modelo origen en BF16 del que deriva este GGUF |
| Qwen3-1.7B (base) | No disponible en esta ficha | No disponible | Apache 2.0 | SafeTensors | Modelo base original de la cadena |

## Limitaciones y advertencias

- El modelo solo esta etiquetado para ingles; no se documenta soporte multilingue y su comportamiento en castellano no esta verificado.
- La model card recomienda repeat_penalty 1.3 de forma explicita porque el modelo tiende a caer en bucles de enumeracion sin ese parametro.
- El esquema DualMind expone fases con etiquetas que el usuario debe iniciar manualmente en el prompt (por ejemplo explore); el modelo no genera de forma autonoma la secuencia completa sin ser guiado.
- La generacion de fases explore y examine consume tokens adicionales respecto a una respuesta directa, lo que aumenta la latencia por respuesta.
- Al ser un modelo de 1.7B con destilacion, la precision en tareas de razonamiento complejas queda limitada por el tamano de parametros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla si las trazas de entrenamiento de Opus 4.6 imponen restricciones adicionales derivadas del uso de datos generados por otro modelo.
- No se ha publicado evaluacion independiente de sesgos; el modelo no ha sido auditado por terceros segun la informacion disponible.
- La longitud de contexto no se especifica en la model card, por lo que no se puede garantizar su comportamiento con prompts largos.
- El autor y el proyecto (Convergent Intelligence LLC) no cuentan con un historial publico verificable en la informacion proporcionada; se recomienda evaluar el modelo en la tarea objetivo antes de desplegarlo en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo origen (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI metodologia: https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI 10.57967/hf/8165)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI 10.57967/hf/8194)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
