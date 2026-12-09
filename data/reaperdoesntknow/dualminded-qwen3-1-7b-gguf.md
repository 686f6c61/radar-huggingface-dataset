# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la distribucion cuantizada en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de una especializacion del Qwen3-1.7B afinada mediante un pipeline de destilacion de conocimiento y un ajuste supervisado (SFT) sobre trazas de razonamiento de Claude Opus 4.6, con el objetivo de producir cadenas de razonamiento mas largas y estructuradas en un modelo de parametros reducidos apto para despliegue en el borde (edge).

El modelo implementa la arquitectura DualMind, que estructura la generacion en tres fases explicitas: explore (razonamiento sin restricciones), examine (autocritica adversarial) y response (sintesis limpia). Esta organizacion busca mejorar la calidad del razonamiento y reducir errores mediante un mecanismo interno de verificacion, sin incrementar el numero de parametros del modelo base.

Con 2.031.739.904 parametros totales (aproximadamente 2 mil millones) y licencia Apache 2.0, esta pensado para inferencia local en CPU y GPU de consumo mediante llama.cpp, Ollama o LM Studio. Su relevancia actual radica en ofrecer razonamiento estructurado y autocritico en un tamano que cabe en hardware modesto, aunque la informacion publica sobre arquitectura interna, contexto y rendimiento cuantitativo es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B), con esquema de generacion DualMind en tres fases |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (~3,4 GB), Q8_0 (~1,8 GB), Q5_K_M (~1,3 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |
| Tamano del repositorio | 9,0 GB |
| Modelo base | reaperdoesntknow/DualMinded-Qwen3-1.7B |
| Linea de entrenamiento | Qwen3-1.7B → DistilQwen3 → Disctil → TKD checkpoint-512 → DualMind SFT v2 sobre Opus-4.6-Reasoning |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se construye a traves de una cadena de destilacion de conocimiento. El fundamento es TKD (Topological Knowledge Distillation), una destilacion "consciente de la topologia" desde Qwen3-30B-A3B-Thinking sobre datos de chain-of-thought de fisica, que produce el checkpoint TKD-512. Sobre esa base se aplica un ajuste supervisado (SFT v2) con el dataset Opus-4.6-Reasoning-3000x-filtered, compuesto por trazas de razonamiento de alta calidad generadas por Claude Opus 4.6.

La innovacion principal es el esquema DualMind, que divide la generacion en tres fases: explore (razonamiento libre derivado directamente de la columna thinking de Opus, sin segmentacion heuristica), examine (autocritica adversarial del razonamiento previo) y response (sintesis final limpia). La model card menciona fundamentos matematicos como el calculo de discrepancias (operador Df(x)) y la descomposicion BV, que segun el autor estructuran el pipeline de entrenamiento; no se aportan detalles verificables sobre estos formalismos en la informacion disponible. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento estructurado en multiples fases (explore, examine, response) con autocritica interna.
- Razonamiento matematico y cientifico derivado de las trazas de entrenamiento (fisica, logica, derivaciones extendidas).
- Razonamiento creativo y derivaciones largas, gracias al entrenamiento sobre trazas de Opus 4.6.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el bucle explore-examine-response puede interpretarse como razonamiento multi-paso interno.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo de razonamiento estructurado con etiquetas think (fases explore y examine), optimizado para despliegue en el borde.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas paso a paso usando la fase explore para derivar y examine para verificar, adecuado para entornos sin conexion o con requisitos de privacidad.
- Tutoria educativa en ingles: generar explicaciones razonadas de conceptos cientificos, con autocritica que reduce errores en las derivaciones antes de la respuesta final.
- Prototipado de agentes de razonamiento en hardware de consumo: su tamano (1,1 GB en Q4_K_M) permite ejecutarlo en portatiles y dispositivos de borde para experimentar con bucles de autocritica.
- Generacion de explicaciones tecnicas: producir derivaciones estructuradas de conceptos de fisica o matematicas para documentacion o material didactico.
- Filtrado y mejora de cadenas de razonamiento: usar la fase examine para detectar fallos logicos en borradores generados por otros modelos en un pipeline de verificacion.
- Evaluacion de tecnicas de destilacion: servir como referencia practica para investigadores que estudian destilacion topologica y SFT sobre trazas de modelos grandes.
- Despliegue en asistentes conversacionales ligeros: integracion via Ollama o llama.cpp en aplicaciones de chat en ingles con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16), sin contar el overhead del runtime ni la cache KV.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para cuantizaciones bajas; GPU profesionales (A100, H100) no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF.
- Parametros de inferencia recomendados: temperature 0,6, top_p 0,9, repeat_penalty 1,3 (importante para evitar bucles de enumeracion), num_predict 512-1024.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 2,03 B | no disponible | GGUF | Apache 2.0 | Razonamiento con autocritica (explore-examine-response) |
| DualMind (mismo autor) | ~1,7 B (base Qwen3) | no disponible | BF16 / GGUF | Apache 2.0 | Razonamiento con datos LogicInference_OA |
| Qwen3-1.7B (base) | ~1,7 B | no disponible | safetensors / GGUF | Apache 2.0 | Modelo generalista multilingue |
| Dualmind-Qwen-1.7B-Thinking (mismo autor) | ~1,7 B | no disponible | BF16 | Apache 2.0 | Variante con deliberacion extendida |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Entrenado y documentado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 1,7 B, especialmente en razonamiento largo; la fase examine mitiga pero no elimina este riesgo.
- Tendencia a bucles de enumeracion segun la propia model card, que recomienda repeat_penalty 1,3 para contenerlos.
- La longitud de contexto no esta documentada; no debe asumirse la del Qwen3-1.7B original sin verificacion.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- El modelo es una especializacion de investigacion; su robustez en produccion no esta validada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-1.7B, cuyos terminos conviene revisar.
- La model card incluye afirmaciones teoricas (calculo de discrepancias, destilacion topologica) sin validacion externa disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Dualmind-Qwen-1.7B-Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Paper de metodologia (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper Discrepancy Calculus (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
