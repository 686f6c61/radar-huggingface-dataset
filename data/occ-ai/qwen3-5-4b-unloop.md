# occ-ai/Qwen3.5-4B-Unloop

## Resumen

Qwen3.5-4B-Unloop es un ajuste fino de OCC AI sobre Qwen3.5-4B, un modelo multimodal (imagen-texto a texto) con capacidad de razonamiento. Su objetivo es resolver un problema concreto y frecuente en modelos de razonamiento: los bucles (loops) y la ineficiencia en la fase de pensamiento, que desperdician tokens y pueden agotar la ventana de salida sin llegar a una respuesta. Para ello, el equipo de OCC AI desarrolló LoopScore, una métrica que detecta frases repetidas y marca el punto donde comienza el bucle, y entrenó el modelo con DPO para que prefiera continuaciones que avancen hacia la respuesta.

Los resultados publicados por el autor son notables: sobre 6.000 prompts reales seleccionados por provocar bucles, el modelo reduce las respuestas con bucles un 43,9% y las que alcanzan el límite de tokens un 26,7%. En siete benchmarks usa de media un 12,2% menos de tokens de salida con puntuaciones casi idénticas al modelo base (71,9 frente a 70,9). Además, funciona sin necesidad de presence penalty y es menos sensible a los parámetros de muestreo.

Es relevante ahora porque el razonamiento eficiente es una de las líneas de trabajo más activas en modelos pequeños de código abierto: reducir tokens de salida reduce coste de inferencia y latencia sin sacrificar calidad. Forma parte de una familia de modelos Unloop en tamaños 0.8B, 2B, 4B y 9B, todos con versión GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal imagen-texto a texto |
| Parametros totales | 4.659.865.088 (dato real de safetensors, ~4,66B) |
| Parametros activos | no disponible (no hay indicación de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos del repo); GGUF disponible en versión aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo Qwen3.5-4B-Unloop-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 con pipeline image-text-to-text y modo de razonamiento (thinking). OCC AI no publica cambios de arquitectura, por lo que cabe asumir la del modelo base: transformer denso con soporte de entrada de imagen y texto, y modo de pensamiento activable.

El entrenamiento se centra en el alineamiento anti-bucles. Primero, el equipo desarrolló LoopScore, una métrica que cuenta frases repetidas dentro de una respuesta —incluidas las que reaparecen con texto intercalado, no solo repeticiones consecutivas— y marca el punto exacto donde comienza el bucle. A partir de esa marca, truncaron las respuestas problemáticas y construyeron pares de preferencia: la continuación que avanza hacia la respuesta frente a la que se repite. Sobre esos datos aplicaron Direct Preference Optimization (DPO), sin indicación de uso previo de RLHF. La evaluación se realizó en BF16 con thinking activado, usando los ajustes de muestreo recomendados por cada modelo.

## Capacidades

- Generacion de texto conversacional con razonamiento (modo thinking), heredada de Qwen3.5-4B.
- Comprension multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento eficiente en tokens: reduce un 12,2% los tokens de salida sin perdida de calidad en benchmarks.
- Resistencia a bucles: mantiene respuestas coherentes en prompts que provocan repeticion, sin depender de presence penalty.
- Menor sensibilidad a los parametros de muestreo que el modelo base, lo que facilita el despliegue.
- No hay informacion explicita sobre tool calling, function calling, agentes, audio ni idiomas soportados.

## Casos de uso

- Chatbots de razonamiento en produccion: el modo thinking consume muchos tokens; reducir un 12,2% la salida abarata directamente el coste por conversacion en despliegues de alto volumen.
- Sistemas con limite de tokens de salida ajustado: al reducir un 26,7% las respuestas que agotan el presupuesto de tokens, es adecuado para APIs o pipelines donde una respuesta truncada es un fallo funcional.
- Despliegue sin post-procesado anti-repeticion: funciona sin presence penalty, eliminando la necesidad de ajustar heuristicas de repeticion que a menudo degradan la calidad del texto.
- Aplicaciones con prompts adversarios o largos: la evaluacion usa 6.000 prompts reales de Antidoom-mix elegidos por provocar bucles, un escenario tipico en agentes con contexto complejo.
- Ajuste de parametros de muestreo simplificado: al ser menos sensible a temperature y top-p, es util en servicios donde no se puede afinar el muestreo por caso de uso.
- Vision-language en dispositivos o servicios ligeros: con ~4,7B de parametros y version GGUF, cabe en GPUs de consumo para tareas de descripcion de imagenes y preguntas visuales.

