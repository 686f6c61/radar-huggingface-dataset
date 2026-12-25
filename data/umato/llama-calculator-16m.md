# Umato/llama-calculator-16m

## Resumen

Llama Calculator 16M es un modelo de lenguaje de 16,05 millones de parametros desarrollado por Umato, entrenado desde cero sobre expresiones aritmeticas generadas de forma sintetica. Su proposito es actuar como calculadora entera: recibe una expresion sin espacios terminada en `=` y genera los calculos intermedios junto con el resultado final. Soporta parentesis, suma, resta, multiplicacion y division entera (sin decimales).

El modelo emplea una arquitectura tipo Llama (transformer decoder-only) con 12 capas, anchura de 320, FFN de 960 y 10 cabezas de atencion, con una ventana de contexto de solo 256 tokens y un vocabulario reducido de 200 tokens. Es un ejemplo de modelo ultra-pequeno especializado en una tarea acotada, disenado para ejecutarse en hardware muy modesto (el autor lo valido en una Tesla T4).

Su relevancia es principalmente experimental y educativa: demuestra hasta que punto una arquitectura transformer minima puede aprender aritmetica con seguimiento de pasos intermedios, y documenta de forma transparente sus limites (caida fuerte del rendimiento en expresiones fuera de distribucion). No es un modelo de proposito general ni cuenta con licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama |
| Parametros totales | 16.046.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la tarea es aritmetica sobre digitos; la model card esta en ruso) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas | 12 |
| Anchura (hidden size) | 320 |
| FFN | 960 |
| Cabezas de atencion | 10 |
| Vocabulario | 200 tokens |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuracion clasica de Llama (RMSNorm, atencion multi-cabeza, MLP con activacion tipo SwiGLU), pero escalado a un tamano minimo: 12 capas, dimension oculta 320, FFN 960 y 10 cabezas de atencion. El vocabulario es de solo 200 tokens, lo que refleja que el modelo no procesa lenguaje natural sino secuencias de digitos y operadores. Una particularidad del diseno es que, en la expresion de entrada, el token de cada digito depende de su posicion (su "rango" o lugar decimal), mientras que en la solucion generada se usan digitos en notacion normal.

El entrenamiento se realizo desde cero sobre expresiones aritmeticas generadas sinteticamente, en cuatro etapas documentadas bajo el nombre de checkpoint "DivStep Control". En la primera etapa se entreno con expresiones de dificultad variable; en la segunda se aumento la proporcion de expresiones largas; en la tercera se amplio el limite de escritura de la solucion de 64 a 128 tokens; y en la cuarta, sobre 500.000 ejemplos, 150.000 correspondian a division y 140.000 a expresiones mixtas. La funcion de perdida incluia los tokens de la solucion y el token EOS. El modelo genera pasos intermedios: por ejemplo, para `61*8-5=` produce `884=488=483`, donde el primer bloque es el producto 61 x 8 con los digitos en orden inverso, seguido de 488 en notacion normal y el resultado de la resta, 483. La validacion se realizo con PyTorch 2.11.0 y Transformers 5.20.2 sobre una Tesla T4.

## Capacidades

- Evaluacion de expresiones aritmeticas enteras con parentesis, suma, resta, multiplicacion y division entera.
- Generacion de calculos intermedios paso a paso antes del resultado final (cadena de pasos, no solo la respuesta).
- Decodificacion greedy determinista (el autor recomienda `do_sample=False`, `num_beams=1`).
- Control de finalizacion mediante token EOS: el script de referencia comprueba que la generacion termina en EOS antes de aceptar la respuesta.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera de la aritmetica.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo "thinking" explicito ni de vision o audio.

## Casos de uso

