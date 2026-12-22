# xiiiiiihuiiiii/SLT-Qwen3-4B-GSM8K-Aug-NL

## Resumen

SLT-Qwen3-4B-GSM8K-Aug-NL es un checkpoint de pesos publicado por el usuario xiiiiiihuiiiii que implementa Selective Latent Thinking (SLT), una tecnica de compresion de cadenas de razonamiento presentada en el articulo "Selective Latent Thinking: Adaptive Compression of LLM Reasoning Chains" (ICLR 2027). El modelo parte de Qwen/Qwen3-4B y se ha entrenado con RL sobre el conjunto GSM8k-Aug-NL.

La innovacion principal es que SLT redacta los siguientes tokens de razonamiento con un decodificador de caracteristicas pequeno, conserva el prefijo mas largo que una puerta de confianza considera fiable y lo pliega en un unico vector latente; cuando nada se considera fiable, el siguiente token se emite de forma convencional. El resultado es una reduccion notable de la longitud de razonamiento manteniendo la precision en tareas aritmeticas.

El repositorio ocupa 10,7 GB e incluye el modelo objetivo (pesos completos y tokenizador), el modelo borrador (decodificador de caracteristicas y la puerta de confianza) y el compresor latente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B) con modulo SLT de razonamiento latente |
| Parametros totales | 4B (modelo base Qwen3-4B); parametros adicionales del borrador y compresor no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (target_model y draft_model) y compress_model.pt (PyTorch) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B, un transformer denso de 4.000 millones de parametros. Sobre esa base se anade el mecanismo SLT, que consta de tres componentes: un decodificador de caracteristicas (draft_model) que propone los siguientes tokens de razonamiento, una puerta de confianza (confidence_head_new.safetensors) que decide que prefijo se acepta, y un compresor latente (compress_model.pt) que pliega el prefijo aceptado en un vector latente unico. Cuando la puerta no confia en ningun prefijo, el modelo emite el siguiente token de forma estandar.

El entrenamiento indicado en la model card es SLT-RL sobre el dataset GSM8k-Aug-NL, partiendo de Qwen3-4B. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF fuera del propio SLT-RL.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos (GSM8K, GSM-Hard, SVAMP, MultiArith).
- Compresion adaptativa de cadenas de razonamiento mediante vectores latentes, con emision convencional cuando la puerta de confianza no acepta prefijos.
- Razonamiento con etiquetas think heredado de la base Qwen3-4B.
- Generacion de codigo y matematicas (capacidades de la base Qwen3-4B, no verificadas especificamente en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en compresion de razonamiento: el checkpoint sirve para reproducir los resultados del articulo SLT sobre Qwen3-4B y comparar precision frente a longitud de cadena en GSM8K, GSM-Hard, SVAMP y MultiArith.
- Sistemas de resolucion de problemas aritmeticos con presupuesto de tokens ajustado: la compresion latente reduce la longitud media de razonamiento (38,36 tokens en GSM8K, 14,75 en SVAMP) manteniendo precision alta, lo que abarata la inferencia en produccion.
- Integracion en pipelines de evaluacion con vLLM o llama.cpp: al estar en formato safetensors y ser compatible con transformers, puede cargarse en servidores de inferencia estandar, aunque requiere el codigo del repositorio SLT para activar el modulo de compresion.
- Fine-tuning posterior sobre dominios especificos: al partir de Qwen3-4B con licencia Apache 2.0, es posible adaptarlo a tareas de matematicas o razonamiento estructurado en entornos comerciales.
- Investigacion sobre mecanismos de confianza y gating: la puerta de confianza (confidence_head_new.safetensors) permite estudiar umbrales de aceptacion y su impacto en precision y latencia.
- Prototipado de asistentes de resolucion de problemas en entornos con GPU consumer: el tamano de 4B permite desplegarlo en tarjetas de gama alta de consumo, aunque el modulo SLT anade componentes adicionales.

## Benchmarks y rendimiento

Resultados del articulo (umbral de puerta 0.0), expresados como precision (%) / longitud de razonamiento:

| Benchmark | Precision (%) | Longitud de razonamiento |
|---|---|---|
| GSM8K | 75,28 | 38,36 |
| GSM-Hard | 35,10 | 63,90 |
| SVAMP | 81,10 | 14,75 |
| MultiArith | 99,44 | 15,70 |

No se han publicado en la informacion disponible resultados comparativos frente a Qwen3-4B sin SLT ni frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 10,7 GB e incluye pesos completos en safetensors, borrador y compresor. Para el modelo base de 4B en fp16 se estiman en torno a 8-10 GB de VRAM, mas el espacio de los componentes SLT.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en A100, H100, RTX 4090 y RTX 3090.
- Cabe en GPU consumer: previsiblemente si en RTX 4090/3090 en fp16 o cuantizado, aunque no se confirma en la documentacion.
- Opciones de despliegue: transformers (libreria indicada en la model card); el script de evaluacion del repositorio SLT usa GPUS=0 y MAXN=5. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-Qwen3-4B-GSM8K-Aug-NL | 4B | no disponible | SLT (compresion latente) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | CoT estandar | Apache 2.0 | Hugging Face |
| Otros SLT-Qwen3-4B (variantes del autor) | 4B | no disponible | SLT | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a Qwen3-4B base ni frente a otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta especializado en GSM8k-Aug-NL; su rendimiento en otras tareas no esta documentado.
- La precision en GSM-Hard es baja (35,10 %), lo que indica dificultades en problemas aritmeticos complejos.
- La longitud de contexto y los idiomas soportados no se especifican; no se recomienda asumir capacidades multilingues sin verificacion.
- Requiere el codigo del repositorio SLT para activar el modulo de compresion; no es un modelo transformers estandar de uso directo.
- Riesgo de alucinacion inherente a modelos de 4B en tareas de razonamiento; no se han publicado evaluaciones de sesgo.
- El repositorio incluye un archivo compress_model.pt en formato PyTorch, lo que puede requerir dependencias adicionales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xiiiiiihuiiiii/SLT-Qwen3-4B-GSM8K-Aug-NL
- Paper: https://arxiv.org/abs/2605.25745
- Codigo: https://github.com/hunshi34/SLT
- Project page: https://hunshi34.github.io/SLT/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
