# ruisv/rcdl-qwen3.5

## Resumen

rcdl-qwen3.5 es una conversion del modelo Qwen3.5-0.8B de Qwen al stack RCDL, una biblioteca C++17/Python para ejecutar modelos de vision, voz y lenguaje directamente sobre la NPU de las placas Rockchip RK3588 y RK3588S. El modelo combina un encoder de vision con un transformer hibrido de capas Gated DeltaNet y atencion con compuertas, y esta empaquetado en int8 por canal para inferencia en el acelerador neuronal, sin necesidad de ejecutar transformers ni compilar nada en la placa.

El problema que resuelve es la ejecucion local de un modelo vision-lenguaje de 0,8B parametros en hardware de borde con NPU Rockchip, un escenario donde normalmente faltan toolchains maduras. La relevancia practica esta en los datos medidos: 38,2 tokens/s de generacion con decodificacion especulativa, perplexity apenas un 0,23% por encima de float32 y MMLU/C-Eval de 43,2%/50,6% a 0-shot, cifras que superan a rkllm 1.3.1 (W8A8) en la misma placa.

La licencia es Apache-2.0 y el modelo base es Qwen/Qwen3.5-0.8B. El repo ocupa 1,0 GB y la carga requiere RCDL 0.10.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + capas de atencion con compuertas, mas encoder de vision (patches de 16x16, 576 patches) |
| Parametros totales | 0,8B (heredados del modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 por canal (pesos lineales), activaciones cuantizadas por token en tiempo de ejecucion; float32 para recurrencias, atencion y normas; float16 para el encoder de vision |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (weights.safetensors, 741,1 MB) + vision_576.rnpu (197,9 MB) + vision_576.npz (6,8 MB) + tokenizer.json (12,2 MB) + draft_vocab.txt (0,4 MB) |

## Arquitectura y entrenamiento

El modelo es un hibrido de capas Gated DeltaNet (recurrencia lineal con compuertas) y capas de atencion con compuertas, acompanado de un encoder de vision que procesa 576 patches de 16x16 pixeles conservando la relacion de aspecto de la imagen. En esta build, todas las capas lineales se ejecutan en la NPU en int8 con escala por canal de salida y activaciones cuantizadas por token; las recurrencias, la atencion y las normas se ejecutan en CPU en float32. El encoder de vision corre en la NPU en float16.

La decodificacion especulativa se apoya en la capa de prediccion multi-token del propio modelo: en cada paso se propone un segundo token, que el modelo verifica, de modo que la velocidad aumenta sin alterar las respuestas. El vocabulario de borrador cubre 65.536 tokens. La conversion se realizo con las herramientas de RCDL (`rcdl.llm.convert --precision w8`, `rcdl.llm.draft_vocab` y `rcdl.llm.vision`), y los ficheros resultantes son reproducibles en cualquier maquina. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento con modo thinking opcional (`enable_thinking=True`), que devuelve el razonamiento junto con la respuesta.
- Comprension de imagenes: descripcion, preguntas sobre imagenes y multiples imagenes por mensaje, con conservacion de la relacion de aspecto.
- Tool calling / function calling en estilo OpenAI, con las llamadas devueltas ya parseadas.
- Conversaciones multi-turno con streaming token a token.
- Decodificacion especulativa activada por defecto para acelerar la generacion.
- Parametros de muestreo configurables: temperature, top_p, top_k, presence_penalty, min_p, frequency_penalty, repetition_penalty, logit_bias y seed.
- No se documentan capacidades de audio ni de agentes multi-paso autonomos en la informacion disponible.

## Casos de uso

- Asistente de conversacion local en placa RK3588: el modelo gestiona dialogos multi-turno con streaming a 38,2 tokens/s, adecuado para interfaces de voz o chat embebidas donde no hay conectividad a la nube.
- Descripcion y consulta de imagenes en el borde: con 277 ms por imagen en la NPU, se puede usar en camaras industriales o domoticas para etiquetar escenas, leer paneles o responder preguntas sobre fotogramas sin enviar datos a servidores externos.
- Automatizacion con tool calling: el soporte de function calling en estilo OpenAI permite integrar el modelo en flujos que consultan APIs locales (temperatura, estado de sensores, bases de datos) desde una placa embebida.
- Prototipado de agentes de borde: el modo thinking y el multi-turno permiten construir asistentes que razonan sobre el contexto de una tarea antes de responder, con la ventaja de ejecutarse integramente en la NPU.
- Clasificacion y extraccion de informacion en dispositivos sin red: tareas de resumen, extraccion de campos o preguntas y respuestas sobre documentos cortos en chino o ingles, con requisitos de memoria de unos 2,5 GB.
- Evaluacion y benchmarking de stacks NPU: al comparar sus metricas publicadas (perplexity +0,23% frente a float32, MMLU 43,2%) con rkllm, sirve como referencia para medir el rendimiento de RCDL frente a otras soluciones en la misma placa.
- Educacion e investigacion en inferencia cuantizada: el modelo demuestra una pipeline completa de cuantizacion int8 con decodificacion especulativa y encoder de vision en NPU, util como caso de estudio reproducible.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en RK3588S (kernel BSP 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, gobernador `performance`):

| Metrica | rcdl-qwen3.5 | rkllm 1.3.1 (W8A8) | float32 (referencia) |
|---|---|---|---|
| Velocidad de respuesta (especulativa) | 38,2 tokens/s (35,6 con gobernador por defecto) | 23,4 tokens/s | no disponible |
| Velocidad de respuesta (token a token) | 28,6 tokens/s | no disponible | no disponible |
| Velocidad de prompt (512 tokens) | 510 tokens/s | no disponible | no disponible |
| Perplexity WikiText-2 | 15,263 (+0,23%) | +2,94% | 15,228 |
| MMLU (500 preguntas, 0-shot) | 43,2% | 39,0% | 43,4% |
| C-Eval (500 preguntas, 0-shot) | 50,6% | 47,6% | 51,6% |
| Concordancia next-token | 97,6% | no disponible | — |
| Encoder de vision (coseno medio vs float32) | 0,9995-0,9997 | no disponible | — |
| Latencia por imagen | 277 ms NPU / ~25 ms CPU | no disponible | — |

La perplexity se midio sobre 32 ventanas de 512 tokens (8.160 objetivos). En una placa RK3588 (kernel 6.1.141) los resultados son identicos bit a bit.

## Requisitos de hardware

- Placa Rockchip RK3588 o RK3588S con driver NPU RKNPU 0.9.x de un kernel BSP de Rockchip.
- Memoria libre: aproximadamente 2,5 GB.
- Permisos: el usuario debe pertenecer a los grupos `video` y `render`.
- El modelo cabe en hardware de borde con NPU; no requiere GPU de escritorio ni A100/H100.
- Despliegue mediante la biblioteca RCDL 0.10.0 o superior (C++17/Python), que accede directamente al driver rknpu sin necesitar librknnrt, rkllm ni rknn-toolkit2.
- Tiempo de carga: aproximadamente 7 s.
- Rendimiento medido: 38,2 tokens/s especulativo y 510 tokens/s de prompt a 1 GHz de NPU.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RK3588 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-qwen3.5 (ruisv) | 0,8B | no disponible | 38,2 tok/s, perplexity +0,23%, MMLU 43,2% | Apache-2.0 | Hugging Face, stack RCDL |
| Qwen3.5-0.8B (original) | 0,8B | no disponible | no ejecuta en NPU sin conversion | Apache-2.0 | Hugging Face, transformers |
| rkllm 1.3.1 (W8A8) | no disponible | no disponible | 23,4 tok/s, perplexity +2,94%, MMLU 39,0% | no disponible | stack Rockchip |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se documenta soporte de otros idiomas.
- La longitud de contexto no esta indicada en la informacion disponible.
- El modelo es de 0,8B parametros: el MMLU de 43,2% indica un conocimiento factual limitado y un riesgo apreciable de alucinacion en tareas que requieran conocimiento enciclopedico.
- Requiere RCDL 0.10.0 o superior; versiones anteriores fallan con tokenizers 1.0.
- Depende de un kernel BSP de Rockchip con driver RKNPU 0.9.x y de permisos en los grupos `video` y `render`; no funciona en placas con otros kernels o drivers.
- El modo thinking consume tokens adicionales antes de la respuesta, lo que reduce la velocidad efectiva percibida.
- No se han publicado detalles sobre sesgos del modelo base ni sobre datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias del stack RCDL y del firmware NPU deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion del stack NPU: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Guia de modelos de lenguaje: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md