- Validacion de expresiones aritmeticas en pipelines de datos: el modelo puede usarse como verificador rapido de resultados enteros en conjuntos sinteticos, comparando la salida tras el ultimo `=` con el valor de referencia; su tamano (16M) permite ejecutarlo en CPU.
- Prototipado de modelos aritmeticos minimos: sirve como linea base reproducible para investigar como transformers pequenos aprenden a descomponer operaciones en pasos intermedios, con codigo y metricas publicadas.
- Pruebas de tokenizacion posicional: el diseno de tokens dependientes del rango del digito lo convierte en un banco de pruebas para estudiar esquemas de tokenizacion numerica.
- Docencia y divulgacion: ejemplo compacto (12 capas, 200 tokens de vocabulario) para explicar el ciclo completo de entrenamiento, evaluacion y despliegue de un transformer decoder-only.
- Evaluacion de robustez frente a OOD: util para estudiar la degradacion de modelos pequenos cuando la longitud de las expresiones se duplica (caida de 80,0% a 33,8% en EM).
- Despliegue en entornos con recursos minimos: al ocupar ~0,1 GB en safetensors, puede integrarse en scripts de calculo simbolico ligero o en entornos embebidos donde no cabe un modelo mayor.
- Generacion de datos de entrenamiento para modelos mayores: sus trazas intermedias pueden servir como datos sinteticos etiquetados de razonamiento aritmetico.

## Benchmarks y rendimiento

Metrica: Exact Match con decodificacion greedy y limite de 159 tokens nuevos. El evaluador compara el numero tras el ultimo `=` con la referencia; si no hay `=`, se compara la cadena completa. Se exige EOS para dar por valida la respuesta.

| Muestra | Aciertos | EM |
|---|---:|---:|
| Validation | 856 / 1.000 | 85,6% |
| Fresh3 | 835 / 1.000 | 83,5% |
| Public | 400 / 500 | 80,0% |
| Sintetico OOD | 169 / 500 | 33,8% |

Fresh3 contiene expresiones nuevas de longitud normal. En el conjunto OOD sintetico la longitud maxima de expresion se duplica; la mayor caida se da en multiplicacion: de 100 ejemplos resuelve 81 en Public y 3 en OOD. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M parametros, ~64 MB en fp32; ~32 MB en fp16/bf16), mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna; el autor lo valido en una Tesla T4. Cabe en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer y tambien en CPU: al ser un modelo de 16M y contexto de 256 tokens, la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El limite de 159 tokens nuevos por generacion acota el coste por consulta.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio modelo se describe como una implementacion minima de la arquitectura Llama (12 capas, 320 de anchura), por lo que cualquier comparacion con Llama 3 o Llama 2 no seria homogenea: aquellos son modelos de lenguaje general de miles de millones de parametros, mientras que este es una calculadora aritmetica de 16M con vocabulario de 200 tokens. No se dispone de datos de licencia, idiomas ni benchmarks estandar para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- Riesgo de alucinacion aritmetica: el modelo genera pasos intermedios que pueden ser incorrectos; el EM cae al 33,8% en expresiones OOD con longitud duplicada.
- Degradacion severa en multiplicacion con expresiones largas: 3 aciertos de 100 en OOD frente a 81 de 100 en Public.
- Contexto muy limitado (256 tokens): las expresiones y sus soluciones deben caber en esa ventana; el autor fija un limite de 159 tokens nuevos por generacion.
- Requisito de EOS: si la generacion no termina en EOS antes del limite, la respuesta debe descartarse (el script de referencia lanza un error).
- Formato de entrada estricto: expresion sin espacios y con `=` final; no se documenta tolerancia a otros formatos.
- Solo enteros: la division es entera; no hay soporte de decimales, numeros negativos documentado ni funciones matematicas adicionales.
- Sin capacidades de lenguaje natural: no es adecuado para dialogo, codigo, traduccion ni tareas generales.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no declarados: la model card esta en ruso y el modelo no procesa texto libre.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datos sinteticos, el riesgo principal es de distribucion (expresiones fuera del rango de longitudes visto en entrenamiento).

## Enlaces

- Hugging Face: https://huggingface.co/Umato/llama-calculator-16m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