## Benchmarks y rendimiento

Evaluacion anti-bucles sobre 6.000 prompts de Antidoom-mix (LiquidAI), maximo 8.192 tokens por respuesta, ambos modelos en BF16 con thinking activado:

| Metrica | Base (Qwen3.5-4B) | Unloop | Reduccion relativa |
|---|---|---|---|
| Respuestas con bucle (LoopScore) | 4,78% | no disponible (tabla truncada en la model card) | -43,9% |
| Respuestas con bucle (detector find_inner_repetition de Antidoom) | 0,38% | no disponible | no disponible |
| Respuestas que alcanzan el limite de tokens | no disponible | no disponible | -26,7% |
| Tokens de salida en 7 benchmarks | no disponible | -12,2% de media | -12,2% |
| Puntuacion media en 7 benchmarks | 70,9 | 71,9 | +1,0 |

Nota: la model card contenia una tabla HTML incompleta; los valores absolutos de Unloop en algunas filas no estaban disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~9,3 GB solo de pesos (tamano del repo), mas overhead de KV cache; en la practica una GPU de 12-16 GB es adecuada.
- Con GGUF cuantizado (Q4/Q8, cuantizaciones concretas no disponibles), el modelo puede funcionar en GPUs de consumo tipo RTX 3060/4060 (8-12 GB) o incluso parcialmente en CPU, aunque no se publican requisitos exactos.
- GPUs recomendadas: RTX 4090 o A100 para BF16 con contexto largo; no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama para la version GGUF; compatibilidad con vLLM o TGI no confirmada en la model card.
- Latencia y throughput: no disponibles explicitamente; la reduccion del 12,2% en tokens de salida se traduce directamente en menor latencia de fin de generacion respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Multimodal | Licencia | Diferenciador |
|---|---|---|---|---|
| Qwen3.5-4B-Unloop | 4,66B | Si (imagen+texto) | Apache 2.0 | Entrenado con DPO anti-bucles; -12,2% tokens de salida |
| Qwen3.5-4B (base) | ~4,7B | Si | Apache 2.0 | Modelo original; mayor tasa de bucles (4,78% LoopScore) |
| Qwen3.5-2B-Unloop | ~2B | Si | Apache 2.0 | Version mas ligera de la misma familia anti-bucles |
| Qwen3.5-9B-Unloop | ~9B | Si | Apache 2.0 | Version mayor de la familia, mayor capacidad a costa de VRAM |

## Limitaciones y advertencias

- La evaluacion de benchmarks proviene del propio autor (OCC AI); no hay verificacion independiente de las cifras de reduccion de bucles.
- La comparativa de bucles se realizo con ajustes de muestreo distintos para cada modelo (los recomendados por cada uno), lo que puede sesgar la comparacion.
- Idiomas soportados y longitud de contexto no estan documentados en la model card.
- No hay informacion sobre tool calling, agentes ni uso en frameworks de agentes.
- El proyecto es muy reciente (creado en noviembre de 2026) con solo 159 descargas y 5 likes, por lo que tiene poca trazabilidad comunitaria y posible presencia de errores sin reportar.
- El riesgo de alucinacion es el inherente al modelo base Qwen3.5-4B; el fine-tune no aborda ese aspecto, solo la eficiencia del razonamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Enlaces

- Model card: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop
- Version GGUF: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop-GGUF
- Coleccion Qwen3.5-Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GitHub de OCC AI: https://github.com/optimal-cognitive-core
- Dataset de evaluacion Antidoom-mix: https://huggingface.co/datasets/LiquidAI/antidoom-mix-v1.0
- Repositorio Antidoom (detector): https://github.com/Liquid4All/antidoom
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop/blob/main/LICENSE
