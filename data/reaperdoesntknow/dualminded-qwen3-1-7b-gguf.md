# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division). Se trata de un modelo derivado de Qwen3-1.7B que ha pasado por una cadena de destilacion de conocimiento y un ajuste fino supervisado (SFT) sobre trazas de razonamiento de Claude Opus 4.6, con el objetivo de implementar la arquitectura DualMind: un bucle cognitivo explicito de tres fases (exploracion, auto-critica adversarial y sintesis de respuesta).

El modelo resuelve el problema de obtener razonamiento estructurado y auto-verificacion en un tamano apto para despliegue en el borde (edge), con aproximadamente 2.030 millones de parametros. La cadena de entrenamiento parte de Qwen3-1.7B, pasa por DistilQwen3 y un checkpoint de destilacion topologica (TKD), y culmina en un SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered. El resultado es un modelo conversacional en ingles que expone fases de pensamiento mediante etiquetas explore, examine y response.

Esta publicacion concreta ofrece cuatro niveles de cuantizacion (F16, Q8_0, Q5_K_M y Q4_K_M) para inferencia local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. Su relevancia actual radica en la posibilidad de ejecutar un modelo con razonamiento por fases en hardware de consumo, con licencia Apache 2.0 y sin dependencia de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con bucle cognitivo DualMind de tres fases (exploracion, auto-critica, respuesta) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (~3,4 GB), Q8_0 (~1,8 GB), Q5_K_M (~1,3 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos fuente en SafeTensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de Qwen3 con 1.700 millones de parametros nominales (2.031.739.904 reales en los tensores). Sobre esa base, el proyecto DualMind impone una estructura de razonamiento en tres fases delimitadas por etiquetas: una fase de exploracion sin restricciones, una fase de auto-critica adversarial y una fase de sintesis limpia de la respuesta. El modelo base DualMinded se entreno sobre el dataset Opus-4.6-Reasoning-3000x-filtered, que contiene trazas de razonamiento de Claude Opus 4.6; la columna de pensamiento de ese dataset se mapea directamente a la fase de exploracion sin necesidad de division heuristica, lo que segun el autor produce transiciones cognitivas mas limpias.

La cadena de entrenamiento documentada es: Qwen3-1.7B, DistilQwen3, Disctil, checkpoint TKD-512 y finalmente el SFT DualMind v2 sobre las trazas de Opus. El fundamento TKD (Topological Knowledge Distillation) proviene de una destilacion con conciencia de topologia desde Qwen3-30B-A3B-Thinking sobre datos de cadena de pensamiento de fisica. La variante DualMinded se distingue de la variante DualMind original en el dataset de SFT (Opus frente a LogicInference_OA) y en el checkpoint de partida (TKD-512 frente al TKD final). El autor afirma que las fronteras estructurales detectadas durante el entrenamiento (operador de discrepancia, descomposicion BV) quedan fijadas en los pesos y se preservan tras la cuantizacion. No se especifican el numero de tokens de entrenamiento ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles con cadenas de razonamiento extendidas.
- Razonamiento estructurado por fases explicitas: exploracion, auto-critica adversarial y respuesta final.
- Auto-critica y verificacion interna de las propias derivaciones antes de responder.
- Razonamiento matematico y demostraciones formales (el autor cita como ejemplo la explicacion de por que los autovalores de una matriz simetrica real son reales).
- Derivacion creativa y razonamiento de multiples pasos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no documentado explicitamente; el bucle explore-examine-response es un patron de razonamiento multi-paso, no un framework de agentes.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidad especial: modo de pensamiento por fases con etiquetas explore, examine y response (el autor las describe como etiquetas de razonamiento, no como etiquetas think convencionales).

## Casos de uso

- Inferencia local en el borde: con Q4_K_M (~1,1 GB) el modelo cabe en CPU y en GPUs de consumo de 4-6 GB, lo que permite desplegar razonamiento por fases en portatiles y dispositivos sin conexion.
- Asistente de estudio de matematicas y fisica: el bucle de exploracion y auto-critica permite generar derivaciones paso a paso y revisar errores antes de dar la respuesta final, adecuado para entornos educativos.
- Generacion de explicaciones tecnicas verificadas: la fase de auto-critica adversarial actua como filtro interno, util para documentacion donde interesa reducir afirmaciones erroneas.
- Prototipado rapido de pipelines de razonamiento: al ser un modelo pequeno con fases etiquetadas, sirve para experimentar con patrones de razonamiento estructurado antes de escalar a modelos mayores.
- Despliegue con Ollama o LM Studio: el autor proporciona el comando `ollama run reaperdoesntrun/DualMinded-1.7B`, lo que facilita integrarlo en herramientas de escritorio y flujos de trabajo locales.
- Filtrado y sintesis de cadenas de pensamiento: el modelo puede usarse para reescribir o condensar razonamientos largos en respuestas limpias, aprovechando la fase de sintesis.
- Evaluacion comparativa de destilacion: util como referencia para estudiar el efecto de distintas fuentes de SFT (Opus frente a LogicInference) sobre los mismos pesos TKD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en F16, 1,8 GB en Q8_0, 1,3 GB en Q5_K_M y 1,1 GB en Q4_K_M, mas la memoria del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M o Q5_K_M; Q8_0 requiere unos 2-3 GB adicionales de margen; F16 requiere alrededor de 4 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores, y en CPU para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Parametros de inferencia recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict entre 512 y 1024.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 2.031.739.904 | no disponible | GGUF | Apache 2.0 | Razonamiento por fases con auto-critica; solo ingles |
| DualMind (LogicInference) | ~1,7 B | no disponible | BF16 / GGUF | Apache 2.0 | Misma base TKD, SFT sobre LogicInference_OA; orientado a logica formal |
| Dualmind-Qwen-1.7B-Thinking | ~1,7 B | no disponible | BF16 | Apache 2.0 | Variante con profesor de pensamiento y deliberacion extendida |
| Qwen3-1.7B (base) | ~1,7 B | no disponible | SafeTensors / GGUF | Apache 2.0 | Modelo original sin el bucle DualMind |

## Limitaciones y advertencias

- Modelo entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de bucles de enumeracion: el propio autor recomienda repeat_penalty 1.3 para mitigarlo, lo que sugiere que es un fallo conocido en produccion.
- Riesgo de alucinacion inherente a un modelo de 1,7 B; la fase de auto-critica no garantiza correccion factual.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no debe asumirse la ventana nativa de Qwen3.
- El modelo depende de etiquetas de fase (explore, examine, response) para funcionar segun lo previsto; su uso sin esas etiquetas puede degradar la calidad del razonamiento.
- Las afirmaciones sobre preservacion de fronteras estructurales tras la cuantizacion provienen del autor y no estan respaldadas por benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 y de los datos de entrenamiento derivados de Opus 4.6.
- El repositorio tiene pocas interacciones (1 like) y no se han publicado evaluaciones independientes; tratar el rendimiento declarado con cautela.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Dualmind-Qwen-1.7B-Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Paper de metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
