# qaz1029/picomath-1m

## Resumen

PicoMath-1M es un transformer decoder-only extremadamente pequeno (994.688 parametros entrenables) desarrollado por qaz1029 y entrenado especificamente para realizar aritmetica exacta con numeros enteros: suma, resta, multiplicacion, division con resto y expresiones mixtas con parentesis. No es un modelo de proposito general: no mantiene conversacion, no responde preguntas factuales, no genera codigo ni razonamiento general.

El modelo emplea una arquitectura transformer estandar (d_model=128, 5 capas, 4 cabezas, SwiGLU, RoPE, RMSNorm, embeddings atados) con un vocabulario de 40 tokens y una longitud maxima de secuencia de 8192. Una transformacion externa fija invierte el orden de los digitos antes de entrar en el modelo (menos significativo primero) y revierte la respuesta a la salida.

Su relevancia es principalmente de investigacion: demuestra que un modelo de menos de un millon de parametros puede aprender aritmetica entera exacta dentro de rangos acotados mediante un curriculo de entrenamiento por etapas y datos sinteticos generados en vivo. No supera a una calculadora convencional y sus rangos de entrenamiento son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, RoPE, RMSNorm, embeddings atados, sin sesgos |
| Parametros totales | 994.688 (limite duro en codigo: 1.000.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch y safetensors en punto flotante) |
| Idiomas soportados | no disponible como idioma natural; solo digitos y operadores `+ - * / ( )` |
| Licencia | no disponible |
| Formato de pesos | `picomath_checkpoint.pt` (PyTorch), `model.safetensors`, `config.json`, `pico_model.py` |

## Arquitectura y entrenamiento

Transformer decoder-only con d_model=128, 5 capas, 4 cabezas de atencion, feed-forward SwiGLU con dimension interna 344, RoPE, RMSNorm, embeddings de token atados a la capa de salida, sin sesgos y dropout 0. Vocabulario de 40 tokens y longitud maxima de secuencia de 8192. El codigo impone un limite duro de 1.000.000 de parametros entrenables.

Entrenamiento por curriculo en etapas: suma, resta, multiplicacion por un digito, multiplicacion larga, division, expresiones mixtas y pulido final. Los datos se generan sinteticamente en vivo con respuestas enteras exactas y comprobacion linea a linea. Se usan splits train/val/test por huella hash, AdamW con lr 1e-3 (1000 pasos de warmup y luego constante), bf16, aproximadamente 32k tokens supervisados por paso y EMA 0.999. Los archivos incluyen pesos, pesos EMA, configuraciones y metadatos de paso/validacion.

Una transformacion externa fija invierte cada numero (digito menos significativo primero) antes de entrar al modelo y revierte la respuesta a la salida; no realiza aritmetica. El modelo genera lineas de trabajo digito a digito, cada una con el estado completo necesario para la siguiente.

## Capacidades

- Aritmetica exacta con numeros enteros dentro de los rangos entrenados: suma y resta hasta 12 digitos; multiplicacion por un digito hasta 12x1; multiplicacion larga hasta 6x6 digitos; division hasta 8 entre 3 digitos; expresiones mixtas hasta 4 operaciones con literales de hasta 3 digitos.
- Division independiente devuelve cociente y resto; la division dentro de una expresion mixta devuelve solo el cociente.
- Entrada restringida a digitos y a los operadores `+ - * / ( )`.
- Generacion de lineas de trabajo digito a digito con estado explicito.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, vision, audio ni conversacion.
- No procesa texto en lenguaje natural, decimales, fracciones, porcentajes, exponentes, variables ni algebra.

## Casos de uso

- Investigacion sobre eficiencia de modelos pequenos: evaluar cuanta capacidad aritmetica puede adquirir un transformer de menos de un millon de parametros mediante curriculos por etapas.
- Generacion de datos sinteticos de aritmetica con trazas: servir como referencia para construir datasets supervisados paso a paso con respuestas exactas verificables.
- Analisis pedagogico de representacion: estudiar como un modelo con inversion de digitos y lineas de trabajo intermedio resuelve operaciones sin calculadora.
- Pruebas unitarias de pipelines de inferencia personalizada: validar carga de checkpoints propios, configuracion de atencion y evaluacion exacta en entornos GPU.
- Experimentos de extrapolacion: medir el fallo fuera de rango (por ejemplo, multiplicacion de 10x9 digitos) como caso de estudio de generalizacion.
- Demostracion tecnica reproducible: el repositorio de GitHub incluye generador de datos, pipeline de entrenamiento, `demo.py` y `evaluate.py` para repetir el experimento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta validacion interna: cada etapa alcanzo 1.0000 en una validacion fija de 100 muestras, y la etapa 1 verifico 999/1000 en una muestra mayor. El conjunto de test reservado aun no se ha ejecutado. Se documenta como fallo verificado la multiplicacion de 10x9 digitos, fuera del rango de entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para pesos (994.688 parametros en bf16/fp32) mas memoria de activaciones; el codigo de inferencia es exclusivamente GPU por diseno.
- GPU recomendadas: cualquier GPU CUDA; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer NVIDIA con CUDA; no hay soporte CPU documentado en el codigo.
- Opciones de despliegue: PyTorch con `pico_model.py` y `picomath_checkpoint.pt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de practicamente un millon de parametros especializados en aritmetica entera exacta con curriculum por etapas. Cualquier comparacion con LLM generales de ~1B parametros esta fuera de alcance, ya que segun la propia model card esos modelos no fueron entrenados para esta tarea concreta.

## Limitaciones y advertencias

- Solo aritmetica entera exacta: no chat, no hechos, no codigo, no razonamiento general.
- Solo numeros enteros: sin decimales, fracciones, porcentajes, exponentes, variables ni algebra.
- Entrada restringida a digitos y `+ - * / ( )`; debe usarse `*` y no `x` ni `×`.
- Los rangos de entrenamiento son acotados; fuera de ellos la extrapolacion es poco fiable (fallo verificado en 10x9 digitos).
- En expresiones mixtas los resultados intermedios nunca son negativos en entrenamiento; la division dentro de una mixta devuelve solo el cociente.
- El conjunto de test reservado no se ha ejecutado todavia.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Requiere CUDA: el codigo de entrenamiento e inferencia es GPU-only por diseno.
- Riesgo de alucinacion en el dominio tratado: fuera de rango puede producir resultados incorrectos con formato valido.
- Una calculadora convencional es mas precisa y rapida para esta tarea; el valor del modelo es de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/qaz1029/picomath-1m
- Repositorio GitHub: https://github.com/Sharar12/picomath-1m
- Archivo `FORMAT.md` del repositorio (formato de lineas de trabajo): https://github.com/Sharar12/picomath-1m/blob/main/FORMAT.md
