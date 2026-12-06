# ParadiseYu/TFRT-Qwen3-8B-Math-a0.5

## Resumen

TFRT-Qwen3-8B-Math-a0.5 es un ajuste fino del modelo Qwen3-8B desarrollado por el usuario ParadiseYu, publicado en Hugging Face. Se trata de un experimento de transferencia de capacidades de razonamiento matematico sin entrenamiento adicional (la tecnica que el autor denomina TFRT, siglas de *training-free reasoning transfer*), que importa el comportamiento de un modelo Qwen3-4B entrenado con RL para matematicas (checkpoint paso 500) hacia el modelo mayor de 8B. El resultado es un checkpoint de 8.190.735.360 parametros que conserva la arquitectura original de Qwen3-8B pero incorpora una actualizacion de pesos compilada.

El modelo forma parte de un barrido de valores alpha (0.1, 0.2, 0.25, 0.3, 0.35, 0.4 y 0.5), donde alpha controla la intensidad de la transferencia. Segun la model card, todos los checkpoints de este barrido comparten una unica actualizacion de pesos compilada (gradW), calculada el 5 de diciembre de 2026 a partir de rollouts, de modo que la unica diferencia entre ellos es el valor de alpha. El checkpoint con alpha = 0.2 procede de un calculo de gradW anterior y por tanto no es estrictamente comparable.

La relevancia del modelo es fundamentalmente experimental: demuestra una via para inyectar capacidades de razonamiento matematico en un modelo base sin reentrenar, lo que reduce costes de computo. No obstante, se trata de una publicacion con cero descargas y cero likes en el momento de redactar esta ficha, sin licencia declarada ni idiomas especificados, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Tamano del repositorio | 16.4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B, un transformer denso de aproximadamente 8.200 millones de parametros. La innovacion de este checkpoint no reside en la arquitectura, sino en el procedimiento de transferencia: el autor ha calculado una actualizacion de pesos compilada (gradW) a partir de rollouts de un modelo Qwen3-4B entrenado con RL para matematicas (checkpoint paso 500) y la ha aplicado sobre Qwen3-8B con un factor de escala alpha = 0.5. Segun la model card, este proceso es *training-free*, es decir, no requiere un ciclo de entrenamiento supervisado ni RL adicional sobre el modelo de 8B.

El protocolo de evaluacion declarado es: modo no-thinking, temperatura T = 1, top-p = 1, max_tokens = 39936 y promedio sobre 32 muestras (avg@32) en los conjuntos AIME24, AIME25, HMMT25 Feb y HMMT25 Nov. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a Qwen3-8B y no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento matematico, presumiblemente reforzado por la transferencia desde el modelo Qwen3-4B entrenado con RL para matematicas, aunque no se aportan resultados cuantitativos en la informacion disponible.
- Modo no-thinking como protocolo de evaluacion declarado; se desconoce si conserva el modo thinking original de Qwen3.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (Qwen3-8B lo soporta, pero no se confirma en este checkpoint).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre transferencia de capacidades: el modelo sirve como caso de estudio para validar si una actualizacion de pesos compilada desde un modelo menor entrenado con RL puede mejorar el rendimiento matematico de un modelo mayor sin reentrenamiento. Es adecuado porque el autor publica todo el barrido de alpha para comparar.
- Experimentos de ablation sobre el parametro alpha: al existir checkpoints con alpha 0.1, 0.2, 0.25, 0.3, 0.35, 0.4 y 0.5 construidos sobre el mismo gradW, permite aislar el efecto de la intensidad de transferencia en tareas de matematica.
- Evaluacion comparativa en benchmarks de competicion (AIME24, AIME25, HMMT25): el protocolo declarado (avg@32, T = 1, top-p = 1) permite reproducir las mediciones del autor y contrastarlas con Qwen3-8B original.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: el modelo puede emplearse para producir cadenas de razonamiento en problemas de competicion, aunque sin garantias de produccion por la falta de licencia.
- Reproduccion de pipelines de RL ligero: util para equipos que quieran replicar el metodo TFRT con otros pares de modelos (por ejemplo, transferir de 4B a 14B) y medir la ganancia.
- Docencia y formacion en tecnicas de ajuste eficiente: sirve como ejemplo didactico de transferencia de pesos sin entrenamiento y de diseno de barridos de hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el protocolo de evaluacion (avg@32 en AIME24, AIME25, HMMT25 Feb y HMMT25 Nov) pero no incluye los valores numericos obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16.4 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de VRAM; a 4 bits: alrededor de 5-6 GB, aunque no se confirman cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para precision completa; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion, y en RTX 3090 con cuantizacion agresiva; en precision completa requiere al menos 24 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan archivos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TFRT-Qwen3-8B-Math-a0.5 | 8.190 M | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental de transferencia sin entrenamiento |
| Qwen/Qwen3-8B | ~8.200 M | no disponible en esta ficha | Apache 2.0 (segun Qwen3) | Hugging Face, ampliamente usado | Modelo base original, sin transferencia matematica |
| Qwen3-4B math RL (paso 500) | ~4.000 M | no disponible | no disponible | Referenciado en la model card | Fuente de la transferencia; menor tamano |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la informacion disponible, lo que impide determinar si el uso comercial esta permitido. No debe usarse en produccion sin aclarar este punto.
- Idiomas no especificados: se desconoce si conserva el multilingue de Qwen3-8B o si la transferencia lo ha degradado.
- Sin resultados de benchmarks publicados: no hay evidencia numerica de que la transferencia mejore el rendimiento matematico frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el ajuste matematico no elimina la posibilidad de generar pasos erroneos con apariencia de correccion.
- Repositorio con cero descargas y cero likes: no hay validacion externa de la comunidad sobre la calidad del checkpoint.
- Metodologia experimental: el checkpoint alpha = 0.2 del barrido procede de un gradW distinto, por lo que las comparaciones entre alphas no son homogeneas en ese punto.
- Contexto y cuantizaciones no documentados: dificulta planificar el despliegue.
- Etiquetas think: la model card menciona el protocolo no-thinking; se desconoce si el modo thinking original de Qwen3 sigue operativo tras la transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math-a0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint con alpha = 0.2 (mencionado en la model card): https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math
