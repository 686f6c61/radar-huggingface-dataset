# zgcagi/Recurloop-766M

## Resumen

Recurloop-766M es un modelo de lenguaje base de 766 millones de parametros desarrollado por zgcagi (grupo asociado al paper "Recurloop Transformer: Superposition Across Depth and Tokens", arXiv:2612.03907). Pertenece a la familia Recurloop, una arquitectura de transformer con nucleo compartido que se reutiliza en varias iteraciones de profundidad y que ademas propaga el estado oculto de una posicion de token a la siguiente como retroalimentacion entre tokens.

El modelo se ha entrenado sobre 80.000 millones de tokens con una longitud de contexto de 8.192 tokens y se distribuye como checkpoint base (sin ajuste por instrucciones) en formato safetensors con parametros en FP32. Su relevancia radica en que propone una alternativa a los transformers apilados convencionales: segun el paper, la variante Recurloop-1.3B de la misma familia obtiene una media de 55,65% en diez tareas frente al 53,60% de Qwen3.5-2B-Base, y en un experimento a 400M alcanza la misma perdida de validacion que la linea base con un 41,8% de los FLOPs de entrenamiento.

Es un modelo pequeno, orientado a investigacion en arquitecturas eficientes y a experimentacion con decodificacion en multiples pasadas, no a despliegues de produccion de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con nucleo compartido (looped transformer) y retroalimentacion de estado entre tokens; backbone de dos flujos con Dynamic Hyper-Connections |
| Parametros totales | 766.706.024 (metadatos del Hub); 765.657.448 parametros unicos segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en safetensors con parametros FP32 originales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

Recurloop reutiliza un unico nucleo Transformer que se repite verticalmente en varias iteraciones de profundidad para refinar la representacion de cada token. Ademas, el estado oculto resultante de una posicion se pasa como retroalimentacion a la posicion siguiente. El backbone tiene dos flujos: uno parte solo del embedding del token y el otro anade retroalimentacion con compuerta del estado previo; las Dynamic Hyper-Connections mezclan ambos flujos durante las iteraciones del nucleo.

El entrenamiento se realiza en paralelo sobre todas las posiciones: la primera pasada usa retroalimentacion nula y las pasadas siguientes reciben el estado de la pasada anterior en la posicion t-1. En el ejemplo de tres pasadas, las pasadas 2 y 3 contribuyen a la perdida de siguiente token, mientras que la pasada 1 aprende a traves de la retroalimentacion que suministra a la pasada 2. Los datos provienen de una mezcla curada del corpus ZGCM-1 (dataset ZGCM-Recurloop-Data), con 80.000 millones de tokens de entrenamiento. No se indica en la informacion disponible si hubo RLHF, DPO u otro ajuste posterior.

En decodificacion se describen dos modos: decodificacion cacheada de una sola pasada (se ejecutan una o mas pasadas sobre el prompt, se conserva el KV cache de la ultima pasada y cada token nuevo requiere una pasada) y decodificacion de prefijo completo con Parallel KV (cada token generado ejecuta las K pasadas, cada una con su propio KV cache). Los resultados principales del paper usan K=2 y ocho iteraciones del nucleo compartido por pasada.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado por instrucciones).
- Razonamiento y conocimiento general medido en tareas como CORE22 y Extended46.
- Matematicas: evaluado en GSM8K (52,01) y MATH-500 (29,60).
- Generacion de codigo: evaluado en HumanEval+ (31,71) y MBPP+ (41,80).
- Contexto de 8.192 tokens para entradas y generacion.
- Decodificacion en multiples pasadas con KV cache por pasada (Parallel KV) y modo de una sola pasada cacheada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en arquitecturas eficientes: el modelo sirve para reproducir y extender el Recurloop Transformer, comparando el coste en FLOPs y la perdida de validacion frente a transformers apilados de tamano similar.
- Experimentacion con decodificacion en multiples pasadas: permite medir el compromiso entre numero de pasadas K, coste de prefill y calidad de generacion usando Parallel KV o decodificacion cacheada de una pasada.
- Fine-tuning de modelos pequenos: con 766M parametros y checkpoint base en FP32, es adecuado para ajuste supervisado en tareas concretas (clasificacion, extraccion, resumen) en una sola GPU.
- Evaluacion de retroalimentacion entre tokens: util para estudiar como la propagacion del estado oculto entre posiciones afecta a tareas de copia, seguimiento de contexto largo y consistencia.
- Generacion de codigo y matematicas en entornos de investigacion: los resultados en HumanEval+, MBPP+, GSM8K y MATH-500 permiten usarlo como linea base en estudios comparativos, no como asistente de produccion.
- Docencia y prototipado de arquitecturas looped: su tamano reducido y su codigo de inferencia publico facilitan demostrar el funcionamiento interno de un transformer con nucleo compartido.
- Benchmarking de motores de inferencia: el backend "fast" y los dos modos de decodificacion lo convierten en un caso de prueba para medir latencia y throughput con KV cache multiple.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint Recurloop-766M (decodificacion greedy en BF16, dos pasadas con Parallel KV y ocho iteraciones del nucleo por pasada):

