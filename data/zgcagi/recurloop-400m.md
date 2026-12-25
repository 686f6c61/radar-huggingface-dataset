# zgcagi/Recurloop-400M

## Resumen

Recurloop-400M es un modelo de lenguaje base de la familia Recurloop Transformer, desarrollado por zgcagi (grupo de investigacion con autores como Wenjun Feng, Yifei Shen, Zhouchen Lin y Bin Shao, entre otros). Se trata de una arquitectura de transformer con bucle ("looped transformer") que reutiliza un nucleo compartido para refinar la representacion de cada token a lo largo de varios pasos de profundidad, y que ademas propaga el estado oculto resultante a la posicion siguiente como realimentacion entre tokens.

El modelo tiene 399.771.888 parametros unicos (400M en los metadatos del Hub) y se ha entrenado con 40.000 millones de tokens sobre AI2 Dolma 3 Dolmino Mix (100B-1025), con una longitud de contexto de 4.096 tokens. Es relevante ahora porque propone una alternativa eficiente en computo al escalado clasico en profundidad: segun la model card, en un experimento separado a 400M sobre un dataset fijo de 84B tokens, Recurloop alcanza la misma perdida de validacion final que una linea base con bucle usando el 41,8 % de sus FLOPs de entrenamiento.

La ficha se centra en el checkpoint de 400M, uno de los cuatro tamanos publicados de la familia (113M, 400M, 766M y 1,3B), que incluye tambien un paper en arXiv (2612.03907), codigo en GitHub y una coleccion de modelos en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurloop Transformer (transformer con nucleo compartido en bucle, realimentacion de estado entre tokens y Dynamic Hyper-Connections) |
| Parametros totales | 399.771.888 unicos (400.296.176 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en FP32 original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint con parametros FP32 originales) |
| Tamano del repositorio | 1,6 GB |
| Tokens de entrenamiento | 40B |
| Dataset de entrenamiento | AI2 Dolma 3 Dolmino Mix (100B-1025) |
| Libreria | transformers (requiere custom_code) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Recurloop es un transformer con bucle que reutiliza un nucleo compartido para refinar la representacion de cada token durante varios pasos de profundidad. A diferencia de un transformer apilado convencional, donde cada capa tiene pesos propios, aqui el mismo bloque se aplica repetidamente; ademas, el estado oculto final de cada posicion se pasa a la posicion siguiente como realimentacion entre tokens. La arquitectura usa dos flujos: uno parte solo del embedding del token y otro anade realimentacion con compuerta del estado previo; las Dynamic Hyper-Connections mezclan ambos flujos durante las iteraciones del nucleo.

El entrenamiento se realiza en paralelo sobre todas las posiciones de token. La primera pasada usa realimentacion nula; en pasadas posteriores, la posicion t recibe el estado de la pasada anterior en la posicion t-1. En el ejemplo de tres pasadas de la model card, las pasadas 2 y 3 contribuyen a la perdida de siguiente token, mientras que la pasada 1 aprende a traves de la realimentacion que suministra a la pasada 2. El modelo se entreno con 40.000 millones de tokens de AI2 Dolma 3 Dolmino Mix (100B-1025) y ventana de 4.096 tokens. No se documenta en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento; las etiquetas del Hub lo identifican como "base-model".

En decodificacion se describen dos modos: decodificacion con cache de una sola pasada (se ejecutan una o mas pasadas sobre el prompt y se conserva el KV cache de la ultima pasada y el ultimo estado oculto; cada token nuevo requiere una pasada) y decodificacion de prefijo completo con Parallel KV (cada token generado ejecuta las K pasadas, cada una con su propio KV cache). Los resultados principales del paper usan K = 2 con ocho iteraciones del nucleo compartido por pasada y decodificacion greedy en BF16.

## Capacidades

- Generacion de texto autoregresiva en ingles (el dataset de entrenamiento es AI2 Dolma, mayoritariamente en ingles; no se documentan otros idiomas).
- Modelo base sin instrucciones: no se ha sometido a fine-tuning de instrucciones ni a alineamiento documentado, por lo que su uso natural es como punto de partida para fine-tuning o evaluacion.
- Razonamiento matematico basico y resolucion de problemas tipo GSM8K y MATH-500 (con resultados parciales, ver benchmarks).
- Generacion de codigo (HumanEval+ y MBPP+), con rendimiento limitado a este tamano.
- Evaluacion de conocimiento y sentido comun mediante CORE22 y Extended46.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso con etiquetas think, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en arquitecturas eficientes: el modelo sirve como referencia reproducible para estudiar transformers con bucle y realimentacion entre tokens, comparando perdida de validacion y FLOPs de entrenamiento frente a lineas base convencionales.
- Fine-tuning de dominio en ingles: al ser un modelo base de 400M con contexto de 4.096 tokens, se puede ajustar con datasets propios para tareas de clasificacion, resumen o generacion de texto en dominios acotados con presupuesto de computo reducido.
- Experimentos de decodificacion: permite evaluar los dos modos de decodificacion documentados (cache de una pasada y Parallel KV con K = 2) y medir el compromiso entre coste de prefill y coste por token generado.
- Prototipado de pipelines de generacion de texto: con 1,6 GB de pesos en FP32, es viable cargarlo en una GPU de consumo para pruebas de integracion con la libreria transformers y el codigo de ejemplo del repositorio.
- Benchmarking academico de tareas de razonamiento y codigo: los protocolos de evaluacion publicados (GSM8K, MATH-500, HumanEval+, MBPP+, CORE22, Extended46) permiten reproducir comparativas con otros modelos de ~400M.
- Estudio de escalado de la familia Recurloop: al existir variantes de 113M, 766M y 1,3B, el checkpoint de 400M permite analizar curvas de escalado y comparar con el modelo de 1,3B, que segun la model card promedia 55,65 % en diez tareas frente al 53,60 % de Qwen3.5-2B-Base.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint de 400M (decodificacion greedy en BF16, dos pasadas con Parallel KV y ocho iteraciones del nucleo por pasada):

