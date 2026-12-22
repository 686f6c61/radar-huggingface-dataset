# steviel/PowerRL-Qwen3-4B-Polaris-rej512-ckpt-500

## Resumen

PowerRL-Qwen3-4B-Polaris-rej512-ckpt-500 es un ajuste fino por refuerzo del modelo Qwen/Qwen3-4B-Thinking-2507, publicado por el usuario steviel en Hugging Face. El entrenamiento aplica PowerRL, una tecnica de RL con utilidad de potencia en la cola (tail power-utility) disenada para hacer controlable el esfuerzo de razonamiento del modelo: el usuario elige, mediante el prompt de sistema, cuanto debe pensar el modelo antes de responder.

El modelo se entrena sobre Polaris-53K (53.291 problemas matematicos), cada uno emparejado con cinco niveles de esfuerzo de razonamiento (b0 a b0.8), con prompts de sistema del sistema ORBIT. El resultado es un modelo de 4.022 millones de parametros que sacrifica precision a cambio de una reduccion muy marcada de tokens de razonamiento cuando se le pide, y que mantiene el rendimiento del modelo base cuando se le permite pensar sin restricciones.

Es relevante porque aborda un problema practico de los modelos de razonamiento: el coste computacional y de latencia de las cadenas de pensamiento largas. Este checkpoint corresponde al paso 500 de una ejecucion de 600 pasos y se distribuye en BF16 con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa un limite de respuesta de 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Thinking-2507 y anade un ajuste fino por aprendizaje por refuerzo. El objetivo de PowerRL es una utilidad de potencia en la cola con r = 0,5, baseline leave-one-out, recompensa lineal por longitud hasta 32.768 tokens, ratio PPO frente a los log-probs del sampler y centrado de puntuaciones (top-32).

Cada paso muestrea 8 respuestas para cada uno de 512 pares (problema, nivel), descarta los pares cuyas 8 respuestas son todas correctas o todas incorrectas y entrena con un maximo de 256 de los restantes en un paso de optimizador. La tasa de aprendizaje es 1e-6 y el limite de respuesta es de 32.768 tokens. El conjunto de datos es Polaris-53K con cinco niveles de esfuerzo, usando los prompts de sistema de ORBIT. El checkpoint publicado corresponde al paso 500 de una ejecucion de 600 pasos, con pesos fusionados completos en BF16.

## Capacidades

