# rodnik05/llm-calculator

## Resumen

LLM Calculator (ArithmeticLM) es un modelo de lenguaje simbólico entrenado desde cero por el usuario rodnik05 para evaluar expresiones aritméticas con enteros. Con 31 480 832 parámetros, se distribuye en el Hub de Hugging Face con la librería `transformers` y requiere código personalizado (`trust_remote_code=True`) para su carga.

El modelo emplea una arquitectura basada en bloques Llama: 12 bloques, dimensión oculta de 512, 16 cabezas de atención y FFN de 1024, con una ventana de contexto de 16 512 tokens. Su innovación principal es un RoPE posicional de dos componentes que codifica tanto la posición del símbolo en la secuencia como la posición del dígito dentro de cada número, permitiendo además reordenar dígitos internamente durante el cálculo.

Es relevante como ejemplo de especialización extrema: en lugar de un modelo generalista, se trata de un sistema que resuelve un dominio acotado (aritmética entera) con alta precisión declarada (96,6 % en 500 casos de test abierto), lo que lo convierte en una referencia útil para estudiar entrenamiento simbólico, tokenización numérica y evaluación de razonamiento aritmético en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (12 bloques, código personalizado `arithmetic_model.py`) |
| Parametros totales | 31 480 832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors a precisión original) |
| Idiomas soportados | no disponibles (modelo simbólico orientado a expresiones aritméticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de 12 bloques tipo Llama con dimensión oculta de 512, 16 cabezas de atención y FFN de 1024, según indica la model card. La modificación clave es el uso de un RoPE de "dos ejes" (posición del símbolo en la secuencia y posición del dígito dentro del número), lo que permite al modelo razonar sobre la magnitud y el orden de los dígitos de cada operando. La model card menciona explícitamente que el modelo "cambia el orden de los dígitos dentro de los números", lo que sugiere una capacidad aprendida de reordenamiento interno durante el cálculo.

El entrenamiento se realizó "desde cero" sobre expresiones enteras ("целочисленных выражениях", según la model card). No se detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO; estos datos no están disponibles en la información proporcionada. La generación incluye trazas intermedias: el ejemplo muestra la salida `8-5-(1-8)=8-5=3;1-8=-7;3-(-7)=10`, es decir, el modelo produce los pasos de cálculo separados por punto y coma antes del resultado final.

## Capacidades

- Evaluación de expresiones aritméticas enteras sin espacios y terminadas en el signo `=`.
- Generación de trazas de cálculo intermedias (pasos separados por `;`) además del resultado.
- Reordenamiento interno de dígitos dentro de números para facilitar el cálculo.
- Manejo de números negativos y paréntesis anidados (según el ejemplo de la model card).
- Modelo especializado en un único dominio; no se declaran capacidades generales de lenguaje natural, código, tool calling, agentes o multilingüismo.

## Casos de uso

- Validación simbólica de expresiones aritméticas: útil como oráculo de bajo coste computacional para comprobar resultados de calculadoras o de sistemas de evaluación automática en tareas de matemáticas básicas.
- Generación de trazas de razonamiento para datasets de entrenamiento: el modelo produce pasos intermedios (`8-5=3;1-8=-7;3-(-7)=10`) que pueden emplearse como datos sintéticos supervisados en pipelines de destilación.
- Evaluación de investigaciones sobre RoPE y tokenización numérica: al ser un modelo pequeño con un RoPE de dos ejes, sirve como banco de pruebas controlado para comparar esquemas de codificación posicional de dígitos.
- Docencia y experimentación en entrenamiento desde cero: con 31 M de parámetros y pesos en safetensors (repositorio de 0,1 GB), permite reproducir el ciclo de carga, inferencia y análisis en entornos académicos.
- Componente auxiliar en agentes de cálculo: integrado mediante `AutoModelForCausalLM` y `max_new_tokens` bajo control, puede resolver subexpresiones aritméticas en bucles multi-paso siempre que se respete el formato sin espacios terminado en `=`.
- Pruebas de robustez aritmética: útil para medir tasas de acierto por longitud de número, ya que la model card reporta diferencia entre longitudes conocidas (93,57 %) y números más largos (61,61 %).

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Test abierto (500 casos) | 483 de 500 correctos (96,6 %) |
| Validacion local V1, longitudes conocidas | 93,57 % |
| Validacion local V1, números más largos | 61,61 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte de que los errores se concentran especialmente en la multiplicación de números largos y que los tests cerrados no están incluidos en estas cifras.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 31 480 832 parámetros; en FP32 ocupa aproximadamente 126 MB, en FP16/BF16 unos 63 MB y en cuantización de 8 bits unos 32 MB (sin contar buffers de activación y KV cache).
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres de VRAM; cabe holgadamente en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media (RTX 3060, GTX 1660) e incluso en CPU.
- Sí cabe en GPU de consumo: la VRAM necesaria es mínima; el cuello de botella real será el coste del código personalizado y la longitud de la secuencia (contexto de 16 512 tokens), no el tamaño de los pesos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado con Transformers 5.16.1 y PyTorch), text-generation-inference (según los tags del Hub) y endpoints compatibles. No se declaran formatos GGUF ni soporte explícito para llama.cpp u Ollama, aunque el tamaño permitiría conversiones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables con la misma arquitectura y especialización (calculadora aritmética simbólica con RoPE de dos ejes). Los modelos del ecosistema Llama de tamaño adulto (p. ej. Llama 3 8B) no son directamente comparables en propósito ni en grado de especialización. Se indica: no disponible.

## Limitaciones y advertencias

- Importante degradación en números largos: la precisión cae del 93,57 % a longitudes conocidas al 61,61 % con números más largos, con errores concentrados en multiplicación de operandos largos.
- Ausencia de licencia declarada: no consta licencia en el Hub, por lo que no puede asumirse permiso para uso comercial ni redistribución; debe contactarse con el autor antes de cualquier despliegue.
- Formato de entrada estricto: requiere expresiones sin espacios y terminadas en `=`. Cualquier formato distinto eleva el riesgo de salida incorrecta.
- Código personalizado: el uso exige `trust_remote_code=True`, lo que implica revisar `arithmetic_model.py` antes de ejecutarlo en entornos productivos.
- Sin capacidades generales: no se ha entrenado (ni se declara) para lenguaje natural, código, tool calling, agentes ni multilingüismo; su uso fuera del dominio aritmético no está respaldado.
- Riesgo de alucinación en resultados: al ser un modelo generativo, puede producir resultados aritméticos plausibles pero incorrectos; se recomienda validación con un oráculo simbólico (e.g. Python `eval` con restricciones) en producción.
- Resultados medidos en dataset propio: las cifras del 96,6 % corresponden a test abierto, no a tests cerrados, lo que limita la confianza en la generalización.
- Repositorio creado y actualizado el 2026-12-31, con 0 descargas y 0 likes: ecosistema mínimo, poca evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodnik05/llm-calculator
- No se encontraron papers, blogs, repositorios adicionales ni demos en la búsqueda web proporcionada.