| Metrica | Valor |
|---|---:|
| Validation CE (menor es mejor) | 1,61 |
| QA BPB (menor es mejor) | 1,03 |
| CORE22 | 27,30 |
| Extended46 | 19,22 |
| GSM8K | 45,56 |
| MATH-500 | 17,60 |
| HumanEval+ | 17,07 |
| MBPP+ | 29,37 |

Las puntuaciones de generacion son porcentajes. La model card tambien menciona que Recurloop-1.3B promedia 55,65 % en diez tareas frente al 53,60 % de Qwen3.5-2B-Base, y que en un experimento a 400M sobre un dataset fijo de 84B tokens Recurloop alcanza la perdida de validacion final de la linea base con bucle usando el 41,8 % de sus FLOPs de entrenamiento. No se proporcionan resultados de benchmarks para el checkpoint de 400M frente a modelos comparables de su mismo tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP32 para los pesos; en BF16/FP16 alrededor de 0,8 GB; en cuantizaciones de 8 bits o 4 bits seria menor, aunque no se documentan variantes cuantizadas oficiales. A esto hay que sumar el KV cache, que en el modo Parallel KV con K = 2 usa dos conjuntos de caches.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP32 con margen para activaciones y cache; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o fine-tuning se recomienda una GPU de datacenter (A100, H100) o una RTX 4090, aunque no se publican requisitos oficiales.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 8 GB o mas, incluso en FP32.
- Opciones de despliegue: la model card indica el uso de transformers con custom_code y un script de ejemplo (`python -m examples.generate`), con un backend "fast" opcional. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el generador por defecto usa dos pasadas, cada una con su propio KV cache, y que el modo Parallel KV con K = 2 evita recalcular tokens anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Recurloop-400M | 400M | 4.096 | GSM8K 45,56; HumanEval+ 17,07; CORE22 27,30 | no disponible | Hugging Face, codigo en GitHub, paper en arXiv |
| Qwen3.5-2B-Base | ~2B | no disponible | 53,60 % de media en diez tareas (dato de la model card de Recurloop) | no disponible en la informacion proporcionada | Hugging Face |
| Recurloop-1.3B | ~1,3B | no disponible | 55,65 % de media en diez tareas (dato de la model card) | no disponible | Hugging Face |
| Recurloop-113M | ~113M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de Recurloop-400M frente a modelos de su mismo tamano (por ejemplo, modelos base de ~400M de otras familias), por lo que la comparativa cuantitativa a igualdad de parametros no esta disponible.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento documentado: no sigue instrucciones de forma fiable y puede generar contenido incoherente o inapropiado si se usa directamente en produccion.
- Riesgo de alucinacion: al ser un modelo de 400M entrenado con 40B tokens, su conocimiento factual es limitado y las respuestas pueden ser incorrectas o inventadas.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas: no se documenta soporte multilingue; el dataset de entrenamiento (AI2 Dolma) es mayoritariamente en ingles, por lo que el rendimiento en castellano es previsiblemente bajo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar el repositorio y el paper antes de usarlo en produccion.
- Requiere custom_code en transformers: la carga del modelo depende de codigo personalizado del autor, lo que anade riesgo de mantenimiento y compatibilidad con versiones futuras de la libreria.
- Los resultados de decodificacion dependen del modo elegido (cache de una pasada frente a Parallel KV con K = 2 y ocho iteraciones del nucleo); no se documentan resultados en otros modos.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/Recurloop-400M
- Paper (arXiv:2612.03907): https://arxiv.org/abs/2612.03907
- Coleccion Recurloop en Hugging Face: https://huggingface.co/collections/zgcagi/recurloop
- Codigo en GitHub: https://github.com/zgcagi/Recurloop
- Ejemplo de inferencia: https://github.com/zgcagi/Recurloop/blob/main/examples/generate.py
- Guia de evaluacion: https://github.com/zgcagi/Recurloop/blob/main/evaluation/README.md
- Procedencia del checkpoint: https://huggingface.co/zgcagi/Recurloop-400M/blob/main/provenance.json
- Variante 113M: https://huggingface.co/zgcagi/Recurloop-113M
- Variante 766M: https://huggingface.co/zgcagi/Recurloop-766M
- Variante 1.3B: https://huggingface.co/zgcagi/Recurloop-1.3B