- Generacion de texto y razonamiento matematico en modo de cadena de pensamiento, con etiquetas think.
- Control explicito del esfuerzo de razonamiento mediante el prompt de sistema, con cinco niveles (b0, b0.2, b0.4, b0.6 y b0.8) que van de razonamiento exhaustivo a respuesta directa y concisa.
- Resolucion de problemas matematicos de competicion (AIME 2024 y AIME 2025 evaluados en la model card).
- Salida de respuesta final en formato `\boxed{}` cuando se le indica en el turno de usuario.
- Capacidad conversacional (tag conversational en el Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico con presupuesto controlado: el modelo permite fijar el nivel de esfuerzo con el prompt de sistema, de modo que en produccion se puede elegir b0.8 para consultas simples y b0 para problemas complejos, ajustando latencia y coste por consulta.
- Sistemas de tutoria o resolucion de problemas paso a paso: con el nivel b0.4 o b0.2 el modelo produce explicaciones detalladas sin agotar el presupuesto de tokens, adecuado para entornos interactivos donde el usuario espera una respuesta razonada.
- Evaluacion de tecnicas de RL para razonamiento: el checkpoint sirve como referencia reproducible para investigadores que comparan metodos de control de esfuerzo de razonamiento sobre Qwen3-4B.
- Clasificacion y resolucion de problemas en pipelines batch: al poder reducir la longitud media de respuesta a unos 6.000-8.000 tokens con b0.8, el modelo resulta viable en entornos con limite de contexto o de coste por peticion.
- Generacion de soluciones verificables: la salida en `\boxed{}` facilita la extraccion automatica de la respuesta final para evaluacion o correccion automatica en plataformas educativas.
- Prototipado en investigacion academica: al ser un modelo de 4.000 millones de parametros con licencia Apache 2.0, se puede desplegar en una unica GPU para experimentos de razonamiento con refuerzo.

## Benchmarks y rendimiento

Resultados de validacion durante el entrenamiento del checkpoint publicado (paso 500; 8 muestras por pregunta, 240 por celda, temperatura 0,6, top-p 0,95, limite de 32.768 tokens; una respuesta que alcanza el limite cuenta como incorrecta). El error de muestreo es de aproximadamente 2 puntos:

| Nivel | AIME 2024 | AIME 2025 |
|---|---|---|
| b0 | 80,0% a 14,5k tokens | 78,3% a 15,4k tokens |
| b0.2 | 82,1% a 13,1k tokens | 74,6% a 14,8k tokens |
| b0.4 | 80,0% a 11,8k tokens | 76,2% a 13,2k tokens |
| b0.6 | 75,0% a 7,8k tokens | 63,3% a 8,2k tokens |
| b0.8 | 67,9% a 6,3k tokens | 61,3% a 6,6k tokens |

El ultimo checkpoint de la misma ejecucion (paso 600, no incluido en este repositorio) se evaluo con 256 muestras por pregunta (7.680 por celda) y los ajustes de muestreo del articulo ORBIT (temperatura 0,6, top-p 0,95, top-k 20, limite de 49.152 tokens):

| Nivel | AIME 2024 | AIME 2025 |
|---|---|---|
| b0 | 82,0% a 13,2k tokens | 76,4% a 14,7k tokens |
| b0.2 | 81,0% a 11,8k tokens | 75,6% a 13,4k tokens |
| b0.4 | 79,0% a 10,1k tokens | 73,0% a 11,8k tokens |
| b0.6 | 70,1% a 6,2k tokens | 61,0% a 6,6k tokens |
| b0.8 | 64,2% a 4,6k tokens | 55,5% a 4,9k tokens |

El modelo base bajo el protocolo de entrenamiento (paso 0 de la ejecucion, 240 muestras por celda) obtiene AIME 2024 74,6-80,4% a 15,8k-20,0k tokens y AIME 2025 72,5-75,0% a 17,5k-21,9k tokens en los cinco prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en BF16 para los 4.022 millones de parametros, mas la memoria de la cache KV, que crece con la longitud de la cadena de pensamiento (hasta 32.768 tokens en el entrenamiento).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con cadenas de pensamiento largas; RTX 4090 (24 GB) o A6000 para despliegues individuales.
- Cabida en GPU de consumo: si, en RTX 4090 o RTX 3090 en BF16; en GPUs de 12-16 GB es necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag en el Hub) y endpoints compatibles; llama.cpp, Ollama y vLLM no estan declarados en la informacion disponible.
- Latencia y throughput: no disponibles de forma directa; la model card reporta la longitud media de respuesta por nivel (de 6,3k a 15,4k tokens en el paso 500), lo que permite estimar el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AIME 2024/2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PowerRL-Qwen3-4B-Polaris-rej512-ckpt-500 | 4.022 M | no disponible (limite de respuesta de 32.768 tokens) | 80,0% / 78,3% (b0); 67,9% / 61,3% (b0.8) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (modelo base) | 4.022 M (derivado) | no disponible | 74,6-80,4% / 72,5-75,0% | Apache 2.0 | Hugging Face |
| PowerRL paso 600 (misma ejecucion) | 4.022 M | no disponible | 82,0% / 76,4% (b0); 64,2% / 55,5% (b0.8) | Apache 2.0 | No en este repositorio |

## Limitaciones y advertencias

- El checkpoint corresponde al paso 500 de una ejecucion de 600 pasos; no es el modelo final y la model card indica que el paso 600 se evaluo con un protocolo distinto y mejores resultados en algunos niveles.
- La evaluacion se limita a AIME 2024 y AIME 2025 en dominio matematico; no hay datos de rendimiento en codigo, conocimiento general u otras tareas.
- Los niveles de esfuerzo bajos (b0.6 y b0.8) degradan la precision de forma notable (hasta 67,9% y 61,3% en AIME 2025 en el paso 500), por lo que no son adecuados para problemas que exijan maxima exactitud.
- El error de muestreo de la evaluacion del paso 500 es de unos 2 puntos, lo que impide extraer conclusiones finas sobre diferencias pequenas entre niveles.
- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera del dominio matematico.
- Riesgo de alucinacion en problemas fuera del dominio de entrenamiento (matematicas) no cuantificado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no hay informacion sobre restricciones adicionales del modelo base.
- El rendimiento con prompts de sistema distintos a los cinco niveles documentados no ha sido evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/steviel/PowerRL-Qwen3-4B-Polaris-rej512-ckpt-500
- Repositorio de PowerRL: https://github.com/xuecheng02/PowerRL
- Articulo ORBIT (referenciado en la model card): arXiv 2601.08310
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