| Metrica | Valor |
|---|---:|
| Validation CE (↓) | 1,43 |
| QA BPB (↓) | 0,97 |
| CORE22 (↑) | 31,86 |
| Extended46 (↑) | 24,62 |
| GSM8K | 52,01 |
| MATH-500 | 29,60 |
| HumanEval+ | 31,71 |
| MBPP+ | 41,80 |

Datos comparativos de la familia citados en la model card: Recurloop-1.3B promedia 55,65% en diez tareas frente a 53,60% de Qwen3.5-2B-Base; en un experimento a 400M sobre un dataset fijo de 84.000 millones de tokens, Recurloop alcanza la perdida de validacion final de la linea base looped con el 41,8% de sus FLOPs de entrenamiento. No se publican resultados comparativos especificos para el checkpoint de 766M frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 3,1 GB solo de pesos, mas KV cache; en BF16/FP16, unos 1,5-1,6 GB de pesos.
- El checkpoint se distribuye en FP32; para reducir memoria habria que convertir a BF16/FP16 o cuantizar, aunque no se documentan formatos de cuantizacion soportados.
- Cabe en GPU de consumo: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutarlo en BF16; en FP32 se recomienda al menos 8-12 GB.
- GPU de datacenter (A100, H100) no son necesarias para inferencia, pero pueden usarse para entrenamiento o evaluacion a gran escala.
- Opciones de despliegue: transformers con custom_code y el generador del repositorio (backend por defecto y backend "fast"). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste depende del numero de pasadas K y de las iteraciones del nucleo por pasada (los resultados del paper usan K=2 y ocho iteraciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Recurloop-766M | 766M | 8.192 | CORE22 31,86; GSM8K 52,01; HumanEval+ 31,71 | No disponible | Hugging Face (zgcagi) |
| Recurloop-1.3B | 1.3B | No disponible | Media 55,65% en diez tareas | No disponible | Hugging Face (zgcagi) |
| Qwen3.5-2B-Base | 2B | No disponible | Media 53,60% en diez tareas | No disponible | No disponible en la informacion proporcionada |

La comparativa directa con modelos de 700M-1B de otros autores no esta disponible en la informacion proporcionada. La unica referencia cuantitativa es la comparacion de la familia Recurloop-1.3B con Qwen3.5-2B-Base en diez tareas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable y requiere fine-tuning o prompting few-shot para tareas concretas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles: no hay garantia de calidad fuera del idioma o idiomas del corpus ZGCM-1.
- Riesgo de alucinacion propio de un modelo de 766M entrenado con 80.000 millones de tokens; los resultados en MATH-500 (29,60) y HumanEval+ (31,71) indican capacidad limitada en razonamiento matematico y codigo.
- La arquitectura requiere codigo personalizado (custom_code) y un generador especifico; no es compatible de forma directa con motores de inferencia estandar.
- El coste de inferencia depende del numero de pasadas y de iteraciones del nucleo, por lo que la latencia puede ser mayor que la de un transformer apilado de tamano equivalente.
- El checkpoint se publica en FP32, lo que triplica el uso de memoria frente a BF16.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/Recurloop-766M
- Paper (arXiv:2612.03907): https://arxiv.org/abs/2612.03907
- Coleccion Recurloop: https://huggingface.co/collections/zgcagi/recurloop
- Codigo: https://github.com/zgcagi/Recurloop
- Ejemplo de inferencia: https://github.com/zgcagi/Recurloop/blob/main/examples/generate.py
- Guia de evaluacion: https://github.com/zgcagi/Recurloop/blob/main/evaluation/README.md
- Dataset ZGCM-Recurloop-Data: https://huggingface.co/datasets/zgcagi/ZGCM-Recurloop-Data
- Provenance del checkpoint: https://huggingface.co/zgcagi/Recurloop-766M/blob/main/provenance.json
- Variantes de la familia: https://huggingface.co/zgcagi/Recurloop-113M · https://huggingface.co/zgcagi/Recurloop-400M · https://huggingface.co/zgcagi/Recurloop-1.3B
